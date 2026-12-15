"""Pictures of the case from out/mesh.json: exploded 3D view and a top-view drawing with the lid openings over the board."""
import json, numpy as np
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
R = Path(__file__).resolve().parent.parent
M = json.load(open(R / "out" / "mesh.json")); P = json.load(open(R / "case_params.json")); C = json.load(open(R / "out" / "check.json"))
def add(ax, name, color, dz=0.0, alpha=1.0):
    v = np.array(M[name]["v"]); f = np.array(M[name]["f"]); t = v[f]; t[:, :, 2] += dz
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)
    sh = 0.55 + 0.45 * np.abs(n @ np.array([0.35, -0.5, 0.8]) / np.linalg.norm([0.35, -0.5, 0.8]))
    col = np.clip(np.outer(sh, matplotlib.colors.to_rgb(color)), 0, 1)
    ax.add_collection3d(Poly3DCollection(t, facecolors=np.c_[col, np.full(len(col), alpha)], edgecolors="none"))
fig = plt.figure(figsize=(15, 8))
for k, (el, az, title, dzb, dzl) in enumerate([(28, -60, "Exploded: base, demo board, strap, lid with OLED", 22, 60), (30, -60, "Closed", 0, 0)]):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    add(ax, "base", "#8aa4c8")
    if dzb: add(ax, "board", "#3c8c4a", dzb)
    add(ax, "lcd", "#1b1b1b", dzl); add(ax, "strap", "#e0a030", dzl - (14 if dzl else 0)); add(ax, "lid", "#c9cfd8", dzl)
    ax.set_xlim(-10, 95); ax.set_ylim(-10, 95); ax.set_zlim(0, 105 if dzl else 60); ax.set_box_aspect((105, 105, 105 if dzl else 60))
    ax.view_init(el, az); ax.set_axis_off(); ax.set_title(title)
fig.suptitle(f"Case for the Tiny Tapeout demo board + 2.42 inch OLED: {C['outer_mm'][0]} x {C['outer_mm'][1]} x {C['outer_mm'][2]} mm"); fig.tight_layout()
fig.savefig(R / "out" / "case_3d.png", dpi=110)

fig, ax = plt.subplots(figsize=(9.5, 9.5)); o = 2.9
ax.add_patch(FancyBboxPatch((-o + 6, -o + 6), 85 + 2 * o - 12, 85 + 2 * o - 12, boxstyle="round,pad=6", fc="#eef1f5", ec="k", lw=1.5))
ax.add_patch(FancyBboxPatch((3.2, 3.2), 85 - 6.4, 85 - 6.4, boxstyle="round,pad=3.2", fc="#d9ecd9", ec="#3c8c4a", lw=1))
def r(b, c, lab, **kw):
    ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fc=c, ec="k", lw=0.6, **kw)); ax.text((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, lab, ha="center", va="center", fontsize=7)
r(P["carrier"], "#b8d8b8", "breakout board\n(chip)"); r(P["dip"], "#f0c9a0", "DIP"); r(P["seg7"], "#f4a0a0", "7-seg")
for b in P["buttons"]: r(b, "#dddddd", "")
for n, b in P["headers"].items(): r(b, "#fff3b0", n)
for i, b in enumerate(P["pmods"]): r([b[0] - 1.27, -7, b[2] + 1.27, 5.9], "#c7b8e8", "PMOD")
r([P["usb"][0], P["usb"][1], P["usb"][2], 85.3], "#aaaaaa", "USB-C")
for x, y in P["holes"]: ax.add_patch(Circle((x, y), 3.25, fc="none", ec="red", lw=1.5)); ax.text(x, y, "M3", ha="center", va="center", fontsize=6, color="red")
for x, y in P["rests"]: ax.add_patch(Circle((x, y), 2.5, fc="none", ec="gray", ls="--"))
cx, cy = 42.5, 52.0
r(P["j12"], "#ffd27f", "J12")
ax.add_patch(Rectangle((cx - 30.75, cy - 19.75), 61.5, 39.5, fc="none", ec="#2c5fb0", lw=1.5, ls="--")); ax.add_patch(Rectangle((cx - 28.5, cy - 14.75), 57, 29.5, fc="#2c5fb0", alpha=0.25, ec="#2c5fb0", lw=1.5))
ax.text(cx, cy + 17, "OLED module outline (dashed) and lid window (shaded)", ha="center", fontsize=8, color="#2c5fb0")
ax.add_patch(Rectangle((cx - 39.25, cy + 6), 78.5, 8, fc="#e0a030", alpha=0.35, ec="#a06000"))
for sx in (-1, 1): ax.add_patch(Circle((cx + sx * 35.25, cy + 10), 3.5, fc="none", ec="#a06000"))
ax.text(cx, cy + 10, "retaining strap (behind the module)", ha="center", va="center", fontsize=7, color="#704000")
for i in range(7): ax.add_patch(Rectangle((11 + 8 * i, 9), 2, 20, fc="white", ec="k", lw=0.6))
ax.text(36, 31, "lid vents", ha="center", fontsize=7)
ax.set_xlim(-12, 97); ax.set_ylim(-12, 97); ax.set_aspect("equal"); ax.set_xlabel("mm"); ax.set_ylabel("mm"); ax.grid(alpha=0.2)
ax.set_title("Top view: board features (from the KiCad file) and lid openings\nred = clamp screws through the board's two mounting holes, grey dashed = support posts")
fig.tight_layout(); fig.savefig(R / "out" / "case_top.png", dpi=110)
