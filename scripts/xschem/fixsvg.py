"""Prepare an xschem SVG export for viewing: evaluate the component-value expressions that xschem only evaluates in its
window (R=..., C=...), and double the pixel size. Usage: fixsvg.py file.svg ..."""
import re, sys

def eng(v):
    for s, m in (("G", 1e9), ("M", 1e6), ("k", 1e3), ("", 1), ("m", 1e-3), ("u", 1e-6), ("n", 1e-9), ("p", 1e-12), ("f", 1e-15)):
        if abs(v) >= m: return f"{v / m:.4g}{s}"
    return f"{v:.3g}"

def ev(m):
    e = m[1]
    return eng(eval(e, {"__builtins__": {}})) if re.fullmatch(r"[-+*/(). 0-9e]+", e) else m[0]

for f in sys.argv[1:]:
    t = open(f).read()
    t = re.sub(r"expr_eng\(([^<]*)\)(?=<)", ev, t)
    m = re.search(r'<svg ([^>]*)width="(\d+)" height="(\d+)"', t)
    if m and "viewBox" not in t[:400]:
        w, h = int(m[2]), int(m[3])
        t = t.replace(m[0], f'<svg {m[1]}width="{2 * w}" height="{2 * h}" viewBox="0 0 {w} {h}"', 1)
    open(f, "w").write(t)
