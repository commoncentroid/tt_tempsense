"""Closed-loop transistor-level simulation: front end + sigma-delta modulator + ideal sampling flip-flop.

For each run it reports, over a window of M modulator samples:
  mu_bits : ones density, corrected by the integrator residue (the charge left on CINT)
  mu_fe   : I_PTAT / (I_PTAT + I_CTAT) from the currents actually delivered by the front end
The difference is the modulator's own error (mirror, steering charge, leakage).

Usage as a module: run(name, corner, vdd, temp, ph, seed=None, M=2048)
"""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import gen_fe
import gen_sd

ROOT = Path(__file__).resolve().parent.parent
SIM = ROOT / "sim"
RUNS = SIM / "runs"
LIB = "/opt/pdk/share/pdk/sky130A/libs.tech/combined/sky130.lib.spice"
TS = 800e-9            # modulator sample period (clk / 8 at 10 MHz)
T0 = 188 * TS          # start of the measurement window (150.4 us, on a sample edge)
OVER = {}
RAMP = 5e-6            # supply rise time
PROBE = ()             # (node, time) pairs: voltages reported in res['probe'] (start-up checks)
SUPPLY = None          # supply-noise test (extracted netlist only): dict(rsh, ra, rd, cdec, cdig, qclk, qs, qbs)
#   rsh: resistance shared by both blocks in each rail (grid + power switch), ra/rd: each block's own stripes,
#   cdec: decoupling across the analog block, cdig: capacitance of the digital block,
#   digital charge drawn per clock edge (qclk), extra per modulator sample (qs) and extra when bs = 1 (qbs)
SPARSE = False         # True: sparse solver instead of KLU (KLU aborts the transient when BSRIPPLE is used)
BSRIPPLE = 0.0         # volts added to the supply while the feedback bit is 1 (pad-driver / test-output coupling check)
PRE = "x1.m_"          # prefix of the modulator nodes inside the extracted netlist (tile netlist: deeper)
PEX = None             # path of an extracted tsense_analog netlist: simulate the layout instead of the schematic


def deck(corner, vdd, temp, ph, seed, M, keep_wave):
    c, cb = ("0", "vdd") if ph == "a" else ("vdd", "0")
    tend = T0 + (M + 2) * TS
    if PEX:
        import re
        order = re.search(r"^\.subckt tsense_analog (.*)$", Path(PEX).read_text(), re.M).group(1).split()
        S = SUPPLY
        nodes = " ".join(dict(vdd="vddx" if S else "vdd", vss="vssx" if S else "0", comp="comp", bs="bs", chop=c)[x] for x in order)   # port order varies
        dut = (f".include {PEX}\nX1 {nodes} tsense_analog\n"
               "Imp 0 zz1 1u\nVmp zz1 0 0\nImc 0 zz2 1u\nVmc zz2 0 0")
        if S:
            a = 0.65e-9      # area of the unit current pulse below, in seconds
            dut += f"""
Rsv vdd vddg {S['rsh']}
Rsg 0 vssg {S['rsh']}
Rav vddg vddx {S['ra']}
Rag vssg vssx {S.get('rag', S['ra'])}
Cdec vddx vssx {S['cdec'] + 1e-18}
Rdv vddg vddd {S['rd']}
Rdg vssg vssd {S['rd']}
Cdig vddd vssd {S['cdig'] + 1e-18}
Vpc pc 0 pulse(0 1 0.2n 0.2n 0.5n 0.3n 100n)
Vps ps 0 pulse(0 1 0.4n 0.2n 0.5n 0.3n {TS})
Bdig vddd vssd I = (v(vddd) - v(vssd)) / {vdd} * ({S['qclk'] / a} * v(pc) + ({S['qs'] / a} + {S['qbs'] / a} * v(bsr) / {vdd}) * v(ps))"""
        pre = PRE
    else:
        dut = (f".include {SIM / 'tsense_fe.lib'}\n.include {SIM / 'tsense_sdm.lib'}\n"
               f"X1 vdd 0 ipo ico vg vg2 vbt {c} {cb} tsense_fe\nVmp ipo ipi 0\nVmc ico ici 0\n"
               f"X2 vdd 0 ipi ici vg vbt bs {c} {cb} comp tsense_sdm")
        pre = "x2."
    sup_meas = (f"let vsup = v(vddx) - v(vssx)\nmeas tran vsmax max vsup from={T0} to={T0 + M * TS}\nmeas tran vsmin min vsup from={T0} to={T0 + M * TS}\n"
                f"meas tran vsavg avg vsup from={T0} to={T0 + M * TS}\nmeas tran vgmax max v(vssx) from={T0} to={T0 + M * TS}\n"
                f"echo \"SUP $&vsmax $&vsmin $&vsavg $&vgmax\"") if (PEX and SUPPLY) else ""
    save_extra = "".join(f" v({n})" for n, _ in PROBE) + (" v(vddx) v(vssx) v(bsr)" if (PEX and SUPPLY) else "")
    prb_meas = "\n".join(f"meas tran prb{i} find v({n}) at={t}\necho \"PRB {i} $&prb{i}\"" for i, (n, t) in enumerate(PROBE))
    sup = (f"Vdd vdd 0 pwl(0 0 {RAMP} {vdd})" if not BSRIPPLE else
           f"Vdd vdd0 0 pwl(0 0 {RAMP} {vdd})\nRrip bsr rip 1k\nCrip rip 0 5p\nErip vdd vdd0 rip 0 {BSRIPPLE / vdd}")    # 5 ns edges
    return f"""* front end + sigma-delta modulator, {corner} {vdd} V {temp} C phase {ph}
.lib "{LIB}" {corner}
{gen_fe.params(**{k: v for k, v in OVER.items() if k in gen_fe.SIZES})}
{gen_sd.params(**{k: v for k, v in OVER.items() if k in gen_sd.SIZES})}
{f".options seed={seed}" if seed is not None else ""}
.temp {temp}
{sup}
{dut}
* ideal flip-flop: comp is sampled ~210 ns (two clk periods: the RTL synchroniser) before each sample edge
.model swm sw vt=0.5 ron=100 roff=1e12
Vck1 ck1 0 pulse(0 1 {TS - 230e-9} 1n 1n 20n {TS})
Vck2 ck2 0 pulse(0 1 {TS - 6e-9} 1n 1n 4n {TS})
S1 comp h1 ck1 0 swm
C1 h1 0 1p
B1 q1 0 V = v(h1) > {vdd / 2} ? {vdd} : 0
S2 q1 h2 ck2 0 swm
C2 h2 0 1p
B2 bsr 0 V = v(h2) > {vdd / 2} ? {vdd} : 0
Rbs bsr bs 1k
Cbs bs 0 0.2p
.option method=gear reltol=1e-4
{'.option sparse' if SPARSE else ''}
* keep only what is read below: with every node of an extracted netlist kept, one run needs about 6 GB
.save v(bs) v({pre}vint) v({pre}s) v({pre}d) v(comp) v({pre}vcm) i(Vmp) i(Vmc){save_extra}
.control
tran 100n {tend} 0 20n uic
meas tran ipavg avg i(Vmp) from={T0} to={T0 + M * TS}
meas tran icavg avg i(Vmc) from={T0} to={T0 + M * TS}
meas tran vcm find v({pre}vcm) at={T0}
echo "ROW $&ipavg $&icavg $&vcm"
{sup_meas}
{prb_meas}
linearize v(bs) v({pre}vint) v({pre}s) v({pre}d) v(comp)
wrdata wave.dat v(bs) v({pre}vint) v({pre}s) v({pre}d) v(comp)
.endc
.end
"""


def run(name, corner="tt", vdd=1.8, temp=27, ph="a", seed=None, M=2048, keep_wave=False):
    d = RUNS / name
    d.mkdir(parents=True, exist_ok=True)
    (d / ".spiceinit").write_text((SIM / ".spiceinit").read_text())
    (d / "sdm.cir").write_text(deck(corner, vdd, temp, ph, seed, M, keep_wave))
    out = subprocess.run(["perl", "-e", "alarm 7200; exec @ARGV", "ngspice", "-b", "sdm.cir"], cwd=d,
                         capture_output=True, text=True).stdout
    res = dict(ok=False, temp=temp, ph=ph)
    try:
        row = [l for l in out.splitlines() if l.startswith("ROW")][0].split()[1:]
        ip, ic, vcm = (float(x) for x in row)
        w = np.loadtxt(d / "wave.dat")
        t, bs, vint, vs, vd = w[:, 0], w[:, 1], w[:, 3], w[:, 5], w[:, 7]
        k = np.arange(M + 1)
        # bs is constant over each period: read it mid-period; vint just before each edge
        bits = np.interp(T0 + (k[:-1] + 0.5) * TS, t, bs) > vdd / 2
        vedge = np.interp(T0 + k * TS - 50e-9, t, vint - vs)     # voltage across CINT
        dv = np.diff(vedge)
        up, dn = dv[bits].mean(), -dv[~bits].mean()       # bs=1: rises (I_CTAT); bs=0: falls (I_PTAT)
        n = bits.sum()
        mu_bits = n / M - (vedge[-1] - vedge[0]) / (M * (up + dn))
        sel = (t > T0) & (t < T0 + M * TS)
        res.update(ok=True, ip=-ip, ic=-ic, vcm=vcm, mu_fe=ip / (ip + ic), mu_bits=mu_bits, mu_count=n / M,
                   mu_step=dn / (up + dn), vint_min=vint[sel].min(), vint_max=vint[sel].max(),
                   s_pp=np.ptp(vs[sel]), d_pp=np.ptp(vd[sel]), step=up + dn)
        h = M // 2                                            # the two halves of the window separately: drift during the run
        for nm, sl in (("mu_h1", slice(0, h)), ("mu_h2", slice(h, M))):
            b2 = bits[sl]; res[nm] = b2.sum() / h - (vedge[sl.stop] - vedge[sl.start]) / (h * (up + dn))
        res["probe"] = [float(l.split()[2]) for l in out.splitlines() if l.startswith("PRB")]
        sup = [l for l in out.splitlines() if l.startswith("SUP")]
        if sup:
            a, b, c, g = (float(x) for x in sup[0].split()[1:]); res.update(sup_pp=a - b, sup_avg=c, gnd_pk=g)
    except Exception as e:      # noqa: BLE001
        res["err"] = repr(e) + out[-400:]
    if keep_wave:
        shutil.copy(d / "wave.dat", ROOT / "results" / f"sdm_wave_{name}.dat")
    shutil.rmtree(d)
    return res


if __name__ == "__main__":
    import time
    t = time.time()
    r = run("try", temp=int(sys.argv[1]) if len(sys.argv) > 1 else 27, M=int(sys.argv[2]) if len(sys.argv) > 2 else 256,
            keep_wave=True)
    print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()}, f"{time.time() - t:.0f} s")
