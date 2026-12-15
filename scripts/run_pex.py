"""Layout (parasitic-extracted) vs schematic, full chain: python3 -I run_pex.py [M=512] [kinds=sch,pex]
kinds: sch = schematic, anything else = mag/analog/tsense_analog.<kind>.spice (pex: C only, hierarchical; fcx: C only, flat;
rcx: R and C, flat)."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm
ROOT = Path(__file__).resolve().parent.parent
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 512))
KINDS = next((a[6:] for a in sys.argv if a.startswith("kinds=")), "sch,pex").split(",")
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))


def one(a):
    kind, T, ph = a
    run_sdm.PEX = str(ROOT / "mag" / "analog" / f"tsense_analog.{kind}.spice") if kind != "sch" else None
    r = run_sdm.run(f"pex_{kind}_{T}_{ph}", "tt", 1.8, T, ph, 1, M, False)
    return a, r


if __name__ == "__main__":
    jobs = [(k, T, ph) for k in KINDS for T in (-40, 25, 125) for ph in "ab"]
    res = dict(Pool(6).map(one, jobs))
    for a, r in res.items():
        if not r.get('ok'): print('FAILED', a, r.get('err', '')[-600:])
    for k in KINDS:
        for T in (-40, 25, 125):
            if not all(res[(k, T, ph)].get('ok') for ph in 'ab'): continue
            mu = [res[(k, T, ph)]["mu_bits"] for ph in "ab"]
            rd = [(fit["K1"] * m - fit["K0"]) / 10 for m in mu]
            r = res[(k, T, "a")]
            print(f"{k} T={T:4d}  reading a {rd[0]:7.2f}  b {rd[1]:7.2f}  mean {sum(rd)/2:7.2f}  err {sum(rd)/2 - T:+.2f}"
                  f"  vint {r['vint_min']:.2f}..{r['vint_max']:.2f}  s_pp {r['s_pp']*1e3:.0f} mV  ok {r['ok']}", flush=True)
