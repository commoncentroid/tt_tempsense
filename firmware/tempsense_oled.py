# MicroPython for the Tiny Tapeout demo board (RP2350): read the temperature sensor's serial output and show it on a
# 2.42" 128x64 SSD1309 OLED (SPI) plugged into the demo board's J12 socket.
#
# NOT YET RUN ON HARDWARE. Things to confirm on the real board are marked CHECK.
#
# Chip side (src/tsense_digital.v): uio[4] sends 4 bytes per conversion (every 52 ms), 8N1, clk/1024 = 9765.6 baud at
# clk = 10 MHz. Byte 0 has bit 7 set, bytes 1-3 have it clear. Payload (28 bits, MSB first) = {T[21:0], trim[5:0]},
# T signed in units of 0.1/256 degC and including the display's +0.05 degC rounding offset.
# uio[3] is the chip's only uio INPUT (test enable, no pull-down on the chip): this program drives it, low by default.
# All other uio pins are chip outputs and are left as inputs on the RP2350 side.
#
# Wiring, J12 (2x5 socket) -> OLED:   CHECK that ADCn is GPIO(40+n) on this board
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
W, H = 128, 64


class Decoder:
    """Feed received bytes; returns (temp_C, trim, mu) each time a frame completes, else None."""
    def __init__(self):
        self.n = 0; self.v = 0

    def feed(self, b):
        if b & 0x80:
            self.n = 1; self.v = b & 0x7F
            return None
        if self.n == 0:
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


def draw(fb, temp, lo, hi, mu, trim):
    """Big temperature for across the room, two small lines of detail underneath."""
    fb.fill(0)
    if temp is None:
        fb.text("waiting for chip", 0, 28, 1)
        return
    s = "%.1f" % temp
    x = max(0, (W - big_width(s)) // 2)
    for c in s:
        x = big_char(fb, c, x, 0)
    fb.text("lo%.1f hi%.1f" % (lo, hi), 0, 46, 1)
    fb.text("mu%.5f tr%+d" % (mu, trim), 0, 56, 1)


def main():
    import machine, framebuf, time
    from machine import Pin

    # --- select and clock the design with the Tiny Tapeout SDK that ships on the board ---  CHECK these calls
    from ttboard.demoboard import DemoBoard
    tt = DemoBoard.get()
    getattr(tt.shuttle, PROJECT).enable()
    tt.ui_in.value = ((TRIM & 0x3F) << 2) | 0x01          # trim, hold off, tenths on
    tt.uio_oe_pico.value = 0b00001000                     # RP2350 drives uio[3] only   CHECK attribute name in this SDK version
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

    uart = machine.UART(0, baudrate=BAUD, rx=Pin(PIN_RX), bits=8, parity=None, stop=1)
    dec = Decoder(); lo = hi = None; acc = 0.0; n = 0; skip = 2; last = time.ticks_ms()
    while True:
        data = uart.read()
        for b in data or b"":
            r = dec.feed(b)
            if r is None: continue
            if skip: skip -= 1; continue                  # first frames after reset are not a full conversion
            acc += r[0]; n += 1; mu, trim = r[2], r[1]
        if n and time.ticks_diff(time.ticks_ms(), last) >= 500:     # average about 10 conversions per update
            t = acc / n; acc = 0.0; n = 0; last = time.ticks_ms()
            lo = t if lo is None else min(lo, t); hi = t if hi is None else max(hi, t)
            draw(fb, t, lo, hi, mu, trim); show()
            print("%.2f" % t)
        time.sleep_ms(20)


if __name__ == "__main__":
    main()
