"""Stand-in MicroPython hardware for running firmware/tempsense_oled.py on a computer against pin recordings from
tb_cosim.v. Everything runs on one virtual clock (nanoseconds): time.sleep_ms and the blocking calls advance it, the
UART and PIO models hand over only what the chip has sent by then.

Modelled: UART receiver (start-bit detect, mid-bit sampling, stop-bit check, 256-byte buffer), PIO sampler state
machine (one in_(pins, 1) per cycle with autopush), SoftSPI + SSD1309 controller (command parser, address window,
display RAM), FrameBuffer MONO_VLSB (pixels for fill/fill_rect/pixel/line; text is recorded, not rasterised).
Not modelled: electrical levels, pad delays, where inside a bit the PIO samples, real execution speed of MicroPython.
"""
import bisect, sys, types
from pathlib import Path

W, H = 128, 64


class StopSim(Exception):
    pass


class World:
    def __init__(self, rundir, board=None):
        d = Path(rundir)
        meta = dict(l.split() for l in (d / "meta.txt").read_text().splitlines())
        self.bs_t0 = int(meta["bs_t0_ns"]); self.bs_dt = int(meta["bs_period_ns"]); self.rel = int(meta["reset_release_ns"])
        ev = [l.split() for l in (d / "ser.txt").read_text().splitlines()]
        self.ser_t = [int(a) for a, b in ev]; self.ser_v = [1 if b in "1x" else 0 for a, b in ev]   # undriven before reset reads idle
        self.bs = (d / "bs.txt").read_bytes()
        self.conv = [tuple(map(int, l.split())) for l in (d / "conv.txt").read_text().splitlines()]
        self.end = self.bs_t0 + len(self.bs) * self.bs_dt
        self.now = 0                 # firmware time, ns
        self.t_release = None        # firmware time at which the chip left reset (chip time 0)
        self.log = []                # board calls
        self.shows = []              # (firmware time, chip time, texts, display RAM copy)
        self.oled = None; self.fbs = []; self.uarts = []; self.sms = []; self.pinmodes = []
        self.board = board

    def chip(self):                  # chip time now, or None while it is still in reset
        return None if self.t_release is None else self.now - self.t_release + self.rel

    def advance(self, ns):
        self.now += int(ns)
        c = self.chip()
        if c is not None and c > self.end - 60_000_000:
            raise StopSim

    def ser_at(self, t):
        return self.ser_v[max(0, bisect.bisect_right(self.ser_t, t) - 1)]


def uart_bytes(w, baud):
    """Decode the whole serial recording the way a UART does. Returns [(time the byte is complete, byte)], framing errors."""
    bit = 1e9 / baud; out = []; ferr = 0; i = 1; n = len(w.ser_t); ready = 0
    while i < n:
        t = w.ser_t[i]
        if w.ser_v[i] == 0 and w.ser_v[i - 1] == 1 and t >= ready:
            if w.ser_at(t + bit / 2) == 0:
                b = sum(w.ser_at(t + (1.5 + k) * bit) << k for k in range(8))
                if w.ser_at(t + 9.5 * bit) == 1: out.append((t + 9.5 * bit, b))
                else: ferr += 1
                ready = t + 9.5 * bit
        i += 1
    return out, ferr


class FrameBuffer:
    def __init__(self, buf, w, h, fmt):
        assert (w, h, fmt) == (W, H, "MONO_VLSB") and len(buf) == W * H // 8
        self.buf = buf; self.texts = []; self.clipped = []; WORLD.fbs.append(self)

    def pixel(self, x, y, c=None):
        if not (0 <= x < W and 0 <= y < H):
            self.clipped.append(("pixel", x, y)); return
        if c: self.buf[(y >> 3) * W + x] |= 1 << (y & 7)
        else: self.buf[(y >> 3) * W + x] &= ~(1 << (y & 7))

    def fill(self, c):
        for i in range(len(self.buf)): self.buf[i] = 0xFF if c else 0
        self.texts = []

    def fill_rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w): self.pixel(xx, yy, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0); dy = -abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx + dy
        while True:
            self.pixel(x0, y0, c)
            if x0 == x1 and y0 == y1: break
            e2 = 2 * e
            if e2 >= dy: e += dy; x0 += sx
            if e2 <= dx: e += dx; y0 += sy

    def text(self, s, x, y, c=1):
        if not (0 <= x and x + 8 * len(s) <= W and 0 <= y and y + 8 <= H): self.clipped.append(("text", s, x, y))
        self.texts.append((s, x, y))


class Pin:
    IN, OUT, PULL_UP, PULL_DOWN = "in", "out", "up", "down"

    def __init__(self, n, mode=None, pull=None, value=None):
        self.n = n; self.mode = mode; self.v = 1 if value is None and pull == Pin.PULL_UP else (value or 0)
        if mode is not None and WORLD is not None: WORLD.pinmodes.append((n, mode))

    def __call__(self, v=None):
        if v is None: return self.v
        self.v = v
        if WORLD.oled: WORLD.oled.pin(self.n, v)

    value = __call__


class SSD1309:
    """Display controller as seen from the SPI pins: commands with DC low, display RAM writes with DC high."""
    NARG = {0x20: 1, 0x21: 2, 0x22: 2, 0x81: 1, 0x8D: 1, 0xA8: 1, 0xD3: 1, 0xD5: 1, 0xD9: 1, 0xDA: 1, 0xDB: 1}

    def __init__(self, sck, mosi):
        self.sck, self.mosi = sck, mosi; self.pins = {}; self.ram = bytearray(W * H // 8)
        self.on = False; self.mode = 2; self.col = [0, W - 1]; self.page = [0, 7]; self.c = 0; self.p = 0
        self.remap = self.flip = False; self.resets = 0; self.bad = []; self.cmds = []

    def pin(self, n, v):
        import tempsense_oled as m
        if n == m.PIN_RST and self.pins.get(n, 1) == 1 and v == 0:
            self.resets += 1; self.on = False; self.mode = 2; self.col = [0, W - 1]; self.page = [0, 7]
        self.pins[n] = v

    def write(self, data):
        import tempsense_oled as m
        if self.pins.get(m.PIN_CS, 1) != 0: self.bad.append("SPI write with CS high"); return
        if self.pins.get(m.PIN_RST, 0) != 1: self.bad.append("SPI write while in reset"); return
        if self.pins.get(m.PIN_DC, 0) == 0:
            i = 0
            while i < len(data):
                c = data[i]; na = self.NARG.get(c, 0); a = list(data[i + 1:i + 1 + na]); i += 1 + na
                self.cmds.append((c, a))
                if len(a) < na: self.bad.append("command 0x%02X cut short" % c)
                elif c == 0x20: self.mode = a[0]
                elif c == 0x21: self.col = a; self.c = a[0]
                elif c == 0x22: self.page = a; self.p = a[0]
                elif c == 0xAE: self.on = False
                elif c == 0xAF: self.on = True
                elif c in (0xA0, 0xA1): self.remap = c == 0xA1
                elif c in (0xC0, 0xC8): self.flip = c == 0xC8
                elif not (na or c in (0xA4, 0xA5, 0xA6, 0xA7, 0xE3) or 0x40 <= c <= 0x7F): self.bad.append("unknown command 0x%02X" % c)
        else:
            if self.mode != 0: self.bad.append("data written outside horizontal addressing mode")
            for b in data:
                self.ram[self.p * W + self.c] = b
                self.c += 1
                if self.c > self.col[1]:
                    self.c = self.col[0]; self.p += 1
                    if self.p > self.page[1]: self.p = self.page[0]
            if len(data) == W * H // 8:
                f = WORLD.fbs[-1]
                WORLD.shows.append((WORLD.now, WORLD.chip(), list(f.texts), bytes(self.ram), self.on))


class SoftSPI:
    def __init__(self, baudrate=500_000, polarity=0, phase=0, sck=None, mosi=None, miso=None):
        assert (polarity, phase) == (0, 0), "SSD1309 needs SPI mode 0"
        self.baud = baudrate; WORLD.oled = SSD1309(sck.n, mosi.n)

    def write(self, data):
        WORLD.oled.write(bytes(data)); WORLD.advance(len(data) * 8 * 1e9 / self.baud)


class UART:
    RXBUF = 256

    def __init__(self, n, baudrate=115200, rx=None, tx=None, bits=8, parity=None, stop=1):
        assert n == 0 and bits == 8 and parity is None and stop == 1
        self.rxpin = rx.n; self.baud = baudrate; self.t_open = WORLD.now
        self.stream, self.ferr = uart_bytes(WORLD, baudrate); self.i = 0; self.lost = 0; WORLD.uarts.append(self)

    def read(self):
        c = WORLD.chip()
        if c is None: return None
        j = self.i
        while j < len(self.stream) and self.stream[j][0] <= c: j += 1
        got = [b for t, b in self.stream[self.i:j] if t - 9.5e9 / self.baud >= self.t_open - WORLD.t_release + WORLD.rel]   # bytes that began before the UART was opened are not received
        self.i = j
        if len(got) > self.RXBUF: self.lost += len(got) - self.RXBUF; got = got[:self.RXBUF]
        return bytes(got) if got else None


class _PIO:
    SHIFT_LEFT, SHIFT_RIGHT, JOIN_NONE, JOIN_TX, JOIN_RX = 0, 1, 0, 1, 2


def asm_pio(**kw):
    def deco(f):
        prog = []
        f.__globals__["in_"] = lambda src, n: prog.append(("in", src, n))
        f.__globals__["pins"] = "pins"
        f()
        return {"prog": prog, **kw}
    return deco


class StateMachine:
    """The sampler program only: in_(pins, n) once per cycle, autopush at 32 bits. Pins come from the recordings:
    GPIO26 = uio[1] (bs.txt), GPIO27 = uio[2] (comp, not recorded, read as 0), GPIO28 = uio[3] (what the board drives),
    GPIO29 = uio[4] (ser.txt)."""
    def __init__(self, n, prog, freq=None, in_base=None):
        pr = prog["prog"]
        assert len(pr) == 1 and pr[0][:2] == ("in", "pins") and prog.get("autopush") and prog.get("push_thresh") == 32, "only the one-instruction sampler is modelled"
        self.nb = pr[0][2]; self.left = prog.get("in_shiftdir") == _PIO.SHIFT_LEFT; self.freq = freq; self.pin = in_base.n
        self.on = False; self.t0 = None; WORLD.sms.append(self); self.captures = []

    def active(self, v=None):
        if v is None: return self.on
        if v and not self.on: self.t0 = WORLD.chip()
        self.on = bool(v)

    def restart(self): pass
    def rx_fifo(self): return 0

    def pinval(self, g, t):
        w = WORLD
        if g == 26:
            j = int((t - w.bs_t0) // w.bs_dt); return 1 if 0 <= j < len(w.bs) and w.bs[j] == 0x31 else 0
        if g == 28: return (w.board.uio_in.value >> 3) & 1 if isinstance(w.board, SimpleBoard) else 0
        if g == 29: return w.ser_at(t)
        return 0

    def get(self, buf=None):
        """Blocking read of len(buf) words: samples the recorded pins at t0 + k / freq."""
        assert self.on
        n = 1 if buf is None else len(buf); out = []
        per = 1e9 / self.freq; w = WORLD; nb = self.nb; ns = 32 // nb; mask = (1 << nb) - 1
        for i in range(n):
            v = 0
            for k in range(ns):
                t = self.t0 + (i * ns + k) * per
                x = sum(self.pinval(self.pin + q, t) << q for q in range(nb))
                v = ((v << nb) | x) & 0xFFFFFFFF if self.left else (v >> nb) | (x << (32 - nb))
            out.append(v)
        t_end = self.t0 + n * ns * per
        self.captures.append((self.t0, t_end))
        w.advance(max(0, t_end - w.chip())); self.t0 = t_end
        if buf is None: return out[0]
        for i, v in enumerate(out): buf[i] = v


class _Sig:           # a port of the simple stand-in board: .value and item assignment
    def __init__(self, name): self.name = name; self._v = 0
    @property
    def value(self): return self._v
    @value.setter
    def value(self, v): self._v = int(v); WORLD.log.append((self.name, self._v))
    def __setitem__(self, i, v): self.value = (self._v & ~(1 << i)) | (int(v) << i)


class SimpleBoard:
    """Used when the real Tiny Tapeout SDK is not in the loop: accepts the calls the firmware makes and records them."""
    def __init__(self):
        self.ui_in, self.uio_in, self.uio_oe_pico = _Sig("ui_in"), _Sig("uio_in"), _Sig("uio_oe_pico")
        outer = self

        class Shuttle:
            def __getattr__(s, name):
                return types.SimpleNamespace(enable=lambda: WORLD.log.append(("enable", name)))
        self.shuttle = Shuttle()

    mode = property(lambda s: s._mode, lambda s, v: (setattr(s, "_mode", v), WORLD.log.append(("mode", v)))[0])
    _mode = None

    def clock_project_PWM(self, f): WORLD.log.append(("clock", f))

    def reset_project(self, on):
        WORLD.log.append(("reset", bool(on)))
        if not on and WORLD.t_release is None: WORLD.t_release = WORLD.now

    @classmethod
    def get(cls): return WORLD.board


WORLD = None


def install(rundir, real_sdk=False):
    """Create the world and put the stand-in modules where the firmware's imports find them."""
    global WORLD
    WORLD = World(rundir)
    t = types.ModuleType("time")
    t.ticks_ms = lambda: WORLD.now // 1_000_000
    t.ticks_us = lambda: WORLD.now // 1000
    t.ticks_diff = lambda a, b: a - b
    t.sleep_ms = lambda ms: WORLD.advance(ms * 1e6)
    t.sleep_us = lambda us: WORLD.advance(us * 1e3)
    t.sleep = lambda s: WORLD.advance(s * 1e9)
    mach = types.ModuleType("machine"); mach.Pin = Pin; mach.SoftSPI = SoftSPI; mach.UART = UART
    fbm = types.ModuleType("framebuf"); fbm.FrameBuffer = FrameBuffer; fbm.MONO_VLSB = "MONO_VLSB"
    rp2 = types.ModuleType("rp2"); rp2.PIO = _PIO; rp2.asm_pio = asm_pio; rp2.StateMachine = StateMachine
    mods = {"time": t, "machine": mach, "framebuf": fbm, "rp2": rp2}
    if not real_sdk:
        WORLD.board = SimpleBoard()
        tb = types.ModuleType("ttboard"); db = types.ModuleType("ttboard.demoboard"); db.DemoBoard = SimpleBoard; tb.demoboard = db
        md = types.ModuleType("ttboard.mode"); md.RPMode = types.SimpleNamespace(SAFE=0, ASIC_RP_CONTROL=1, ASIC_MANUAL_INPUTS=2, STANDALONE=3); tb.mode = md
        mods.update({"ttboard": tb, "ttboard.demoboard": db, "ttboard.mode": md})
    saved = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    return WORLD, saved


def uninstall(saved):
    for k, v in saved.items():
        if v is None: sys.modules.pop(k, None)
        else: sys.modules[k] = v
