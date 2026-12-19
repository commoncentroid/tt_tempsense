"""Host-side check of tempsense_oled.py (no hardware): frame decoder against the chip's encoding, and a preview of the screen."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import tempsense_oled as m
def encode(tq, trim):          # same packing as src/tsense_digital.v
    tq &= 0x3FFFFF; f = [0x80 | (tq >> 15), (tq >> 8) & 0x7F, (tq >> 1) & 0x7F, ((tq & 1) << 6) | (trim & 0x3F)]
    return bytes(f)
bad = 0
for temp, trim in ((-40.5, 0), (25.37, 6), (125.0, -32), (0.04, 31), (-0.04, -1)):
    tq = round(temp * 2560) + 128
    d = m.Decoder(); out = [d.feed(b) for b in b"\x12\x05" + encode(tq, trim) + encode(tq, trim)]   # junk first, then 2 frames
    got = [o for o in out if o]
    ok = len(got) == 2 and abs(got[0][0] - temp) < 1e-3 and got[0][1] == trim
    bad += not ok; print(temp, trim, "->", round(got[0][0], 4), got[0][1], round(got[0][2], 5), "ok" if ok else "FAIL")
# noise figure: 5 mK of noise on a 0.5 degC/min drift must read about 5 mK, and the drift about +0.5
rng = np.random.default_rng(1); st = m.Stats()
for i in range(1300):
    v = 25 + 0.5 / 60 * i * 0.0524 + rng.normal(0, 0.005); st.add(v)
    if i % 10 == 9: st.push(25 + 0.5 / 60 * (i - 4.5) * 0.0524)
ok = 3.8 < st.noise_mk() < 6.2 and abs(st.rate(0.524) - 0.5) < 0.02
bad += not ok; print("noise %.2f mK (5 put in), drift %+.3f C/min (+0.5 put in)" % (st.noise_mk(), st.rate(0.524)), "ok" if ok else "FAIL")


def capture_words(mu_lo, mu_hi, start):
    """What the PIO would capture over one conversion: first-order modulator bits with the ones density following the
    chop phase, plus the serial pin (low at each start bit of a 4-byte frame, high for the last 7/8), starting part-way
    through a conversion. 4 bits per sample: bit 0 = bs, bit 3 = serial."""
    acc = 0.3; n = 65536; nib = np.zeros(n, np.uint32)
    for i in range(n):
        cyc = (i + start) % n
        acc += mu_hi if (cyc >> 12) & 1 else mu_lo
        b = 0
        if acc >= 1: acc -= 1; b = 1
        ser = 0 if cyc < 8192 and ((cyc >> 7) & 15) in (0, 3, 5) else 1      # start bit and a couple of data zeros per byte
        nib[i] = b | (ser << 3)
    return [int(sum(int(v) << (28 - 4 * k) for k, v in enumerate(nib[j:j + 8]))) for j in range(0, n, 8)]


for d_c, start in ((0.19, 1234), (-0.5, 30000), (0.0, 0), (0.1, 60001)):
    dmu = d_c * 10 / m.K1; mu, diff = m.chop_split(capture_words(0.4921 + dmu / 2, 0.4921 - dmu / 2, start))
    ok = abs(mu - 0.4921) < 2e-4 and diff is not None and abs(diff - d_c) < 0.08
    bad += not ok; print("chop split: put in %+.2f C, capture starts %d samples into a conversion -> %+.3f C, mu %.5f" % (d_c, start, diff, mu), "ok" if ok else "FAIL")
ok = m.chop_split([0x88888888] * 8192)[1] is None
bad += not ok; print("chop split with a silent serial pin gives no result", "ok" if ok else "FAIL")


class FB:
    def __init__(s): s.a = np.zeros((m.H, m.W), np.uint8); s.t = []
    def fill(s, c): s.a[:] = c; s.t = []
    def fill_rect(s, x, y, w, h, c): assert 0 <= x and x + w <= m.W and 0 <= y and y + h <= m.H, (x, y, w, h); s.a[y:y + h, x:x + w] = c
    def text(s, t, x, y, c): assert 0 <= x and x + 8 * len(t) <= m.W and y + 8 <= m.H, t; s.t.append((t, x, y))
    def pixel(s, x, y, c): assert 0 <= x < m.W and 0 <= y < m.H, (x, y); s.a[y, x] = c
    def line(s, x0, y0, x1, y1, c):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1): s.pixel(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)


def touch(n=128):       # chart example: a finger on the chip after 20 s, taken away at 40 s; 4 mK of noise on each conversion
    s = m.Stats(); T = 25.2; out = None
    for i in range(n * 10):
        sec = i * 0.0524; tgt = 27.0 if 20 < sec < 40 else 25.2; T += (tgt - T) * 0.0524 / 6
        v = T + rng.normal(0, 0.004); s.add(v)
        if i % 10 == 9: s.push(v); out = v
    return s, out


import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, axs = plt.subplots(2, 3, figsize=(15, 6.6)); screens = []
fb = FB(); m.draw(fb, 25.4, 22.9, 25.6, 0.49213, 0); screens.append((fb, "page 1: 25.4 degC"))
fb = FB(); m.draw(fb, 25.4, 22.9, 25.6, 0.49213, 0, "F"); screens.append((fb, "page 2: the same in degF"))
for t in (-40.5, 125.0, -17.8, 37.8):      # widest strings in both units must fit (the mock asserts on overflow)
    for u in "CF": m.draw(FB(), t, -40.6, 125.0, 0.5, 0, u)
s1, v1 = touch(); fb = FB(); m.draw_chart(fb, v1, s1); screens.append((fb, "page 3: strip chart (made-up finger touch)"))
s2 = m.Stats()
for i in range(100): s2.add(-40.5 + rng.normal(0, 0.004)); s2.push(-40.5)
fb = FB(); m.draw_chart(fb, -40.5, s2); screens.append((fb, "page 3: steady reading, 0.2 degC full scale"))
fb = FB(); m.draw_diag(fb, v1, s1, 0.49213, 0, 19.1, 0, None); screens.append((fb, "page 4: diagnostics, TEST_EN = 0"))
fb = FB(); m.draw_diag(fb, 124.987, s2, 0.64396, -32, 19.1, 999, (0.64391, -0.11)); screens.append((fb, "page 4: diagnostics, TEST_EN = 1"))
for a, (fb, title) in zip(axs.flat, screens):
    a.imshow(fb.a, cmap="gray", vmin=0, vmax=1, extent=(0, m.W, m.H, 0)); a.set_xticks([]); a.set_yticks([])
    for s, x, y in fb.t: a.text(x, y + 4, s, color="white", family="monospace", fontsize=12.5, va="center")
    a.set_title(title)
fig.suptitle("OLED screen preview, 128 x 64, example values (small text is approximate)"); fig.tight_layout(); fig.savefig(Path(__file__).parent / "screen_preview.png", dpi=110)
print("PASS" if not bad else "FAILED")
