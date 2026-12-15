"""results/pvt_summary.png: temperature error after one-point trim, corners and Monte Carlo."""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parent.parent / "results"
panels = (("pvt_corners", "27 corners × supply (chopped)", "#1f6feb"),
          ("pvt_mc", "200 Monte Carlo chips, chopped", "#1a7f37"),
          ("pvt_mc_nochop", "Same 200 chips, not chopped", "#b35900"))
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6), sharex=True)
for ax, (f, title, c) in zip(axs, panels):
    d = np.load(R / f"{f}.npz", allow_pickle=True)
    ax.plot(d["T"], d["err_trim"].T, color=c, lw=0.6, alpha=0.45)
    pk = np.abs(d["err_trim"]).max(1)
    ax.set_title(f"{title}\nworst error per chip: median {np.median(pk):.2f} °C, max {pk.max():.2f} °C", fontsize=10)
    ax.axhline(0, color="0.4", lw=0.8)
    ax.set_xlabel("Temperature (°C)"); ax.grid(alpha=0.3)
    lim = 2.5 if f != "pvt_mc_nochop" else 20
    ax.set_ylim(-lim, lim)
axs[0].set_ylabel("Error after one-point trim at 25 °C (°C)")
fig.suptitle("Temperature-sensor front end: reading error from −40 to 125 °C (note the larger scale on the right panel)", fontsize=11)
fig.tight_layout(); fig.savefig(R / "pvt_summary.png", dpi=130)
