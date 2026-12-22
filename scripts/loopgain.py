"""Loop gain of the PTAT loop (1) and VBE-to-current loop (2): crossover, phase margin, DC gain.
Usage: python3 -I loopgain.py [corner] [KEY=VAL ...]   (KEY = any gen_fe.SIZES parameter, VDD, T, or PH=b for chopper phase b)"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_fe

ROOT = Path(__file__).resolve().parent.parent
corner = sys.argv[1] if len(sys.argv) > 1 and "=" not in sys.argv[1] else "tt"
over = dict(a.split("=") for a in sys.argv[1:] if "=" in a)
vdd = float(over.pop("VDD", 1.8)); PH = over.pop("PH", "a")
D = ROOT / "sim" / "dbg" / f"lg_{corner}_{vdd}_{PH}"
D.mkdir(parents=True, exist_ok=True)
(D / ".spiceinit").write_text((ROOT / "sim" / ".spiceinit").read_text())
temps = [int(over.pop("T"))] if "T" in over else (-40, 27, 125)

def ngspice(name, deck):
    (D / name).write_text(deck)
    return subprocess.run(["perl", "-e", "alarm 900; exec @ARGV", "ngspice", "-b", name], cwd=D,
                          capture_output=True, text=True).stdout


def head(t, lib):
    return f""".lib "/opt/pdk/share/pdk/sky130A/libs.tech/combined/sky130.lib.spice" {corner}
{gen_fe.params(**over)}
.include {lib}
.temp {t}
Vdd vdd 0 {VDD_SRC}
X1 vdd 0 ip ic vg vg2 vbt {'vdd 0' if PH == 'b' else '0 vdd'} tsense_fe
Vip ip 0 {vdd/2}
Vic ic 0 {vdd/2}
"""


def settled_nodes(t):
    """Operating point from a power-up transient of the closed-loop circuit, as .nodeset lines
    (.op alone often lands on the zero-current state, especially at -40 C)."""
    global VDD_SRC
    VDD_SRC = f"pwl(0 0 5u {vdd})"
    ngspice("pre.cir", head(t, ROOT / "sim" / "tsense_fe.lib") + """.option method=gear reltol=1e-4
.control
tran 50n 100u uic
wrnodev nodes.ic
.endc
.end
""")
    VDD_SRC = str(vdd)
    ns, v = [], {}
    for l in (D / "nodes.ic").read_text().splitlines():
        if l.lower().startswith(".ic"):
            node, val = l[3:].split("=")
            node = node.strip().lower()
            if "#" in node:
                continue
            v[node] = val.strip()
            ns.append(f".nodeset {node}={val.strip()}")
    for brk, src in (("v(x1.vn1i)", "v(x1.vn1)"), ("v(x1.fi)", "v(x1.f)")):
        if src in v:
            ns.append(f".nodeset {brk}={v[src]}")
    return "\n".join(ns) + "\n"


for loop, (nout, nin) in ((1, ("vn1", "vn1i")), (2, ("f", "fi"))):
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "gen_fe.py"), str(D / f"lb{loop}.lib"),
                    f"--loopbreak{loop}"], check=True)
    for t in temps:
        ns = settled_nodes(t)
        deck = head(t, f"lb{loop}.lib") + ns + f""".control
op
ac dec 40 1 1e9
let lg = -v(x1.{nout})/v(x1.{nin})
let mag = db(lg)
let ph = 180/pi*cph(lg)
meas ac ugf when mag=0 fall=1
meas ac phu find ph at=ugf
meas ac g0 find mag at=1
echo "RES $&ugf $&phu $&g0"
.endc
.end
"""
        out = ngspice("lg.cir", deck)
        res = [l.split()[1:] for l in out.splitlines() if l.startswith("RES")]
        try:
            ugf, phu, g0 = map(float, res[0])
            print(f"loop{loop} {corner} T={t:4d}: DC gain {g0:5.1f} dB, crossover {ugf/1e3:8.1f} kHz, "
                  f"phase margin {180 + phu:6.1f} deg")
        except (IndexError, ValueError):
            print(f"loop{loop} {corner} T={t:4d}: measurement failed")
