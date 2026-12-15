"""Flow check: the modulator's 5-T OTA with its two degenerated tail units, through DRC and LVS."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lay import *

OUT = ROOT / "mag" / "test_ota"
p40, n8, pt, rt = pfet(40, 1), nfet(8, 2), pfet(32, 4), rpoly(12.5)
rows = [
    [Inst("XMn1", n8, dict(D="x", G="x", S="vss", B="vss")), Inst("XMn2", n8, dict(D="out", G="x", S="vss", B="vss"))],
    [Inst("XMp1", p40, dict(D="x", G="inp", S="t", B="t")), Inst("XMp2", p40, dict(D="out", G="inn", S="t", B="t"))],
    [Inst("XT0", pt, dict(D="t", G="vg", S="s0", B="vdd"), up={"S"}), Inst("XT1", pt, dict(D="t", G="vg", S="s1", B="vdd"), up={"S"})],
    [Inst("XR0", rt, dict(R1="vdd", R2="s0", B="vss")), Inst("XR1", rt, dict(R1="vdd", R2="s1", B="vss"))],
]
b = Block("test_ota", rows, ["vdd", "vss", "inp", "inn", "out", "vg"]).build()
b.write(OUT)
print("size um", b.width / U, b.height / U)
for x in b.shorts()[:10]: print("SHORT", x)
for l in drc("test_ota", OUT): print(l)
(OUT / "ref.spice").write_text("""* reference
.subckt test_ota vdd vss inp inn out vg
XMn1 x x vss vss sky130_fd_pr__nfet_01v8_lvt w=8 l=2
XMn2 out x vss vss sky130_fd_pr__nfet_01v8_lvt w=8 l=2
XMp1 x inp t t sky130_fd_pr__pfet_01v8_lvt w=40 l=1
XMp2 out inn t t sky130_fd_pr__pfet_01v8_lvt w=40 l=1
XT0 t vg s0 vdd sky130_fd_pr__pfet_01v8_lvt w=32 l=4
XT1 t vg s1 vdd sky130_fd_pr__pfet_01v8_lvt w=32 l=4
XR0 vdd s0 vss sky130_fd_pr__res_xhigh_po_0p69 l=12.5
XR1 vdd s1 vss sky130_fd_pr__res_xhigh_po_0p69 l=12.5
.ends
""")
extract("test_ota", OUT)
log = lvs("test_ota", "ref.spice", OUT)
print("\n".join(log.splitlines()[-25:]))
