"""Flow check for the supply filter parts: tall stacked decap transistors in a ring with a middle tap bar, and filter
resistor candidates, through DRC and LVS."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lay import *

OUT = ROOT / "mag" / "test_decap"
ref = []
def f(i, nf):
    ref.append(f"XC{i} vss vdda vss vss sky130_fd_pr__nfet_01v8 w={15 * nf} l=8")
    return make_inst(f"XC{i}", "nfet_01v8", ["vss", "vdda", "vss", "vss"], dict(w=15 * nf, l=8), nf, ring=False)
ring = Ring("RD", [[f(0, 3), f(1, 3)], [f(2, 2), f(3, 2)]], "vss", midtap=True)
res = []
for k, (kind, l) in enumerate((("2p85", 0.5), ("2p85", 0.6), ("5p73", 1.05))):
    ref.append(f"XR{k} vdd vdda vss sky130_fd_pr__res_xhigh_po_{kind} l={l}")
    res.append(make_inst(f"XR{k}", f"res_xhigh_po_{kind}", ["vdd", "vdda", "vss"], dict(l=l)))
b = Block("test_decap", [res, [ring]], ["vdd", "vdda", "vss"]).build()
b.write(OUT)
print("size um", b.width / U, b.height / U)
for x in b.shorts()[:10]: print("SHORT", x)
for l in drc("test_decap", OUT): print(l[:300])
(OUT / "ref.spice").write_text("* reference\n.subckt test_decap vdd vdda vss\n" + "\n".join(ref) + "\n.ends\n")
extract("test_decap", OUT)
print("\n".join(l for l in lvs("test_decap", "ref.spice", OUT).splitlines()[-12:] if l.strip()))
