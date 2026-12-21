"""Corners, mismatch and start-up on the extracted analog block (with the supply filter).
python3 -I run_layout_checks.py corners|mc N|mcc N|startup [M=512] [kind=rcx] [P=10]     (kind: rcx = R+C, fcx = C only; P = runs at once,
each R+C run needs 3-6 GB)
mcc N: mismatch (N seeds, the same seeds in every corner) at four process/supply corners.
Reading = K1*mu - K0 with the nominal schematic fit (results/sdm_fit.json), mean of both chop phases, no trim."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm as rs
ROOT = Path(__file__).resolve().parent.parent
mode = sys.argv[1]
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 512))
KIND = next((a[5:] for a in sys.argv if a.startswith("kind=")), "rcx")
NPROC = int(next((a[2:] for a in sys.argv if a.startswith("P=")), 10))
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
rd = lambda mu: (fit["K1"] * mu - fit["K0"]) / 10
TS = rs.TS
PN = ["x1.vg", "x1.vg2", "x1.m_vint"]
if mode == "corners":
    jobs = [(f"{c}_{v}", c, v, t, ph, None, 5e-6) for c in ("tt", "ff", "ss", "fs", "sf") for v in (1.62, 1.98) for t in (-40, 25, 125) for ph in "ab"]
elif mode == "mc":
    jobs = [(f"mc{s}", "tt_mm", 1.8, t, ph, s, 5e-6) for s in range(1, int(sys.argv[2]) + 1) for t in (-40, 25, 125) for ph in "ab"]
elif mode == "mcc":
    MCC = [("ss", 1.62), ("sf", 1.62), ("fs", 1.62), ("ff", 1.98)]
    jobs = [(f"{c}{v}_mc{s}", c + "_mm", v, t, ph, s, 5e-6) for c, v in MCC for s in range(1, int(sys.argv[2]) + 1) for t in (-40, 25, 125) for ph in "ab"]
else:
    cs = [("tt", 1.8, 25), ("ss", 1.62, -40), ("sf", 1.62, -40), ("fs", 1.62, 125), ("ff", 1.98, 125), ("ff", 1.98, -40), ("ss", 1.98, -40)]
    jobs = [(f"{c}_{v}_{t}_{r}", c, v, t, "a", None, r) for c, v, t in cs for r in (5e-6, 1e-3)]


def one(j):
    n, c, v, t, ph, s, ramp = j
    rs.PEX = str(ROOT / "mag" / "analog" / f"tsense_analog.{KIND}.spice"); rs.RAMP = ramp
    rs.T0 = (188 + int(round((ramp - 5e-6) / TS))) * TS
    if mode == "startup":       # bias rails 20, 50, 100 us after the supply is up, and at the start of the window
        rs.PROBE = tuple((p, ramp + d) for p in PN for d in (20e-6, 50e-6, 100e-6)) + tuple((p, rs.T0) for p in PN)
    return rs.run(f"lc_{mode}_{n}_{t}_{ph}".replace("-", "m").replace(".", "p"), c, v, t, ph, s, M)


if __name__ == "__main__":
    res = Pool(NPROC).map(one, jobs)
    json.dump([dict(job=j, **{k: (v if not isinstance(v, np.generic) else float(v)) for k, v in r.items()}) for j, r in zip(jobs, res)],
              open(ROOT / "results" / f"layout_{mode}.json", "w"), default=float)
    for j, r in zip(jobs, res):
        if not r.get("ok"): print("FAILED", j, r.get("err", "")[-200:])
    R = {(j[0], j[3], j[4]): r for j, r in zip(jobs, res)}
    if mode == "startup":
        print("case (corner_vdd_T_ramp)      reading   half1-half2   vint         vg, vg2 at +20/+50/+100 us and at window start")
        for j, r in zip(jobs, res):
            if not r.get("ok"): continue
            p = r["probe"]; g = lambda i: " ".join(f"{p[i * 3 + k]:.4f}" for k in range(3)) + f" | {p[9 + i]:.4f}"
            print(f"{j[0]:26s} {rd(r['mu_bits']):8.2f}  {rd(r['mu_h1']) - rd(r['mu_h2']):+8.3f}   {r['vint_min']:.2f}..{r['vint_max']:.2f}   vg {g(0)}   vg2 {g(1)}")
    else:
        names = list(dict.fromkeys(j[0] for j in jobs)); T = (-40, 25, 125); E = []
        for n in names:
            row = []
            for t in T:
                a, b = R[(n, t, "a")], R[(n, t, "b")]
                row.append(((rd(a["mu_bits"]) + rd(b["mu_bits"])) / 2 - t, rd(a["mu_bits"]) - rd(b["mu_bits"])) if a.get("ok") and b.get("ok") else (np.nan, np.nan))
            E.append(row)
            print(f"{n:>13}  error at -40/25/125: " + "  ".join(f"{e:+6.2f}" for e, _ in row) + "    phase a-b: " + "  ".join(f"{d:+6.2f}" for _, d in row))
        E = np.array(E)
        ok = [r for r in res if r.get("ok")]
        print("worst |error| %.2f C, median |error| %.2f C; vint %.2f..%.2f V; S ripple max %.0f mV" % (
            np.nanmax(abs(E[:, :, 0])), np.nanmedian(abs(E[:, :, 0])), min(r["vint_min"] for r in ok), max(r["vint_max"] for r in ok), 1e3 * max(r["s_pp"] for r in ok)))
        if mode == "mcc":
            for c, v in MCC:
                e = np.array([E[i, :, 0] for i, n in enumerate(names) if n.startswith(f"{c}{v}_")])
                print(f"{c} {v} V: mean error", np.round(np.nanmean(e, 0), 2), " sigma", np.round(np.nanstd(e, 0, ddof=1), 2),
                      " worst |error| %.2f" % np.nanmax(abs(e)), " sigma of (error - error at 25 C)", np.round(np.nanstd(e - e[:, 1:2], 0, ddof=1), 2),
                      " worst after 25 C trim %.2f" % np.nanmax(abs(e - e[:, 1:2])))
        if mode == "mc":
            e = E[:, :, 0]; print("mean error", np.round(np.nanmean(e, 0), 2), " sigma", np.round(np.nanstd(e, 0, ddof=1), 2),
                                  " sigma of (error - error at 25 C)", np.round(np.nanstd(e - e[:, 1:2], 0, ddof=1), 2))
