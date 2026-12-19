"""Process/supply corners and Monte Carlo mismatch for the temperature-sensor front end.

For every run: DC temperature sweep -40..125 C -> I_PTAT, I_CTAT -> mu -> the hardware's
fixed conversion T = (K1*mu - K0)/10 -> error, before and after a one-point offset trim at
25 C (0.5 C steps, +-16 C range, like ui_in[7:2]).

Usage: python3 -I run_pvt.py corners
       python3 -I run_pvt.py mc <n_runs> [corner=tt_mm] [vdd=1.8]
Writes results/pvt_<mode>.npz
"""
import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import gen_fe  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SIM = ROOT / "sim"
RUNS = SIM / "runs"
OVER = {}          # size overrides for gen_fe parameters
LIB = "/opt/pdk/share/pdk/sky130A/libs.tech/combined/sky130.lib.spice"
FIT = json.load(open(ROOT / "results" / "sd_fit.json"))
K1, K0 = FIT["K1"], FIT["K0"]
TCAL = 25.0


TEMPS = list(range(-40, 126, 15))


IDEAL = False      # True: hard-wired phase netlists (tsense_fe_a/_b) instead of real switches


def deck(corner, vdd, ph="a", seed=None):
    # One power-up transient per temperature (DC sweeps occasionally land on non-physical
    # solutions with these models); values are read after 100 us, settling checked at 80 us.
    # 50 ns step + reltol 1e-4: with looser settings ~0.5 % of power-ups land on a non-physical
    # state (VG at -1 V).
    temps = " ".join(str(t) for t in TEMPS)
    if IDEAL:
        dut = f"X1 vdd 0 ip ic vg vg2 vbt tsense_fe_{ph}"
    else:   # chop logic levels follow the supply ramp
        c, cb = ("0", "vdd") if ph == "a" else ("vdd", "0")
        dut = f"X1 vdd 0 ip ic vg vg2 vbt {c} {cb} tsense_fe"
    return f"""* front end, corner {corner}, VDD {vdd}
.lib "{LIB}" {corner}
{gen_fe.params(**OVER)}
{f".options seed={seed}" if seed is not None else ""}
.include {SIM / 'tsense_fe.lib'}
Vdd vdd 0 pwl(0 0 5u {vdd})
{dut}
Vip ip 0 {vdd / 2}
Vic ic 0 {vdd / 2}
.option method=gear reltol=1e-4
.control
foreach t {temps}
  option temp=$t
  tran 50n 100u uic
  meas tran ip find i(Vip) at=100u
  meas tran ic find i(Vic) at=100u
  meas tran ip8 find i(Vip) at=80u
  meas tran ic8 find i(Vic) at=80u
  meas tran va find v(x1.a) at=100u
  meas tran vb find v(x1.b) at=100u
  meas tran vf find v(x1.f) at=100u
  meas tran ve find v(x1.e3) at=100u
  meas tran vgmin min v(vg) from=0 to=100u
  meas tran vg2min min v(vg2) from=0 to=100u
  echo "ROW $t $&ip $&ic $&va $&vb $&vf $&ve $&ip8 $&ic8 $&vgmin $&vg2min"
end
.endc
.end
"""


def run(name, corner, vdd, seed=None, ph="a"):
    d = RUNS / name
    d.mkdir(parents=True, exist_ok=True)
    init = (SIM / ".spiceinit").read_text()
    (d / ".spiceinit").write_text(init)
    (d / "fe.cir").write_text(deck(corner, vdd, ph, seed))
    out = subprocess.run(["perl", "-e", "alarm 600; exec @ARGV", "ngspice", "-b", "fe.cir"],
                         cwd=d, capture_output=True, text=True).stdout
    shutil.rmtree(d)
    rows = {}
    for line in out.splitlines():
        if line.startswith("ROW"):
            f = line.split()[1:]
            try:
                rows[int(f[0])] = [float(x) for x in f[1:]]
            except ValueError:
                pass
    a = np.array([rows.get(t, [np.nan] * 10) for t in TEMPS])
    T = np.array(TEMPS, float)
    ip, ic, va, vb, vf, ve, ip8, ic8, vgmin, vg2min = a.T
    os1, os2 = vb - va, vf - ve
    # a gate rail below ground needs a negative supply: a solver artifact, never a circuit state
    bad = (vgmin < -0.1) | (vg2min < -0.1) | ~np.isfinite(ip) | (ip <= 0) | (ic <= 0) | (ip > 5e-6) | (ic > 5e-6) | (abs(ip - ip8) > 1e-3 * abs(ip)) | (abs(ic - ic8) > 1e-3 * abs(ic))
    return T, ip, ic, os1, os2, bad


def evaluate(T, ip, ic):
    mu = ip / (ic + ip)
    t_est = (K1 * mu - K0) / 10.0
    err = t_est - T
    e_cal = np.interp(TCAL, T, np.nan_to_num(err))
    trim = np.clip(np.round(-e_cal / 0.5), -32, 31) * 0.5
    return err, err + trim, trim


def main():
    mode = sys.argv[1]
    jobs = []
    tag = mode
    if mode == "corners":
        for c in ["tt", "ff", "ss", "fs", "sf", "ff_ll", "ss_hh", "hh", "ll"]:
            for v in (1.62, 1.8, 1.98):
                jobs.append((f"{c}_{v}", c, v, None))
    else:
        n = int(sys.argv[2])
        corner = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "tt_mm"
        vdd = float(sys.argv[4]) if len(sys.argv) > 4 else 1.8
        jobs = [(f"mc{s}", corner, vdd, s) for s in range(1, n + 1)]
    with ThreadPoolExecutor(10) as ex:
        ra = list(ex.map(lambda j: run(j[0] + "a", *j[1:], ph="a"), jobs))
        rb = list(ex.map(lambda j: run(j[0] + "b", *j[1:], ph="b"), jobs))
    # chopped result = average of the two phases' currents (what the integrator sees)
    res = [(a[0], (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, a[3], a[4], a[5] | b[5]) for a, b in zip(ra, rb)]
    raw = [(a[0], a[1], a[2], a[3], a[4], a[5]) for a in ra]

    names = [j[0] for j in jobs]
    T = res[0][0]
    i25 = np.argmin(abs(T - TCAL))
    for label, rset, t in (("chopped", res, tag), ("not chopped (phase a only)", raw, tag + "_nochop")):
        out = {k: [] for k in ("ip", "ic", "os1", "os2", "bad", "err", "err_trim", "trim")}
        for (tt, ip, ic, os1, os2, bad) in rset:
            e, et, tr = evaluate(tt, ip, ic)
            for k, v in zip(out, (ip, ic, os1, os2, bad, e, et, tr)):
                out[k].append(v)
        out = {k: np.array(v) for k, v in out.items()}
        np.savez(ROOT / "results" / f"pvt_{t}.npz", T=T, names=names, **out)
        print(f"\n=== {label} ===")
        print(f"{'run':>12} {'bad':>4} {'err@25':>7} {'trim':>6} {'untrim pk':>9} {'trim pk':>8}  os1@25(mV)  os2@25(mV)")
        for k, nm in enumerate(names):
            if mode != "corners" and k >= 8:
                break
            print(f"{nm:>12} {int(out['bad'][k].sum()):4d} {out['err'][k][i25]:7.2f} {out['trim'][k]:6.1f} "
                  f"{abs(out['err'][k]).max():9.2f} {abs(out['err_trim'][k]).max():8.2f}  "
                  f"{out['os1'][k][i25]*1e3:9.3f}  {out['os2'][k][i25]*1e3:9.3f}")
        good = ~out["bad"].any(axis=1)
        et, e = out["err_trim"][good], out["err"][good]
        w = abs(et).max(1)
        print(f"{good.sum()}/{len(names)} runs clean. Error at 25 C before trim: mean {e[:, i25].mean():.2f}, "
              f"sigma {e[:, i25].std():.2f} C. After one-point trim, worst |err| per chip over -40..125 C: "
              f"median {np.median(w):.2f}, 90th pct {np.percentile(w, 90):.2f}, max {w.max():.2f} C")


if __name__ == "__main__":
    main()
