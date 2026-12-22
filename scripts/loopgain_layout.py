"""Loop gain of the PTAT loop (1) and the VBE-to-current loop (2) on the extracted layout: same cuts, same measurement and
same operating-point method as scripts/loopgain.py (schematic), chopper in phase a (or b with ph=b).
The operating point comes from a 100 us power-up transient (600 us if the solve then does not return to that point).
Usage: python3 -I loopgain_layout.py [corner=tt] [vdd=1.8] [kind=rcx] [T] [ph=b]     (kind: rcx = R+C, fcx = C only; ph=b: chop pin high)

The extracted netlist is flat, so each loop is opened by moving device terminals to a new node:
  loop 1: the gates of the two Mdrv1 fingers (vn1.t* -> vn1i), loop 2: the OTA2 input switches' terminals on f (f.t* -> fi).
The new node is tied back through 1 GH and driven through 1 F, as in gen_fe.py. The output mirrors feed fixed voltages
(run_noise.flat_netlist) so the modulator does not have to run.
Solver: sparse. KLU returned a wrong operating point on this netlist (see DESIGN_NOTES, noise on the extracted layout)."""
import re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gen_fe, run_noise  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LIB = run_noise.LIB
CUTS = {1: ("vn1", "vn1i", lambda n, cell: "nfet" in cell and n[1].startswith("vn1.") and "vg" in (n[0].split(".")[0], n[2].split(".")[0]), 1),
        2: ("f", "fi", lambda n, cell: "nfet" in cell and n[1].split(".")[0] in ("chop", "chopb") and n[2].startswith("f."), 2)}


def broken(text, loop):
    """Netlist with loop `loop` opened; also the names of the nodes that were moved (for the nodeset)."""
    out, moved = [], []
    a, b, pick, pos = CUTS[loop]
    for line in text.splitlines():
        w = line.split()
        if w and w[0].startswith("X"):
            args = [x for x in w[1:] if "=" not in x]
            if pick(args[:-1], args[-1]):
                moved.append(w[1 + pos]); w[1 + pos] = b; line = " ".join(w)
        elif line.startswith(".ends"):
            out += [f"Lbrk {a} {b} 1e9", f"Cinj {b} inj 1", "Vinj inj vss dc 0 ac 1"]
        out.append(line)
    assert len(moved) == 2, moved
    return "\n".join(out) + "\n", moved


def run(corner, vdd, temp, kind="rcx", tset="100u", ph="a"):
    d = ROOT / "sim" / "dbg" / ("lgl_%s_%g_%d_%s_%s" % (corner, vdd, temp, kind, ph))
    text, _ = run_noise.flat_netlist(kind)
    order = re.search(r"^\.subckt tsense_analog (.*)$", text, re.M).group(1).split()
    inst = "X1 %s tsense_analog\nVchop chop 0 %g\nVbs bs 0 0\nRcomp comp 0 1e9\n" % (" ".join(
        dict(vdd="vdd", vss="0", chop="chop", bs="bs", comp="comp", ipx="ip", icx="ic")[x] for x in order), vdd if ph == "b" else 0)
    head = lambda f: f"""* loop gain on the extracted layout, {corner} {vdd} V {temp} C
.lib "{LIB}" {corner}
{gen_fe.params()}
.include {f}
{inst}Vip ip 0 {vdd / 2}
Vic ic 0 {vdd / 2}
.option temp={temp}
.option sparse
"""
    d.mkdir(parents=True, exist_ok=True); (d / "dut.spice").write_text(text)
    out = run_noise.ngspice(d, "up.cir", head("dut.spice") + f"""Vdd vdd 0 pwl(0 0 5u {vdd})
.option method=gear reltol=1e-4
.control
tran 50n {tset} uic
meas tran ip find i(Vip) at={tset}
meas tran ic find i(Vic) at={tset}
wrnodev nodes.ic
echo "ROW $&ip $&ic"
.endc
.end
""", timeout=3000)
    row = [l for l in out.splitlines() if l.startswith("ROW")]
    if not row: return [(loop, None) for loop in (1, 2)]
    ip, ic = [float(x) for x in row[0].split()[1:]]
    ic_text = (d / "nodes.ic").read_text(); res = []
    for loop in (1, 2):
        btext, moved = broken(text, loop); (d / f"lb{loop}.spice").write_text(btext)
        ns = re.sub(r"^\.ic", ".nodeset", ic_text, flags=re.M)
        m = re.search(r"^\.ic v\(x1\.%s\)\s*=\s*(\S+)" % re.escape(moved[0].lower()), ic_text, re.M)
        ns += ".nodeset v(x1.%s)=%s\n" % (CUTS[loop][1], m.group(1))
        a, b = CUTS[loop][:2]
        out = run_noise.ngspice(d, f"lg{loop}.cir", head(f"lb{loop}.spice") + f"Vdd vdd 0 {vdd}\n" + ns + f""".control
op
echo "OP $&i(Vip) $&i(Vic)"
ac dec 40 1 1e9
let lg = -v(x1.{a})/v(x1.{b})
let mag = db(lg)
let ph = 180/pi*cph(lg)
meas ac ugf when mag=0 fall=1
meas ac phu find ph at=ugf
meas ac g0 find mag at=1
echo "RES $&ugf $&phu $&g0"
.endc
.end
""", timeout=3000)
        try:
            op = [float(x) for x in [l for l in out.splitlines() if l.startswith("OP")][0].split()[1:]]
            ugf, phu, g0 = [float(x) for x in [l for l in out.splitlines() if l.startswith("RES")][0].split()[1:]]
            # guard: the small-signal run must sit at the operating point the power-up transient reached
            ok = abs(op[0] / ip - 1) < 2e-3 and abs(op[1] / ic - 1) < 2e-3
            res.append((loop, (g0, ugf, 180 + phu, ok, ip, ic)))
        except (IndexError, ValueError):
            res.append((loop, None))
    return res


if __name__ == "__main__":
    PH = "b" if "ph=b" in sys.argv else "a"; sys.argv = [a for a in sys.argv if not a.startswith("ph=")]
    corner = sys.argv[1] if len(sys.argv) > 1 else "tt"; vdd = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
    kind = sys.argv[3] if len(sys.argv) > 3 else "rcx"
    for t in ([int(sys.argv[4])] if len(sys.argv) > 4 else (-40, 27, 125)):
        res = run(corner, vdd, t, kind, ph=PH)
        if any(r is None or not r[3] for _, r in res):     # modulator nodes not yet at rest after 100 us: the operating-point solve
            res = run(corner, vdd, t, kind, "600u", PH)       # can then land on another solution; settle longer and solve again
        for loop, r in res:
            if r is None: print(f"VDD={vdd} loop{loop} {corner} T={t:4d}: measurement failed", flush=True)
            else: print(f"VDD={vdd} loop{loop} {corner} T={t:4d}: DC gain {r[0]:5.1f} dB, crossover {r[1]/1e3:8.1f} kHz, phase margin {r[2]:6.1f} deg"
                        + ("" if r[3] else "   OPERATING POINT DIFFERS FROM POWER-UP (Ip %.4g Ic %.4g)" % r[4:]), flush=True)
