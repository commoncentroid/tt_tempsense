"""Saturation margin (|Vds| - |Vdsat|) of every analog transistor that carries a signal or bias current.

Closed loop (front end + modulator, schematic netlists), so the steering-dependent nodes move as they do
in use.  For each device: the minimum over the measurement window of |Vds| - |Vdsat|, plus the time average
of |Vdsat|, |Vgs| - |Vth| and Id.  Chopper and steering switches (triode by design) and the comparator's
output side (rails on every decision) are left out.

Usage: python3 -I scripts/headroom.py            -> results/headroom.json, results/headroom.txt
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import gen_fe
import gen_sd
import run_sdm as R

P, PL, N, NL = ("sky130_fd_pr__pfet_01v8", "sky130_fd_pr__pfet_01v8_lvt",
                "sky130_fd_pr__nfet_01v8", "sky130_fd_pr__nfet_01v8_lvt")
OTA = [("xmt", PL), ("xmp1", PL), ("xmp2", PL), ("xmn1", NL), ("xmn2", NL)]
DEV = ([("x1." + n, PL) for n in "xm1 xm2 xm3 xm4 xmop xmoc xmd1 xmd2 xmys".split()]
       + [("x1.xmdrv1", NL), ("x1.xmdrv2", NL)]
       + [(f"x1.{a}.{n}", m) for a in ("xa1", "xa2") for n, m in OTA]
       + [("x2." + n, PL) for n in "xmcm0 xti xmp1i xmp2i xtb xmp1b xmp2b xtc xmp1c".split()] + [("x1.xmpt", PL), ("x1.xmnt", N), ("x1.xmnd", N)]
       + [("x2." + n, NL) for n in "xmna xmnb xmn1i xmn2i xmn1b xmn2b xmn1c".split()])
M = 96
Q = ("vds", "vdsat", "vgs", "vth", "id")


def vec(path, model, q):
    return f"@m.{path}.m{model}[{q}]"


def one(job):
    corner, vdd, temp, ph = job
    name = f"hr_{corner}_{vdd}_{temp}_{ph}"
    d = R.RUNS / name
    d.mkdir(parents=True, exist_ok=True)
    (d / ".spiceinit").write_text((R.SIM / ".spiceinit").read_text())
    deck = R.deck(corner, vdd, temp, ph, None, M, False)
    vs = [vec(p, m, q) for p, m in DEV for q in Q]
    head, tail = deck.split(".control\n")
    ctl = "save " + " ".join(vs) + f"\ntran 100n {R.T0 + (M + 2) * R.TS} 0 20n uic\nset wr_singlescale\n"
    ctl += "".join(f"wrdata hr{i}.dat " + " ".join(vs[i * 40:(i + 1) * 40]) + "\n" for i in range((len(vs) + 39) // 40))
    (d / "hr.cir").write_text(head + ".control\n" + ctl + ".endc\n.end\n")
    out = subprocess.run(["perl", "-e", "alarm 3600; exec @ARGV", "ngspice", "-b", "hr.cir"], cwd=d,
                         capture_output=True, text=True)
    try:
        cols, t = [], None
        for i in range((len(vs) + 39) // 40):
            w = np.loadtxt(d / f"hr{i}.dat")
            t = w[:, 0]
            cols.append(w[:, 1:])
        w = np.hstack(cols)
        sel = t >= R.T0
        res = {}
        for k, (p, m) in enumerate(DEV):
            vds, vdsat, vgs, vth, idd = (np.abs(w[sel, k * 5 + j]) for j in range(5))
            res[p] = dict(margin=float((vds - vdsat).min()), avg=float((vds - vdsat).mean()), vds=float(vds.min()), vdsat=float(vdsat.mean()),
                          vov=float((vgs - vth).mean()), id=float(idd.mean()))
        import shutil
        shutil.rmtree(d)
        return dict(job=job, ok=True, dev=res)
    except Exception as e:      # noqa: BLE001
        return dict(job=job, ok=False, err=repr(e) + out.stdout[-600:] + out.stderr[-300:])


if __name__ == "__main__":
    jobs = [("tt", 1.8, 27, "a")] + [(c, v, t, "a") for c in ("tt", "ss", "sf", "fs", "ff") for v in (1.62, 1.8, 1.98)
                                     for t in (-40, 125)]
    if len(sys.argv) > 1:
        jobs = jobs[:1]
    with ThreadPoolExecutor(8) as ex:
        rs = list(ex.map(one, jobs))
    root = Path(__file__).resolve().parent.parent
    json.dump(rs, open(root / "results" / "headroom.json", "w"), indent=1)
    bad = [r for r in rs if not r["ok"]]
    for r in bad:
        print("FAILED", r["job"], r["err"])
    ok = [r for r in rs if r["ok"]]
    lines = [f"{'device':16s} {'nominal: Vds':>12s} {'Vdsat':>6s} {'Vov':>6s} {'Id uA':>6s} {'margin':>7s} | {'worst min':>9s} {'avg there':>9s}  at"]
    for p, _ in DEV:
        n = ok[0]["dev"][p]
        wr = min(ok, key=lambda r: r["dev"][p]["margin"])
        lines.append(f"{p:16s} {n['vds']:12.3f} {n['vdsat']:6.3f} {n['vov']:6.3f} {n['id'] * 1e6:6.2f} {n['margin']:7.3f} | "
                     f"{wr['dev'][p]['margin']:9.3f} {wr['dev'][p]['avg']:9.3f}  {wr['job'][0]} {wr['job'][1]} V {wr['job'][2]} C")
    txt = "\n".join(lines)
    (root / "results" / "headroom.txt").write_text(txt + "\n")
    print(txt)
