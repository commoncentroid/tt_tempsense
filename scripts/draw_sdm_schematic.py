"""Transistor-level schematic of the sigma-delta modulator (sim/tsense_sdm.lib) -> results/sch_sdm.png"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

ROOT = Path(__file__).resolve().parent.parent
VDD, VSS = 15.0, 1.0
NET, SIG = "#6a35c9", "#b45309"
fig, ax = plt.subplots(figsize=(28.3, 10.5))
FS = 8.5


def wire(*p, c="k", lw=1.4):
    ax.plot([q[0] for q in p], [q[1] for q in p], c=c, lw=lw, solid_capstyle="round", zorder=2)


def dot(x, y):
    ax.add_patch(Circle((x, y), 0.07, color="k", zorder=4))


def text(x, y, s, **kw):
    kw.setdefault("fontsize", FS); kw.setdefault("ha", "center"); kw.setdefault("va", "center")
    ax.text(x, y, s, **kw)


def net(x, y, s, ha="left", c=NET, dy=0.0):
    text(x + (0.12 if ha == "left" else -0.12), y + dy, s, ha=ha, color=c, fontweight="bold")


def mos(x, y, kind, side, name, size):
    """Terminals on the vertical line at x: top (x, y+0.6), bottom (x, y-0.6). Gate lead ends at x + side*0.9."""
    s = side
    wire((x, y + 0.6), (x, y + 0.3), (x + s * 0.3, y + 0.3), (x + s * 0.3, y - 0.3), (x, y - 0.3), (x, y - 0.6))
    wire((x + s * 0.42, y + 0.28), (x + s * 0.42, y - 0.28))
    if kind == "p":
        ax.add_patch(Circle((x + s * 0.52, y), 0.09, fc="w", ec="k", lw=1.2, zorder=3))
        wire((x + s * 0.61, y), (x + s * 0.9, y))
    else:
        wire((x + s * 0.42, y), (x + s * 0.9, y))
    text(x - s * 0.15, y, f"{name}\n{size}", ha="right" if s > 0 else "left", fontsize=FS - 1)
    return (x + s * 0.9, y)


def res(x, y1, y2, lab=None, side=1):
    ym, h = (y1 + y2) / 2, 0.45
    wire((x, y1), (x, ym - h))
    pts = [(x, ym - h)] + [(x + (0.13 if i % 2 else -0.13), ym - h + (i + 0.5) * 2 * h / 6) for i in range(6)] + [(x, ym + h)]
    wire(*pts)
    wire((x, ym + h), (x, y2))
    if lab:
        text(x + side * 0.25, ym, lab, ha="left" if side > 0 else "right", fontsize=FS - 1)


def cap(x, y1, y2, lab, side=1):
    ym = (y1 + y2) / 2
    wire((x, y1), (x, ym - 0.08)); wire((x, ym + 0.08), (x, y2))
    wire((x - 0.3, ym - 0.08), (x + 0.3, ym - 0.08), lw=2); wire((x - 0.3, ym + 0.08), (x + 0.3, ym + 0.08), lw=2)
    text(x + side * 0.4, ym, lab, ha="left" if side > 0 else "right", fontsize=FS - 1)


def sw(p, q, ctl, name, off=(0.35, 0), ha="left"):
    a = (p[0] + 0.3 * (q[0] - p[0]), p[1] + 0.3 * (q[1] - p[1]))
    b = (p[0] + 0.7 * (q[0] - p[0]), p[1] + 0.7 * (q[1] - p[1]))
    wire(p, a); wire(b, q)
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = (dx * dx + dy * dy) ** 0.5
    wire(a, (b[0] - 0.28 * dy / n - 0.12 * dx / n, b[1] + 0.28 * dx / n - 0.12 * dy / n), c=SIG, lw=1.8)
    for z in (a, b):
        ax.add_patch(Circle(z, 0.06, fc="w", ec="k", lw=1.1, zorder=4))
    text((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], f"{name}\n{ctl}", ha=ha, fontsize=FS - 1, color=SIG)


def psrc(x, name, size, rlab, side=-1, y=13.0):
    """PMOS current source from VDD with source resistor; gate = VG. Returns the drain point."""
    res(x, y + 0.6, VDD, rlab, side=-side)
    g = mos(x, y, "p", side, name, size)
    net(g[0], g[1], "VG", ha="right" if side < 0 else "left")
    return (x, y - 0.6)


def vtail(x, name, size, side=-1, y=13.0):
    """Amplifier tail: PMOS straight from VDD (no source resistor), gate = VBT. Returns the drain point."""
    wire((x, y + 0.6), (x, VDD))
    g = mos(x, y, "p", side, name, size)
    net(g[0], g[1], "VBT", ha="right" if side < 0 else "left")
    return (x, y - 0.6)


def ota_p(xo, xd, gate_out_side, tag, tail, pair="40/1", load="32/2", ref="vcm"):
    """PMOS-input 5-T OTA. Output device at xo (gate on gate_out_side), diode side at xd (gate net = ref)."""
    go = mos(xo, 10, "p", gate_out_side, f"Mp2{tag}", pair)
    gd = mos(xd, 10, "p", -gate_out_side, f"Mp1{tag}", pair)
    wire((xo, 9.4), (xo, 5.1)); wire((xd, 9.4), (xd, 5.1))
    n2 = mos(xo, 4.5, "n", -gate_out_side, f"Mn2{tag}", load)
    n1 = mos(xd, 4.5, "n", gate_out_side, f"Mn1{tag}", load)
    wire(n2, n1)
    xm = (xo + xd) / 2
    wire((xm, 4.5), (xm, 6.5), (xd, 6.5)); dot(xm, 4.5); dot(xd, 6.5)
    wire((xo, 3.9), (xo, VSS)); wire((xd, 3.9), (xd, VSS))
    wire((xo, 10.6), (xo, 11.3), (xd, 11.3), (xd, 10.6))
    d = vtail(xm, f"MT{tag}", f"8/2, m = {tail}")
    wire(d, (xm, 11.3)); dot(xm, 11.3)
    net(gd[0], gd[1], ref, ha="left" if gate_out_side < 0 else "right")
    return go


# ---------------- rails
wire((0.8, VDD), (47.3, VDD), lw=2); text(0.5, VDD, "VDD\n1.8 V", ha="right", fontweight="bold")
wire((0.8, VSS), (47.3, VSS), lw=2); text(0.5, VSS, "VSS", ha="right", fontweight="bold")

# ---------------- bias: VCM (the amplifier tails take VBT from the front end)
d = psrc(2.2, "Mcm", "4/4", "290 k")
wire(d, (2.2, 6.6)); dot(2.2, 9.0); wire((2.2, 9.0), (2.9, 9.0)); net(2.9, 9.0, "vcm")
ax.add_patch(Polygon([(1.85, 6.6), (2.55, 6.6), (2.2, 6.0)], fc="w", ec="k", lw=1.4, zorder=3))
wire((1.85, 6.0), (2.55, 6.0), lw=2); wire((2.2, 6.0), (2.2, VSS))
text(2.6, 7.4, "Q4\nPNP 3.4x3.4\ndiode-connected", ha="left", fontsize=FS - 1)
text(5.3, 5.2, "VBT comes from the front end:\na PMOS diode 8/2 carrying one\nI_PTAT copy. Each 8/2 tail unit\ntherefore carries 1 x I_PTAT\nand needs only its own Vdsat\nbelow VDD.", fontsize=FS - 1, color=NET)
text(3.9, 16.1, "Bias\nvcm = VBE of Q4 (0.55 ... 0.83 V)", fontsize=FS, fontweight="bold")

# ---------------- I_CTAT sink: NMOS mirror with chop exchange
xa, xb = 9.1, 11.9
x1, x2, x3, x4 = 8.4, 9.8, 11.2, 12.6
ga = mos(xa, 4.5, "n", 1, "Mna", "4/4"); gb = mos(xb, 4.5, "n", -1, "Mnb", "4/4")
res(xa, VSS, 3.9, "290 k", side=-1); res(xb, VSS, 3.9, "290 k")
wire(ga, gb); xm = (xa + xb) / 2; dot(xm, 4.5)
wire((xm, 4.5), (xm, 6.0), (7.7, 6.0), (7.7, 11.4), (x1, 11.4)); dot(x1, 11.4)
wire((xa, 5.1), (xa, 7.0)); wire((xb, 5.1), (xb, 7.0)); dot(xa, 7.0); dot(xb, 7.0)
wire((x1, 7.0), (x2, 7.0)); wire((x3, 7.0), (x4, 7.0))
net(xa, 6.5, "da"); net(xb, 6.5, "db")
sw((x1, 7.0), (x1, 9.8), "chop=0", "Sn1", off=(0.2, 0.1))
sw((x2, 7.0), (x2, 9.8), "chop=1", "Sn4", off=(0.2, 0.1))
sw((x3, 7.0), (x3, 9.8), "chop=1", "Sn3", off=(0.2, 0.1))
sw((x4, 7.0), (x4, 9.8), "chop=0", "Sn2", off=(0.2, 0.1))
wire((x1, 9.8), (x1, 11.4), (x3, 11.4), (x3, 9.8))          # ic_in bus
wire((x2, 9.8), (x2, 10.5), (x4, 10.5), (x4, 9.8))          # nn bus (crosses Sn3 lead, no connection)
dot(x4, 10.5); wire((x4, 10.5), (x4, 11.9)); net(x4, 11.9, "nn", ha="right", dy=0.25)
wire((x1, 11.4), (x1, 13.4)); ax.annotate("", (x1, 12.2), (x1, 13.4), arrowprops=dict(arrowstyle="-|>", color="#1d6ae5", lw=2))
text(x1 + 0.6, 13.9, "I_CTAT in (ic_in)\nfrom front end", color="#1d6ae5", fontweight="bold")
text(10.4, 16.1, "I_CTAT sink\n1:1 mirror, devices exchanged by chop", fontsize=FS, fontweight="bold")

# ---------------- dummy-node buffer
go = ota_p(18.0, 15.0, 1, "b", 16)
xD, xC, xS = 21.0, 22.2, 23.4
wire(go, (xD, 10)); dot(xD, 10)
dot(18.0, 7.5); wire((18.0, 7.5), (19.8, 7.5), (19.8, 10)); dot(19.8, 10)
wire((19.8, 7.5), (19.8, 3.4)); cap(19.8, VSS, 3.4, "Cd\nMIM 20x20\n0.8 pF", side=-1); dot(19.8, 7.5)
text(16.5, 16.1, "Dummy-node buffer\nholds D at vcm, tail 16 x I_PTAT", fontsize=FS, fontweight="bold")

# ---------------- current steering
wire((xD, 13), (xS, 13)); dot(xC, 13)
wire((xC, 13), (xC, 14.2)); ax.annotate("", (xC, 13.1), (xC, 14.3), arrowprops=dict(arrowstyle="-|>", color="#d62839", lw=2))
text(xC, 14.6, "I_PTAT in (ip_in) from front end", color="#d62839", fontweight="bold")
sw((xD, 13), (xD, 10.6), "bs = 1", "Sp2", off=(-0.45, 0), ha="right")
sw((xS, 13), (xS, 10.6), "bs = 0", "Sp1", off=(0.45, 0))
wire((xD, 10.6), (xD, 6.6)); wire((xS, 10.6), (xS, 6.6))
sw((xD, 6.6), (xD, 4.2), "bs = 0", "Sc2", off=(-0.45, 0), ha="right")
sw((xS, 6.6), (xS, 4.2), "bs = 1", "Sc1", off=(0.45, 0))
wire((xD, 4.2), (xS, 4.2)); dot(xC, 4.2); wire((xC, 4.2), (xC, 3.5)); net(xC, 3.3, "nn", ha="right", dy=-0.1)
net(xD, 8.6, "D", ha="right"); net(xS, 8.6, "S")
ax.add_patch(Polygon([(21.6, 2.55), (21.6, 1.85), (22.3, 2.2)], fc="w", ec="k", lw=1.3, zorder=3))
ax.add_patch(Circle((22.4, 2.2), 0.09, fc="w", ec="k", lw=1.2, zorder=3))
wire((21.0, 2.2), (21.6, 2.2)); wire((22.49, 2.2), (23.0, 2.2))
text(20.9, 2.2, "bs", ha="right", color=SIG, fontweight="bold"); text(23.1, 2.2, "bsb (2/0.15, 1/0.15)", ha="left", fontsize=FS - 1, color=SIG)
text(22.2, 16.1, "Current steering\nswitches: lvt NMOS 1/0.5", fontsize=FS, fontweight="bold")

# ---------------- integrator
go = ota_p(27.4, 30.4, -1, "i", 16)
wire((xS, 10), go); dot(xS, 10); dot(25.6, 10)
wire((25.6, 10), (25.6, 9.3)); cap(25.6, 7.5, 9.3, "Cint\nMIM 63x63\n8 pF", side=-1)
wire((25.6, 7.5), (27.4, 7.5)); dot(27.4, 7.5); wire((27.4, 7.5), (28.1, 7.5)); net(28.1, 7.5, "vint")
text(28.9, 16.1, "Integrator\n5-T OTA, tail 16 x I_PTAT (12 uA)", fontsize=FS, fontweight="bold")

# ---------------- comparator: PMOS-input OTA (inputs sit at vcm = 0.55-0.83 V), then a common-source stage
go = ota_p(37.9, 34.9, 1, "c", 4, pair="20/1", load="16/2", ref="vint")
net(go[0], go[1], "vcm")
dot(37.9, 7.5); wire((37.9, 7.5), (39.6, 7.5), (39.6, 4.5)); text(38.8, 7.8, "o1", color=NET, fontweight="bold")
g5 = mos(40.9, 4.5, "n", -1, "Mc5", "16/2"); wire((39.6, 4.5), g5)
wire((40.9, 3.9), (40.9, VSS))
d = vtail(40.9, "Mc6", "8/2, m = 2")
wire(d, (40.9, 5.1)); dot(40.9, 9.5); text(41.3, 9.85, "o2", color=NET, fontweight="bold")
text(37.5, 16.1, "Comparator, continuous\nOTA tail 4 x I_PTAT, second stage 2 x I_PTAT", fontsize=FS, fontweight="bold")


def inv(x, xin, pn, ps, nn_, ns):
    gp = mos(x, 11.5, "p", -1, pn, ps); gn = mos(x, 7.5, "n", -1, nn_, ns)
    wire(gp, gn); dot(gp[0], 9.5); wire((xin, 9.5), (gp[0], 9.5))
    wire((x, 12.1), (x, VDD)); wire((x, 6.9), (x, VSS)); wire((x, 10.9), (x, 8.1)); dot(x, 9.5)


inv(43.5, 40.9, "Mi1p", "2/0.5", "Mi1n", "1/0.5")
inv(45.7, 43.5, "Mi2p", "2/0.15", "Mi2n", "1/0.15")
text(44.2, 9.85, "o3", color=NET, fontweight="bold")
wire((45.7, 9.5), (46.9, 9.5)); ax.annotate("", (47.7, 9.5), (46.8, 9.5), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.6))
text(47.2, 10.2, "comp", color=SIG, fontweight="bold"); text(47.3, 8.7, "to digital\n(returns bs)", fontsize=FS - 1)
text(44.7, 16.1, "Output inverters\ncomp = 1 when vint < vcm", fontsize=FS, fontweight="bold")

for xsep in (7.2, 13.4, 20.4, 24.4, 32.4, 42.4):
    ax.plot([xsep, xsep], [VSS + 0.3, 16.6], c="#bbbbbb", lw=0.8, ls=(0, (4, 4)), zorder=1)

text(0.8, 17.6, "Sigma-delta modulator, transistor level (sim/tsense_sdm.lib)", ha="left", fontsize=14, fontweight="bold")
text(0.8, 0.1,
     "Sizes are W/L in um. PMOS, switches and analog NMOS are lvt devices; the inverters use standard-Vt devices. Mcm mirrors the front end's VG rail (4/4 with 290 k = 1 x I_PTAT); amplifier tails are 8/2 units on the VBT rail, 1 x I_PTAT each, no source resistor.\n"
     "bs = 0: I_PTAT flows into S (vint falls) and the I_CTAT sink idles on D.   bs = 1: the sink pulls I_CTAT out of S (vint rises) and I_PTAT idles on D.   Ones-density of bs = I_PTAT / (I_PTAT + I_CTAT).",
     ha="left", fontsize=FS)
ax.set_xlim(-0.6, 48.4); ax.set_ylim(-0.7, 18.1); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(ROOT / "results" / "sch_sdm.png", dpi=110, bbox_inches="tight", facecolor="w")
