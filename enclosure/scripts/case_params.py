"""Turn board.json into case_params.json (all mm, local frame: x right, y up, origin at the board's lower-left corner
as seen from the component side)."""
import json, math
from pathlib import Path
R = Path(__file__).resolve().parent.parent
b = json.load(open(R / "board.json"))
pts = [e[k] for e in b["edge"] for k in ("start", "end") if k in e]
x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
L = lambda x, y: (round(x - x0, 3), round(y1 - y, 3))
W, H = round(x1 - x0, 3), round(y1 - y0, 3)
arc = [e for e in b["edge"] if e["t"] == "gr_arc"][0]
rc = round(abs(arc["start"][0] - arc["end"][0]), 3)
fp = {f["ref"]: f for f in b["fps"]}
def box(ref, m=0.0):
    f = fp[ref]; (ax, ay), (bx, by) = L(f["bb"][0], f["bb"][1]), L(f["bb"][2], f["bb"][3])
    return [round(min(ax, bx) - m, 2), round(min(ay, by) - m, 2), round(max(ax, bx) + m, 2), round(max(ay, by) + m, 2)]
holes = [L(h["x"], h["y"]) for h in b["holes"]]
# obstacles under the board: through-hole pads and bottom-side pads
obst = [(*L(p[0], p[1]), p[4] / 2) for p in b["pads"] if p[2] == "thru_hole" or p[3] == "B.Cu"]
def free_spot(cx, cy, r=2.5, search=22):
    best = None
    for i in range(int(search * 2) + 1):
        for j in range(int(search * 2) + 1):
            x = cx + (i * 0.5 if cx < W / 2 else -i * 0.5); y = cy + (j * 0.5 if cy < H / 2 else -j * 0.5)
            if not (r + 0.5 <= x <= W - r - 0.5 and r + 0.5 <= y <= H - r - 0.5): continue
            if all(math.hypot(x - ox, y - oy) > r + orad + 0.8 for ox, oy, orad in obst):
                d = math.hypot(x - cx, y - cy)
                if best is None or d < best[0]: best = (d, round(x, 2), round(y, 2))
    return best[1:] if best else None
corners = [(0, 0), (W, 0), (0, H), (W, H)]
rests = []
for c in corners:
    if min(math.hypot(c[0] - h[0], c[1] - h[1]) for h in holes) > 20: rests.append(free_spot(*c))
P = {"W": W, "H": H, "rc": rc, "holes": holes, "hole_d": b["holes"][0]["d"], "rests": rests,
     "usb": box("J1"), "pmods": [box(r) for r in ("J14", "J15", "J16")], "seg7": box("U4", 1.5), "dip": box("SW1", 1.0),
     "carrier": box("J5"), "j12": box("J12", 1.27), "headers": {r: box(r, 1.27) for r in fp if r and r.startswith("J") and "PinHeader" in fp[r]["fp"]},
     "buttons": [box(r, 2.0) for r in ("SW2", "SW3", "SW4")]}
json.dump(P, open(R / "case_params.json", "w"), indent=1)
print(json.dumps(P))
