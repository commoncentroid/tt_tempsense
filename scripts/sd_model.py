"""Behavioral first-order charge-balancing sigma-delta on the simulated front-end currents.

mu = Ip / (Ic + Ip); the digital block counts ones over 2^NBITS clocks and computes
T10 (0.1 degC units) = ((count * K1) >> NBITS) - K0.   Writes results/sd_fit.json.
Usage: python3 -I sd_model.py [fe_temp.dat]
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
NBITS = 16
dat = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "sim" / "fe_temp.dat"
d = np.loadtxt(dat)
T, ip, ic = d[:, 0], d[:, 1], d[:, 3]
mu = ip / (ic + ip)

# linear fit T = c1*mu + c0, then integer constants for the hardware
c1, c0 = np.polyfit(mu, T, 1)
K1 = int(round(c1 * 10))              # T10 = K1*mu + 10*c0, mu = count/2^NBITS
K0 = int(round(-c0 * 10))


def sigma_delta(u, n):
    """First-order modulator: integrator += u - bs; bs = integ >= 0."""
    integ, ones = 0.0, 0
    for _ in range(n):
        bs = integ >= 0
        ones += bs
        integ += u - bs
    return ones


rows = []
for t, m in zip(T, mu):
    cnt = sigma_delta(m, 1 << NBITS)
    t10 = ((cnt * K1) >> NBITS) - K0
    rows.append((t, m, cnt, t10 / 10, t10 / 10 - t))
err = np.array([r[4] for r in rows])
for r in rows[::3]:
    print(f"T={r[0]:6.1f}  mu={r[1]:.5f}  count={r[2]:5d}  display={r[3]:6.1f}  err={r[4]:+.2f} C")
print(f"K1={K1} K0={K0}  dmu/dT={1/c1:.4e}/C  peak error {abs(err).max():.2f} C (tt, no mismatch)")
(ROOT / "results").mkdir(exist_ok=True)
json.dump({"NBITS": NBITS, "K1": K1, "K0": K0, "c1": c1, "c0": c0, "peak_err_C": float(abs(err).max()),
           "T": T.tolist(), "mu": mu.tolist(), "err": err.tolist()},
          open(ROOT / "results" / "sd_fit.json", "w"), indent=1)
