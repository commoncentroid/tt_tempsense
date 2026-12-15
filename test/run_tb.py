"""Run tb_tsense.v over temperatures from results/sd_fit.json and check the displayed reading."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
f = {**json.load(open(ROOT / "results" / "sd_fit.json")), **json.load(open(ROOT / "results" / "sdm_fit.json"))}  # full-chain K1/K0
K1, K0, N = f["K1"], f["K0"], f["NBITS"]
subprocess.run(["iverilog", "-g2012", "-o", "sim.vvp", "tb_tsense.v", str(ROOT / "src" / "tsense_digital.v")],
               cwd=Path(__file__).parent, check=True)
cases = [(t, m, 0, 1) for t, m in list(zip(f["T"], f["mu"]))]
cases += [(f["T"][4], f["mu"][4], 6, 1), (f["T"][4], f["mu"][4], -32, 1), (f["T"][0], f["mu"][0], 0, 0)]
fails = 0
for t, m, trim, ten in cases:
    out = subprocess.run(["vvp", "-n", "sim.vvp", f"+mu={m:.6f}", f"+trim={trim}", f"+tenths={ten}"],
                         cwd=Path(__file__).parent, capture_output=True, text=True).stdout
    line = [l for l in out.splitlines() if l.startswith(("SEQ", "TIMEOUT"))][0]
    exp10 = (int(m * 2**N) * K1 >> N) - K0 + 5 * trim
    if line.startswith("TIMEOUT"):
        ok, shown = False, "TIMEOUT"
    else:
        w = line.split(); shown, ser, strim, frames, bad = w[1], int(w[3]), int(w[5]), int(w[7]), int(w[9])
        val = float(shown)
        expq = ((int(m * 2**N) * K1 + ((5 * trim - K0) << N)) >> (N - 8))          # 0.1/256 degC
        ok = (abs(val - exp10 / 10) <= (0.11 if ten else 1.0) and abs(ser - expq) <= 300 and (ser >> 8) in (exp10 - 1, exp10, exp10 + 1)
              and strim == trim and frames >= 2 and bad == 0 and int(w[13]) == 0 and int(w[15]) > 1000)
    fails += not ok
    print(f"T={t:6.1f} trim={trim:+3d} tenths={ten}  display '{shown}'  serial {ser/2560:8.3f}  expected {exp10/10:6.1f}  {'ok' if ok else 'FAIL'}  {'' if ok else line}")
print("PASS" if not fails else f"{fails} FAILED"); sys.exit(bool(fails))
