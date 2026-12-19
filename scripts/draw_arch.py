"""Architecture figures -> results/arch_system.png (block diagram) and results/arch_frontend.png (schematic)."""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle

ROOT = Path(__file__).resolve().parent.parent
LW = 1.5
NET, CH, PT, CT = "#6e40c9", "#b35900", "#d1242f", "#1f6feb"
ax = None


def wire(*p, c="k", lw=LW, ls="-"):
    p = np.array(p, float)
    ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, ls=ls, solid_capstyle="round")


def dot(x, y):
    ax.plot(x, y, "o", color="k", ms=4.5, zorder=4)


def text(x, y, s, **kw):
    kw.setdefault("fontsize", 8.5)
    ax.text(x, y, s, **kw)


def label(x, y, s, side=1, c=NET):
    text(x + side * 0.12, y, s, ha="left" if side > 0 else "right", va="center", color=c,
         fontsize=9, fontweight="bold")


def mos(xc, yc, kind, gs, h=0.9, src="bottom", color="k"):
    cx = xc + gs * 0.42
    gx = cx + gs * 0.14
    wire((cx, yc - 0.5 * h), (cx, yc + 0.5 * h), c=color, lw=2.2)
    wire((gx, yc - 0.42 * h), (gx, yc + 0.42 * h), c=color, lw=2.2)
    wire((gx, yc), (xc + gs * 1.0, yc))
    sd = -1 if src == "bottom" else 1
    ys, yd = yc + sd * 0.38 * h, yc - sd * 0.38 * h
    wire((cx, ys), (xc, ys), (xc, yc + sd * h))
    wire((cx, yd), (xc, yd), (xc, yc - sd * h))
    a, b = (xc, cx) if kind == "n" else (cx, xc)
    ax.annotate("", xy=(a + (b - a) * 0.8, ys), xytext=(a + (b - a) * 0.15, ys),
                arrowprops=dict(arrowstyle="-|>", color="k", lw=1.0, mutation_scale=9))
    return {"s": (xc, yc + sd * h), "d": (xc, yc - sd * h), "g": (xc + gs * 1.0, yc)}


def pmos_top(xc, yt, gate_label, color="k", gs=-1):
    """Low-Vt PMOS with a source-degeneration resistor up to the VDD rail at yt."""
    m = mos(xc, yt - 1.9, "p", gs, src="top", color=color)
    res(xc, yt - 1.0, yt, n=3, w=0.13); dot(xc, yt)
    if gate_label:
        label(*m["g"], gate_label, side=gs)
    return m


def res(x, y1, y2, n=5, w=0.16, c="k"):
    lo, hi = min(y1, y2), max(y1, y2)
    z = np.linspace(lo + 0.2, hi - 0.2, 2 * n + 1)
    xs = [x] + [x + (w if i % 2 else -w) if 0 < i < 2 * n else x for i in range(2 * n + 1)] + [x]
    ax.plot(xs, [lo] + list(z) + [hi], color=c, lw=LW)


def pnp(x, ye, yg, mult=None):
    """Substrate PNP: emitter terminal at (x, ye), base and collector to ground rail yg."""
    yc = ye - 1.0
    ax.add_patch(Circle((x, yc), 0.5, fill=False, lw=1.2))
    bx = x - 0.15
    wire((bx, yc - 0.3), (bx, yc + 0.3), lw=2.4)
    wire((x, ye), (x, yc + 0.5), (bx, yc + 0.15))
    ax.annotate("", xy=(bx + 0.02, yc + 0.17), xytext=(x - 0.02, yc + 0.42),
                arrowprops=dict(arrowstyle="-|>", color="k", lw=1.0, mutation_scale=9))
    wire((bx, yc - 0.15), (x, yc - 0.5), (x, yg))
    wire((bx, yc), (x - 0.85, yc), (x - 0.85, yg))
    dot(x, yg); dot(x - 0.85, yg)
    if mult:
        text(x + 0.6, yc, mult, va="center", fontsize=9, fontweight="bold")


def cap_gnd(x, y, name):
    """Capacitor from (x, y) down to a local ground symbol."""
    wire((x, y), (x, y - 0.7)); dot(x, y)
    wire((x - 0.3, y - 0.7), (x + 0.3, y - 0.7), lw=2.2); wire((x - 0.3, y - 0.9), (x + 0.3, y - 0.9), lw=2.2)
    wire((x, y - 0.9), (x, y - 1.4))
    for i, w in enumerate((0.3, 0.2, 0.1)):
        wire((x - w, y - 1.4 - 0.1 * i), (x + w, y - 1.4 - 0.1 * i), lw=1.2)
    text(x + 0.4, y - 0.8, name, va="center", fontsize=8)


def ota(cx, cy, inp, inn, out, name):
    s = 0.8
    ax.add_patch(Polygon([(cx - s, cy + s), (cx - s, cy - s), (cx + s, cy)], closed=True, fill=False, lw=1.6))
    wire((cx - s - 0.5, cy + 0.4), (cx - s, cy + 0.4)); wire((cx - s - 0.5, cy - 0.4), (cx - s, cy - 0.4))
    text(cx - s + 0.1, cy + 0.4, "+", va="center", fontsize=10)
    text(cx - s + 0.1, cy - 0.4, "−", va="center", fontsize=10)
    label(cx - s - 0.5, cy + 0.4, inp, side=-1)
    label(cx - s - 0.5, cy - 0.4, inn, side=-1)
    wire((cx + s, cy), (cx + s + 0.4, cy)); label(cx + s + 0.4, cy, out)
    text(cx - 0.3, cy - s - 0.25, name, ha="center", va="top", fontsize=8.5)
    # chopper marks
    ax.add_patch(FancyBboxPatch((cx - s - 0.45, cy - 0.65), 0.3, 1.3, boxstyle="round,pad=0.02",
                                fill=False, ec=CH, lw=1.3, ls="--"))


def frontend():
    global ax
    fig, ax = plt.subplots(figsize=(21, 9))
    YT, YG = 12.0, 1.0
    wire((0.0, YT), (32.5, YT)); text(0.0, YT + 0.2, "VDPWR 1.8 V", fontsize=9, fontweight="bold")
    wire((0.0, YG), (32.5, YG)); text(0.0, YG - 0.35, "VGND", fontsize=9, fontweight="bold")

    # ---- PTAT core
    md1 = pmos_top(1.6, YT, None)
    wire(md1["g"], (md1["g"][0], 8.8), (1.6, 8.8)); dot(1.6, 8.8); label(1.6, 8.8, "VG")
    n1 = mos(1.6, 6.8, "n", -1)
    wire(md1["d"], n1["d"]); res(1.6, 5.9, 4.3, n=3, w=0.13); wire((1.6, 4.3), (1.6, YG)); dot(1.6, YG)
    label(*n1["g"], "vn1", side=-1); text(1.9, 5.1, "Rd1\n3 kΩ", fontsize=8, va="center")
    text(2.0, 10.1, "Md1", fontsize=8); text(2.0, 6.5, "Mdrv1", fontsize=8)
    m1 = pmos_top(4.6, YT, "VG", color=CH)
    m2 = pmos_top(6.6, YT, "VG", color=CH)
    text(4.7, 10.15, "M1", fontsize=8, color=CH); text(6.7, 10.15, "M2", fontsize=8, color=CH)
    ax.add_patch(FancyBboxPatch((3.05, 8.95), 3.9, 2.0, boxstyle="round,pad=0.05", fill=False, ec=CH, lw=1.2, ls="--"))
    text(5.0, 12.25, "DEM: M1/M2 swap drains each chop phase", ha="center", va="bottom", fontsize=8, color=CH)
    wire(m1["d"], (4.6, 7.6), (4.3, 7.6), (4.3, 6.3)); dot(4.3, 7.6); label(4.3, 7.6, "A", side=-1)
    pnp(4.3, 6.3, YG)
    text(4.85, 5.3, "Q1", fontsize=8.5)
    wire(m2["d"], (6.6, 7.9)); dot(6.6, 7.9); label(6.6, 7.9, "B")
    res(6.6, 7.9, 6.0); text(6.85, 6.95, "R1\n4 units", fontsize=8, va="center")
    dot(6.6, 6.0); pnp(6.6, 6.0, YG, mult="×8")
    text(7.2, 4.6, "Q2", fontsize=8.5)
    ota(10.0, 7.3, "A", "B", "vn1", "OTA1"); cap_gnd(11.0, 7.3, "Cc1 3.2 pF")
    text(8.6, 3.8, "Loop: OTA1 sets I so that\nV_A = V_B  →  I·R1 = ΔVBE\n= (kT/q)·ln 8\nI_PTAT ≈ 0.8 µA at 27 °C",
         fontsize=8.5, va="top", color=PT)

    # ---- VBE-to-current
    m3 = pmos_top(13.3, YT, "VG")
    text(13.4, 10.15, "M3", fontsize=8)
    wire(m3["d"], (13.3, 6.3)); dot(13.3, 7.6); label(13.3, 7.6, "E3")
    pnp(13.3, 6.3, YG); text(13.85, 5.3, "Q3", fontsize=8.5)
    md2 = pmos_top(16.2, YT, None)
    wire(md2["g"], (md2["g"][0], 8.8), (16.2, 8.8)); dot(16.2, 8.8); label(16.2, 8.8, "VG2")
    n2 = mos(16.2, 6.8, "n", -1)
    wire(md2["d"], n2["d"]); res(16.2, 5.9, 4.3, n=3, w=0.13); wire((16.2, 4.3), (16.2, YG)); dot(16.2, YG)
    label(*n2["g"], "vn2", side=-1); text(16.5, 5.1, "Rd2\n150 kΩ", fontsize=8, va="center")
    text(16.6, 10.1, "Md2", fontsize=8); text(16.6, 6.5, "Mdrv2", fontsize=8)
    m4 = pmos_top(19.0, YT, "VG2")
    text(19.1, 10.15, "M4", fontsize=8)
    wire(m4["d"], (19.0, 7.9)); dot(19.0, 7.9); label(19.0, 7.9, "F")
    res(19.0, 7.9, YG + 0.4); wire((19.0, YG + 0.4), (19.0, YG)); dot(19.0, YG)
    text(19.25, 4.6, "R2\n48 units", fontsize=8, va="center")
    ota(22.2, 7.3, "E3", "F", "vn2", "OTA2"); cap_gnd(23.2, 7.3, "Cc2 5 pF")
    text(20.8, 3.8, "Loop: OTA2 forces V_F = VBE(Q3)\nI_CTAT = VBE / R2 ≈ 0.8 µA at 27 °C",
         fontsize=8.5, va="top", color=CT)

    # ---- output mirrors
    mop = pmos_top(25.2, YT, "VG", gs=-1)
    moc = pmos_top(27.5, YT, "VG2", gs=-1)
    text(25.3, 10.15, "Mop", fontsize=8); text(27.6, 10.15, "Moc", fontsize=8)
    for m, s, c in ((mop, "I_PTAT", PT), (moc, "I_CTAT", CT)):
        x = m["d"][0]
        ax.annotate("", xy=(x, 7.6), xytext=(x, m["d"][1]),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=2, mutation_scale=14))
        text(x, 7.4, s, ha="center", va="top", color=c, fontsize=9, fontweight="bold")
    text(26.35, 6.6, "to sigma-delta\nintegrator", ha="center", va="top", fontsize=8)

    # ---- start-up
    mys = pmos_top(30.0, YT, "VG")
    text(30.1, 10.15, "Mys", fontsize=8)
    wire(mys["d"], (30.0, 8.4)); dot(30.0, 8.4); label(30.0, 8.4, "Z", side=-1)
    mnd = mos(30.0, 7.2, "n", 1)
    wire((30.0, 8.4), mnd["d"]); wire(mnd["g"], (31.0, 8.1), (30.0, 8.1)); dot(30.0, 8.1)
    wire(mnd["s"], (30.0, YG)); dot(30.0, YG)
    mx2 = mos(32.0, 7.0, "n", -1, h=0.7)
    mx = mos(32.0, 9.7, "p", -1, src="top", h=0.7)
    wire(mx["s"], (32.0, YT)); dot(32.0, YT); label(*mx["g"], "VGND", side=-1)
    wire(mx["d"], mx2["d"]); dot(32.0, 8.5); label(32.0, 8.5, "X")
    wire(mx2["s"], (32.0, YG)); dot(32.0, YG)
    msu = mos(32.0, 4.0, "n", -1, h=0.7)
    wire(msu["s"], (32.0, YG)); label(*msu["g"], "X", side=-1); label(*msu["d"], "VG")
    text(30.1, 6.0, "Mnd", fontsize=8); text(32.2, 6.4, "Mx2 ×8", fontsize=8); text(32.2, 10.3, "Mx\n(weak)", fontsize=8)
    text(32.2, 3.4, "Msu", fontsize=8)
    text(24.6, 3.0, "Start-up: a copy of I_PTAT (×8)\npulls X low. With the core off,\nX goes high and Msu pulls VG down.",
         fontsize=8, va="top")
    text(11.0, 12.25, "Every VG / VG2 device and both OTA tails: low-Vt PMOS 4/4 µm with a 290 kΩ poly source resistor "
         "(≈0.24 V drop) — matching is set by the resistors, and loop gain is lowered for stability.", fontsize=8, va="bottom")

    text(0, 13.1, "Front end (sim/tsense_fe.lib) — all transistors are 1.8 V devices; PNPs are sky130 substrate PNP (W3p40L3p40)",
         fontsize=12.5)
    text(0, 0.1, "Orange dashed = swapped every 4096 clocks by 'chop' / 'chopb' from the digital block, through low-Vt NMOS switches "
         "(1/0.5 µm): 8 per OTA (4 at the inputs, 4 at the load/output) and 4 that exchange the M1/M2 drains. "
         "The integrator averages both phases, cancelling offset and mirror mismatch.",
         fontsize=8.5, color=CH)
    ax.set_xlim(-0.3, 33.6); ax.set_ylim(-0.3, 13.6); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(); fig.savefig(ROOT / "results" / "arch_frontend.png", dpi=140); plt.close(fig)


def box(x, y, w, h, title, body, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", fc=fc, ec="0.3", lw=1.2))
    text(x + w / 2, y + h - 0.2, title, ha="center", va="top", fontsize=10.5, fontweight="bold")
    text(x + w / 2, y + h - 0.65, body, ha="center", va="top", fontsize=8.3, linespacing=1.35)


def arrow(p, q, s="", c="k", off=(0, 0.15), ha="center"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=c, lw=1.6, mutation_scale=13))
    if s:
        text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], s, ha=ha, va="bottom", fontsize=8.5, color=c)


def system():
    global ax
    fig, ax = plt.subplots(figsize=(17, 7.6))
    G, O, B = "#dcf5e3", "#fff1d6", "#dde9ff"
    box(0.2, 3.2, 4.2, 3.6, "1. Front end", "PTAT core: Q1 vs 8×Q2, OTA1\n→ I_PTAT = ΔVBE/R1\n\nVBE-to-current: Q3, OTA2\n→ I_CTAT = VBE/R2\n\nchopped OTAs + DEM mirrors\nresistor-degenerated mirrors\ncurrent-sensing start-up", G)
    box(5.6, 3.2, 4.6, 3.6, "2. Sigma-delta modulator", "summing node S held at VCM (a VBE)\nby integrator OTA + 8 pF Cint\n\nbs = 0: I_PTAT into S\nbs = 1: I_CTAT out of S\nunused current → buffered dummy node\n\ncontinuous comparator → comp\nsampled at 1.25 MHz", G)
    box(11.4, 1.0, 5.2, 6.0, "3. Digital back end (RTL)", "bs = comp, every 8th clock\n(closes the loop)\n\nDecimator: 2^16 samples (52 ms),\nacc += K1 when bs = 1\n→ T10 = acc >> 16  (0.1 °C)\n  μ = I_PTAT/(I_PTAT+I_CTAT)\n\nDouble dabble → BCD\n\n7-segment sequencer:\n'-' '4' '0.' '2' (gap)\n\nchop = cycle[12]", B)
    arrow((4.4, 5.6), (5.6, 5.6), "I_PTAT", c=PT)
    arrow((4.4, 4.6), (5.6, 4.6), "I_CTAT", c=CT)
    arrow((10.2, 5.6), (11.4, 5.6), "comp")
    arrow((11.4, 4.3), (10.2, 4.3), "bs")
    wire((14.0, 1.0), (14.0, 0.4), (2.3, 0.4)); arrow((2.3, 0.4), (2.3, 3.2)); text(8, 0.5, "chop (front-end chopper/DEM phase)", fontsize=8.5, ha="center")
    arrow((16.6, 5.6), (17.9, 5.6)); text(18.0, 5.6, "uo_out[7:0]\n7-segment a–g, dp", va="center", fontsize=9)
    arrow((16.6, 3.9), (17.9, 3.9)); text(18.0, 3.9, "uio_out[7:0]\nsigned °C byte", va="center", fontsize=9)
    arrow((19.5, 2.2), (16.6, 2.2)); text(18.0, 1.7, "ui_in: tenths, hold,\n6-bit trim (0.5 °C)", va="top", fontsize=9)
    arrow((19.5, 7.6), (14.0, 7.0)); text(19.6, 7.6, "clk 10 MHz, rst_n", va="center", fontsize=9)
    for i, (c, s) in enumerate(((G, "transistor level, simulated"), (B, "RTL, testbench passes"))):
        ax.add_patch(FancyBboxPatch((0.3 + i * 4.6, 7.55), 0.35, 0.3, boxstyle="round,pad=0.02", fc=c, ec="0.3"))
        text(0.8 + i * 4.6, 7.7, s, va="center", fontsize=8.5)
    text(0.2, 8.3, "tt_um_commoncentroid_tempsense — system architecture (one 2×2 analog tile, VDPWR 1.8 V)", fontsize=13)
    ax.set_xlim(0, 21.5); ax.set_ylim(0, 8.8); ax.axis("off")
    fig.tight_layout(); fig.savefig(ROOT / "results" / "arch_system.png", dpi=140); plt.close(fig)


def sw(x, y, name, ctl, c="k"):
    """Horizontal switch from (x, y) to (x + 1.2, y) with its control label."""
    wire((x, y), (x + 0.35, y), c=c); wire((x + 0.35, y), (x + 0.85, y + 0.3), c=c); wire((x + 0.85, y), (x + 1.2, y), c=c)
    ax.plot([x + 0.35, x + 0.85], [y, y], "o", color=c, ms=3.5)
    text(x + 0.6, y + 0.42, ctl, ha="center", fontsize=8.5, color=CH if "chop" in ctl else "k", fontweight="bold")


def modulator():
    global ax
    fig, ax = plt.subplots(figsize=(17, 8))
    # sources
    text(0.3, 7.5, "I_PTAT\n(Mop, front end)", color=PT, fontsize=9, fontweight="bold", va="center")
    ax.annotate("", xy=(3.4, 7.0), xytext=(2.4, 7.0), arrowprops=dict(arrowstyle="-|>", color=PT, lw=2))
    wire((3.4, 7.0), (4.0, 7.0), c=PT); dot(4.0, 7.0); label(4.0, 7.25, "P", side=0.2)
    wire((4.0, 7.0), (4.0, 7.6), (4.6, 7.6)); sw(4.6, 7.6, "", "bs = 0"); wire((5.8, 7.6), (7.0, 7.6), (7.0, 6.0))
    wire((4.0, 7.0), (4.0, 8.9), (4.6, 8.9)); sw(4.6, 8.9, "", "bs = 1"); wire((5.8, 8.9), (11.5, 8.9))
    text(0.3, 3.9, "I_CTAT\n(Moc, front end)", color=CT, fontsize=9, fontweight="bold", va="center")
    ax.annotate("", xy=(3.0, 3.4), xytext=(2.4, 3.4), arrowprops=dict(arrowstyle="-|>", color=CT, lw=2))
    ax.add_patch(FancyBboxPatch((3.0, 2.3), 2.3, 2.2, boxstyle="round,pad=0.05", fill=False, ec=CH, lw=1.3, ls="--"))
    text(4.15, 3.4, "1:1 NMOS mirror\n290 kΩ degeneration\ndevices swapped\nby chop", ha="center", va="center", fontsize=8.5)
    wire((5.35, 3.4), (5.9, 3.4), c=CT); dot(5.9, 3.4); label(5.9, 3.15, "N", side=0.2)
    text(6.1, 3.4, "sinks I_CTAT", fontsize=8, color=CT, va="center")
    wire((5.9, 3.4), (5.9, 4.6), (6.3, 4.6)); sw(6.3, 4.6, "", "bs = 1"); wire((7.5, 4.6), (7.5, 6.0), (7.0, 6.0))
    wire((5.9, 3.4), (5.9, 1.6), (6.3, 1.6)); sw(6.3, 1.6, "", "bs = 0"); wire((7.5, 1.6), (8.3, 1.6)); label(8.3, 1.6, "D (dummy node)")
    # summing node and integrator
    dot(7.0, 6.0); dot(7.5, 6.0); wire((7.0, 6.0), (9.2, 6.0)); label(8.0, 6.3, "S", side=0.2)
    s_ = 0.9; cx, cy = 10.2, 5.6
    ax.add_patch(Polygon([(cx - s_, cy + s_), (cx - s_, cy - s_), (cx + s_, cy)], closed=True, fill=False, lw=1.6))
    wire((9.2, 6.0), (cx - s_, 6.0)); text(cx - s_ + 0.1, 6.0, "−", va="center", fontsize=11)
    wire((8.7, 5.2), (cx - s_, 5.2)); text(cx - s_ + 0.1, 5.2, "+", va="center", fontsize=11); label(8.7, 5.2, "VCM", side=-1)
    text(cx - 0.25, cy, "OTA\n13 µA", ha="center", va="center", fontsize=8)
    dot(8.6, 6.0); wire((8.6, 6.0), (8.6, 7.4), (9.9, 7.4)); wire((9.9, 7.15), (9.9, 7.65), lw=2.2); wire((10.1, 7.15), (10.1, 7.65), lw=2.2)
    wire((10.1, 7.4), (11.6, 7.4), (11.6, cy)); text(10.0, 7.8, "Cint 8 pF", ha="center", fontsize=8.5)
    wire((cx + s_, cy), (12.6, cy)); dot(11.6, cy); label(11.9, cy + 0.28, "vint", side=0.2)
    # comparator
    cx2 = 13.6
    ax.add_patch(Polygon([(cx2 - s_, cy + s_), (cx2 - s_, cy - s_), (cx2 + s_, cy)], closed=True, fill=False, lw=1.6))
    wire((12.6, cy), (12.6, 5.2), (cx2 - s_, 5.2)); text(cx2 - s_ + 0.1, 5.2, "−", va="center", fontsize=11)
    wire((12.2, 6.0), (cx2 - s_, 6.0)); text(cx2 - s_ + 0.1, 6.0, "+", va="center", fontsize=11); label(12.2, 6.3, "VCM", side=0.2)
    text(cx2 - 0.25, cy, "comp\n6 µA", ha="center", va="center", fontsize=8)
    wire((cx2 + s_, cy), (15.2, cy)); text(15.3, cy, "two inverters → comp\n(1 when vint < VCM)", va="center", fontsize=8.5)
    box(17.6, 4.6, 2.9, 2.0, "Digital block", "2-flop synchroniser\nbs = comp every 8th clk", "#dde9ff")
    arrow((16.9, cy - 0.45), (17.6, cy - 0.45)); wire((19.0, 4.6), (19.0, 0.5), (5.2, 0.5)); arrow((5.2, 0.5), (5.2, 1.2))
    text(12.0, 0.6, "bs (and its inverse, made by an inverter in the modulator) drives the four steering switches", ha="center", fontsize=8.5)
    # dummy buffer
    cx3 = 13.0; cy3 = 9.3
    dot(11.5, 8.9); label(10.6, 9.15, "D", side=0.2)
    ax.add_patch(Polygon([(cx3 + s_, cy3 + s_), (cx3 + s_, cy3 - s_), (cx3 - s_, cy3)], closed=True, fill=False, lw=1.6))
    wire((11.5, 8.9), (11.5, cy3), (cx3 - s_, cy3)); text(cx3 + 0.25, cy3, "buffer\n13 µA", ha="center", va="center", fontsize=8)
    wire((cx3 + s_, cy3 + 0.4), (14.6, cy3 + 0.4)); label(14.6, cy3 + 0.4, "VCM")
    wire((cx3 + s_, cy3 - 0.4), (14.3, cy3 - 0.4), (14.3, 8.1), (11.5, 8.1)); dot(11.5, 8.1)
    text(15.4, 8.6, "Dummy node D is held at VCM, so the idle\ncurrent source sees the same voltage as S\nand switching moves almost no charge.", fontsize=8.5, va="center")
    text(0.3, 1.2, "VCM = VBE of a fourth PNP biased by an\nI_PTAT copy (0.55 V hot … 0.83 V cold).\nAll tails are copies of I_PTAT.", fontsize=8.5, va="center")
    text(0.2, 10.6, "Sigma-delta modulator (sim/tsense_sdm.lib): charge balance gives ones-density μ = I_PTAT / (I_PTAT + I_CTAT)", fontsize=12.5)
    ax.set_xlim(0, 21); ax.set_ylim(0, 11); ax.axis("off")
    fig.tight_layout(); fig.savefig(ROOT / "results" / "arch_sdm.png", dpi=130); plt.close(fig)


def full():
    """Whole signal chain, analog and digital, on one page -> results/arch_full.png."""
    global ax
    fig, ax = plt.subplots(figsize=(19, 9))
    G, B = "#dcf5e3", "#dde9ff"
    for x, w, c, t in ((0.3, 12.1, "#2da44e", "Analog block (transistor level)"), (12.8, 7.7, "#1f6feb", "Digital block (standard cells)")):
        ax.add_patch(FancyBboxPatch((x, 1.5), w, 8.3, boxstyle="round,pad=0.05", fill=False, ec=c, lw=1.2, ls="--"))
        text(x + 2.4, 9.55, t, color=c, fontsize=10, fontweight="bold", va="center")
    # analog
    box(0.8, 6.3, 2.9, 2.3, "PTAT current", "Q1 (1×) against Q2 (8×)\nΔVBE across R1\nI_PTAT = ΔVBE / R1\nrises with temperature", G)
    box(0.8, 2.4, 2.9, 2.3, "CTAT current", "Q3 base-emitter voltage\nacross R2\nI_CTAT = VBE / R2\nfalls with temperature", G)
    box(4.7, 4.3, 2.6, 2.4, "Current steering", "bs = 0:\nI_PTAT flows into S\nbs = 1:\nI_CTAT flows out of S", G)
    box(8.0, 4.6, 1.9, 1.8, "Integrator", "OTA + 8 pF\nholds S at VCM", G)
    box(10.5, 4.6, 1.5, 1.8, "Comparator", "vint against\nVCM", G)
    box(4.7, 7.6, 2.6, 1.4, "Supply filter", "400 Ω + 51 pF MOS cap", G)
    box(8.0, 7.6, 4.0, 1.4, "Common-mode reference", "VCM = VBE of a fourth PNP", G)
    wire((3.7, 7.4), (4.2, 7.4), (4.2, 6.0), c=PT); arrow((4.2, 6.0), (4.7, 6.0), c=PT); text(3.8, 7.55, "I_PTAT", color=PT, fontweight="bold")
    wire((3.7, 3.5), (4.2, 3.5), (4.2, 4.9), c=CT); arrow((4.2, 4.9), (4.7, 4.9), c=CT); text(3.8, 3.1, "I_CTAT", color=CT, fontweight="bold")
    arrow((7.3, 5.5), (8.0, 5.5), "S"); arrow((9.9, 5.5), (10.5, 5.5), "vint"); arrow((12.0, 5.5), (13.3, 5.5)); text(12.1, 5.65, "comp")
    # digital
    box(13.3, 4.6, 2.5, 1.8, "Sync + bit latch", "2 flip-flops, then\nbs every 8th clock\n(1.25 MHz)", B)
    box(13.3, 7.4, 2.5, 1.6, "Sample counter", "16 bits = 65,536\nsamples = 52 ms", B)
    box(16.6, 6.6, 3.5, 2.4, "Decimator", "accumulator starts at\n−2986 + 5·trim, adds 6578\nfor every 1 in bs, dumps\nafter 65,536 samples", B)
    box(16.6, 3.9, 3.5, 1.7, "BCD + digit sequencer", "double dabble, then one\ndigit at a time: 2, 5., 0", B)
    box(16.6, 1.8, 3.5, 1.5, "Serial framer", "4 bytes per reading, 9766 baud", B)
    wire((15.8, 5.5), (16.2, 5.5), (16.2, 7.2)); arrow((16.2, 7.2), (16.6, 7.2)); text(15.9, 5.65, "bs")
    arrow((15.8, 8.3), (16.6, 8.3), "dump")
    wire((18.35, 6.6), (18.35, 6.1)); dot(18.35, 6.1); arrow((18.35, 6.1), (18.35, 5.6)); text(18.2, 6.1, "temperature, 0.1 °C units", va="center", ha="right")
    wire((18.35, 6.1), (20.45, 6.1), (20.45, 3.65), (19.6, 3.65)); arrow((19.6, 3.65), (19.6, 3.38))
    # feedback paths
    wire((14.55, 4.6), (14.55, 3.4), (6.0, 3.4)); arrow((6.0, 3.4), (6.0, 4.3))
    text(9.3, 3.5, "bs feedback: each bit chooses the next current", ha="center")
    wire((14.55, 9.0), (14.55, 10.15), (2.25, 10.15)); arrow((2.25, 10.15), (2.25, 8.6))
    text(8.4, 10.25, "chop (counter bit 12): swaps amplifier inputs and mirror devices so offsets average out over a conversion", ha="center")
    # pins
    arrow((20.1, 4.75), (21.3, 4.75)); text(21.4, 4.75, "uo[7:0]\n7-segment display", va="center", fontsize=9)
    arrow((20.1, 2.2), (21.3, 2.2)); text(21.4, 2.2, "uio[4]\nserial out", va="center", fontsize=9)
    arrow((21.3, 8.0), (20.1, 8.0)); text(21.4, 8.0, "ui[7:2] trim\nui[1] hold, ui[0] tenths", va="center", fontsize=9)
    text(21.4, 9.55, "clk 10 MHz, rst_n", va="center", fontsize=9)
    text(13.3, 1.95, "Test pins: uio[1] = bs and\nuio[2] = comp while uio[3] = 1", va="center", fontsize=8.5)
    text(0.4, 0.75, "Charge balance: over a conversion the integrator neither gains nor loses charge, so the fraction of ones is  μ = I_PTAT / (I_PTAT + I_CTAT).", fontsize=10)
    text(0.4, 0.3, "Decimator output: T = 657.8·μ − 298.6 °C.   Example: μ = 0.4919 (32,240 ones in 65,536 samples) reads 25.0 °C.", fontsize=10)
    text(0.3, 10.8, "tt_um_commoncentroid_tempsense — how a temperature becomes a number", fontsize=13)
    ax.set_xlim(0, 24); ax.set_ylim(0, 11.2); ax.axis("off")
    fig.tight_layout(); fig.savefig(ROOT / "results" / "arch_full.png", dpi=130); plt.close(fig)


def concept():
    """Conceptual circuit of the whole chain: simplified transistor-level analog, logic symbols for digital
    -> results/arch_concept.png. Simplified on purpose: no degeneration resistors, start-up, dummy buffer or drivers; the tail-bias current copy is
    drawn as one PMOS from VG (in the circuit it is taken from the start-up sense branch)."""
    global ax
    fig, ax = plt.subplots(figsize=(23.6, 16.5))
    YT, YG = 13.0, 1.0
    wire((0.8, YT), (40.3, YT)); text(0.8, YT + 0.25, "VDD 1.8 V (through the 400 Ω + 51 pF supply filter)", fontsize=9, fontweight="bold")
    wire((0.8, YG), (40.3, YG)); text(0.8, YG - 0.45, "GND", fontsize=9, fontweight="bold")

    def src(x, name, gs=-1):
        m = mos(x, 11.5, "p", gs, src="top"); wire(m["s"], (x, YT)); dot(x, YT)
        text(x - gs * 0.25, 11.5, name, fontsize=8.5, va="center", ha="left" if gs < 0 else "right")
        return m

    def ota_up(cx, name, xl, xr, yn=8.0):
        """Amplifier pointing up, between two branches: + input wired to (xl, yn), - input to (xr, yn)."""
        ya, yb = 9.7, 8.6
        ax.add_patch(Polygon([(cx - 0.8, yb), (cx + 0.8, yb), (cx, ya)], closed=True, fill=False, lw=1.6))
        wire((cx - 0.4, yb), (cx - 0.4, yn), (xl, yn)); wire((cx + 0.4, yb), (cx + 0.4, yn), (xr, yn))
        text(cx - 0.4, yb + 0.2, "+", ha="center", va="center", fontsize=10)
        text(cx + 0.4, yb + 0.2, "−", ha="center", va="center", fontsize=10)
        ax.add_patch(FancyBboxPatch((cx - 0.62, yb - 0.42), 1.24, 0.26, boxstyle="round,pad=0.02", fill=False, ec=CH, lw=1.3, ls="--"))
        text(cx + 0.95, yb + 0.35, name, fontsize=8.5, va="center")
        dot(xl, yn); dot(xr, yn)

    # PTAT core: OTA1 sits between the two branches and drives the shared gate line VG
    m1 = src(2.5, "M1", gs=1); m2 = src(6.5, "M2"); wire(m1["g"], m2["g"])
    wire(m1["d"], (2.5, 6.6)); label(2.5, 8.0, "A", side=-1); pnp(2.5, 6.6, YG, mult="Q1  ×1")
    wire(m2["d"], (6.5, 8.0)); label(6.5, 8.0, "B"); res(6.5, 8.0, 6.6); text(6.8, 7.3, "R1", fontsize=9, va="center")
    pnp(6.5, 6.6, YG, mult="Q2  ×8")
    ota_up(4.5, "OTA1", 2.5, 6.5); wire((4.5, 9.7), (4.5, 11.5)); dot(4.5, 11.5); dot(4.5, 10.1)
    m3 = src(10.5, "M3"); mop = src(20.6, "Mop")
    wire((4.5, 10.1), (19.6, 10.1), (19.6, 11.5)); wire((9.5, 10.1), (9.5, 11.5)); dot(9.5, 10.1)
    label(7.6, 10.35, "VG", side=0.2)
    text(1.2, 14.6, "1. PTAT current", fontsize=11, fontweight="bold", color=PT)
    text(1.2, 14.05, "OTA1 makes V(A) = V(B), so I·R1 = ΔVBE = (kT/q)·ln 8.  Rises with T.", fontsize=8.5, color=PT)
    # CTAT branch: OTA2 between Q3 and R2 drives its own gate line VG2
    wire(m3["d"], (10.5, 6.6)); label(10.5, 8.0, "E", side=-1); pnp(10.5, 6.6, YG, mult="Q3")
    m4 = src(14.5, "M4"); wire(m4["d"], (14.5, 8.0)); label(14.5, 8.0, "F")
    res(14.5, 8.0, 5.6); wire((14.5, 5.6), (14.5, YG)); dot(14.5, YG); text(14.8, 6.8, "R2", fontsize=9, va="center")
    ota_up(12.5, "OTA2", 10.5, 14.5); wire((12.5, 9.7), (12.5, 11.5), m4["g"]); dot(12.5, 10.7)
    moc = src(17.3, "Moc"); wire((12.5, 10.7), (16.3, 10.7), moc["g"]); label(15.0, 10.95, "VG2", side=0.2)
    wire(moc["d"], (17.3, 3.9), c=CT)
    mnd = mos(17.3, 3.0, "n", 1); wire(mnd["s"], (17.3, YG)); dot(17.3, YG)
    wire(mnd["g"], (18.3, 4.4), (17.3, 4.4)); dot(17.3, 4.4); dot(18.3, 3.0)
    text(17.05, 3.0, "Mnd", fontsize=8.5, va="center", ha="right")
    text(9.6, 14.6, "2. CTAT current", fontsize=11, fontweight="bold", color=CT)
    text(9.6, 14.05, "OTA2 makes V(F) = VBE(Q3), so I_CTAT = VBE / R2.  Falls with T.", fontsize=8.5, color=CT)
    # steering
    wire(mop["d"], (20.6, 8.4), (21.3, 8.4), c=PT); dot(20.6, 9.8)
    wire((20.6, 9.8), (21.3, 9.8), c=PT); sw(21.3, 9.8, "", "bs = 1"); label(22.5, 9.8, "D")
    sw(21.3, 8.4, "", "bs = 0"); wire((22.5, 8.4), (23.6, 8.4), (23.6, 7.2))
    text(19.2, 8.4, "I_PTAT", fontsize=9, color=PT, fontweight="bold")
    m = mos(20.6, 3.0, "n", -1); wire(m["s"], (20.6, YG)); dot(20.6, YG); wire((18.3, 3.0), m["g"])
    text(20.85, 3.0, "Mn", fontsize=8.5, va="center")
    wire(m["d"], (20.6, 6.0), (21.3, 6.0), c=CT); dot(20.6, 4.6); wire((20.6, 4.6), (21.3, 4.6), c=CT)
    sw(21.3, 6.0, "", "bs = 1"); wire((22.5, 6.0), (23.6, 6.0), (23.6, 7.2))
    sw(21.3, 4.6, "", "bs = 0"); label(22.5, 4.6, "D")
    text(19.2, 5.3, "I_CTAT", fontsize=9, color=CT, fontweight="bold")
    text(21.0, 14.6, "3. Sigma-delta modulator", fontsize=11, fontweight="bold")
    text(21.0, 14.05, "bs = 0: I_PTAT charges the integrator.  bs = 1: I_CTAT discharges it.  D is a dummy node held at VCM.", fontsize=8.5)
    # integrator
    dot(23.6, 7.2); wire((23.6, 7.2), (25.5, 7.2)); label(24.0, 7.5, "S", side=0.2)
    s_ = 0.9; cx, cy = 26.4, 6.8
    ax.add_patch(Polygon([(cx - s_, cy + s_), (cx - s_, cy - s_), (cx + s_, cy)], closed=True, fill=False, lw=1.6))
    text(cx - s_ + 0.1, 7.2, "−", va="center", fontsize=11); text(cx - s_ + 0.1, 6.4, "+", va="center", fontsize=11)
    wire((25.0, 6.4), (cx - s_, 6.4)); label(25.0, 6.4, "VCM", side=-1)
    dot(24.8, 7.2); wire((24.8, 7.2), (24.8, 8.9), (26.2, 8.9)); wire((26.2, 8.6), (26.2, 9.2), lw=2.2); wire((26.4, 8.6), (26.4, 9.2), lw=2.2)
    wire((26.4, 8.9), (27.9, 8.9), (27.9, cy)); text(25.9, 9.4, "Cint 8 pF", ha="center", fontsize=8.5)
    wire((cx + s_, cy), (29.3, cy), (29.3, 6.4), (30.0, 6.4)); dot(27.9, cy); label(28.2, cy + 0.3, "vint", side=0.2)
    text(cx - 0.25, cy, "∫", ha="center", va="center", fontsize=13)
    # comparator: PMOS-input amplifier (first stage), common-source second stage, two inverters
    cx2 = 30.9
    ax.add_patch(Polygon([(cx2 - s_, cy + s_), (cx2 - s_, cy - s_), (cx2 + s_, cy)], closed=True, fill=False, lw=1.6))
    text(cx2 - s_ + 0.1, 6.4, "+", va="center", fontsize=11); text(cx2 - s_ + 0.1, 7.2, "−", va="center", fontsize=11)
    wire((29.7, 7.2), (30.0, 7.2)); label(29.7, 7.2, "VCM", side=-1)
    text(cx2 - 0.3, cy - s_ - 0.25, "comparator\n1st stage", ha="center", va="top", fontsize=8.5, linespacing=1.2)
    text(24.2, 4.3, "VCM = VBE of a fourth PNP", fontsize=8.5)
    mc5 = mos(33.6, cy, "n", -1); wire((cx2 + s_, cy), mc5["g"]); wire(mc5["s"], (33.6, YG)); dot(33.6, YG)
    text(33.85, cy, "Mc5", fontsize=8.5, va="center"); text(33.85, cy - 0.9, "2nd stage", fontsize=8.5, va="center")
    mc6 = src(33.6, "Mc6"); wire(mc6["d"], mc5["d"]); dot(33.6, 9.0)

    def inv(x):
        ax.add_patch(Polygon([(x, 9.35), (x, 8.65), (x + 0.55, 9.0)], closed=True, fill=False, lw=1.4))
        ax.add_patch(Circle((x + 0.63, 9.0), 0.08, fill=False, lw=1.2))
        return x + 0.71
    x1 = inv(34.3); wire((33.6, 9.0), (34.3, 9.0)); x2 = inv(x1 + 0.3); wire((x1, 9.0), (x1 + 0.3, 9.0))
    wire((x2, 9.0), (36.3, 9.0), (36.3, -0.6), (0.5, -0.6), (0.5, -7.2)); label(35.2, 9.55, "comp", side=0.2)
    # amplifier tails, all biased from VBT (no source resistors)
    ti = src(26.7, "tail"); wire(ti["d"], (26.7, cy + 0.3))
    tc = src(31.2, "tail"); wire(tc["d"], (31.2, cy + 0.3))
    # tail bias: an I_PTAT copy (Mb, gate on VG) is mirrored by Mz/Mnt into the PMOS diode Mpt -> VBT
    mb = src(37.6, "Mb"); label(mb["g"][0], mb["g"][1], "VG", side=-1)
    mz = mos(37.6, 3.0, "n", 1); wire(mb["d"], mz["d"]); wire(mz["s"], (37.6, YG)); dot(37.6, YG)
    wire(mz["g"], (38.6, 4.4), (37.6, 4.4)); dot(37.6, 4.4); dot(38.6, 3.0)
    text(37.35, 3.0, "Mz", fontsize=8.5, va="center", ha="right")
    mnt = mos(39.8, 3.0, "n", -1); wire((38.6, 3.0), mnt["g"]); wire(mnt["s"], (39.8, YG)); dot(39.8, YG)
    text(40.05, 3.0, "Mnt", fontsize=8.5, va="center")
    mpt = src(39.8, "Mpt"); wire(mpt["d"], mnt["d"]); wire(mpt["g"], (38.8, 10.4), (39.8, 10.4)); dot(39.8, 10.4)
    wire((38.8, 10.4), (25.7, 10.4), ti["g"]); dot(38.8, 10.4)
    for m in (tc, mc6):
        wire(m["g"], (m["g"][0], 10.4)); dot(m["g"][0], 10.4)
    label(35.3, 10.65, "VBT", side=0.2)
    text(22.6, 10.4, "VBT also feeds the tails of\nOTA1, OTA2 and the D buffer", fontsize=8, va="center", ha="left", linespacing=1.3)
    text(36.6, 14.6, "Tail bias", fontsize=11, fontweight="bold")
    text(36.6, 14.05, "I_PTAT copy into diode Mpt.", fontsize=8.5)
    text(36.6, 13.6, "Tails need only Vdsat below VDD.", fontsize=8.5)
    ax.add_patch(FancyBboxPatch((0.2, 0.0), 40.4, 15.2, boxstyle="round,pad=0.05", fill=False, ec="#2da44e", lw=1.2, ls="--"))
    text(40.3, 0.35, "analog block", color="#2da44e", fontsize=10, fontweight="bold", ha="right")

    # ---------------- digital (logic symbols) ----------------
    OY = -14.0

    def W(*p, **k):
        wire(*[(x, y + OY) for x, y in p], **k)

    def blk(x, y, w, h, name, sub="", clk=True):
        ax.add_patch(FancyBboxPatch((x, y + OY), w, h, boxstyle="square,pad=0", fc="#eef3ff", ec="k", lw=1.4))
        text(x + w / 2, y + OY + h - 0.3, name, ha="center", va="top", fontsize=9, fontweight="bold")
        if sub:
            text(x + w / 2, y + OY + h - 0.85, sub, ha="center", va="top", fontsize=8, linespacing=1.3)
        if clk:
            W((x, y + 0.2), (x + 0.3, y + 0.4), (x, y + 0.6), lw=1.2)

    def dff(x, name, en=False):
        blk(x, 5.5, 1.5, 2.2, name)
        text(x + 0.12, 6.8 + OY, "D", va="center", fontsize=8.5); text(x + 1.38, 6.8 + OY, "Q", va="center", ha="right", fontsize=8.5)
        if en:
            text(x + 0.75, 5.75 + OY, "EN", ha="center", fontsize=8)

    def T(x, y, s_, **k):
        text(x, y + OY, s_, **k)

    def A(p, q):
        arrow((p[0], p[1] + OY), (q[0], q[1] + OY))

    W((0.5, 6.8), (1.4, 6.8))
    dff(1.4, "FF"); W((2.9, 6.8), (3.8, 6.8)); dff(3.8, "FF"); W((5.3, 6.8), (6.2, 6.8)); dff(6.2, "FF", en=True)
    T(2.15, 7.95, "synchroniser", ha="center", fontsize=8.5); T(4.55, 7.95, "(2 flip-flops)", ha="center", fontsize=8.5)
    T(7.1, 7.95, "bit latch", ha="left", fontsize=8.5)
    W((0.9, 4.6), (6.2, 4.6)); T(0.4, 4.25, "clk 10 MHz (to every clocked block)", fontsize=8.5)
    for x in (1.4, 3.8, 6.2):
        W((x - 0.4, 4.6), (x - 0.4, 5.9), (x, 5.9)); ax.plot(x - 0.4, 4.6 + OY, "o", color="k", ms=3.5)
    # prescaler and sample counter
    blk(3.2, 10.0, 2.6, 1.7, "÷8 counter", "3 bits")
    W((5.8, 10.85), (9.2, 10.85)); T(6.0, 11.0, "ce: 1 clock in 8 (1.25 MHz)", fontsize=8.5)
    ax.plot(6.95, 10.85 + OY, "o", color="k", ms=4.5); W((6.95, 10.85), (6.95, 7.7))
    blk(9.2, 10.0, 3.2, 1.7, "16-bit counter", "counts samples\n0 … 65,535")
    W((10.2, 11.7), (10.2, 12.6)); label(10.2, 12.6 + OY, "chop = bit 12  →  swaps OTA inputs and mirror devices (orange dashed)", c=CH)
    W((12.4, 10.85), (18.3, 10.85), (18.3, 7.7)); T(12.6, 11.0, "dump: count = 65,535", fontsize=8.5)
    ax.plot(14.9, 10.85 + OY, "o", color="k", ms=4.5); W((14.9, 10.85), (14.9, 7.7)); T(15.05, 8.6, "load preset\nat count 0", fontsize=8, va="center")
    # bs net
    W((7.7, 6.8), (8.9, 6.8)); ax.plot(8.3, 6.8 + OY, "o", color="k", ms=4.5); W((8.3, 6.8), (8.3, 8.9))
    label(8.3, 8.9 + OY, "bs  →  steering switches", c=NET)
    # mux, adder, accumulator
    W((8.9, 6.8), (8.9, 5.3), (10.5, 5.3), (10.5, 6.15)); ax.plot(8.9, 6.8 + OY, "o", color="k", ms=4.5)
    ax.add_patch(Polygon([(10.2, 5.9 + OY), (10.2, 7.7 + OY), (10.8, 7.4 + OY), (10.8, 6.2 + OY)], closed=True, fc="#eef3ff", ec="k", lw=1.4))
    T(10.1, 7.3, "6578", ha="right", va="center", fontsize=8.5); T(10.1, 6.3, "0", ha="right", va="center", fontsize=8.5)
    T(10.5, 7.3, "1", ha="center", va="center", fontsize=7.5); T(10.5, 6.3, "0", ha="center", va="center", fontsize=7.5)
    T(10.5, 8.0, "mux", ha="center", fontsize=8.5)
    W((10.8, 6.8), (11.75, 6.8))
    ax.add_patch(Circle((12.2, 6.8 + OY), 0.45, fc="#eef3ff", ec="k", lw=1.4)); T(12.2, 6.8, "+", ha="center", va="center", fontsize=13)
    W((12.65, 6.8), (13.8, 6.8))
    blk(13.8, 5.5, 2.2, 2.2, "accumulator", "30-bit\nregister")
    W((16.0, 6.8), (17.2, 6.8)); ax.plot(16.5, 6.8 + OY, "o", color="k", ms=4.5)
    W((16.5, 6.8), (16.5, 4.7), (12.2, 4.7)); A((12.2, 4.7), (12.2, 6.35))
    T(13.9, 4.15, "preset = (−2986 + 5·trim) · 2¹⁶", fontsize=8.5)
    blk(17.2, 5.5, 2.2, 2.2, "result reg", "÷ 2⁸ then\nlatch")
    W((19.4, 6.8), (20.3, 6.8)); ax.plot(20.3, 6.8 + OY, "o", color="k", ms=4.5); T(19.5, 7.0, "T", fontsize=9, fontweight="bold")
    # outputs
    W((20.3, 6.8), (20.3, 8.6), (21.2, 8.6)); W((20.3, 6.8), (20.3, 5.0), (21.2, 5.0))
    blk(21.2, 7.6, 3.4, 2.0, "binary → BCD", "shift register,\ndouble dabble")
    W((24.6, 8.6), (25.5, 8.6)); blk(25.5, 7.6, 3.6, 2.0, "digit sequencer", "counter + 7-segment\ndecoder")
    A((29.1, 8.6), (30.4, 8.6)); T(30.5, 8.6, "uo[7:0]\n7-segment", va="center", fontsize=9)
    blk(21.2, 4.0, 3.4, 2.0, "serial mux", "bit picked by the\n16-bit counter", clk=False)
    A((24.6, 5.0), (30.4, 5.0)); T(30.5, 5.0, "uio[4]\nserial out", va="center", fontsize=9)
    T(21.2, 10.9, "ui[7:2] trim,  ui[1] hold,  ui[0] show tenths", fontsize=8.5)
    ax.add_patch(FancyBboxPatch((0.2, 2.9 + OY), 33.2, 10.3, boxstyle="round,pad=0.05", fill=False, ec="#1f6feb", lw=1.2, ls="--"))
    text(33.2, 3.25 + OY, "digital block", color="#1f6feb", fontsize=10, fontweight="bold", ha="right")
    text(0.6, 12.6 + OY, "4. Digital: close the loop, count, convert", fontsize=11, fontweight="bold")
    text(0.6, 3.4 + OY, "Fraction of ones in bs:  μ = I_PTAT / (I_PTAT + I_CTAT).    T = 657.8·μ − 298.6 °C.    "
         "Example: 32,240 ones in 65,536 samples → 25.0 °C.", fontsize=9.5)
    text(0.2, 15.9, "tt_um_commoncentroid_tempsense — conceptual circuit (simplified)", fontsize=13)
    ax.set_xlim(-0.2, 41.0); ax.set_ylim(-11.6, 16.5); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(); fig.savefig(ROOT / "results" / "arch_concept.png", dpi=110); plt.close(fig)


if __name__ == "__main__":
    concept()
    full()
    system()
    frontend()
    modulator()
