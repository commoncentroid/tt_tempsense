"""results/layout_tile.png: the whole tile drawn from the .mag files (analog block, digital macro with its standard cells).
python3 -I scripts/layout/render_tile.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lay  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SEARCH = [ROOT / "mag" / "tile", ROOT / "mag" / "analog", ROOT / "digital" / "final" / "mag", lay.DEVDIR,
          Path(f"{lay.PDK}/libs.ref/sky130_fd_sc_hd/mag"), Path(f"{lay.PDK}/libs.ref/sky130_fd_pr/mag")]
CACHE = {}


def cell(name):
    """(rects by layer in um, [(child, transform in um)]) of one .mag file."""
    if name in CACHE: return CACHE[name]
    f = next((d / f"{name}.mag" for d in SEARCH if (d / f"{name}.mag").exists()), None)
    rects, uses, layer, use, s = {}, [], None, None, 0.01
    for ln in (f.read_text().splitlines() if f else []):
        p = ln.split()
        if not p: continue
        if p[0] == "magscale": s = 0.01 * int(p[1]) / int(p[2])
        elif ln.startswith("<<"): layer = p[1]
        elif p[0] == "rect" and layer not in ("checkpaint", "labels", "properties", "end"):
            rects.setdefault(layer, []).append(tuple(int(v) * s for v in p[1:5]))
        elif p[0] == "use": use = p[1]
        elif p[0] == "transform" and use:
            a, b, c, d, e, g = (int(v) for v in p[1:7]); uses.append((use, (a, b, c * s, d, e, g * s))); use = None
    CACHE[name] = (rects, uses)
    return CACHE[name]


def flat(name, t=(1, 0, 0, 0, 1, 0), out=None):
    out = {} if out is None else out
    rects, uses = cell(name); a, b, c, d, e, g = t
    for layer, rs in rects.items():
        o = out.setdefault(layer, [])
        for x0, y0, x1, y1 in rs:
            X0, Y0, X1, Y1 = a * x0 + b * y0 + c, d * x0 + e * y0 + g, a * x1 + b * y1 + c, d * x1 + e * y1 + g
            o.append((min(X0, X1), min(Y0, Y1), max(X0, X1), max(Y0, Y1)))
    for child, (a2, b2, c2, d2, e2, g2) in uses:
        flat(child, (a * a2 + b * d2, a * b2 + b * e2, a * c2 + b * g2 + c, d * a2 + e * d2, d * b2 + e * e2, d * c2 + e * g2 + g), out)
    return out


if __name__ == "__main__":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Rectangle
    top = "tt_um_commoncentroid_tempsense"; fl = flat(top)
    xs = [v for rs in fl.values() for r in rs for v in (r[0], r[2])]; ys = [v for rs in fl.values() for r in rs for v in (r[1], r[3])]
    w, h = 334.88, 225.76; sc = min(16 / w, 11 / h)
    fig, ax = plt.subplots(figsize=(w * sc + 1, h * sc + 1))

    def cls(l):
        if l in ("nwell", "pwell", "locali", "metal1", "metal2", "metal3", "metal4"): return l
        if "mimcap" in l: return "mimcap"
        if "diff" in l or "mos" in l or "fet" in l: return "diff"
        if "xpoly" in l or "rpoly" in l: return "res"
        if "poly" in l: return "poly"
    for key, col, al in lay.COLORS:
        ps = [Rectangle((r[0], r[1]), r[2] - r[0], r[3] - r[1]) for l, rs in fl.items() if cls(l) == key for r in rs]
        ax.add_collection(PatchCollection(ps, facecolor=col, edgecolor="none", alpha=al))
    ax.set_xlim(0, 334.88); ax.set_ylim(0, 225.76); ax.set_aspect("equal")
    ax.set_xlabel("um"); ax.set_ylabel("um"); ax.set_title(f"{top}: 2x2 tile (334.88 x 225.76 um), digital macro left, analog block right")
    fig.savefig(ROOT / "results" / "layout_tile.png", dpi=140, bbox_inches="tight"); plt.close(fig)
    print({k: len(v) for k, v in sorted(fl.items()) if len(v) > 2000}, "missing cells:", [n for n, (r, u) in CACHE.items() if not r and not u][:10])
