"""Live chopping: toggle chop every 4096 clocks (409.6 us at 10 MHz) and compare the time-averaged
output currents over one full chop period with the average of the two static phases.
Usage: python3 -I chop_dynamic.py [seed ...]   (seed 0 = no mismatch)"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import gen_fe
import run_pvt as r

TP = 409.6e-6          # one chop phase
T0 = 100e-6            # power-up settling before chopping starts
TEMPS = (-40, 27, 125)
EDGE = "1n"


def dynamic(seed):
    d = r.RUNS / f"dyn{seed}"
    d.mkdir(parents=True, exist_ok=True)
    (d / ".spiceinit").write_text((r.SIM / ".spiceinit").read_text())
    corner = "tt_mm" if seed else "tt"
    t1, t2 = T0 + 2 * TP, T0 + 4 * TP      # third and fourth phase = one full period, after one warm-up period
    (d / "dyn.cir").write_text(f"""* live chopping
.lib "{r.LIB}" {corner}
{gen_fe.params()}
{f".options seed={seed}" if seed else ""}
.include {r.SIM / 'tsense_fe.lib'}
Vdd vdd 0 pwl(0 0 5u 1.8)
Vchop chop 0 pulse(0 1.8 {T0} {EDGE} {EDGE} {TP} {2 * TP})
Bcb chopb 0 V = v(vdd) - v(chop)
X1 vdd 0 ip ic vg vg2 vbt chop chopb tsense_fe
Vip ip 0 0.9
Vic ic 0 0.9
.option method=gear reltol=1e-4
.control
foreach t {' '.join(map(str, TEMPS))}
  option temp=$t
  tran 50n {t2} uic
  meas tran ipavg avg i(Vip) from={t1} to={t2}
  meas tran icavg avg i(Vic) from={t1} to={t2}
  meas tran ippk max i(Vip) from={t1} to={t2}
  meas tran ipmn min i(Vip) from={t1} to={t2}
  meas tran tset when i(Vip)=ipavg cross=last from={t1} to={t1 + TP}
  echo "ROW $t $&ipavg $&icavg $&ippk $&ipmn"
end
.endc
.end
""")
    out = subprocess.run(["perl", "-e", "alarm 3000; exec @ARGV", "ngspice", "-b", "dyn.cir"], cwd=d,
                         capture_output=True, text=True).stdout
    rows = {int(l.split()[1]): [float(x) for x in l.split()[2:]] for l in out.splitlines() if l.startswith("ROW")}
    return rows


def static(seed):
    r.TEMPS = list(TEMPS)
    corner = "tt_mm" if seed else "tt"
    a = r.run(f"dsa{seed}", corner, 1.8, seed or None, "a")
    b = r.run(f"dsb{seed}", corner, 1.8, seed or None, "b")
    return (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, (a[1] - b[1]) / 2


def one(seed):
    return seed, dynamic(seed), static(seed)


if __name__ == "__main__":
    seeds = [int(x) for x in sys.argv[1:]] or [0, 1, 2, 3, 5, 8]
    K1 = r.K1 / 10
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(one, seeds))
    print("seed    T   static: ip, ic (uA)   phase a-b ip   live avg: ip, ic (uA)   ip glitch pk   live - static (C)")
    worst = 0
    for seed, dyn, (ips, ics, dip) in res:
        for k, t in enumerate(TEMPS):
            if t not in dyn:
                print(f"{seed:4d} {t:4d}   live run failed"); continue
            ipd, icd, pk, mn = dyn[t]
            dT = K1 * (ipd / (ipd + icd) - ips[k] / (ips[k] + ics[k]))
            worst = max(worst, abs(dT))
            print(f"{seed:4d} {t:4d}   {ips[k]*1e6:7.4f} {ics[k]*1e6:7.4f}   {dip[k]/ips[k]*100:+6.2f} %     "
                  f"{ipd*1e6:7.4f} {icd*1e6:7.4f}   {mn*1e6:6.2f}..{pk*1e6:5.2f} uA   {dT:+7.3f}")
    print(f"worst live-vs-static difference: {worst:.3f} C")
