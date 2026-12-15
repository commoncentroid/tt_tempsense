"""Supply-noise test on the extracted analog block (flat R+C netlist): python3 -I run_supply.py [M=256] [T=25]
Series resistance in both rails, shared with a model of the digital block that draws charge at every clock edge,
more at every modulator sample and more again when the feedback bit is 1 (bitstream-correlated)."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm
ROOT = Path(__file__).resolve().parent.parent
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 256))
T = int(next((a[2:] for a in sys.argv if a.startswith("T=")), 25))
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
SET = next((a[4:] for a in sys.argv if a.startswith("set=")), "1")
Z = dict(qclk=0, qs=0, qbs=0)
if SET == "1":      # first look: activity concentrated at the sample edge, small digital capacitance
    Q = dict(qclk=8e-12, qs=30e-12, qbs=30e-12)
    B = dict(rsh=20, ra=8, rd=8, cdec=0, cdig=10e-12)
    CASES = {"ideal supply": None, "R only (20 + 8 ohm per rail)": {**B, **Z}, "nominal noise, 20 ohm shared": {**B, **Q},
             "3x noise, 20 ohm shared": {**B, **{k: 3 * v for k, v in Q.items()}},
             "3x noise, 50 ohm shared": {**B, "rsh": 50, **{k: 3 * v for k, v in Q.items()}},
             "3x noise, 50 ohm, 50 pF analog decap": {**B, "rsh": 50, "cdec": 50e-12, **{k: 3 * v for k, v in Q.items()}}}
else:               # which part matters, a more realistic split (clock tree dominates, 25 pF in the macro), and fixes
    B = dict(rsh=20, ra=8, rd=8, cdec=0, cdig=25e-12)
    R = dict(qclk=12e-12, qs=10e-12, qbs=10e-12)     # about 145 uA average
    CASES = {"ideal supply": None,
             "clock-edge charge only (12 pC)": {**B, **Z, "qclk": 12e-12},
             "per-sample charge only (30 pC)": {**B, **Z, "qs": 30e-12},
             "bit-dependent charge only (30 pC)": {**B, **Z, "qbs": 30e-12},
             "realistic split 12/10/10 pC": {**B, **R},
             "realistic + 50 pF decap": {**B, **R, "cdec": 50e-12},
             "realistic + 200 ohm filter + 100 pF": {**B, **R, "ra": 200, "cdec": 100e-12},
             "realistic x3 + 200 ohm filter + 100 pF": {**B, **{k: 3 * v for k, v in R.items()}, "ra": 200, "cdec": 100e-12}}
if SET == "3":      # filter in the 1.8 V rail only: the analog ground cannot be isolated (it is the substrate)
    X3 = {k: 3 * v for k, v in R.items()}
    CASES = {"ideal supply": None,
             "realistic, no filter": {**B, **R},
             "vdd filter 200 ohm + 100 pF": {**B, **R, "ra": 200, "rag": 8, "cdec": 100e-12},
             "vdd filter 400 ohm + 50 pF": {**B, **R, "ra": 400, "rag": 8, "cdec": 50e-12},
             "vdd filter 1k + 20 pF": {**B, **R, "ra": 1000, "rag": 8, "cdec": 20e-12},
             "x3, vdd filter 400 ohm + 50 pF": {**B, **X3, "ra": 400, "rag": 8, "cdec": 50e-12},
             "x3, 50 ohm shared, vdd filter 400 ohm + 50 pF": {**B, **X3, "rsh": 50, "ra": 400, "rag": 8, "cdec": 50e-12},
             }

if SET == "4":      # the filter (400 ohm + decap) is now inside the block: only the outside world is modelled here
    X3 = {k: 3 * v for k, v in R.items()}
    CASES = {"ideal supply": None, "R only": {**B, **Z}, "realistic noise, 20 ohm shared": {**B, **R},
             "x3 noise, 20 ohm shared": {**B, **X3}, "x3 noise, 50 ohm shared": {**B, **X3, "rsh": 50}}


def one(a):
    name, ph = a
    run_sdm.PEX = str(ROOT / "mag" / "analog" / "tsense_analog.rcx.spice"); run_sdm.SUPPLY = CASES[name]
    return a, run_sdm.run(f"sup_{abs(hash(name)) % 10**8}_{ph}", "tt", 1.8, T, ph, 1, M, False)


if __name__ == "__main__":
    res = dict(Pool(8).map(one, [(n, ph) for n in CASES for ph in "ab"]))
    ref = None
    for n in CASES:
        if not all(res[(n, ph)].get("ok") for ph in "ab"):
            print(f"{n:38s} FAILED", res[(n, "a")].get("err", "")[-300:], res[(n, "b")].get("err", "")[-300:]); continue
        rd = [(fit["K1"] * res[(n, ph)]["mu_bits"] - fit["K0"]) / 10 for ph in "ab"]; mean = sum(rd) / 2
        ref = mean if ref is None else ref
        r = res[(n, "a")]
        print(f"{n:38s} a {rd[0]:7.3f}  b {rd[1]:7.3f}  mean {mean:7.3f}  shift {mean - ref:+.3f}  a-b {rd[0] - rd[1]:+.3f}"
              f"  supply ripple {r.get('sup_pp', 0) * 1e3:6.1f} mV pp  avg {r.get('sup_avg', 1.8):.4f} V  gnd peak {r.get('gnd_pk', 0) * 1e3:5.1f} mV  vint {r['vint_min']:.2f}..{r['vint_max']:.2f}", flush=True)
