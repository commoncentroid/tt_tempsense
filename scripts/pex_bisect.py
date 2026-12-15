"""Which parasitics cause the post-layout shift? Re-simulate the extracted netlist with groups of parasitic capacitors removed.
python3 -I pex_bisect.py [T=25] [M=512] [variant ...]"""
import json, re, sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_sdm
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "mag" / "analog" / "tsense_analog.pex.spice"
fit = json.load(open(ROOT / "results" / "sdm_fit.json"))
arg = lambda k, d: next((a.split("=")[1] for a in sys.argv if a.startswith(k + "=")), d)
T, M = int(arg("T", 25)), int(arg("M", 512))
VARIANTS = {            # name -> nets whose top-level parasitic capacitors are removed ("*" = every capacitor, also inside cells)
    "full": [], "noC": ["*"], "no_iptat": ["iptat_o"], "no_nn": ["m_nn"], "no_ictat": ["ictat_o"],
    "no_s_d": ["m_s", "m_d"], "no_bs": ["bs", "m_bsb"], "no_chop": ["chop", "chopb"], "no_vint": ["m_vint"],
    "no_cur": ["iptat_o", "m_nn", "ictat_o"],
}


MOD = lambda n: n.startswith("m_") or n in ("bs", "comp")
PRED = {            # name -> predicate(net1, net2, in_top_cell) that says which capacitors to remove
    "no_cell": lambda a, b, top: not top,
    "no_top": lambda a, b, top: top,
    "no_fe": lambda a, b, top: top and not MOD(a) and not MOD(b),
    "no_mod": lambda a, b, top: top and (MOD(a) or MOD(b)),
    "no_comp": lambda a, b, top: top and bool({a, b} & {"comp", "m_o1", "m_o2", "m_o3"}),
    "comp_load": lambda a, b, top: top and bool({a, b} & {"comp", "m_o1", "m_o2", "m_o3"}) and bool({a, b} & {"vss", "vdd"}),
    "comp_coup": lambda a, b, top: top and bool({a, b} & {"comp", "m_o1", "m_o2", "m_o3"}) and not ({a, b} & {"vss", "vdd"}),
    "o2_only": lambda a, b, top: top and "m_o2" in (a, b),
    "o3_only": lambda a, b, top: top and "m_o3" in (a, b),
    "comp_only": lambda a, b, top: top and "comp" in (a, b),
    "no_vg": lambda a, b, top: top and bool({a, b} & {"vg", "vg2"}),
    "no_tail": lambda a, b, top: top and bool({a, b} & {"m_ti", "m_tb", "m_tc", "m_xi", "m_xb"}),
    "no_vcm": lambda a, b, top: top and bool({a, b} & {"m_vcm", "m_vbn"}),
    "no_xb": lambda a, b, top: top and "m_xb" in (a, b),
    "no_ti": lambda a, b, top: top and "m_ti" in (a, b),
    "no_tb": lambda a, b, top: top and "m_tb" in (a, b),
    "no_xi": lambda a, b, top: top and "m_xi" in (a, b),
}
for k, nets in VARIANTS.items():
    PRED[k] = (lambda nets: lambda a, b, top: "*" in nets or (top and (a in nets or b in nets)))(nets)


def make(name):
    if name.startswith("pair:"):        # pair:netA:netB removes only the capacitor(s) directly between two nets
        x = set(name.split(":")[1:]); PRED[name] = lambda a, b, top: top and {a, b} == x
    out = []; top = False
    for ln in SRC.read_text().splitlines():
        if ln.startswith(".subckt tsense_analog"):
            top = True
        t = ln.split()
        if t and re.match(r"C\d+$", t[0]) and len(t) == 4 and PRED[name](t[1], t[2], top):
            continue
        out.append(ln)
    f = ROOT / "sim" / "dbg" / f"pex_{name.replace(':', '_')}.spice"; f.parent.mkdir(exist_ok=True); f.write_text("\n".join(out) + "\n")
    return str(f)


def one(a):
    name, ph = a
    run_sdm.PEX = make(name) if name != "sch" else None
    return a, run_sdm.run(f"bis_{name.replace(':', '_')}_{ph}", "tt", 1.8, T, ph, 1, M, "wave" in sys.argv)


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if "=" not in a and a != "wave"] or ["sch"] + list(VARIANTS)
    res = dict(Pool(8).map(one, [(n, ph) for n in names for ph in "ab"]))
    rd = lambda r: (fit["K1"] * r["mu_bits"] - fit["K0"]) / 10 if r.get("ok") else float("nan")
    for n in names:
        a, b = rd(res[(n, "a")]), rd(res[(n, "b")])
        print(f"{n:10s} T={T}  a {a:7.2f}  b {b:7.2f}  mean {(a + b) / 2:7.2f}  a-b {a - b:+.2f}", flush=True)
