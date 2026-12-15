"""Full-chain (front end + modulator) sweeps. Saves results/sdm_<mode>.npz and prints a summary.
Usage: python3 -I sweep_sdm.py nominal | corners | mc N      [M=1024]
Each case runs both chop phases at each temperature; the chopped reading is the mean of the two
phases' ones densities (equal time in each phase)."""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import run_sdm as rs

ROOT = Path(__file__).resolve().parent.parent
mode = sys.argv[1]
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 1024))
if mode == "nominal":
    temps = list(range(-40, 126, 15))
    cases = [("tt", "tt", 1.8, None)]
elif mode == "corners":
    temps = [-40, 25, 125]
    cases = [(f"{c}_{v}", c, v, None) for c in ("tt", "ff", "ss", "fs", "sf") for v in (1.62, 1.98)]
else:
    temps = [-40, 25, 125]
    cases = [(f"mc{s}", "tt_mm", 1.8, s) for s in range(1, int(sys.argv[2]) + 1)]

jobs = [(n, c, v, t, ph, s) for (n, c, v, s) in cases for t in temps for ph in "ab"]


def one(j):
    n, c, v, t, ph, s = j
    return rs.run(f"{mode}_{n}_{t}_{ph}".replace("-", "m"), c, v, t, ph, s, M)


with ThreadPoolExecutor(10) as ex:
    res = list(ex.map(one, jobs))
keys = ("mu_bits", "mu_fe", "ip", "ic", "vcm", "vint_min", "vint_max", "s_pp", "d_pp")
arr = {k: np.full((len(cases), len(temps), 2), np.nan) for k in keys}
for j, r in zip(jobs, res):
    i, k, p = [c[0] for c in cases].index(j[0]), temps.index(j[3]), "ab".index(j[4])
    if r["ok"]:
        for key in keys:
            arr[key][i, k, p] = r[key]
    else:
        print("FAILED", j, r.get("err", "")[:200])
np.savez(ROOT / "results" / f"sdm_{mode}.npz", T=np.array(temps, float), names=[c[0] for c in cases], **arr)

T = np.array(temps, float)
mu = arr["mu_bits"].mean(2)           # chopped
mufe = arr["mu_fe"].mean(2)
if mode == "nominal":
    k1, k0 = np.polyfit(mu[0], T, 1)
    fit = dict(K1=int(round(k1 * 10)), K0=int(round(-k0 * 10)))
    json.dump(fit, open(ROOT / "results" / "sdm_fit.json", "w"))
    print("fit", fit)
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
err = (fit["K1"] * mu - fit["K0"]) / 10 - T
mod = fit["K1"] / 10 * (arr["mu_bits"] - arr["mu_fe"])       # modulator-only error per phase, degC
np.set_printoptions(linewidth=220, precision=2, suppress=True)
print("T              ", T)
for i, c in enumerate(cases):
    print(f"{c[0]:>9} reading error (C) {err[i]}   modulator-only a {mod[i, :, 0]}  b {mod[i, :, 1]}")
print("vint range %.2f..%.2f V; S ripple max %.0f mV; D ripple max %.0f mV" % (
    np.nanmin(arr["vint_min"]), np.nanmax(arr["vint_max"]), 1e3 * np.nanmax(arr["s_pp"]), 1e3 * np.nanmax(arr["d_pp"])))
