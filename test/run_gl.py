"""Gate-level check: tb_gl.v runs the hardened netlist (digital/final/nl) beside the RTL with the real display timing
(about 5.5 s of chip time per case) and compares every output on every clock. python3 -I run_gl.py [sdf]"""
import json, subprocess, sys
from multiprocessing.pool import ThreadPool
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
PV = "/opt/pdk/share/pdk/sky130A/libs.ref/sky130_fd_sc_hd/verilog"
f = {**json.load(open(ROOT / "results" / "sd_fit.json")), **json.load(open(ROOT / "results" / "sdm_fit.json"))}
K1, K0, N = f["K1"], f["K0"], f["NBITS"]
(HERE / "gl").mkdir(exist_ok=True)
src = (ROOT / "src" / "tsense_digital.v").read_text().replace("module tsense_digital ", "module tsense_digital_rtl ", 1)
assert "module tsense_digital_rtl" in src
(HERE / "gl" / "rtl_ref.v").write_text(src)
subprocess.run(["iverilog", "-g2012", "-DFUNCTIONAL", "-DUNIT_DELAY=#1", "-o", "gl/gl.vvp", "tb_gl.v", "gl/rtl_ref.v",
                str(ROOT / "digital/final/nl/tsense_digital.nl.v"), f"{PV}/primitives.v", f"{PV}/sky130_fd_sc_hd.v"], cwd=HERE, check=True)
TM = list(zip(f["T"], f["mu"])); n = len(TM)
cases = [(*TM[i], 0, 1) for i in (0, 1, n // 3, n // 2, n - 1)] + [(*TM[4], 6, 1), (*TM[4], -32, 1), (*TM[0], 0, 0)]


def one(c):
    t, m, trim, ten = c
    return subprocess.run(["vvp", "-n", "gl/gl.vvp", f"+mu={m:.6f}", f"+trim={trim}", f"+tenths={ten}"], cwd=HERE, capture_output=True, text=True).stdout


fails = 0
for (t, m, trim, ten), out in zip(cases, ThreadPool(8).map(one, cases)):
    line = [l for l in out.splitlines() if l.startswith(("SEQ", "TIMEOUT"))][0]
    exp10 = (int(m * 2**N) * K1 >> N) - K0 + 5 * trim
    ok = False; shown = "TIMEOUT"
    if line.startswith("SEQ"):
        w = line.split(); shown, ser, strim, frames, bad, mism, xs, clocks = w[1], int(w[3]), int(w[5]), int(w[7]), int(w[9]), int(w[13]), int(w[15]), int(w[17])
        expq = ((int(m * 2**N) * K1 + ((5 * trim - K0) << N)) >> (N - 8))
        ok = (abs(float(shown) - exp10 / 10) <= (0.11 if ten else 1.0) and abs(ser - expq) <= 300 and strim == trim and frames >= 2 and bad == 0 and mism == 0 and xs == 0)
        line = f"serial {ser / 2560:8.3f}  frames {frames}  clocks compared {clocks}  mismatches {mism}  unknowns {xs}"
    fails += not ok
    print(f"T={t:6.1f} trim={trim:+3d} tenths={ten}  display '{shown}'  expected {exp10 / 10:6.1f}  {line}  {'ok' if ok else 'FAIL'}")
    for l in out.splitlines():
        if l.startswith("MISMATCH"): print("   ", l)
print("PASS" if not fails else f"{fails} FAILED"); sys.exit(bool(fails))
