"""Flow check: transistors inside shared guard rings (single, stacked two high, multi-finger), through DRC and LVS."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lay import *

OUT = ROOT / "mag" / "test_ring"
P, N = "pfet_01v8_lvt", "nfet_01v8_lvt"
ref, n = [], [0]
def f(model, w, l, d, g, s, b, nf=1):
    n[0] += 1; name = f"XM{n[0]}"
    ref.append(f"{name} {d} {g} {s} {b} sky130_fd_pr__{model} w={w} l={l}")
    return make_inst(name, model, [d, g, s, b], dict(w=w, l=l), nf, ring=False)
pr = Ring("RP", [[f(P, 4, 4, "vdd", "vdd", "vdd", "vdd")], [f(P, 4, 4, "a", "vg", "s1", "vdd")], [f(P, 4, 4, "b", "vg", "s2", "vdd")],
                 [f(P, 2, 4, "c", "vg", "s3", "vdd"), f(P, 2, 4, "d", "vg", "s4", "vdd")],
                 [f(P, 10, 1, "e", "a", "s1", "vdd", nf=2)], [f("pfet_01v8", 2, 0.5, "o", "a", "vdd", "vdd")],
                 [f("pfet_01v8", 2, 0.15, "o2", "o", "vdd", "vdd")]], "vdd")
nr = Ring("RN", [[f(N, 1, 0.5, "a", "ck", "b", "vss"), f(N, 1, 0.5, "c", "ckb", "d", "vss")],
                 [f(N, 1, 0.5, "a", "ckb", "d", "vss"), f(N, 1, 0.5, "c", "ck", "b", "vss")],
                 [f(N, 4, 2, "e", "e", "vss", "vss")], [f(N, 8, 2, "o", "e", "vss", "vss", nf=2)],
                 [f("nfet_01v8", 1, 0.15, "o2", "o", "vss", "vss")]], "vss")
ports = ["vdd", "vss", "vg", "ck", "ckb", "a", "b", "c", "d", "e", "o", "o2", "s1", "s2", "s3", "s4"]
b = Block("test_ring", [[nr], [pr]], ports).build()
b.write(OUT)
print("size um", b.width / U, b.height / U, "rings", [(r.name, (r.box[2] - r.box[0]) / U, (r.box[3] - r.box[1]) / U) for r in (nr, pr)])
for x in b.shorts()[:10]: print("SHORT", x)
for l in drc("test_ring", OUT): print(l[:300])
(OUT / "ref.spice").write_text("* reference\n.subckt test_ring " + " ".join(ports) + "\n" + "\n".join(ref) + "\n.ends\n")
extract("test_ring", OUT)
print("\n".join(l for l in lvs("test_ring", "ref.spice", OUT).splitlines()[-30:] if l.strip()))
