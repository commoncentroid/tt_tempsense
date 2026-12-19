"""Generates the xschem schematics of the analog part into xschem/: chopper, ota_sw, ota5, tsense_fe, tsense_sdm,
tsense_dummies and the top level tsense_analog. Signal nets are drawn as wires; labels are only used for resistor
substrate terminals and a few transistor bulks that cannot be reached without crossing the signal path.
Run: python3 -I scripts/xschem/gen_sch.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from xs import Sch, symbol, OUT

NL, PL, N, P = "nfet_01v8_lvt", "pfet_01v8_lvt", "nfet_01v8", "pfet_01v8"
IO = "inout"


def tri(ports, pins, name, plus_top=True):
    """op-amp style symbol: triangle (-80,-100) (-80,100) (120,0)."""
    lines = []
    for n, (x, y, side, *_) in pins.items():
        if side == "l": lines.append((x, y, -80, y))
        if side == "r": lines.append((x, y, 120, y))
        if side == "t": lines.append((x, y, x, -100 + (x + 80) / 2))
        if side == "b": lines.append((x, y, x, 100 - (x + 80) / 2))
    a, b = ("+", "-") if plus_top else ("-", "+")
    texts = [(a, -72, -52, 0.35), (b, -72, 28, 0.35), ("@name", -70, -12, 0.25), ("@symname", -20, -12, 0.2)]
    pp = {n: (x, y, side, "" if side in "lr" else n) for n, (x, y, side, *_) in pins.items()}
    symbol(name, ports, pp, lines, texts, polys=[[(-80, -100), (-80, 100), (120, 0), (-80, -100)]])


def box(ports, pins, name, w, h, texts=()):
    lines = [(-w, -h, w, -h), (w, -h, w, h), (w, h, -w, h), (-w, h, -w, -h)]
    for n, (x, y, side, *_) in pins.items():
        lines.append((x, y, {"l": -w, "r": w}.get(side, x), {"t": -h, "b": h}.get(side, y)))
    symbol(name, ports, pins, lines, [("@name", -w + 6, -h - 22, 0.25), *texts])


def bulk_to_source(s, f):
    s.wire(f["B"], f["S"])


# ---------------------------------------------------------------- chopper
def chopper():
    ports = [("in1", IO), ("in2", IO), ("out1", IO), ("out2", IO), ("straight", "in"), ("cross", "in"), ("vss", IO)]
    s = Sch("chopper", ports)
    m1 = s.fet(NL, "M1", 0, -150, 1, 0.5, gate="u"); m2 = s.fet(NL, "M2", 0, 150, 1, 0.5, gate="d")
    m3 = s.fet(NL, "M3", 0, -60, 1, 0.5, gate="d"); m4 = s.fet(NL, "M4", 0, 60, 1, 0.5, gate="u")
    s.wire(s.port("in1", -300, -150), (-200, -150), (-30, -150)); s.wire((-200, -150), (-200, -60), (-30, -60))
    s.wire(s.port("in2", -300, 150), (-140, 150), (-30, 150)); s.wire((-140, 150), (-140, 60), (-30, 60))
    s.wire((30, -150), (200, -150), s.port("out1", 300, -150)); s.wire((30, 60), (200, 60), (200, -150))
    s.wire((30, 150), (140, 150), s.port("out2", 300, 150)); s.wire((30, -60), (140, -60), (140, 150))
    s.wire(s.port("cross", -300, 0), (0, 0)); s.wire((0, -20), (0, 0), (0, 20))
    s.wire(s.port("straight", -300, -230), (0, -230), (0, -190)); s.wire((0, -230), (260, -230), (260, 230), (0, 230), (0, 190))
    for m in (m1, m2, m3, m4): s.label("vss", *m["B"], rot=0, flip=1)
    s.wire(s.port("vss", -300, 300, flip=1), (-240, 300)); s.label("vss", -240, 300, flip=1)
    s.text("Chopper / current-steering switch", -300, -330, 0.5)
    s.text("straight = 1:  in1 - out1,  in2 - out2\ncross = 1:      in1 - out2,  in2 - out1", -300, 340, 0.3)
    pins = {"in1": (-60, -20, "l", ""), "in2": (-60, 20, "l", ""), "out1": (60, -20, "r", ""), "out2": (60, 20, "r", ""),
            "straight": (-20, 60, "b", ""), "cross": (20, 60, "b", ""), "vss": (0, 60, "b", "")}
    lines = [(-40, -40, 40, -40), (40, -40, 40, 40), (40, 40, -40, 40), (-40, 40, -40, -40),
             (-60, -20, -40, -20), (-60, 20, -40, 20), (40, -20, 60, -20), (40, 20, 60, 20),
             (-20, 40, -20, 60), (0, 40, 0, 60), (20, 40, 20, 60),
             (-40, -20, -24, -20), (-40, 20, -24, 20), (24, -20, 40, -20), (24, 20, 40, 20), (-24, -20, 24, 20), (-24, 20, 24, -20)]
    symbol("chopper", ports, pins, lines, [("@name", -40, -62, 0.2)])
    return s


# ---------------------------------------------------------------- chopped OTA (front end)
def ota_sw():
    ports = [("inp", "in"), ("inn", "in"), ("out", "out"), ("tail", IO), ("vss", IO), ("chop", "in"), ("chopb", "in")]
    s = Sch("ota_sw", ports)
    # the tail current comes from a mirror leg on the parent sheet
    s.wire(s.port("tail", -100, -330, flip=1), (0, -330), (0, -240)); s.wire((-200, -240), (200, -240))
    mp1 = s.fet(PL, "Mp1", -200, -190, 20, 2); mp2 = s.fet(PL, "Mp2", 200, -190, 20, 2, gate="r")
    md = s.fet(PL, "Mdum", 0, -190, 10, 2, mult=2)
    for m in (mp1, mp2, md): s.wire((m["S"][0], -240), m["S"]); bulk_to_source(s, m)
    s.wire(md["G"], (-40, -240)); s.wire(md["D"], (40, -160), (40, -240))
    # loads and output chopper
    mn1 = s.fet(NL, "Mn1", -200, 330, 8, 2, gate="r"); mn2 = s.fet(NL, "Mn2", 200, 330, 8, 2)
    xo = s.sub("chopper", "xco", 0, 70, rot=1)
    s.wire(mp1["D"], (-200, -60), mn1["D"]); s.wire((-200, -60), (xo["in2"][0], -60), xo["in2"]); s.netname("d1", -120, -60)
    s.wire(mp2["D"], (200, -60), mn2["D"]); s.wire((200, -60), (xo["in1"][0], -60), xo["in1"]); s.netname("d2", 120, -60)
    s.wire(mn1["G"], (xo["out2"][0], 330), mn2["G"]); s.wire(xo["out2"], (xo["out2"][0], 330)); s.netname("ng", 90, 330)
    s.wire(xo["out1"], (xo["out1"][0], 200), s.port("out", 480, 200))
    for m in (mn1, mn2): s.wire(m["S"], (m["S"][0], 420)); bulk_to_source(s, m)
    s.wire(s.port("vss", -640, 420, flip=1), (200, 420))
    s.wire(xo["straight"], (-340, xo["straight"][1]), (-340, 480))
    s.wire(xo["vss"], (-300, xo["vss"][1]), (-300, 420))
    s.wire(xo["cross"], (-260, xo["cross"][1]), (-260, 520))
    # input chopper
    xi = s.sub("chopper", "xci", -420, -210)
    s.wire(s.port("inn", -640, -230), xi["in1"]); s.wire(s.port("inp", -640, -190), xi["in2"])
    s.wire(xi["out2"], mp1["G"]); s.netname("g1", -300, -190)
    s.wire(xi["out1"], (-320, -230), (-320, -260), (280, -260), (280, -190), mp2["G"]); s.netname("g2", 150, -260)
    s.wire(xi["straight"], (xi["straight"][0], 480)); s.wire(xi["vss"], (xi["vss"][0], 420)); s.wire(xi["cross"], (xi["cross"][0], 520))
    s.wire(s.port("chopb", -640, 480), (-340, 480)); s.wire(s.port("chop", -640, 520), (-260, 520))
    s.text("Chopped OTA core (tail current source is on the front-end sheet)", -640, -460, 0.5)
    s.text("chopb = 1: phase a (inp on Mp1, Mn1 is the diode, out = d2)\nchop = 1:  phase b (inputs and load roles exchanged)", -640, 580, 0.3)
    s.text("input chopper", -480, -300, 0.25, 8); s.text("output chopper", 60, 60, 0.25, 8); s.text("well dummies", -60, -130, 0.2, 8)
    pins = {"inp": (-100, -40, "l"), "inn": (-100, 40, "l"), "out": (140, 0, "r"), "tail": (0, -100, "t"),
            "chopb": (-40, 100, "b"), "vss": (0, 100, "b"), "chop": (40, 100, "b")}
    tri(ports, pins, "ota_sw")
    return s


# ---------------------------------------------------------------- plain 5-T OTA (modulator)
def ota5(name="ota5", pw=40, lw=32, nt=16, title="5-transistor OTA (integrator and dummy-node buffer)"):
    ports = [("inp", "in"), ("inn", "in"), ("out", "out"), ("vdd", IO), ("vss", IO), ("vbp", "in")]
    s = Sch(name, ports)
    s.wire(s.port("vdd", -400, -460, flip=1), (0, -460))
    t = s.fet(PL, "T", 0, -310, 8, 2, mult=nt)          # tail: nt units from the vbt rail, no source resistor
    s.wire(t["S"], (0, -460)); bulk_to_source(s, t); s.wire(t["D"], (0, -160))
    s.wire(s.port("vbp", -400, -310), t["G"])
    s.wire((-200, -160), (200, -160)); s.netname("tail", 130, -160)
    mp1 = s.fet(PL, "Mp1", -200, -110, pw, 1); mp2 = s.fet(PL, "Mp2", 200, -110, pw, 1, gate="r")
    md = s.fet(PL, "Mdum", 0, -110, pw / 2, 1, mult=2)
    for m in (mp1, mp2, md): s.wire((m["S"][0], -160), m["S"]); bulk_to_source(s, m)
    s.wire(md["G"], (-40, -160)); s.wire(md["D"], (40, -80), (40, -160))
    s.wire(s.port("inp", -400, -110), mp1["G"]); s.wire(s.port("inn", 400, -110, flip=1), mp2["G"])
    mn1 = s.fet(NL, "Mn1", -200, 150, lw, 2, gate="r"); mn2 = s.fet(NL, "Mn2", 200, 150, lw, 2)
    s.wire(mp1["D"], (-200, 60), mn1["D"]); s.wire((-200, 60), (-100, 60), (-100, 150))
    s.wire(mn1["G"], (-100, 150), mn2["G"])
    s.wire(mp2["D"], (200, 20), mn2["D"]); s.wire((200, 20), s.port("out", 400, 20))
    for m in (mn1, mn2): s.wire(m["S"], (m["S"][0], 240)); bulk_to_source(s, m)
    s.wire(s.port("vss", -400, 240, flip=1), (200, 240))
    s.text(title, -400, -560, 0.5)
    s.text("well dummies", -60, -50, 0.2, 8)
    pins = {"inn": (-100, -40, "l"), "inp": (-100, 40, "l"), "out": (140, 0, "r"), "vbp": (-40, -100, "t"), "vdd": (0, -100, "t"), "vss": (0, 100, "b")}
    tri(ports, pins, name, plus_top=False)
    return s


def ota5c():
    return ota5("ota5c", pw=20, lw=16, nt=4, title="5-transistor OTA, half size (comparator first stage)")


# ---------------------------------------------------------------- helpers for mirror legs
def pleg(s, rname, mname, x, L_r, W, L, gate, yv):
    """vdd rail - degeneration resistor - PMOS. Returns the transistor."""
    sg = 1 if gate == "l" else -1
    r = s.res(rname, x, yv + 70, "0p69", L_r, flip=(gate == "r")); s.label("vss", *r["B"], flip=(gate == "r"))
    m = s.fet(PL, mname, x, yv + 150, W, L, gate=gate)
    s.wire((x, yv), r["P"]); s.wire(r["M"], m["S"]); s.wire(m["B"], (x + 20 * sg, yv + 150), (x + 20 * sg, yv))
    return m


def nleg(s, mname, rname, x, y, L_r, W, L, gate, ys, yr=None):
    """NMOS - degeneration resistor - vss rail; bulk and resistor substrate wired to the rail."""
    sg = 1 if gate == "l" else -1
    m = s.fet(NL, mname, x, y, W, L, gate=gate)
    r = s.res(rname, x, yr or y + 110, "0p69", L_r, flip=(gate == "r"))
    s.wire(m["S"], r["P"]); s.wire(r["M"], (x, ys)); s.wire(r["B"], (r["B"][0], ys)); s.wire(m["B"], (x + 60 * sg, y), (x + 60 * sg, ys))
    return m


def pnp(s, name, x, ys, m=1):
    q = s.pnp(name, x, ys - 100, m)
    s.wire(q["collector"], (x, ys)); s.wire(q["base"], (q["base"][0], ys))
    return q


# ---------------------------------------------------------------- front end
def tsense_fe():
    ports = [("vdd", IO), ("vss", IO), ("iptat_o", "out"), ("ictat_o", "out"), ("vg", "out"), ("vbt", "out"), ("chop", "in"), ("chopb", "in")]
    s = Sch("tsense_fe", ports)
    yv, ys, yg, yg2, ybt, ycb, yc = -800, 720, -540, -580, -600, 800, 840
    yf = yv + 150
    s.wire(s.port("vdd", -1940, yv, flip=1), (1440, yv)); s.wire(s.port("vss", -1940, ys, flip=1), (920, ys))
    leg = lambda n, x, g="l": pleg(s, f"Rs{n}", n, x, 100, 4, 4, g, yv)
    stub = lambda m, y: s.wire(m["G"], (m["G"][0], y))
    # --- start-up
    mx = s.fet(P, "Mx", -1600, yf, 0.42, 20); s.wire(mx["S"], (-1600, yv)); bulk_to_source(s, mx); s.wire(mx["G"], (-1640, yf), (-1640, ys))
    mys = leg("Mys", -1420); stub(mys, yg)
    mnd = s.fet(N, "Mnd", -1420, 620, 1, 2); mx2 = s.fet(N, "Mx2", -1600, 620, 1, 2, mult=8, gate="r")
    msu = s.fet(N, "Msu", -1240, -100, 0.42, 1)
    s.wire(mys["D"], (-1420, 540), mnd["D"]); s.wire(mx2["G"], (-1510, 620), mnd["G"]); s.wire((-1510, 620), (-1510, 540), (-1420, 540)); s.netname("z", -1420, 200, rot=3)
    s.wire(mx["D"], (-1600, -100), mx2["D"]); s.wire((-1600, -100), msu["G"]); s.netname("x", -1520, -100)
    for m in (mnd, mx2, msu): s.wire(m["S"], (m["S"][0], ys)); bulk_to_source(s, m)
    s.wire(msu["D"], (-1240, yg))
    # --- tail bias: an I_PTAT copy into a PMOS diode without source resistor (vbt)
    mnt = s.fet(N, "Mnt", -1780, 620, 1, 2, gate="r"); s.wire(mnt["S"], (-1780, ys)); bulk_to_source(s, mnt)
    s.wire(mnt["G"], (mnt["G"][0], 540), (-1510, 540))
    mpt = s.fet(PL, "Mpt", -1780, yf, 8, 2); s.wire(mpt["S"], (-1780, yv)); bulk_to_source(s, mpt)
    s.wire(mpt["G"], (mpt["G"][0], ybt)); s.wire(mpt["D"], (-1780, ybt), mnt["D"])

    def tail(n, x, L):
        m = s.fet(PL, n, x, yf, 8, L); s.wire(m["S"], (x, yv)); bulk_to_source(s, m); s.wire(m["G"], (m["G"][0], ybt))
        return m
    # --- PTAT core
    m1 = leg("M1", -1180); m2 = leg("M2", -1000); stub(m1, yg); stub(m2, yg)
    xd = s.sub("chopper", "xdem", -880, -400)
    s.wire(m2["D"], (-1000, xd["in1"][1]), xd["in1"]); s.wire(m1["D"], (-1180, xd["in2"][1]), xd["in2"])
    s.netname("dm1", -1100, xd["in2"][1]); s.netname("dm2", -1000, -480, rot=3)
    s.wire(xd["straight"], (xd["straight"][0], ycb)); s.wire(xd["vss"], (xd["vss"][0], ys)); s.wire(xd["cross"], (xd["cross"][0], yc))
    q1 = pnp(s, "Q1", -780, ys); q2 = pnp(s, "Q2", -600, ys, m=8)
    s.wire(xd["out2"], (-780, xd["out2"][1]), (-780, -180), q1["emitter"]); s.netname("a", -780, 100, rot=3)
    r1 = s.res("R10", -600, 400, "2p85", 98)
    s.wire(xd["out1"], (-600, xd["out1"][1]), (-600, -100), r1["P"]); s.wire(r1["M"], q2["emitter"]); s.netname("b", -600, 100, rot=3); s.netname("c", -600, 500, rot=3)
    s.wire(r1["B"], (-680, 400), (-680, ys))
    xa = s.sub("ota_sw", "xa1", -380, -140); mt1 = tail("Mt1", -380, 2); s.wire(mt1["D"], xa["tail"])
    s.wire((-780, -180), xa["inp"]); s.wire((-600, -100), xa["inn"])
    md1 = leg("Md1", -140); stub(md1, yg)
    mdr = nleg(s, "Mdrv1", "Rd1", -140, -140, 1, 16, 2, "l", ys, yr=100)
    s.wire(md1["D"], (-140, yg), mdr["D"])
    s.wire(xa["out"], (-210, -140), mdr["G"]); s.netname("vn1", -225, -140)
    c1 = s.cap("Cc1", -210, 300, 20, 20, MF=4); s.wire((-210, -140), c1["c0"]); s.wire(c1["c1"], (-210, ys))
    # --- VBE to current
    m3 = leg("M3", 20); stub(m3, yg); q3 = pnp(s, "Q3", 20, ys)
    s.wire(m3["D"], (20, -360), q3["emitter"]); s.netname("e3", 20, 100, rot=3)
    m4 = leg("M4", 360, "r"); stub(m4, yg2)
    s.wire(m4["D"], (360, -280), (360, -240)); s.netname("f", 440, -280)
    prev = None
    for k in range(12):
        r = s.res(f"R2{k}", 360, -210 + 80 * k, "2p85", 98)
        if prev: s.wire(prev["M"], r["P"]); s.wire(prev["B"], r["B"])
        prev = r
    s.wire(prev["M"], (360, ys)); s.wire(prev["B"], (prev["B"][0], ys))
    xb = s.sub("ota_sw", "xa2", 620, -320); mt2 = tail("Mt2", 620, 3); s.wire(mt2["D"], xb["tail"])
    s.wire((20, -360), xb["inp"]); s.wire((360, -280), xb["inn"])
    md2 = leg("Md2", 860); stub(md2, yg2)
    mdr2 = nleg(s, "Mdrv2", "Rd2", 860, -320, 52, 32, 1, "l", ys, yr=100)
    s.wire(md2["D"], (860, yg2), mdr2["D"])
    s.wire(xb["out"], (790, -320), mdr2["G"]); s.netname("vn2", 775, -320)
    c2 = s.cap("Cc2", 790, 300, 25, 25, MF=4); s.wire((790, -320), c2["c0"]); s.wire(c2["c1"], (790, ys))
    for x in (xa, xb):
        s.wire(x["vss"], (x["vss"][0], ys))
        s.wire(x["chopb"], (x["chopb"][0], ycb)); s.wire(x["chop"], (x["chop"][0], yc))
    # --- output mirrors
    moc = leg("Moc", 1100); stub(moc, yg2); mop = leg("Mop", 1440, "r"); stub(mop, yg)
    s.wire(moc["D"], (1100, -400), s.port("ictat_o", 1660, -400)); s.wire(mop["D"], (1440, -480), s.port("iptat_o", 1660, -480))
    s.wire((-1460, yg), s.port("vg", 1660, yg)); s.netname("vg", -300, yg)
    s.wire((mpt["G"][0], ybt), s.port("vbt", 1660, ybt)); s.netname("vbt", -1300, ybt)
    s.wire((400, yg2), (1060, yg2)); s.netname("vg2", 720, yg2)
    s.wire(s.port("chopb", -1940, ycb), (xb["chopb"][0], ycb)); s.wire(s.port("chop", -1940, yc), (xb["chop"][0], yc))
    s.text("Temperature-sensor front end:  I_PTAT = dVBE / R1,   I_CTAT = VBE / R2", -1940, -960, 0.6)
    for t, x in (("tail bias", -1900), ("start-up", -1640), ("PTAT core  (Q2 = 8 x Q1, DEM by chop)", -1220), ("loop amplifier 1", -480), ("VBE to current  (R2 = 12 x R1)", -20), ("loop amplifier 2", 520), ("output mirrors", 1060)):
        s.text(t, x, -880, 0.35, 8)
    pins = {"vdd": (0, -140, "t"), "chopb": (-60, 140, "b"), "chop": (-20, 140, "b"), "vss": (60, 140, "b"),
            "vbt": (140, -100, "r"), "vg": (140, -60, "r"), "iptat_o": (140, 0, "r"), "ictat_o": (140, 60, "r")}
    box(ports, pins, "tsense_fe", 120, 120, [("Bandgap", -50, -40, 0.3), ("front end", -55, -10, 0.3), ("@symname", -55, 30, 0.2)])
    return s


# ---------------------------------------------------------------- modulator
def tsense_sdm():
    ports = [("vdd", IO), ("vss", IO), ("ip_in", IO), ("ic_in", IO), ("vg", "in"), ("vbt", "in"), ("bs", "in"), ("chop", "in"), ("chopb", "in"), ("comp", "out")]
    s = Sch("tsense_sdm", ports)
    yv, ys, yg, ybt = -700, 760, -440, -500
    yf = yv + 150
    ycb, yc, ybb, yb = 840, 880, 920, 960
    s.wire(s.port("vdd", -1640, yv, flip=1), (1840, yv)); s.wire(s.port("vss", -1640, ys, flip=1), (1840, ys))

    def inverter(x, y, pn, nn, L, pw=2, nw=1):
        p = s.fet(P, pn, x, y - 100, pw, L); n = s.fet(N, nn, x, y + 100, nw, L)
        s.wire(p["S"], (x, yv)); s.wire(n["S"], (x, ys)); bulk_to_source(s, p); bulk_to_source(s, n)
        s.wire(p["D"], (x, y), n["D"]); s.wire(p["G"], (x - 40, y), n["G"])
        return (x - 40, y), (x, y)
    # --- bs inverter and control buses
    gi, go = inverter(-1400, 0, "Mbp", "Mbi", 0.15)
    xs = s.sub("chopper", "xsteer", -500, -100)
    s.wire(s.port("bs", -1640, yb), (-1500, yb), (xs["cross"][0], yb), xs["cross"]); s.wire((-1500, yb), (-1500, 0), gi)
    s.wire(go, (-1320, 0), (-1320, ybb), (xs["straight"][0], ybb), xs["straight"]); s.netname("bsb", -1000, ybb)
    s.wire(xs["vss"], (xs["vss"][0], ys))
    # --- I_CTAT sink mirror with DEM
    xd = s.sub("chopper", "xdem", -910, 200, rot=3, flip=1)
    mna = nleg(s, "Mna", "Rsna", -1000, 480, 100, 4, 4, "r", ys); mnb = nleg(s, "Mnb", "Rsnb", -820, 480, 100, 4, 4, "l", ys)
    s.wire(s.port("ic_in", -1250, 60), (-1100, 60), (xd["in1"][0], 60), xd["in1"])
    s.wire((-1100, 60), (-1100, 400), (-910, 400), (-910, 480)); s.wire(mna["G"], (-910, 480), mnb["G"])
    s.wire(xd["out1"], (xd["out1"][0], 300), (-1000, 300), mna["D"]); s.wire(xd["out2"], (xd["out2"][0], 300), (-820, 300), mnb["D"])
    s.netname("da", -1000, 370, rot=3); s.netname("db", -820, 370, rot=3)
    s.wire(xd["in2"], (xd["in2"][0], xs["in2"][1]), xs["in2"]); s.netname("nn", -700, xs["in2"][1])
    ctl = sorted([("straight", ycb), ("vss", ys), ("cross", yc)], key=lambda c: xd[c[0]][1])
    for (n, yend), xt in zip(ctl, (-680, -700, -720)): s.wire(xd[n], (xt, xd[n][1]), (xt, yend))
    xcb, xc = [xt for (n, _), xt in zip(ctl, (-680, -700, -720)) if n == "straight"][0], [xt for (n, _), xt in zip(ctl, (-680, -700, -720)) if n == "cross"][0]
    s.wire(s.port("chopb", -1250, ycb), (xcb, ycb)); s.wire(s.port("chop", -1250, yc), (xc, yc))
    # --- steering
    s.wire(s.port("ip_in", -1250, xs["in1"][1]), xs["in1"])
    # --- dummy-node buffer
    xb = s.sub("ota5", "xbuf", -160, 140)
    s.wire(xs["out2"], (-400, xs["out2"][1]), (-400, 20), (-400, xb["inn"][1]), xb["inn"]); s.netname("d", -340, xb["inn"][1])
    s.wire(xb["out"], (20, 140), (20, 20), (-400, 20))
    cd = s.cap("Cd", 20, 430, 20, 20); s.wire((20, 140), cd["c0"]); s.wire(cd["c1"], (20, ys))
    # --- common-mode reference
    mcm = pleg(s, "RsMcm0", "Mcm0", 140, 100, 4, 4, "l", yv); s.wire(mcm["G"], (mcm["G"][0], yg))
    q4 = pnp(s, "Q4", 140, ys)
    s.wire(mcm["D"], (140, -40), (140, 60), (140, 300), q4["emitter"]); s.netname("vcm", 140, 450, rot=3)
    s.wire((140, 300), (-300, 300), (-300, xb["inp"][1]), xb["inp"])
    # --- integrator
    xi = s.sub("ota5", "xint", 420, -80)
    s.wire(xs["out1"], (260, xs["out1"][1]), xi["inn"]); s.netname("s", -100, xs["out1"][1])
    s.wire((140, -40), xi["inp"])
    ci = s.cap("Cint", 500, -300, 21, 21, MF=9, horiz=True)
    s.wire((260, xi["inn"][1]), (260, -300), ci["c0"]); s.wire(xi["out"], (620, -80)); s.wire((620, -80), (620, -300), ci["c1"]); s.netname("vint", 700, -80)
    for x in (xb, xi):
        s.wire(x["vbp"], (x["vbp"][0], ybt)); s.wire(x["vdd"], (x["vdd"][0], yv)); s.wire(x["vss"], (x["vss"][0], ys))
    # --- comparator: half-size OTA, then a common-source stage with a current-source load
    xc = s.sub("ota5c", "xcmp", 1020, -80)
    s.wire((620, -80), (800, -80), (800, xc["inp"][1]), xc["inp"])
    s.wire((140, 60), (860, 60), (860, xc["inn"][1]), xc["inn"])
    s.wire(xc["vbp"], (xc["vbp"][0], ybt)); s.wire(xc["vdd"], (xc["vdd"][0], yv)); s.wire(xc["vss"], (xc["vss"][0], ys))
    mc5 = s.fet(NL, "Mc5", 1340, -80, 16, 2); s.wire(mc5["S"], (1340, ys)); bulk_to_source(s, mc5)
    s.wire(xc["out"], mc5["G"]); s.netname("o1", 1230, -80)
    mc6 = s.fet(PL, "Mc6", 1340, -350, 8, 2, mult=2); s.wire(mc6["S"], (1340, yv)); bulk_to_source(s, mc6)
    s.wire(mc6["G"], (mc6["G"][0], ybt)); s.wire(mc6["D"], (1340, -200), mc5["D"])
    s.wire(s.port("vbt", -1250, ybt), (mc6["G"][0], ybt)); s.netname("vbt", -600, ybt)
    s.wire(s.port("vg", -1250, yg), (mcm["G"][0], yg))
    # --- output inverters
    g1, o1 = inverter(1640, -200, "Mi1p", "Mi1n", 0.5); g2, o2 = inverter(1840, -200, "Mi2p", "Mi2n", 0.15)
    s.wire((1340, -200), g1); s.netname("o2", 1500, -200); s.wire(o1, g2); s.netname("o3", 1720, -200); s.wire(o2, s.port("comp", 2000, -200))
    s.text("First-order charge-balancing sigma-delta modulator", -1640, -860, 0.6)
    s.text("bs = 0: I_PTAT into the integrator (s), I_CTAT sink on the dummy node (d).   bs = 1: the reverse.", -1640, -800, 0.3)
    for t, x, y in (("bs inverter", -1480, -240), ("I_CTAT sink mirror (DEM by chop)", -1120, 110), ("current steering", -580, -180), ("dummy-node buffer", -280, 250),
                    ("common-mode ref.", 170, 560), ("integrator", 330, 30), ("comparator", 950, 80), ("second stage", 1380, -80), ("output buffers", 1640, 20)):
        s.text(t, x, y, 0.3, 8)
    pins = {"vdd": (0, -140, "t"), "vbt": (-140, -100, "l"), "vg": (-140, -60, "l"), "ip_in": (-140, 0, "l"), "ic_in": (-140, 60, "l"),
            "chopb": (-80, 140, "b"), "chop": (-40, 140, "b"), "bs": (0, 140, "b"), "vss": (80, 140, "b"), "comp": (140, 0, "r")}
    box(ports, pins, "tsense_sdm", 120, 120, [("Sigma-delta", -40, -40, 0.3), ("modulator", -35, -10, 0.3), ("@symname", -40, 30, 0.2)])
    return s


# ---------------------------------------------------------------- layout dummies on the supplies
def tsense_dummies():
    ports = [("vdd", IO), ("vss", IO)]
    s = Sch("tsense_dummies", ports)
    s.wire(s.port("vdd", -760, -200, flip=1), (-560, -200)); s.wire(s.port("vss", -760, 200, flip=1), (490, 200))
    p = s.fet(PL, "Mdp", -600, -100, 2, 4, mult=6)
    s.wire(p["S"], (-600, -200)); bulk_to_source(s, p); s.wire(p["G"], (-640, -200)); s.wire(p["D"], (-560, -70), (-560, -200))
    for k, (x, W, L, m) in enumerate(((-400, 2, 4, 4), (-100, 4, 2, 18))):
        n = s.fet(NL, f"Mdn{k}", x, 100, W, L, mult=m)
        s.wire(n["S"], (x, 200)); bulk_to_source(s, n); s.wire(n["G"], (x - 40, 200)); s.wire(n["D"], (x + 40, 70), (x + 40, 200))
    q = pnp(s, "Qd", 60, 200, m=14); s.wire(q["emitter"], (100, 70), (100, 200))
    for k, (x, kind, L) in enumerate(((220, "0p69", 100), (460, "2p85", 98))):
        r = s.res(f"Rd{k}", x, 100, kind, L); r.attrs["mult"] = 2
        s.wire(r["P"], (x + 30, 70), (x + 30, 200)); s.wire(r["M"], (x, 200)); s.wire(r["B"], (x - 20, 200))
    s.text("Layout dummies tied to the supplies (array edges of the matched groups)", -760, -320, 0.5)
    box(ports, {"vdd": (0, -140, "t"), "vss": (0, 140, "b")}, "tsense_dummies", 80, 120, [("Layout", -35, -30, 0.3), ("dummies", -45, 0, 0.3)])
    return s


# ---------------------------------------------------------------- top level
def tsense_analog():
    ports = [("vdd", IO), ("vss", IO), ("chop", "in"), ("bs", "in"), ("comp", "out")]
    s = Sch("tsense_analog", ports)
    yv, ys = -300, 300
    rf = s.res("Rflt", -800, yv, "5p73", 1.05, horiz=True)
    s.wire(s.port("vdd", -940, yv, flip=1), rf["P"]); s.wire(rf["M"], (1240, yv)); s.wire(rf["B"], (-800, ys)); s.netname("vdda", -100, yv)
    s.wire(s.port("vss", -940, ys, flip=1), (1240, ys))
    for k, (x, W, m) in enumerate(((-640, 75, 8), (-520, 60, 2), (-400, 45, 2))):
        c = s.fet(N, f"Cdec{k}", x, 0, W, 8, mult=m)
        s.wire(c["G"], (x - 40, yv)); s.wire(c["S"], (x, ys)); bulk_to_source(s, c); s.wire(c["D"], (x + 40, -30), (x + 40, ys))
    p = s.fet(P, "Mcbp", -200, -100, 2, 0.15); n = s.fet(N, "Mcbn", -200, 100, 1, 0.15)
    s.wire(p["S"], (-200, yv)); s.wire(n["S"], (-200, ys)); bulk_to_source(s, p); bulk_to_source(s, n)
    s.wire(p["D"], (-200, 0), n["D"]); s.wire(p["G"], (-240, 0), n["G"])
    fe = s.sub("tsense_fe", "xfe", 200, 0); sd = s.sub("tsense_sdm", "xsdm", 700, 0); du = s.sub("tsense_dummies", "xdum", 1240, 0)
    for x in (fe, sd, du): s.wire(x["vdd"], (x["vdd"][0], yv)); s.wire(x["vss"], (x["vss"][0], ys))
    s.wire(fe["vbt"], sd["vbt"]); s.wire(fe["vg"], sd["vg"]); s.wire(fe["iptat_o"], sd["ip_in"]); s.wire(fe["ictat_o"], sd["ic_in"])
    s.netname("vbt", 450, -100); s.netname("vg", 450, -60); s.netname("iptat_o", 450, 0); s.netname("ictat_o", 450, 60)
    s.wire((-200, 0), (-140, 0), (-140, 380), (fe["chopb"][0], 380), (sd["chopb"][0], 380), sd["chopb"]); s.wire((fe["chopb"][0], 380), fe["chopb"]); s.netname("chopb", 0, 380)
    s.wire(s.port("chop", -940, 420), (-300, 420), (fe["chop"][0], 420), (sd["chop"][0], 420), sd["chop"]); s.wire((fe["chop"][0], 420), fe["chop"])
    s.wire((-300, 420), (-300, 0), (-240, 0))
    s.wire(s.port("bs", -940, 460), (sd["bs"][0], 460), sd["bs"])
    s.wire(sd["comp"], s.port("comp", 960, 0))
    s.text("Temperature sensor, analog part (tsense_analog)", -940, -480, 0.6)
    s.text("All analog circuits run from vdda = vdd through 400 ohm and 51 pF. The digital macro (tsense_digital) drives chop and bs and counts comp.", -940, -420, 0.3)
    for t, x, y in (("supply filter", -945, -250), ("gate decoupling 51 pF", -700, -345), ("chop inverter", -330, -150)):
        s.text(t, x, y, 0.3, 8)
    return s


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    bad = 0; boxes = []
    for f in (chopper, ota_sw, ota5, ota5c, tsense_dummies, tsense_fe, tsense_sdm, tsense_analog):
        s = f(); n = s.write(); bad += n; boxes.append(f"{s.name} " + " ".join(map(str, s.bbox)))
        labels = sum(1 for i in s.inst if i.sym == "devices/lab_pin.sym")
        print(f"{s.name:16s} devices {sum(1 for i in s.inst if 'sky130' in i.sym):3d}  blocks {sum(1 for i in s.inst if '/' not in i.sym):2d}  wires {len(s.wires):3d}  labels {labels:2d}  problems {n}")
    (OUT / "img").mkdir(exist_ok=True); (OUT / "img" / "bbox.txt").write_text("\n".join(boxes) + "\n")
    sys.exit(1 if bad else 0)
