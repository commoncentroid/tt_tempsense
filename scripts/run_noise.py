"""Noise of the temperature reading from device noise in the front end (schematic, ideal chop phases).

Method, per temperature:
 1. Power the front end up in a transient in each chop phase (a, b) and keep the settled node voltages as the starting
    guess for the operating point (plain DC solves sometimes land on a non-physical state with these models).
 2. Small-signal noise analysis in each phase with the output defined as the reading itself:
       dT = K1/10 * (Ic*dIp - Ip*dIc) / (Ip + Ic)^2      [degC]
    so correlated noise in the two currents is handled by the simulator. ngspice gives every device's share N(f).
 3. For every device also find the SIGN of its gain to the reading in each phase (1 A AC test current across it).
    A device whose gain is ga in phase a and gb in phase b looks, over many chop periods, like a constant gain
    (ga + gb)/2 plus a square wave (ga - gb)/2 at the chop frequency. The first part passes low-frequency (1/f) noise
    straight through; the second moves the device's noise at the odd chop harmonics down to DC:
       S(f) = (sqrt(Na) + s*sqrt(Nb))^2 / 4 at f   +   sum over odd n of 8/(n pi)^2 * (sqrt(Na) - s*sqrt(Nb))^2 / 4 at n*fchop
 4. One conversion is a 52.4 ms average. The noise figure the firmware shows is the RMS difference of neighbouring
    conversions / sqrt(2); the same weighting is applied to S(f). Also reported: wander over the 64 s chart.
 5. Quantisation noise of the first-order modulator (65536 samples per conversion), dithered by the wideband device
    noise found in 2, from a direct count model.

Not included: noise of the integrator, comparator and VCM buffer (inside the loop, shaped like the quantisation
noise), switch resistance noise, supply and substrate noise, digital coupling.

Layout: with a third argument (rcx = R and C extracted, fcx = C only) the front end is taken from the extracted netlist
mag/analog/tsense_analog.<kind>.spice instead. That netlist is the whole analog block with the modulator attached, so the
drains of the two output mirrors (the fingers of Mop and Moc) are cut out of their nets and brought out to the measuring
sources; ideal currents keep the modulator's inputs fed. The chop phase is set by the real chop pin. Parasitic resistors
are noise sources too; they are lumped as "parasitic R" and treated as not chopped.

Usage: python3 -I run_noise.py [corner=tt] [vdd=1.8] [rcx|fcx]   -> results/noise[_kind].json, .png, prints a table
"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import gen_fe  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SIM = ROOT / "sim"; RUNS = SIM / "runs"
LIB = "/opt/pdk/share/pdk/sky130A/libs.tech/combined/sky130.lib.spice"
FIT = json.load(open(ROOT / "results" / "sdm_fit.json")); K1 = FIT["K1"] / 10          # degC per unit mu
FS = 1.25e6; NCONV = 65536; TCONV = NCONV / FS; FCHOP = FS / 8192
TEMPS = (-40, 25, 125)


def flatten(lib, top, path="x1", ports=None):
    """[(instance path, kind, node+, node-)] for every noisy device, nodes as ngspice names them from the top level."""
    subs = {}
    for m in re.finditer(r"^\.subckt (\S+) ([^\n]*)\n(.*?)^\.ends", lib, re.S | re.M):
        subs[m.group(1)] = ([p for p in m.group(2).split() if "=" not in p], m.group(3))
    pnames, body = subs[top]; ports = ports or {}
    out = []
    for line in body.splitlines():
        w = line.split()
        if not w or not w[0].startswith("X"): continue
        args = [x for x in w[1:] if "=" not in x]; cell = args[-1]; nodes = args[:-1]
        nn = [ports.get(n, "%s.%s" % (path, n.lower())) for n in nodes]; inst = "%s.%s" % (path, w[0].lower())
        if cell in subs: out += flatten(lib, cell, inst, dict(zip(subs[cell][0], nn)))
        elif "fet" in cell: out.append((inst, "m", nn[0], nn[2]))
        elif "res" in cell: out.append((inst, "r", nn[0], nn[1]))
        elif "pnp" in cell: out.append((inst, "q", nn[2], nn[0]))
    return out


def flat_netlist(kind):
    """(modified extracted netlist, device list): output mirror drains moved to new ports ipx / icx."""
    out = []; devs = []; cut = {"ipx": 0, "icx": 0}
    for line in (ROOT / "mag" / "analog" / ("tsense_analog.%s.spice" % kind)).read_text().splitlines():
        w = line.split()
        if line.startswith(".subckt tsense_analog"): line += " ipx icx"
        elif line.startswith(".ends"): out += ["Ikp vdd %s 0.77u" % keep["ipx"], "Ikc vdd %s 0.8u" % keep["icx"]]
        elif w and w[0].startswith("X"):
            args = [x for x in w[1:] if "=" not in x]; cell = args[-1]; nodes = args[:-1]
            if "pfet" in cell and nodes[0] in ("sMop", "sMoc"):          # extracted order here: source gate drain body
                new = "ipx" if nodes[0] == "sMop" else "icx"; assert nodes[2].split(".")[0] == ("iptat_o" if new == "ipx" else "ictat_o"), line
                keep = dict(globals().get("keep", {})); keep[new] = nodes[2]; globals()["keep"] = keep
                w[3] = new; nodes[2] = new; line = " ".join(w); cut[new] += 1
            nn = [{"vdd": "vdd", "vss": "0", "ipx": "ip", "icx": "ic"}.get(n, "x1." + n.lower()) for n in nodes]; inst = "x1." + w[0].lower()
            if "fet" in cell: devs.append((inst, "m", nn[0], nn[2]))
            elif "res" in cell: devs.append((inst, "r", nn[0], nn[1]))
            elif "pnp" in cell: devs.append((inst, "q", nn[2], nn[0]))
        out.append(line)
    assert cut == {"ipx": 2, "icx": 2}, cut
    return "\n".join(out) + "\n", devs


def ngspice(d, name, text, timeout=900):
    d.mkdir(parents=True, exist_ok=True)
    (d / ".spiceinit").write_text((SIM / ".spiceinit").read_text())
    (d / name).write_text(text)
    return subprocess.run(["perl", "-e", "alarm %d; exec @ARGV" % timeout, "ngspice", "-b", name], cwd=d, capture_output=True, text=True).stdout


def one(corner, vdd, temp, ph, kind=None):
    d = RUNS / ("noise_%s_%g_%d_%s%s" % (corner, vdd, temp, ph, "_" + kind if kind else ""))
    if kind:
        text, devs = flat_netlist(kind); d.mkdir(parents=True, exist_ok=True); (d / "dut.spice").write_text(text)
        order = re.search(r"^\.subckt tsense_analog (.*)$", text, re.M).group(1).split()
        dut = ".include dut.spice\nX1 %s tsense_analog\nVchop chop 0 %g\nVbs bs 0 0\nRcomp comp 0 1e9" % (
            " ".join(dict(vdd="vdd", vss="0", chop="chop", bs="bs", comp="comp", ipx="ip", icx="ic")[x] for x in order), 0 if ph == "a" else vdd)
    else:
        lib = (SIM / "tsense_fe.lib").read_text(); devs = flatten(lib, "tsense_fe_" + ph, ports={"vdd": "vdd", "vss": "0"})
        dut = f".include {SIM / 'tsense_fe.lib'}\nX1 vdd 0 ip ic vg vg2 vbt tsense_fe_{ph}"
    head = f"""* front-end noise, {corner} {vdd} V {temp} C phase {ph} {kind or 'schematic'}
.lib "{LIB}" {corner}
{gen_fe.params()}
{dut}
Vip ip 0 {vdd / 2}
Vic ic 0 {vdd / 2}
.option temp={temp}
.option sparse
"""
    out = ngspice(d, "up.cir", head + f"""Vdd vdd 0 pwl(0 0 5u {vdd})
.option method=gear reltol=1e-4
.control
tran 50n 100u uic
meas tran ip find i(Vip) at=100u
meas tran ic find i(Vic) at=100u
wrnodev nodes.ic
echo "ROW $&ip $&ic"
.endc
.end
""")
    ip, ic = [float(x) for x in [l for l in out.splitlines() if l.startswith("ROW")][0].split()[1:]]
    ns = re.sub(r"^\.ic", ".nodeset", (d / "nodes.ic").read_text(), flags=re.M)
    a = K1 * ic / (ip + ic) ** 2; b = K1 * ip / (ip + ic) ** 2
    inj = "".join("Iinj%d %s %s dc 0 ac 0\n" % (k, p, n) for k, (inst, kind, p, n) in enumerate(devs))
    body = f"""Vdd vdd 0 dc {vdd} ac 1
{ns}
Hp n1 0 Vip {a}
Hc nt n1 Vic {-b}
Rnt nt 0 1e12
{inj}.control
op
echo "OP $&i(Vip) $&i(Vic)"
"""
    out = ngspice(d, "nz.cir", head + body + """wrnodev op.ic
noise v(nt) Vdd dec 20 0.01 1e6 1
setplot noise1
set filetype=ascii
write noise.raw all
.endc
.end
""", timeout=3000)
    op = [float(x) for x in [l for l in out.splitlines() if l.startswith("OP")][0].split()[1:]]
    raw = (d / "noise.raw").read_text()
    nv = int(re.search(r"No. Variables:\s*(\d+)", raw).group(1)); npnt = int(re.search(r"No. Points:\s*(\d+)", raw).group(1))
    names = [l.split()[1] for l in raw.split("Variables:\n")[1].split("Values:")[0].strip().splitlines()]
    vals = np.array(raw.split("Values:\n")[1].split(), float).reshape(npnt, nv + 1)[:, 1:]
    r = dict(ip=ip, ic=ic, op=op, devs=devs, tf={}, names=names, vals=vals, dir=str(d))
    _, shares, tot = per_device(r)                  # gain signs only for devices that carry at least 1e-5 of the noise somewhere
    want = [k for k, dv in enumerate(devs) if dv[0] in shares and np.max(shares[dv[0]] / tot) > 1e-5]
    known = set(re.findall(r"^\.nodeset (\S+)", ns, re.M))             # only nodes the first guess also named (the solver refuses the rest)
    ns2 = "".join(l.replace(".ic", ".nodeset", 1) + "\n" for l in (d / "op.ic").read_text().splitlines() if l.startswith(".ic") and l.split()[1] in known)
    # sign of each gain from a 0.1 nA DC push (repeated AC analyses in one run made ngspice exit on the extracted netlist).
    # ngspice ends this deck without a message after some number of pushes (about 15 at -40 C; the remaining ones run fine
    # in a fresh deck): ask again for what is missing until an attempt adds nothing twice in a row.
    stuck = 0
    while stuck < 4:
        todo = [k for k in want if k not in r["tf"]]
        if not todo: break
        before = len(r["tf"])
        acs = "let t0 = v(nt)\n" + "".join("alter Iinj%d dc = 0.1n\nop\nlet g = (v(nt) - op1.t0) * 1e10\necho \"TF %d $&g\"\nalter Iinj%d dc = 0\n" % (k, k, k) for k in todo)
        out = ngspice(d, "tf.cir", head + body.replace(ns, ns2) + acs + ".endc\n.end\n", timeout=6000)      # starts from the solved operating point
        opl = [l for l in out.splitlines() if l.startswith("OP")]
        if not opl: stuck += 1; continue                     # ended before the first solve: try again
        op2 = [float(x) for x in opl[0].split()[1:]]
        assert np.allclose(op2, op, rtol=1e-4), "gain-sign run solved a different operating point in %s" % d      # (the KLU solver did: wrong chop state)
        r["tf"].update({int(l.split()[1]): float(l.split()[2]) for l in out.splitlines() if l.startswith("TF") and len(l.split()) == 3})
        stuck = stuck + 1 if len(r["tf"]) == before else 0
    assert len(r["tf"]) == len(want), "gain-sign run incomplete in %s" % d
    return r


def per_device(r):
    """{instance path: N(f) in degC^2/Hz} from the simulator's per-device totals, and the frequency axis."""
    names = r["names"]; nset = set(names); f = r["vals"][:, 0]; out = {}; tot = np.zeros(len(f))
    insts = sorted((d[0] for d in r["devs"]), key=len, reverse=True)
    ent = sorted(n for n in names if re.match(r"onoise[._]\w\.", n)); parents = []
    eset = set(ent)
    for n in ent:                                                    # a device's parts (.id, _ib, _thermal ...) are named device + "." or "_" + part
        if not any(c in "._" and n[:i] in eset for i, c in enumerate(n)): parents.append(n)
    pset = set(parents)
    for j, n in enumerate(names):
        if n not in pset: continue
        inst = next((i for i in insts if ".%s." % i in n + "."), None)
        if inst is None:
            if not re.match(r"onoise_r\.x1\.r\d+$", n): raise SystemExit("noise entry without a device: " + n)
            inst = "parasitic R"
        p = r["vals"][:, j] ** 2                                   # ngspice writes spectra as amplitudes per root hertz
        out[inst] = out.get(inst, 0) + p; tot += p
    on = r["vals"][:, names.index("onoise_spectrum")] ** 2
    assert np.allclose(tot, on, rtol=2e-2), "device shares do not add up to the simulator's total"
    return f, out, tot


def loginterp(f, y, fq):
    return np.exp(np.interp(np.log(fq), np.log(f), np.log(np.maximum(y, 1e-300))))


def combine(ra, rb):
    """Chop-averaged noise of the reading. Returns f, {inst: (S_through(f), S_chopped (flat level))}."""
    f, na, ta = per_device(ra); _, nb, tb = per_device(rb)
    ka = {d[0]: k for k, d in enumerate(ra["devs"])}
    nodd = np.arange(1, 400, 2); fo = nodd * FCHOP; wo = 8 / (nodd * np.pi) ** 2
    ok = fo <= f[-1]
    out = {}
    for inst in na:
        ga, gb = (ra["tf"][ka[inst]], rb["tf"][ka[inst]]) if inst in ka and ka[inst] in ra["tf"] and ka[inst] in rb["tf"] else (1.0, 1.0)
        sgn = -1.0 if ga * gb < 0 else 1.0
        A, B = np.sqrt(na[inst]), np.sqrt(nb[inst])
        thru = (A + sgn * B) ** 2 / 4
        ch = (A - sgn * B) ** 2 / 4
        out[inst] = (thru, float(np.sum(wo[ok] * loginterp(f, ch, fo[ok]))), sgn)
    return f, out, (ta + tb) / 2


def weights(f):
    x = np.pi * f * TCONV; sinc2 = np.sinc(f * TCONV) ** 2
    w_fw = sinc2 * 2 * np.sin(x) ** 2                                   # firmware figure: neighbour differences / sqrt(2)
    w_chart = np.sinc(f * 0.5) ** 2 * (1 - np.sinc(f * 64.0) ** 2)      # scatter of the 0.5 s chart points within the 64 s chart
    return w_fw, w_chart


def integrate(f, S, w_of_f):
    """Integral of S(f) w(f) df on a fine log grid, 1/f-extended below the simulated range down to 1e-4 Hz."""
    slope = np.log(S[1] / S[0]) / np.log(f[1] / f[0]) if S[0] > 0 and S[1] > 0 else 0.0
    fl = np.logspace(-4, np.log10(f[0]), 200, endpoint=False); Sl = S[0] * (fl / f[0]) ** slope
    fg = np.logspace(np.log10(f[0]), np.log10(f[-1]), 20000); Sg = loginterp(f, S, fg)
    ff = np.concatenate([fl, fg]); SS = np.concatenate([Sl, Sg])
    return float(np.trapezoid(SS * w_of_f(ff), ff))


def quantisation(mu, sigma_mu_sample, n=4000, seed=1):
    """Quantisation noise (degC rms, firmware figure) of the first-order modulator: ones in a conversion =
    floor(running sum at its end) - floor(running sum at its start)."""
    rng = np.random.default_rng(seed); res = []
    for m in mu + np.linspace(-2e-4, 2e-4, 41):
        walk = np.cumsum(rng.normal(0, sigma_mu_sample * np.sqrt(NCONV), n + 1))
        run = np.arange(n + 1) * NCONV * m + walk + rng.uniform()
        q = (np.diff(np.floor(run)) - np.diff(run)) / NCONV * K1
        res.append(np.std(np.diff(q), ddof=1) / np.sqrt(2))
    return float(np.sqrt(np.mean(np.square(res)))), float(min(res)), float(max(res))


def main():
    corner = sys.argv[1] if len(sys.argv) > 1 else "tt"; vdd = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
    kind = sys.argv[3] if len(sys.argv) > 3 else None; tag = "_" + kind if kind else ""
    if (corner, vdd) != ("tt", 1.8): tag += "_%s_%sV" % (corner, ("%.2f" % vdd).replace(".", "p"))
    with ThreadPoolExecutor(3 if kind else 6) as ex:
        fut = {(t, p): ex.submit(one, corner, vdd, t, p, kind) for t in TEMPS for p in "ab"}
    res = {k: v.result() for k, v in fut.items()}
    summary = {"corner": corner, "vdd": vdd, "netlist": kind or "schematic", "fchop_hz": FCHOP, "tconv_s": TCONV, "temps": {}}; curves = {}
    for t in TEMPS:
        ra, rb = res[(t, "a")], res[(t, "b")]
        f, dev, raw = combine(ra, rb)
        thru = sum(v[0] for v in dev.values()); chop = sum(v[1] for v in dev.values())
        w_fw = lambda x: weights(x)[0]; w_ch = lambda x: weights(x)[1]
        v_thru = integrate(f, thru, w_fw); v_chop = chop / (2 * TCONV)
        v_raw = integrate(f, raw, w_fw)                                   # what it would be with the chopper stopped
        wander = np.sqrt(integrate(f, thru, w_ch) + chop * integrate(f, np.ones_like(f), w_ch))
        mu = ra["ip"] / (ra["ip"] + ra["ic"])
        wide = np.sqrt(np.trapezoid(raw[f <= FS / 2], f[f <= FS / 2]))        # degC rms in the modulator's sample bandwidth
        q, qlo, qhi = quantisation(mu, wide / K1)
        share = sorted(((integrate(f, v[0], w_fw) + v[1] / (2 * TCONV), k, integrate(f, v[0], w_fw), v[1] / (2 * TCONV), v[2]) for k, v in dev.items()), reverse=True)
        dn = np.sqrt(v_thru + v_chop)
        summary["temps"][str(t)] = dict(ip=ra["ip"], ic=ra["ic"], mu=mu, device_mK=1e3 * dn, device_through_mK=1e3 * np.sqrt(v_thru), device_chopped_mK=1e3 * np.sqrt(v_chop),
                                        unchopped_mK=1e3 * np.sqrt(v_raw), wander64s_mK=1e3 * float(wander), wideband_mK=1e3 * float(wide), quant_mK=1e3 * q, quant_range_mK=[1e3 * qlo, 1e3 * qhi],
                                        total_mK=1e3 * float(np.hypot(dn, q)), white_uK_rtHz=1e6 * float(np.sqrt(loginterp(f, raw, [1e4])[0])),
                                        top=[dict(dev=k, share=v / (v_thru + v_chop), through_mK=1e3 * np.sqrt(a), chopped_mK=1e3 * np.sqrt(b), sign=int(sg)) for v, k, a, b, sg in share[:8]])
        curves[t] = (f, raw, thru + chop)
    (ROOT / "results" / ("noise%s.json" % tag)).write_text(json.dumps(summary, indent=1))
    print("Noise of one conversion (%s, %.2f V, %s), millidegrees rms, as the firmware measures it" % (corner, vdd, kind or "schematic"))
    print("  T     device  (through, chopped)   chopper off   quantisation (range)    total    64 s wander")
    for t in TEMPS:
        s = summary["temps"][str(t)]
        print("%4d   %6.2f  (%5.2f, %5.2f)      %7.2f      %5.2f (%4.2f-%4.2f)     %6.2f    %6.2f" % (t, s["device_mK"], s["device_through_mK"], s["device_chopped_mK"], s["unchopped_mK"], s["quant_mK"], *s["quant_range_mK"], s["total_mK"], s["wander64s_mK"]))
    for t in TEMPS:
        print("  %d C largest device contributions: " % t + ", ".join("%s %.0f%%" % (d["dev"].replace("x1.", ""), 100 * d["share"]) for d in summary["temps"][str(t)]["top"][:6]))
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)); col = {-40: "#257de0", 25: "#3a3a3a", 125: "#f47230"}
    for t in TEMPS:
        f, raw, eff = curves[t]
        ax[0].loglog(f, 1e6 * np.sqrt(raw), color=col[t], lw=1, ls="--"); ax[0].loglog(f, 1e6 * np.sqrt(eff), color=col[t], lw=2, label="%d °C" % t)
    ax[0].set_xlim(0.01, FCHOP / 2); ax[0].set_xlabel("frequency (Hz)"); ax[0].set_ylabel("reading noise (µ°C/√Hz)"); ax[0].legend(frameon=False)
    ax[0].set_title("Device noise referred to the reading, below half the chop frequency\nsolid: with chopping, dashed: chopper stopped", fontsize=10); ax[0].grid(True, which="major", color="0.9")
    x = np.arange(len(TEMPS)); S = [summary["temps"][str(t)] for t in TEMPS]
    ax[1].bar(x - 0.22, [s["device_mK"] for s in S], 0.2, color="#257de0", label="devices")
    ax[1].bar(x, [s["quant_mK"] for s in S], 0.2, color="#f47230", label="quantisation")
    ax[1].bar(x + 0.22, [s["total_mK"] for s in S], 0.2, color="#3a3a3a", label="total")
    for xi, s in zip(x, S): ax[1].text(xi + 0.22, s["total_mK"], "%.1f" % s["total_mK"], ha="center", va="bottom", fontsize=9)
    ax[1].set_xticks(x); ax[1].set_xticklabels(["%d °C" % t for t in TEMPS]); ax[1].set_ylabel("noise of one conversion (m°C rms)"); ax[1].legend(frameon=False)
    ax[1].set_title("One 52 ms conversion, simulated (%s, %s %.1f V)" % ("layout " + kind if kind else "schematic", corner, vdd), fontsize=10)
    for a in ax: a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(ROOT / "results" / ("noise%s.png" % tag), dpi=130)
    import shutil
    for r in res.values(): shutil.rmtree(r["dir"], ignore_errors=True)


if __name__ == "__main__":
    main()
