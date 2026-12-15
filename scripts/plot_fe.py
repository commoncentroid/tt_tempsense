"""Plot front-end currents, mu and conversion error -> results/frontend_tt.png"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent.parent
d = np.loadtxt(ROOT / "sim" / "fe_temp.dat"); f = json.load(open(ROOT / "results" / "sd_fit.json"))
T = d[:, 0]
fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
ax[0].plot(T, d[:, 1] * 1e6, label="I_PTAT = ΔVBE/R1", color="#d1242f", lw=2)
ax[0].plot(T, d[:, 3] * 1e6, label="I_CTAT = VBE/R2", color="#1f6feb", lw=2)
ax[0].plot(T, (d[:, 1] + d[:, 3]) * 1e6, label="I_REF = sum", color="0.3", ls="--")
ax[0].set(xlabel="temperature (°C)", ylabel="current (µA)", title="Front-end currents (transistor level, tt)")
ax[0].legend(fontsize=8)
ax[1].plot(f["T"], f["mu"], color="#8250df", lw=2)
ax[1].set(xlabel="temperature (°C)", ylabel="μ = I_PTAT / I_REF", title="Sigma-delta ones density")
ax[2].plot(f["T"], f["err"], "o-", color="#1a7f37", ms=3)
ax[2].axhline(0, color="0.6", lw=0.8)
ax[2].set(xlabel="temperature (°C)", ylabel="displayed − actual (°C)",
          title=f"Conversion error, 2^16-cycle count (peak {f['peak_err_C']:.1f} °C)")
for a in ax: a.grid(alpha=0.25)
fig.suptitle("SKY130 bandgap temperature sensor — tt corner, no mismatch, VDD 1.8 V", fontsize=11)
fig.tight_layout(); fig.savefig(ROOT / "results" / "frontend_tt.png", dpi=140)
