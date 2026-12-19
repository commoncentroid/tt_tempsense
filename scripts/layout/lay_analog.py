"""Layout of the whole analog part (front end + modulator + chopb inverter) -> mag/analog/tsense_analog.mag.
Reference netlist for LVS: mag/analog/ref.spice (flattened from sim/tsense_fe.lib and sim/tsense_sdm.lib)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent))
from lay import *
import gen_fe, gen_sd

TOP, OUT = "tsense_analog", ROOT / "mag" / "analog"
par = {**gen_fe.SIZES, **gen_sd.SIZES}
PORTS = ["vdd", "vss", "chop", "bs", "comp"]
# Supply filter: the block's circuits run from vdda = vdd through RFLT, decoupled to vss by MOS capacitors (gate = vdda).
# Each entry of DECAP is one shared ring: (fingers per device in each column, finger width); every column is two stacked devices.
RFLT = ("res_xhigh_po_5p73", 1.05)         # about 400 ohm (tt, 25 C); 2p85 with l=0.5 fails DRC (poly.1a sliver)
DEC_L = 8
DECAP = [((5, 5, 5, 5, 4, 3), 15)]      # 2 x 27 fingers of 15 x 8 um = 6480 um2 of gate, about 51 pF


def reference():
    _, fe = flatten((ROOT / "sim" / "tsense_fe.lib").read_text(), "tsense_fe", par)
    sdp = "vdd vss ip_in ic_in vg vbt bs chop chopb comp".split()
    sdn = "vdd vss iptat_o ictat_o vg vbt bs chop chopb comp".split()
    _, sd = flatten((ROOT / "sim" / "tsense_sdm.lib").read_text(), "tsense_sdm", par, "m_", dict(zip(sdp, sdn)))
    inv = ["XMcbp chopb chop vdd vdd sky130_fd_pr__pfet_01v8 w=2 l=0.15", "XMcbn chopb chop vss vss sky130_fd_pr__nfet_01v8 w=1 l=0.15"]
    core = [re.sub(r"\bvdd\b", "vdda", l) for l in fe + sd + inv]
    flt = [f"XRflt vdd vdda vss sky130_fd_pr__{RFLT[0]} l={RFLT[1]:g}"]
    for r, (nfs, w) in enumerate(DECAP):
        flt += [f"XCdec{r}_{2 * c + k} vss vdda vss vss sky130_fd_pr__nfet_01v8 w={w * nf:g} l={DEC_L:g}" for c, nf in enumerate(nfs) for k in (0, 1)]
    return f".subckt {TOP} {' '.join(PORTS)}\n" + "\n".join(core + flt) + "\n.ends\n"


def build(ref):
    """Returns (block, device count, extra reference lines for the dummy devices).
    Matching: PNPs in a 5x5 common-centroid array with a dummy ring; R1 in the middle of the R2 stripes; dummy stripes at
    both ends of every resistor array; current mirrors, front-end input pairs/loads and the I_CTAT sink mirror split in
    halves and placed A B B A (or A B C D D C B A) between dummies."""
    devs = {d[0]: d for d in parse_subckt(ref)}
    used, extra = set(), []
    NF = {(16, 2): 2, (32, 1): 4}
    P, N, PL, NL = "pfet_01v8", "nfet_01v8", "pfet_01v8_lvt", "nfet_01v8_lvt"

    def one(n, up=None, parts=1, k=0, nf=None, ring=True):
        name, model, nets, p = devs[n]; used.add(n)
        if nf is None:
            nf = NF.get((p.get("w"), p.get("l")), 1) if "fet" in model else 1
        if parts > 1:
            p = {**p, "w": p["w"] / parts}; name = f"{name}_h{k}"
        return make_inst(name, model, nets, p, nf, up, ring=ring)

    def row(spec):
        return [one(n) for n in spec.split()]

    def dum(model, w, l, net, nf=1, ring=True):
        name = f"XDUM{len(extra)}"
        if "pnp" in model:
            extra.append(f"{name} {net} {net} {net} sky130_fd_pr__{model}")
            return make_inst(name, model, [net] * 3, {})
        extra.append(f"{name} {net} {net} {net} {net} sky130_fd_pr__{model} w={w * nf:g} l={l:g}")
        return make_inst(name, model, [net] * 4, dict(w=w * nf, l=l), nf, ring=ring)

    # ---- transistors: no individual guard rings; columns of one device or two stacked devices inside shared rings ----
    f = lambda n, **kw: one(n, ring=False, **kw)

    def col(spec):
        """'A' -> [A];  'A/B' -> A below B."""
        return [f(n) for n in spec.split("/")]

    def cols(spec):
        return [col(c) for c in spec.split()]

    def cc2(names, dnet, nf=1, right=True, dnf=None):
        """Two-row common centroid of half devices: top row n1..nk, bottom row nk..n1, a dummy column at each end
        (dummies have dnf fingers of the same size; default: as many as a half device)."""
        _, model, nets, p = devs[names[0]]; k = len(names)
        d = lambda: [dum(model, p["w"] / 2 / nf, p["l"], dnet, dnf or nf, ring=False) for _ in range(2)]
        return [d()] + [[f(names[k - 1 - i], parts=2, k=1, nf=nf), f(names[i], parts=2, k=0, nf=nf)] for i in range(k)] + ([d()] if right else [])

    def cc1(names, dnet, nf=1):
        """One-row common centroid of half devices A B B A between dummies (for devices as tall as the row)."""
        _, model, nets, p = devs[names[0]]
        d = lambda: [dum(model, p["w"] / 2 / nf, p["l"], dnet, nf, ring=False)]
        return [d()] + [[f(n, parts=2, k=0, nf=nf)] for n in names] + [[f(n, parts=2, k=1, nf=nf)] for n in reversed(names)] + [d()]

    def multi(base, m):
        """The m parallel units base_0 .. base_{m-1} drawn as a column of two stacked devices with m fingers each
        (one finger = half a unit)."""
        names = [f"{base}_{i}" for i in range(m)]
        _, model, nets, p = devs[names[0]]; used.update(names)
        return [make_inst(f"{base}_h{k}", model, nets, {**p, "w": p["w"] * m / 2}, m, None, ring=False) for k in (0, 1)]

    def halves(n, nf):
        return [f(n, parts=2, k=0, nf=nf), f(n, parts=2, k=1, nf=nf)]

    def arr(name, kind, l, names):
        pairs = [("vss", "vss")]
        for n in names:
            a, b = devs[n][2][:2]; used.add(n)
            pairs.append((b, a) if a in ("vdda", "vss") else (a, b))      # supply end at the bottom
        pairs.append(("vss", "vss"))
        for _ in range(2):
            extra.append(f"XDUM{len(extra)} vss vss vss sky130_fd_pr__res_xhigh_po_{kind} l={l}")
        return RArr(name, kind, l, pairs)

    # degeneration resistors: the ratio-critical ones (M1 M2 M3 Mop, M4 Moc, Mna Mnb) are neighbours in the middle
    long69 = "XRsMd1 XRsMys XRsM1 XRsM2 XRsM3 XRsMop XRsM4 XRsMoc XRsMd2 Xm_RsMcm0 Xm_Rsna Xm_Rsnb".split()
    chain = [f"XR2{i}" for i in range(6)] + ["XR10"] + [f"XR2{i}" for i in range(6, 12)]
    pairs = [("vss", "vss")]
    for n in chain:        # R2 unit k has its lower-numbered node on top when k is even, so links join neighbours
        a, b = devs[n][2][:2]; used.add(n)
        pairs.append((b, a) if n.startswith("XR2") and int(n[3:]) % 2 else (a, b))
    pairs.append(("vss", "vss"))
    extra.extend(f"XDUM{len(extra) + i} vss vss vss sky130_fd_pr__res_xhigh_po_2p85 l={par['RUL']:g}" for i in range(2))
    rchain = RArr("XRchain", "2p85", f"{par['RUL']:g}", pairs)

    D = None
    grid = [[D, D, D, D, D], [D, "XQ2a", "XQ2b", "XQ2c", D], ["XQ3", "XQ2d", "XQ1", "XQ2e", "Xm_Q4"],
            [D, "XQ2f", "XQ2g", "XQ2h", D], [D, D, D, D, D]]
    pnps = Grid([[one(n) if n else dum("pnp_05v5_W3p40L3p40", 0, 0, "vss") for n in r] for r in grid])

    cint_a = Stack([one(f"Xm_Cint{i}", up={"C1", "C2"}) for i in range(5)])
    cint_b = Stack([one("Xm_Cd")] + [one(f"Xm_Cint{i}", up={"C1", "C2"}) for i in range(5, 9)])
    cc1_ = Stack([one(f"XCc1{i}", up={"C1", "C2"}) for i in range(4)])
    cc2_ = Stack([one(f"XCc2{i}", up={"C1", "C2"}) for i in range(4)])
    sw = lambda p, a: cols(f"{p}{a}a1/{p}{a}b1 {p}{a}b2/{p}{a}a2")        # the four switches of one chopper, cross-coupled
    # Left to right everything follows the signal flow away from the digital block: modulator (clocked) | the two
    # front-end amplifiers | current mirrors, tail sources and bias. Each group sits above the passives it connects to
    # (integrator capacitors | compensation capacitors and PNPs | resistors), so most nets stay local.
    rowB = [
        Ring("RP1", cols("Xm_Mbp Xm_Mi2p Xm_Mi1p XMcbp") + [multi("Xm_Mc6", 2)], "vdda"),
        Ring("RN1", cols("Xm_Mbi Xm_Mi2n Xm_Mi1n XMcbn") + [halves("Xm_Mc5", 2)] + cc2(["Xm_Mn1c", "Xm_Mn2c"], "vss", nf=2, dnf=1), "vss"),
        Ring("RN2", cols("Xm_Sp1/Xm_Sc2 Xm_Sp2/Xm_Sc1 Xm_Sn1/Xm_Sn3 Xm_Sn4/Xm_Sn2") + cc2(["Xm_Mna", "Xm_Mnb"], "vss"), "vss"),
        Ring("RN3", cc2(["Xm_Mn1i", "Xm_Mn2i"], "vss", nf=4, dnf=1, right=False) + cc2(["Xm_Mn1b", "Xm_Mn2b"], "vss", nf=4, dnf=1), "vss"),
        Ring("RP10", [multi("Xm_Tb", 16), multi("Xm_Tc", 4)], "vdda"),
        Ring("RN4", sw("XA1_S", "i") + sw("XA1_S", "o") + cc2(["XA1_Mn1", "XA1_Mn2"], "vss") + cols("XMdrv1"), "vss"),
        Ring("RN5", sw("XA2_S", "i") + sw("XA2_S", "o") + cc2(["XA2_Mn1", "XA2_Mn2"], "vss") + cols("XMdrv2"), "vss"),
        Ring("RN6", cols("XSd0/XSd2 XSd3/XSd1 XMnt XMnd/XMx2_0 XMx2_1/XMx2_2 XMx2_3/XMx2_4 XMx2_5/XMx2_6 XMx2_7/XMsu"), "vss"),
    ]
    rowA = [
        Ring("RP9", cc1(["Xm_Mp1c", "Xm_Mp2c"], "m_tc"), "m_tc"),
        Ring("RP3", cc1(["Xm_Mp1i", "Xm_Mp2i"], "m_ti", nf=2), "m_ti"),
        Ring("RP2", cc1(["Xm_Mp1b", "Xm_Mp2b"], "m_tb", nf=2), "m_tb"),
        Ring("RP5", cc1(["XA1_Mp1", "XA1_Mp2"], "A1_tail"), "A1_tail"),
        Ring("RP6", cc1(["XA2_Mp1", "XA2_Mp2"], "A2_tail"), "A2_tail"),
        Ring("RP4", [multi("Xm_Ti", 16)], "vdda"),
        Ring("RP8", [[f("XMx"), f("XA2_Mt", nf=2)]] + cols("XMd1/XMys") + [[f("XA1_Mt", nf=2), f("XMd2")], [f("Xm_Mcm0"), f("XMpt", nf=2)]], "vdda"),
        Ring("RP7", cc2(["XM1", "XM2", "XM3", "XMop"], "vdda", right=False) + cc2(["XM4", "XMoc"], "vdda"), "vdda"),
    ]
    rows = [
        [cint_b, cint_a, cc2_, cc1_, pnps, one("XRd1"), one("XRd2"), rchain,
         arr("XRlong", "0p69", "100", long69), one("XRflt")],
        rowB, rowA,
        [Ring(f"RDC{r}", [[f(f"XCdec{r}_{2 * c}", nf=nf), f(f"XCdec{r}_{2 * c + 1}", nf=nf)] for c, nf in enumerate(nfs)], "vss", midtap=True)
         for r, (nfs, w) in enumerate(DECAP)],
    ]
    assert used == set(devs), sorted(set(devs) ^ used)
    print("ring widths (um):", [[(r.name, round(r.W / U, 1)) for r in row] for row in (rowB, rowA)])
    noisy = ["bs", "m_bsb", "comp", "m_o1", "m_o2", "m_o3", "chop", "chopb"]      # full-swing nets, kept away from bias wires
    return Block(TOP, rows, PORTS, noisy, power=("vdd", "vdda", "vss"), edge=("bs", "chop", "comp")).build(), len(devs), extra


if __name__ == "__main__":
    base = reference()
    b, n, extra = build(base)
    ref = base.replace(".ends", "\n".join(extra) + "\n.ends")
    OUT.mkdir(parents=True, exist_ok=True); (OUT / "ref.spice").write_text(ref)
    b.write(OUT)
    print(f"size {b.width / U:.1f} x {b.height / U:.1f} um, {n} devices + {len(extra)} dummies; rows (y, h, w) {b.info}")
    for x in b.shorts()[:10]: print("SHORT", x)
    print("track rows per channel zone:", b.zstat)
    render(TOP, OUT, ROOT / "results" / "layout_analog.png")
    top_left = max(r[3] for rs in b.rects.values() for r in rs if r[0] < 60 * U) / U
    print(f"highest routing in the leftmost 60 um: {top_left:.1f} um")
    import json
    # y ranges where metal4 of another net lies within 1.5 um + 0.4 um of a power trunk: the tile's 3 um stripe narrows there
    near = {n: sorted((r[1], r[3]) for r in b.rects["metal4"] if r[4] != n and r[0] < b.trunkx[n] + 380 and r[2] > b.trunkx[n] - 380)
            for n in b.power}
    (OUT / "tile_info.json").write_text(json.dumps(dict(width=b.width, height=b.height, edge_y=b.edge_y,
        power={n: b.trunkx[n] for n in b.power}, near=near, xmin=min(r[0] for rs in b.rects.values() for r in rs))))
    print("metal4 of other nets near the power trunks (um):", {n: [(a / U, c / U) for a, c in v] for n, v in near.items()})
    print("edge pins (um):", {n: y / U for n, y in b.edge_y.items()}, "power stripes x (um):", {n: b.trunkx[n] / U for n in b.power})
    if "nolvs" not in sys.argv:
        extract(TOP, OUT)
        print("\n".join(l for l in lvs(TOP, "ref.spice", OUT).splitlines()[-40:] if l.strip()))
    if "pex" in sys.argv:
        pex(TOP, OUT)
    if "nodrc" not in sys.argv:
        for l in drc(TOP, OUT): print(l[:260])
