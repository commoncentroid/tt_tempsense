"""Coupling from output switching into the analog block, as a supply disturbance that follows the bitstream.

The pad drivers and their supplies are outside the tile and their current paths are not known, so this does not predict
a ripple; it measures how much reading error a given ripple causes. The worst kind is ripple that follows the feedback
bit (the test outputs put the bitstream on a pad when uio[3] is high): the supply at the tile pins is raised or lowered
by dV for as long as bs = 1. The built-in supply filter (about 400 ohm, 51 pF) does not attenuate this (its corner is
near 8 MHz). Extracted R+C netlist, tt 1.8 V, both chop phases, mean of the two.
Usage: python3 -I run_padbounce.py [M=512] [T=25]"""
import json, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm
ROOT = Path(__file__).resolve().parent.parent
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 512))
T = int(next((a[2:] for a in sys.argv if a.startswith("T=")), 25))
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
DV = (0.0, 0.005, -0.005, 0.02, -0.02, 0.05, -0.05)


def one(a):
    dv, ph = a
    run_sdm.PEX = str(ROOT / "mag" / "analog" / "tsense_analog.rcx.spice"); run_sdm.BSRIPPLE = dv; run_sdm.SPARSE = True
    return a, run_sdm.run(("pad_%+.0f_%d_%s" % (dv * 1e3, T, ph)).replace("+", "p").replace("-", "m"), "tt", 1.8, T, ph, None, M)


if __name__ == "__main__":
    res = dict(Pool(4).map(one, [(dv, ph) for dv in DV for ph in "ab"]))
    ref = None
    print("supply step while bs = 1, %d C, M = %d        reading a / b / mean      shift     per mV" % (T, M))
    for dv in DV:
        if not all(res[(dv, ph)].get("ok") for ph in "ab"):
            print("%+6.0f mV  FAILED" % (dv * 1e3), res[(dv, "a")].get("err", "")[-200:], res[(dv, "b")].get("err", "")[-200:]); continue
        rd = [(fit["K1"] * res[(dv, ph)]["mu_bits"] - fit["K0"]) / 10 for ph in "ab"]; mean = sum(rd) / 2
        ref = mean if ref is None else ref
        print("%+6.0f mV                                   %7.3f / %7.3f / %7.3f   %+.3f C   %s" % (
            dv * 1e3, rd[0], rd[1], mean, mean - ref, "" if not dv else "%+.4f C/mV" % ((mean - ref) / (dv * 1e3))), flush=True)
