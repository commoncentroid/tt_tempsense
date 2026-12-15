"""Layout of the sigma-delta modulator (sim/tsense_sdm.lib) -> mag/sdm/tsense_sdm.mag, with DRC and LVS."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent))
from lay import *
import gen_fe, gen_sd

OUT = ROOT / "mag" / "sdm"
par = {**gen_fe.SIZES, **gen_sd.SIZES}
ref = resolve((ROOT / "sim" / "tsense_sdm.lib").read_text(), "tsense_sdm", par)
devs = {d[0]: d for d in parse_subckt(ref)}
NF = {(40, 1): 4, (32, 4): 4}                       # fingers for the wide devices
ROWS = [
    "XTc0 XMc1 XMc2 XMn1i XMn2i XMn1b XMn2b XMbn XMna XMnb XMi1n XMi2n XMbi XSn1 XSn2 XSn3 XSn4 XSp1 XSp2 XSc1 XSc2",
    "XMp1i XMp2i XMp1b XMp2b XMc3 XMc4 XMi1p XMi2p XMbp XMcm0 XMbp0 XTi0 XTi1 XTb0 XTb1",
    "XRsTi0 XRsTi1 XRsTb0 XRsTb1 XRsTc0 XQ4",
    "XRsMcm0 XRsMbp0 XRsbn XRsna XRsnb XCint0+XCint1+XCint2+XCint3+XCint4 XCint5+XCint6+XCint7+XCint8 XCd",
]
SUP = {"XMcm0", "XMbp0", "XTi0", "XTi1", "XTb0", "XTb1"}     # PMOS sources that go up to their resistors
rows, used = [], set()
for r in ROWS:
    row = []
    for grp in r.split():
        its = []
        for n in grp.split("+"):
            name, model, nets, p = devs[n]; used.add(n)
            nf = NF.get((p.get("w"), p.get("l")), 1) if "fet" in model else 1
            its.append(make_inst(name, model, nets, p, nf, up={"G", "S"} if n in SUP else None))
        row.append(its[0] if len(its) == 1 else Stack(its))
    rows.append(row)
assert used == set(devs), set(devs) ^ used
ports = ref.splitlines()[0].split()[2:]
b = Block("tsense_sdm", rows, ports).build()
b.write(OUT)
print(f"size {b.width / U:.1f} x {b.height / U:.1f} um, {len(devs)} devices")
for x in b.shorts()[:10]: print("SHORT", x)
if "nodrc" not in sys.argv:
    for l in drc("tsense_sdm", OUT): print(l[:230])
(OUT / "ref.spice").write_text(ref)
extract("tsense_sdm", OUT)
log = lvs("tsense_sdm", "ref.spice", OUT)
print("\n".join(log.splitlines()[-22:]))
render("tsense_sdm", OUT, ROOT / "results" / "layout_sdm.png")
