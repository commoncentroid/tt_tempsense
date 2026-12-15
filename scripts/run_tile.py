"""Tile-level check: the analog block as it sits in the tile (mag/tile_rc: whole tile extracted with the digital macro as
a pin-only outline), against the block-only extraction, same conditions.
python3 -I run_tile.py [M=512] [kind=rcx]
Tile pins are driven inside a wrapper: clk toggles at 10 MHz; "quiet" = outputs static, "stress" = all 16 output pins
toggling every modulator sample (far worse than the real display and serial activity)."""
import json, re, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm as rs
ROOT = Path(__file__).resolve().parent.parent
M = int(next((a[2:] for a in sys.argv if a.startswith("M=")), 512))
KIND = next((a[5:] for a in sys.argv if a.startswith("kind=")), "rcx")
TR = ROOT / "mag" / "tile_rc"
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
rd = lambda mu: (fit["K1"] * mu - fit["K0"]) / 10


def wrapper(mode):
    t = (TR / f"tile.{KIND}.spice").read_text()
    head = re.search(r"^\.subckt tile_rc (.*?)\n(?!\+)", t, re.S | re.M).group(1)
    ports = head.replace("\n+", " ").split()
    con = []
    for q in ports:
        if q == "uio_oe[3]": con.append("vss")        # uio[3] is an input (test enable)
        elif q == "VDPWR" or q.startswith("uio_oe"): con.append("vdd")
        elif q == "VGND": con.append("vss")
        elif q in ("chop", "bs", "comp"): con.append(q)
        elif q == "clk": con.append("a_clk")
        elif q in ("ena", "rst_n"): con.append("vdd")
        elif q.startswith(("uo_out", "uio_out")): con.append("a_out" if mode == "stress" else "vss")
        else: con.append("vss")                       # ui_in, uio_in: static low
    w = (f"{t}\n.subckt tsense_analog vdd vss chop bs comp\nXt {' '.join(con)} tile_rc\n"
         "Vpc pcl 0 pulse(0 1 0 1n 1n 49n 100n)\nBck a_clk vss V = v(vdd, vss) * v(pcl)\n"
         f"Vpo pou 0 pulse(0 1 3n 1n 1n {rs.TS / 2 - 1e-9} {rs.TS})\nBou a_out vss V = v(vdd, vss) * v(pou)\n.ends\n")
    f = TR / f"tsense_analog.tile_{KIND}_{mode}.spice"; f.write_text(w); return str(f)


CASES = [("tt", 1.8, -40), ("tt", 1.8, 25), ("tt", 1.8, 125), ("sf", 1.62, -40), ("ss", 1.62, -40), ("fs", 1.62, 125), ("fs", 1.98, 125), ("ff", 1.98, -40)]
jobs = [(w, c, v, t, ph) for w in ("block", "quiet") for (c, v, t) in CASES for ph in "ab"] + [("stress", "tt", 1.8, t, ph) for t in (-40, 25, 125) for ph in "ab"]


def one(j):
    w, c, v, t, ph = j
    if w == "block":
        rs.PEX = str(ROOT / "mag" / "analog" / f"tsense_analog.{KIND}.spice"); rs.PRE = "x1.m_"
    else:
        rs.PEX = str(TR / f"tsense_analog.tile_{KIND}_{w}.spice"); rs.PRE = "x1.xt.tsense_analog_0.m_"
    return rs.run(f"tile_{w}_{c}_{v}_{t}_{ph}".replace("-", "m").replace(".", "p"), c, v, t, ph, None, M)


if __name__ == "__main__":
    for m in ("quiet", "stress"): wrapper(m)
    res = Pool(10).map(one, jobs)
    R = {j: r for j, r in zip(jobs, res)}
    for j, r in R.items():
        if not r.get("ok"): print("FAILED", j, r.get("err", "")[-300:])
    def val(w, c, v, t):
        a, b = R.get((w, c, v, t, "a")), R.get((w, c, v, t, "b"))
        if not (a and b and a.get("ok") and b.get("ok")): return None
        return (rd(a["mu_bits"]) + rd(b["mu_bits"])) / 2, rd(a["mu_bits"]) - rd(b["mu_bits"]), min(a["vint_min"], b["vint_min"]), max(a["vint_max"], b["vint_max"])
    print("corner  vdd    T    block-only   in tile (quiet)   difference   phase a-b block / tile   vint in tile")
    for c, v, t in CASES:
        b, q = val("block", c, v, t), val("quiet", c, v, t)
        if b and q: print(f"{c:4s} {v:5.2f} {t:5d}   {b[0]:8.3f}   {q[0]:8.3f}        {q[0] - b[0]:+7.3f}      {b[1]:+6.3f} / {q[1]:+6.3f}        {q[2]:.2f}..{q[3]:.2f}")
    for t in (-40, 25, 125):
        b, s = val("block", "tt", 1.8, t), val("stress", "tt", 1.8, t)
        if b and s: print(f"stress, tt 1.80 {t:5d}: in tile {s[0]:8.3f}  difference from block {s[0] - b[0]:+7.3f}  phase a-b {s[1]:+6.3f}")
