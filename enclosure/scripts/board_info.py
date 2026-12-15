"""Read a KiCad board file (argument 1): outline, footprints (reference, value, position, side), drilled holes >= 2 mm.
Writes board.json next to this script's parent. Treats the file as data only."""
import sys, re, json, math
from pathlib import Path
txt = Path(sys.argv[1]).read_text()

def parse(s):
    tok = re.findall(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()]+', s)
    st = [[]]
    for t in tok:
        if t == "(": st.append([])
        elif t == ")":
            x = st.pop(); st[-1].append(x)
        else: st[-1].append(t[1:-1] if t.startswith('"') else t)
    return st[0][0]
T = parse(txt)
def kids(n, k): return [c for c in n if isinstance(c, list) and c and c[0] == k]
def kid(n, k):
    r = kids(n, k); return r[0] if r else None
edge = []
for n in T[1:]:
    if not isinstance(n, list): continue
    if n[0].startswith("gr_") and kid(n, "layer") and kid(n, "layer")[1] == "Edge.Cuts":
        e = {"t": n[0]}
        for k in ("start", "end", "mid", "center"):
            c = kid(n, k)
            if c: e[k] = [float(c[1]), float(c[2])]
        edge.append(e)
fps = []; holes = []; allpads = []
for n in kids(T, "footprint"):
    at = kid(n, "at"); x, y = float(at[1]), float(at[2]); rot = float(at[3]) if len(at) > 3 else 0.0
    props = {p[1]: p[2] for p in kids(n, "property")}
    side = kid(n, "layer")[1]
    pads = []
    for p in kids(n, "pad"):
        pa = kid(p, "at"); px, py = float(pa[1]), float(pa[2])
        a = math.radians(rot); gx = x + px*math.cos(a) + py*math.sin(a); gy = y - px*math.sin(a) + py*math.cos(a)
        d = kid(p, "drill"); sz = kid(p, "size")
        dr = None
        if d:
            nums = [float(v) for v in d[1:] if isinstance(v, str) and re.fullmatch(r"[\d.]+", v)]
            dr = max(nums) if nums else None
        pads.append((gx, gy))
        allpads.append([round(gx, 3), round(gy, 3), p[2], side, max(float(sz[1]), float(sz[2])) if sz else 1.0])
        if dr and dr >= 2.0: holes.append({"ref": props.get("Reference"), "x": round(gx, 3), "y": round(gy, 3), "d": dr, "type": p[2]})
    if pads:
        xs = [p[0] for p in pads]; ys = [p[1] for p in pads]; bb = [min(xs), min(ys), max(xs), max(ys)]
    else: bb = [x, y, x, y]
    fps.append({"ref": props.get("Reference"), "val": props.get("Value"), "fp": n[1], "x": x, "y": y, "rot": rot, "side": side,
                "npads": len(pads), "bb": [round(v, 2) for v in bb]})
th = [c for c in kids(kid(T, "general") or [], "thickness")]
json.dump({"edge": edge, "fps": fps, "holes": holes, "pads": allpads, "thickness": float(th[0][1]) if th else None},
          open(Path(__file__).resolve().parent.parent / "board.json", "w"), indent=0)
print("edge items", len(edge), "footprints", len(fps), "holes", len(holes), "thickness", th[0][1] if th else None)
