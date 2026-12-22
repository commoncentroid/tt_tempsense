"""Noise that the modulator adds to the reading (schematic): the front end and the modulator together, low-frequency device noise.

The modulator sends I_PTAT into the summing node S while bs = 0 and pulls I_CTAT out of it while bs = 1, so the reading is
mu = Ip0 / (Ip0 + Ic1): Ip0 = current into S in the bs = 0 state, Ic1 = current out of S in the bs = 1 state. For noise
far below the sample rate each state is a DC circuit. This script solves both states (in both chop phases) with S held at
VCM by an ideal source, takes every device's noise gain to the current in S with its sign, and adds the two states per
device: dT = a dIp0 - b dIc1. Chop phases are then combined as in run_noise.py.
Covered: the I_CTAT sink mirror and its DEM, steering switches, VCM reference, dummy buffer, loading of the bias rails.
Not covered (estimated by hand in DESIGN_NOTES): integrator and comparator amplifier noise, which reach the reading only
through charge on the parasitic capacitance of S (bounded, shaped like quantisation noise), and switch kT/C noise.
Usage: python3 -I run_noise_sdm.py [corner=tt] [vdd=1.8]   -> results/noise_sdm[_corner_vdd].json, prints a table
"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import run_noise as rn  # noqa: E402
import gen_fe, gen_sd

FE = (rn.SIM / "tsense_fe.lib").read_text(); SD = (rn.SIM / "tsense_sdm.lib").read_text()


def devices(ph):
    top = {"vdd": "vdd", "vss": "0"}
    d = rn.flatten(FE, "tsense_fe_" + ph, "x1", {**top, "iptat_o": "ipo", "ictat_o": "ico", "vg": "vg", "vg2": "vg2", "vbt": "vbt"})
    d += rn.flatten(SD, "tsense_sdm", "x2", {**top, "ip_in": "ipo", "ic_in": "ico", "vg": "vg", "vbt": "vbt", "bs": "bs",
                                             "chop": "chop", "chopb": "chopb", "comp": "comp"})
    return d


def head(corner, vdd, temp, ph, st):
    c, cb = (0, vdd) if ph == "a" else (vdd, 0)
    return f"""* front end + modulator, static, {corner} {vdd} V {temp} C chop phase {ph}, bs = {st}
.lib "{rn.LIB}" {corner}
{gen_fe.params()}
{gen_sd.params()}
.include {rn.SIM / 'tsense_fe.lib'}
.include {rn.SIM / 'tsense_sdm.lib'}
X1 vdd 0 ipo ico vg vg2 vbt tsense_fe_{ph}
X2 vdd 0 ipo ico vg vbt bs chop chopb comp tsense_sdm
Vchop chop 0 {c}
Vchopb chopb 0 {cb}
Vbs bs 0 {vdd if st else 0}
* S held at VCM (the integrator does this in operation); Vs carries the current delivered to S
Ecl sx 0 x2.vcm 0 1
Vs sx x2.s 0
.option temp={temp}
.option sparse
"""


def settle(corner, vdd, temp, ph, st):
    d = rn.RUNS / ("nsdm_%s_%g_%d_%s%d" % (corner, vdd, temp, ph, st))
    out = rn.ngspice(d, "up.cir", head(corner, vdd, temp, ph, st) + f"""Vdd vdd 0 pwl(0 0 5u {vdd})
.option method=gear reltol=1e-4
.control
tran 50n 200u uic
meas tran is find i(Vs) at=200u
meas tran vs find v(x2.s) at=200u
meas tran vd find v(x2.d) at=200u
wrnodev nodes.ic
echo "ROW $&is $&vs $&vd"
.endc
.end
""")
    i, vs, vd = [float(x) for x in [l for l in out.splitlines() if l.startswith("ROW")][0].split()[1:]]
    return dict(dir=d, i=i, vs=vs, vd=vd)


def noise(corner, vdd, temp, ph, st, pre, coef):
    """coef: degC per ampere of current the circuit delivers into S: a for bs = 0 (that current is Ip0), b for bs = 1 (it is -Ic1)."""
    d = pre["dir"]; devs = devices(ph)
    ns = re.sub(r"^\.ic", ".nodeset", (d / "nodes.ic").read_text(), flags=re.M)
    inj = "".join("Iinj%d %s %s dc 0 ac 0\n" % (k, p, n) for k, (_, _, p, n) in enumerate(devs))
    # i(Vs) is the current from the clamp into S: minus the current the circuit delivers to S
    body = f"""Vdd vdd 0 dc {vdd} ac 1
{ns}
Hn nt 0 Vs {-coef}
Rnt nt 0 1e12
{inj}.control
op
echo "OP $&i(Vs)"
"""
    h = head(corner, vdd, temp, ph, st)
    out = rn.ngspice(d, "nz.cir", h + body + """noise v(nt) Vdd dec 20 0.01 1e6 1
setplot noise1
set filetype=ascii
write noise.raw all
.endc
.end
""")
    op = float([l for l in out.splitlines() if l.startswith("OP")][0].split()[1])
    assert abs(op / pre["i"] - 1) < 2e-3, "operating point differs from power-up in %s: %g vs %g" % (d, op, pre["i"])
    raw = (d / "noise.raw").read_text()
    nv = int(re.search(r"No. Variables:\s*(\d+)", raw).group(1)); npnt = int(re.search(r"No. Points:\s*(\d+)", raw).group(1))
    names = [l.split()[1] for l in raw.split("Variables:\n")[1].split("Values:")[0].strip().splitlines()]
    vals = np.array(raw.split("Values:\n")[1].split(), float).reshape(npnt, nv + 1)[:, 1:]
    r = dict(devs=devs, names=names, vals=vals, tf={})
    f, shares, tot = rn.per_device(r)
    want = [k for k, dv in enumerate(devs) if dv[0] in shares and np.max(shares[dv[0]]) > 0]
    stuck = 0
    while stuck < 2:                                  # sign of each gain from a 0.1 nA DC push (see run_noise.py)
        todo = [k for k in want if k not in r["tf"]]
        if not todo: break
        before = len(r["tf"])
        acs = "let t0 = v(nt)\n" + "".join("alter Iinj%d dc = 0.1n\nop\nlet g = (v(nt) - op1.t0) * 1e10\necho \"TF %d $&g\"\nalter Iinj%d dc = 0\n" % (k, k, k) for k in todo)
        out = rn.ngspice(d, "tf.cir", h + body + acs + ".endc\n.end\n", timeout=3000)
        op2 = float([l for l in out.splitlines() if l.startswith("OP")][0].split()[1])
        assert abs(op2 / op - 1) < 1e-4, "gain-sign run solved a different operating point in %s" % d
        r["tf"].update({int(l.split()[1]): float(l.split()[2]) for l in out.splitlines() if l.startswith("TF") and len(l.split()) == 3})
        stuck = stuck + 1 if len(r["tf"]) == before else 0
    assert len(r["tf"]) == len(want), "gain-sign run incomplete in %s" % d
    return {dv[0]: np.sign(r["tf"][k]) * np.sqrt(shares[dv[0]]) for k, dv in enumerate(devs) if k in r["tf"]}, f, tot


def main():
    corner = sys.argv[1] if len(sys.argv) > 1 else "tt"; vdd = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
    tag = "" if (corner, vdd) == ("tt", 1.8) else "_%s_%sV" % (corner, ("%.2f" % vdd).replace(".", "p"))
    keys = [(t, p, s) for t in rn.TEMPS for p in "ab" for s in (0, 1)]
    with ThreadPoolExecutor(6) as ex:
        pre = dict(zip(keys, ex.map(lambda k: settle(corner, vdd, *k), keys)))
        coef = {}
        for t, p, s in keys:
            ip, ic = -pre[(t, p, 0)]["i"], pre[(t, p, 1)]["i"]
            coef[(t, p, s)] = rn.K1 * ic / (ip + ic) ** 2 if s == 0 else rn.K1 * ip / (ip + ic) ** 2
        res = dict(zip(keys, ex.map(lambda k: noise(corner, vdd, *k, pre[k], coef[k]), keys)))
    nodd = np.arange(1, 400, 2); fo = nodd * rn.FCHOP; wo = 8 / (nodd * np.pi) ** 2
    w_fw = lambda x: rn.weights(x)[0]
    summary = {"corner": corner, "vdd": vdd, "temps": {}}
    print("Device noise of one conversion with the modulator included (%s, %.2f V, schematic), millidegrees rms" % (corner, vdd))
    print("  T      Ip0 uA   Ic1 uA   S-D mV   all devices (through, chopped)   front end only   modulator only   largest modulator devices")
    for t in rn.TEMPS:
        amp = {}
        for p in "ab":                                # per device: signed amplitude, the two bs states added
            a0, f, _ = res[(t, p, 0)]; a1, _, _ = res[(t, p, 1)]
            amp[p] = {k: a0.get(k, 0) + a1.get(k, 0) for k in set(a0) | set(a1)}
        ok = fo <= f[-1]; dev = {}
        for k in set(amp["a"]) | set(amp["b"]):
            A, B = amp["a"].get(k, 0 * f), amp["b"].get(k, 0 * f)
            thru = (A + B) ** 2 / 4; ch = (A - B) ** 2 / 4
            dev[k] = (rn.integrate(f, thru, w_fw), float(np.sum(wo[ok] * rn.loginterp(f, ch, fo[ok]))) / (2 * rn.TCONV))
        tot = lambda pre_: (sum(v[0] for k, v in dev.items() if k.startswith(pre_)), sum(v[1] for k, v in dev.items() if k.startswith(pre_)))
        (at, ac), (ft, fc), (mt, mc) = tot("x"), tot("x1."), tot("x2.")
        top = sorted(((v[0] + v[1], k, v) for k, v in dev.items() if k.startswith("x2.")), reverse=True)[:6]
        ip, ic = -pre[(t, "a", 0)]["i"], pre[(t, "a", 1)]["i"]
        sd = max(abs(pre[(t, p, s)]["vs"] - pre[(t, p, s)]["vd"]) for p in "ab" for s in (0, 1))
        summary["temps"][str(t)] = dict(ip0=ip, ic1=ic, mu=ip / (ip + ic), s_minus_d_max_V=sd, all_mK=1e3 * np.sqrt(at + ac), all_through_mK=1e3 * np.sqrt(at),
                                        all_chopped_mK=1e3 * np.sqrt(ac), front_end_mK=1e3 * np.sqrt(ft + fc), modulator_mK=1e3 * np.sqrt(mt + mc),
                                        modulator_through_mK=1e3 * np.sqrt(mt), modulator_chopped_mK=1e3 * np.sqrt(mc),
                                        top_modulator=[dict(dev=k, mK=1e3 * np.sqrt(s), through_mK=1e3 * np.sqrt(v[0]), chopped_mK=1e3 * np.sqrt(v[1])) for s, k, v in top])
        print("%4d   %7.4f  %7.4f  %6.2f     %6.2f  (%5.2f, %5.2f)          %6.2f          %6.2f       %s" % (
            t, ip * 1e6, ic * 1e6, sd * 1e3, 1e3 * np.sqrt(at + ac), 1e3 * np.sqrt(at), 1e3 * np.sqrt(ac), 1e3 * np.sqrt(ft + fc), 1e3 * np.sqrt(mt + mc),
            ", ".join("%s %.2f" % (k.replace("x2.", ""), 1e3 * np.sqrt(s)) for s, k, _ in top[:4])))
    (rn.ROOT / "results" / ("noise_sdm%s.json" % tag)).write_text(json.dumps(summary, indent=1))
    import shutil
    for p in pre.values(): shutil.rmtree(p["dir"], ignore_errors=True)


if __name__ == "__main__":
    main()
