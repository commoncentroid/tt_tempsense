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
class FB:
    def __init__(s): s.a = np.zeros((m.H, m.W), np.uint8); s.t = []
    def fill(s, c): s.a[:] = c; s.t = []
    def fill_rect(s, x, y, w, h, c): assert 0 <= x and x + w <= m.W and 0 <= y and y + h <= m.H, (x, y, w, h); s.a[y:y + h, x:x + w] = c
    def text(s, t, x, y, c): assert x + 8 * len(t) <= m.W, t; s.t.append((t, x, y))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(15, 3.2))
for a, (t, lo, hi, mu, tr) in zip(ax, ((25.4, 22.9, 25.6, 0.49213, 0), (-40.5, -40.6, 24.1, 0.39236, -3), (125.0, 24.8, 125.0, 0.64396, 15))):
    fb = FB(); m.draw(fb, t, lo, hi, mu, tr)
    a.imshow(fb.a, cmap="gray", vmin=0, vmax=1, extent=(0, m.W, m.H, 0)); a.set_xticks([]); a.set_yticks([])
    for s, x, y in fb.t: a.text(x, y + 4, s, color="white", family="monospace", fontsize=12.5, va="center")
    a.set_title(f"{t} degC")
fig.suptitle("OLED screen preview, 128 x 64 (small text is approximate)"); fig.tight_layout(); fig.savefig(Path(__file__).parent / "screen_preview.png", dpi=110)
print("PASS" if not bad else "FAILED")
