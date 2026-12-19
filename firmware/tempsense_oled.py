# MicroPython for the Tiny Tapeout demo board (RP2350): read the temperature sensor's serial output and show it on a
# 2.42" 128x64 SSD1309 OLED (SPI) plugged into the demo board's J12 socket.
# Four pages (PAGE below): 1 big digits in degC with lo/hi, 2 the same in degF, 3 strip chart of the last 64 s with the
# noise figure, 4 diagnostics (mu, trim, noise, drift, conversions per second, and with TEST_EN = 1 a bitstream check).
#
# NOT YET RUN ON HARDWARE. Checked in simulation against the chip's Verilog (firmware/cosim) and against the Tiny Tapeout
# SDK source for call names and pin numbers (firmware/cosim/check_sdk.py). Things only the real board can confirm are marked CHECK.
#
# Chip side (src/tsense_digital.v): uio[4] sends 4 bytes per conversion (every 52 ms), 8N1, clk/1024 = 9765.6 baud at
# clk = 10 MHz. Byte 0 has bit 7 set, bytes 1-3 have it clear. Payload (28 bits, MSB first) = {T[21:0], trim[5:0]},
# T signed in units of 0.1/256 degC and including the display's +0.05 degC rounding offset.
# uio[3] is the chip's only uio INPUT (test enable, no pull-down on the chip): this program drives it, low by default.
# All other uio pins are chip outputs and are left as inputs on the RP2350 side.
#
# Wiring, J12 (2x5 socket) -> OLED (ADCn is GPIO(40+n) in the SDK's pin map):
#   J12.10 3V3 -> VCC     J12.1 GND -> GND
#   J12.4 ADC2 GPIO42 -> CLK     J12.5 ADC3 GPIO43 -> DIN     J12.3 ADC1 GPIO41 -> CS
#   J12.8 ADC4 GPIO44 -> DC      J12.7 ADC5 GPIO45 -> RST
K1, K0 = 6578, 2986            # must match the chip (0.1 degC per unit mu, offset in 0.1 degC)
PIN_CS, PIN_CLK, PIN_DIN, PIN_DC, PIN_RST = 41, 42, 43, 44, 45
PIN_RX = 29                    # uio[4] = GPIO29 = UART0 RX (demo board README pin table)
BAUD = 9766
PROJECT = "tt_um_commoncentroid_tempsense"
TEST_EN = 0                    # 1 puts the bitstream on uio[1] and the comparator on uio[2]; keep 0 for normal readings
TRIM = 0                       # -32..31, 0.5 degC per step; TENTHS/HOLD affect only the board's own 7-segment digit
PAGE = 0                       # 0 = rotate through the pages, 1 = big digits degC, 2 = big digits degF, 3 = strip chart, 4 = diagnostics
PAGE_S = 6                     # seconds per page when rotating
PIN_BTN = None                 # optional push button to ground: each press goes to the next page and stops the rotation
PIN_BS = 26                    # uio[1] (bitstream, only with TEST_EN = 1); uio[1..4] are read as GPIO26..29 (SDK pin map: uio[n] = GPIO(25+n))
NHIST = 128                    # chart points, one per screen update (0.5 s each -> 64 s across the screen)
NNOISE = 64                    # conversions used for the noise figure (3.4 s)
W, H = 128, 64


class Decoder:
    """Feed received bytes; returns (temp_C, trim, mu) each time a frame completes, else None."""
    def __init__(self):
        self.n = 0; self.v = 0; self.err = 0     # err counts bytes that did not fit the 4-byte framing

    def feed(self, b):
        if b & 0x80:
            if self.n: self.err += 1
            self.n = 1; self.v = b & 0x7F
            return None
        if self.n == 0:
            self.err += 1
            return None
        self.v = (self.v << 7) | b; self.n += 1
        if self.n < 4:
            return None
        self.n = 0
        t = self.v >> 6; trim = self.v & 0x3F
        if t & 0x200000: t -= 0x400000
        if trim & 0x20: trim -= 0x40
        t10 = t / 256 - 0.5                       # 0.1 degC, rounding offset removed
        return t10 / 10, trim, (t10 + K0 - 5 * trim) / K1


#        a
#      f   b      segment bits: a=1 b=2 c=4 d=8 e=16 f=32 g=64
#        g
#      e   c
#        d
SEG = {"0": 0x3F, "1": 0x06, "2": 0x5B, "3": 0x4F, "4": 0x66, "5": 0x6D, "6": 0x7D, "7": 0x07, "8": 0x7F, "9": 0x6F, "-": 0x40, " ": 0}
DW, DH, TH, GAP = 22, 40, 5, 4     # digit width, height, stroke thickness, gap between characters


def big_char(fb, ch, x, y):
    """Draw one character with its left edge at x; returns the x of the next one."""
    if ch == ".":
        fb.fill_rect(x, y + DH - TH, TH, TH, 1)
        return x + TH + GAP
    s = SEG.get(ch, 0); m = DH // 2
    if s & 1:  fb.fill_rect(x + 1, y, DW - 2, TH, 1)
    if s & 64: fb.fill_rect(x + 1, y + m - TH // 2, DW - 2, TH, 1)
    if s & 8:  fb.fill_rect(x + 1, y + DH - TH, DW - 2, TH, 1)
    if s & 32: fb.fill_rect(x, y + 1, TH, m - 1, 1)
    if s & 2:  fb.fill_rect(x + DW - TH, y + 1, TH, m - 1, 1)
    if s & 16: fb.fill_rect(x, y + m, TH, m - 1, 1)
    if s & 4:  fb.fill_rect(x + DW - TH, y + m, TH, m - 1, 1)
    return x + DW + GAP


def big_width(s):
    return sum(TH + GAP if c == "." else DW + GAP for c in s) - GAP


def draw(fb, temp, lo, hi, mu, trim, unit="C"):
    """Big temperature for across the room, two small lines of detail underneath. unit "F" shows temp, lo and hi in degF."""
    fb.fill(0)
    if temp is None:
        fb.text("waiting for chip", 0, 28, 1)
        return
    if unit == "F":
        temp = temp * 1.8 + 32; lo = lo * 1.8 + 32; hi = hi * 1.8 + 32
    s = "%.1f" % temp
    x = max(0, (W - 9 - big_width(s)) // 2)
    for c in s:
        x = big_char(fb, c, x, 0)
    fb.text(unit, W - 8, 0, 1)
    fb.text("lo%.1f hi%.1f" % (lo, hi), 0, 46, 1)
    fb.text("mu%.5f tr%+d" % (mu, trim), 0, 56, 1)


class Stats:
    """Running figures from the stream of conversions: noise, chart history, drift rate."""
    def __init__(self):
        self.ring = []; self.hist = []

    def add(self, t):
        """One conversion (19 per second)."""
        self.ring.append(t)
        if len(self.ring) > NNOISE: self.ring.pop(0)

    def push(self, t):
        """One screen update (the average shown on the display)."""
        self.hist.append(t)
        if len(self.hist) > NHIST: self.hist.pop(0)

    def noise_mk(self):
        """RMS noise of one conversion in millidegrees, from the differences between neighbouring conversions
        (so a slow drift does not count as noise). None until there are 8 conversions."""
        r = self.ring; n = len(r) - 1
        if n < 7: return None
        d = [r[i + 1] - r[i] for i in range(n)]
        m = sum(d) / n
        return 1000 * (sum((x - m) ** 2 for x in d) / (n - 1) / 2) ** 0.5

    def rate(self, dt=0.5):
        """Drift in degC per minute: straight-line fit through the chart history. None until there are 8 points."""
        h = self.hist; n = len(h)
        if n < 8: return None
        mx = (n - 1) / 2; my = sum(h) / n
        return sum((i - mx) * (y - my) for i, y in enumerate(h)) / (n * (n * n - 1) / 12) * 60 / dt


POP = bytes(bin(i & 0x11).count("1") for i in range(256))      # bs bits in one byte of a capture word (2 samples)


def chop_split(cap):
    """Bitstream check. cap = 32-bit capture words of uio[4:1], 4 bits per modulator sample (8 samples per word, bit 0 of
    each group = bs, bit 3 = the serial pin), exactly one conversion long (8192 words). The serial pin is high for the
    last 7/8 of every conversion and its first start bit falls where the conversion begins, which is also where the chop
    phase begins (chop = bit 12 of the sample count: low for 4096 samples, then high, 8 times over).
    Returns (ones density, reading with chop low - reading with chop high in degC), or (ones density, None) if no
    conversion start was found. One capture resolves the difference to about 0.1 degC; main() averages the last 16."""
    n = len(cap); pc = bytearray(n); hi = bytearray(n)
    for i in range(n):
        w = cap[i]
        pc[i] = POP[w & 255] + POP[(w >> 8) & 255] + POP[(w >> 16) & 255] + POP[(w >> 24) & 255]
        if w & 0x88888888 == 0x88888888: hi[i] = 1
    total = sum(pc); hi = hi + hi
    j = hi.find(b"\x01" * (n // 2))                     # the long idle stretch ...
    s0 = hi.find(b"\x00", j) if j >= 0 else -1          # ... ends at the first start bit = start of a conversion
    if s0 < 0:
        return total / (8 * n), None
    pc = pc + pc; seg = n // 16; a = 0
    for k in range(0, 16, 2):
        p = (s0 + k * seg) % n; a += sum(pc[p:p + seg])
    return total / (8 * n), (2 * a - total) / (4 * n) * K1 / 10


def draw_chart(fb, temp, st):
    """Strip chart of the last 64 s, newest at the right, scaled to what is on screen (at least 0.2 degC top to bottom)."""
    fb.fill(0)
    if temp is None or not st.hist:
        fb.text("waiting for chip", 0, 28, 1)
        return
    nz = st.noise_mk()
    fb.text("%.2fC" % temp, 0, 0, 1)
    if nz is not None:
        s = "%.1fmK" % nz if nz < 999 else "%dmK" % nz
        fb.text(s, W - 8 * len(s), 0, 1)
    h = st.hist; lo = min(h); hi = max(h)
    fb.text("%.1f..%.1f %ds" % (lo, hi, len(h) // 2), 0, 9, 1)
    if hi - lo < 0.2:
        c = (hi + lo) / 2; lo = c - 0.1; hi = c + 0.1
    y0, y1 = 19, H - 1; x0 = W - len(h); k = (y1 - y0) / (hi - lo)
    py = None
    for i, v in enumerate(h):
        y = y1 - int((v - lo) * k + 0.5)
        if py is None: fb.pixel(x0 + i, y, 1)
        else: fb.line(x0 + i - 1, py, x0 + i, y, 1)
        py = y


def draw_diag(fb, temp, st, mu, trim, fps, err, chop):
    """Numbers for checking the chip against simulation. chop = None (test outputs off) or (mu from bitstream,
    reading with chop low - chop high averaged over the last captures, or None if the capture found no conversion start)."""
    fb.fill(0)
    if temp is None:
        fb.text("waiting for chip", 0, 28, 1)
        return
    nz = st.noise_mk(); rt = st.rate()
    fb.text("T %.3f C" % temp, 0, 0, 1)
    fb.text("mu %.5f" % mu, 0, 8, 1)
    fb.text("trim %+d %+.1fC" % (trim, trim / 2), 0, 16, 1)
    fb.text("noise --" if nz is None else "noise %.1f mK" % nz, 0, 24, 1)
    fb.text("drift --" if rt is None else "drift %+.2fC/m" % rt, 0, 32, 1)
    fb.text("%.1f conv/s e%d" % (fps, min(err, 999)), 0, 40, 1)
    if chop is None:
        fb.text("bitstream off", 0, 48, 1)
    else:
        fb.text("bs mu %.5f" % chop[0], 0, 48, 1)
        fb.text("chop a-b --" if chop[1] is None else "chop a-b %+.2fC" % chop[1], 0, 56, 1)


def main():
    import machine, framebuf, time
    from machine import Pin

    # --- select and clock the design with the Tiny Tapeout SDK that ships on the board ---
    # The ui_in DIP switches on the board must all be off: the SDK refuses to drive ui_in against a switch that is on.
    from ttboard.demoboard import DemoBoard
    from ttboard.mode import RPMode
    tt = DemoBoard.get()
    tt.mode = RPMode.ASIC_RP_CONTROL                      # the RP2350 drives ui_in (the SDK's default mode, set here in case config.ini differs)
    getattr(tt.shuttle, PROJECT).enable()
    tt.ui_in.value = ((TRIM & 0x3F) << 2) | 0x01          # trim, hold off, tenths on
    tt.uio_oe_pico.value = 0b00001000                     # RP2350 drives uio[3] only
    tt.uio_in[3] = TEST_EN                                # test enable: 0 = bs/comp outputs held at 0
    tt.clock_project_PWM(10_000_000)
    tt.reset_project(True); time.sleep_ms(10); tt.reset_project(False)

    # --- OLED (SSD1309, 4-wire SPI) ---
    spi = machine.SoftSPI(baudrate=1_000_000, polarity=0, phase=0, sck=Pin(PIN_CLK), mosi=Pin(PIN_DIN), miso=Pin(PIN_RST))
    cs, dc, rst = Pin(PIN_CS, Pin.OUT, value=1), Pin(PIN_DC, Pin.OUT), Pin(PIN_RST, Pin.OUT)
    buf = bytearray(W * H // 8)
    fb = framebuf.FrameBuffer(buf, W, H, framebuf.MONO_VLSB)

    def cmd(*b):
        dc(0); cs(0); spi.write(bytes(b)); cs(1)

    def show():
        cmd(0x21, 0, W - 1, 0x22, 0, H // 8 - 1)
        dc(1); cs(0); spi.write(buf); cs(1)

    rst(0); time.sleep_ms(20); rst(1); time.sleep_ms(20)
    cmd(0xAE, 0xD5, 0x80, 0xA8, 0x3F, 0xD3, 0x00, 0x40, 0x20, 0x00, 0xA1, 0xC8, 0xDA, 0x12,
        0x81, 0xCF, 0xD9, 0xF1, 0xDB, 0x34, 0xA4, 0xA6, 0xAF)
    draw(fb, None, 0, 0, 0, 0); show()

    # --- bitstream capture for the diagnostics page (only with TEST_EN = 1) ---
    # One PIO instruction per modulator sample (1.25 MHz) reads uio[1..4] together: bs, comp, test enable, serial.
    # The chip clock and the PIO clock both come from the RP2350 system clock, so the two stay in step; where inside the
    # sample the pins are read is not controlled, but bs and the serial pin change on the same clock edges.
    # (For a 10 MHz project clock the SDK sets the system clock to 120 MHz, which divides exactly to 1.25 MHz.)
    # CHECK on hardware: sm.get() must keep
    # up with 156,000 words per second, and "bs mu" on the diagnostics page must agree with "mu". If it does not, the
    # capture is slipping samples and "chop a-b" means nothing. Working through a capture takes a noticeable fraction of
    # a second in MicroPython, so the diagnostics page updates more slowly than the others.
    sm = None; diffs = []
    if TEST_EN:
        import rp2, array

        @rp2.asm_pio(in_shiftdir=rp2.PIO.SHIFT_LEFT, autopush=True, push_thresh=32, fifo_join=rp2.PIO.JOIN_RX)
        def sampler():
            in_(pins, 4)

        # uio[1..4] are four GPIOs in a row starting at PIN_BS. The pins are not set up again here: the PIO reads them as
        # they are, and GPIO28 (uio[3]) must stay the output that holds test enable high.
        sm = rp2.StateMachine(0, sampler, freq=1_250_000, in_base=Pin(PIN_BS))
        cap = array.array("I", [0] * 8192)                # 65,536 samples = one conversion = 8 chop periods

    def capture():
        sm.active(0)
        while sm.rx_fifo(): sm.get()
        sm.restart(); sm.active(1); sm.get(cap); sm.active(0)   # blocks for 52 ms
        bmu, d = chop_split(cap)
        if d is None: return bmu, None
        diffs.append(d)
        if len(diffs) > 16: diffs.pop(0)
        return bmu, sum(diffs) / len(diffs)

    btn = Pin(PIN_BTN, Pin.IN, Pin.PULL_UP) if PIN_BTN is not None else None
    page = PAGE or 1; rotate = PAGE == 0; was = 1; turned = time.ticks_ms()

    uart = machine.UART(0, baudrate=BAUD, rx=Pin(PIN_RX), bits=8, parity=None, stop=1)
    dec = Decoder(); st = Stats(); lo = hi = None; acc = 0.0; n = 0; skip = 2; last = time.ticks_ms()
    while True:
        data = uart.read()
        for b in data or b"":
            r = dec.feed(b)
            if r is None: continue
            if skip:                                      # first frames after reset are not a full conversion
                skip -= 1; last = time.ticks_ms(); continue   # (time the first update from here, so conv/s starts right)
            acc += r[0]; n += 1; mu, trim = r[2], r[1]; st.add(r[0])
        if btn is not None:
            now = btn()
            if was and not now: page = page % 4 + 1; rotate = False
            was = now
        if rotate and time.ticks_diff(time.ticks_ms(), turned) >= PAGE_S * 1000:
            page = page % 4 + 1; turned = time.ticks_ms()
        dt = time.ticks_diff(time.ticks_ms(), last)
        if n and dt >= 500:                               # average about 10 conversions per update
            t = acc / n; fps = n * 1000 / dt; acc = 0.0; n = 0; last = time.ticks_ms()
            lo = t if lo is None else min(lo, t); hi = t if hi is None else max(hi, t)
            st.push(t)
            if page <= 2: draw(fb, t, lo, hi, mu, trim, "CF"[page - 1])
            elif page == 3: draw_chart(fb, t, st)
            else: draw_diag(fb, t, st, mu, trim, fps, dec.err, capture() if sm else None)
            show()
            print("%.3f" % t)
        time.sleep_ms(20)


if __name__ == "__main__":
    main()
