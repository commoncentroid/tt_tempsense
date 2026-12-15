"""Small row placer + channel router that writes magic .mag files for sky130A.

Units: magic internal units for sky130A (.mag 'magscale 1 2') = 5 nm, i.e. 200 per um.
Style: devices sit in rows. Every terminal leaves its device on a vertical metal2 stub into the routing
channel above or below its row; each net has one horizontal metal3 track per channel half it touches;
tracks of one net are joined by a vertical metal4 trunk to the right of the rows.
"""
import hashlib, os, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PDK = "/opt/pdk/share/pdk/sky130A"
MAGRC = f"{PDK}/libs.tech/magic/sky130A.magicrc"
ENV = {**os.environ, "PATH": "/opt/eda/bin:" + os.environ["PATH"], "PDK_ROOT": "/opt/pdk/share/pdk"}
DEVDIR = ROOT / "mag" / "dev"
U = 200                       # units per um
PITCH, TW, SW_ = 140, 70, 56  # track pitch, track/trunk width, stub width
EDGE = 200                    # edge-pin stubs stick out this far left of x = 0
MARG = 150                    # row edge to first track centre


def magic(tcl, cwd, timeout=600):
    f = Path(cwd) / "_run.tcl"; f.write_text(tcl + "\nquit -noprompt\n")
    r = subprocess.run(["magic", "-dnull", "-noconsole", "-rcfile", MAGRC, str(f)], cwd=cwd, env=ENV,
                       capture_output=True, text=True, timeout=timeout)
    return r.stdout + r.stderr


class Cell:
    """A generated device cell: name, bounding box, port points and the metal1 shape under each port."""
    def __init__(self, name, path):
        self.name = name
        txt = Path(path).read_text().splitlines()
        layer, self.ports, m1, allr, self.li, core = None, {}, [], [], [], []
        for ln in txt:
            if ln.startswith("<<"):
                layer = ln.split()[1]; continue
            p = ln.split()
            if p and p[0] == "rect":
                r = tuple(map(int, p[1:5]))
                if layer != "checkpaint":
                    allr.append(r)
                    if layer not in ("nwell", "pwell"):
                        core.append(r)
                if layer in ("metal1", "viali"):
                    m1.append(r)
                if layer == "locali":
                    self.li.append(r)
            if p and p[0] in ("rlabel", "flabel"):
                i = 2 if p[0] == "rlabel" else 3
                x1, y1, x2, y2 = map(int, p[i:i + 4])
                self.ports[p[-1]] = ((x1 + x2) // 2, (y1 + y2) // 2)
        self.box = (min(r[0] for r in allr), min(r[1] for r in allr), max(r[2] for r in allr), max(r[3] for r in allr))
        self.m1 = m1
        self.core = tuple(f(r[i] for r in core) for i, f in enumerate((min, min, max, max)))

    def m1_at(self, x, y):
        """Bounding box of the connected metal1 shape containing (x, y)."""
        grp = [r for r in self.m1 if r[0] <= x <= r[2] and r[1] <= y <= r[3]]
        if not grp:
            raise ValueError(f"{self.name}: no metal1 at {x},{y}")
        rest = [r for r in self.m1 if r not in grp]; grew = True
        while grew:
            grew = False
            for r in rest[:]:
                if any(r[0] <= g[2] and g[0] <= r[2] and r[1] <= g[3] and g[1] <= r[3] for g in grp):
                    grp.append(r); rest.remove(r); grew = True
        return (min(r[0] for r in grp), min(r[1] for r in grp), max(r[2] for r in grp), max(r[3] for r in grp))


_cache = {}


def device(dev, **params):
    """Generate (or reuse) a PDK device cell with magic's generator. Returns a Cell."""
    args = " ".join(f"{k} {v}" for k, v in params.items())
    key = hashlib.md5(f"{dev} {args}".encode()).hexdigest()[:10]
    if key in _cache:
        return _cache[key]
    DEVDIR.mkdir(parents=True, exist_ok=True)
    w = DEVDIR / f"w_{key}.mag"
    if not w.exists():
        magic(f"drc off\nload w_{key}\nbox 0 0 0 0\nmagic::gencell sky130::sky130_fd_pr__{dev} x1 {args}\nwriteall force", DEVDIR)
    name = re.search(r"^use (\S+)", w.read_text(), re.M).group(1)
    f = DEVDIR / f"{name}.mag"
    if not f.exists():
        f = Path(f"{PDK}/libs.ref/sky130_fd_pr/mag/{name}.mag")
    c = Cell(name, f); c.kind = dev; c.params = params; c.lib = "libs.ref" in str(f)
    t = f.read_text()
    # a single 0.69 um resistor needs a wider implant (rpm.1, 1.27 um). The 2 kohm/sq resistors use URPM (GDS 79/20), not RPM
    # (86/20): magic's own check accepts either hint, the Tiny Tapeout KLayout deck checks the real URPM shape.
    if "MASKHINTS_RPM" in t and not c.lib:
        t = t.replace("string MASKHINTS_RPM", "string MASKHINTS_URPM"); f.write_text(t)
    if "res_xhigh_po_0p69" in dev and "MASKHINTS_URPM" not in t and "R1" in c.ports:
        yt = c.ports["R1"][1] + 80
        f.write_text(t.replace("<< properties >>", f"<< properties >>\nstring MASKHINTS_URPM -140 {-yt} 140 {yt}"))
    _cache[key] = c
    return c


def _fet(dev, w, l, nf, lvt, ring):
    g = dict(guard=1, viagb=100, viagt=100) if ring else dict(guard=0)
    return device(dev + ("_lvt" if lvt else ""), w=w, l=l, nf=nf, **g, botc=int(float(l) >= 0.4))


def nfet(w, l, nf=1, lvt=True, ring=True): return _fet("nfet_01v8", w, l, nf, lvt, ring)
def pfet(w, l, nf=1, lvt=True, ring=True): return _fet("pfet_01v8", w, l, nf, lvt, ring)
def mim(w): return device("cap_mim_m3_1", w=w, l=w)
def pnp(): return device("pnp_05v5_W3p40L3p40", nx=1, ny=1)
def rpoly(l, kind="0p69"): return device(f"res_xhigh_po_{kind}", l=l, guard=1, viagb=100)


class Inst:
    """A placed device. nets maps port -> net. Ports: FET D G S B; resistor R1 R2 B; capacitor C1 (top) C2; PNP E B C."""
    def __init__(self, name, cell, nets, up=None):
        self.name, self.cell, self.nets = name, cell, nets
        k = cell.kind; fet = "fet" in k
        dflt = {"G"} if fet else {"R1"} if "res" in k else {"E", "B", "C"} if "pnp" in k else set()
        self.up = set(up) if up is not None else dflt
        self.gap = 280 if "pfet" in k else 300 if "cap" in k else 140
        self.bside = 1
        if fet:
            sd = {"S", "D"} & self.up
            if len(sd) < 2:
                self.up.add("B")
            self.bside = -1 if sd == {"S"} else 1
        b = cell.box
        self.box = (b[0] - 430, b[1] - 120, b[2] + 190, b[3] + 120) if "cap" in k else b

    def placements(self):
        return [(self.cell, self.name, 0, 0)]

    def _via1(self, x, y, hmax=80, wide=False):
        b = self.cell.m1_at(max(-79, min(79, x)) if abs(x) == 85 else x, y); yc = (b[1] + b[3]) // 2
        hh = max(26, min(hmax, (b[3] - b[1]) // 2 - 4))
        m1 = ("metal1", x - 34, yc - hh, x + 34, yc + hh) if wide else ("metal1", x - 26, yc - hh - 8, x + 26, yc + hh + 8)
        return (x, yc - hh - 12, yc + hh + 12, [("via1", x - 26, yc - hh, x + 26, yc + hh), m1])

    def lands(self, port):
        """Landings for a port: list of (x, ylo, yhi, shapes); a metal2 column at x must cover ylo..yhi."""
        c = self.cell; k = c.kind; P = c.ports
        if "fet" in k:
            nf = int(c.params["nf"])
            if port == "B":
                x, y = P["B"]; y = -y if "B" in self.up else y
                b = c.m1_at(x, y)
                return [self._via1((b[2] - 46) * self.bside, y)]
            if nf == 1:
                xs = dict(D=[P["D"][0]], S=[P["S"][0]], G=[P["G"][0]]); gy = P["G"][1]
                assert not (getattr(self, "spread", False) and abs(P["D"][0]) < 60), f"{self.name}: too short to stack"
                if getattr(self, "spread", False) and abs(P["D"][0]) < 85:      # room for the gate stub between them
                    xs["D"], xs["S"] = [-85 if P["D"][0] < 0 else 85], [-85 if P["S"][0] < 0 else 85]
            else:
                x0, pitch, gy = P["D0"][0], P["S1"][0] - P["D0"][0], P["G0"][1]
                xs = dict(D=[x0 + i * pitch for i in range(0, nf + 1, 2)], S=[x0 + i * pitch for i in range(1, nf + 1, 2)],
                          G=[P["G0"][0] + i * pitch for i in range(nf)])
            y = (gy if "G" in self.up else -gy) if port == "G" else 0
            return [self._via1(x, y, 80 if port == "G" or abs(x) >= 90 else abs(gy) - 80, port == "G") for x in xs[port]]
        if "res" in k:
            x, y = P[port]
            if port == "B":
                x = c.m1_at(x, y)[2] - 46
            return [self._via1(x, y)]
        if "cap" in k:
            if port == "C2":
                xr = c.box[2]
                return [(xr + 90, -46, 46, [("metal3", xr - 10, -60, xr + 150, 60), ("via2", xr + 62, -28, xr + 118, 28)])]
            xl = c.box[0]
            return [(xl - 300, -46, 46, [("metal4", xl - 370, -50, xl + 300, 50), ("via3", xl - 332, -32, xl - 268, 32),
                                         ("metal3", xl - 360, -60, xl - 240, 60), ("via2", xl - 328, -28, xl - 272, 28)])]
        if "pnp" in k:
            if port == "E":
                b = c.m1_at(*P["Emitter"]); x, y = getattr(self, "ex", (b[0] + b[2]) // 2), b[3] - 60
                return [(x, y - 38, y + 38, [("via1", x - 26, y - 26, x + 26, y + 26)])]
            lab = dict(B="Base", C="Collector")[port]; lx, ly = P[lab]
            r = [r for r in c.li if r[0] <= lx <= r[2] and r[1] <= ly <= r[3]][0]
            y = (r[1] + r[3]) // 2; x = lx + (-170 if port == "B" else 170)
            return [(x, y - 38, y + 38, [("viali", x - 17, y - 17, x + 17, y + 17), ("metal1", x - 40, y - 26, x + 40, y + 26),
                                         ("via1", x - 26, y - 26, x + 26, y + 26)])]
        raise ValueError(k)


class Ring:
    """Transistors drawn without their own guard rings, inside one shared ring (and one well).
    cols: columns left to right, each [inst] (gate stub up, source/drain stubs down) or [bottom inst, top inst]
    (all stubs of the bottom one go down, all of the top one go up). Ports are 'D#i', 'G#i', 'S#i' and 'B'."""
    SP, MX, MY, BW = 60, 68, 52, 34          # device spacing, ring clearance in x and y, ring bar width

    def __init__(self, name, cols, bnet, midtap=False):
        """midtap: a tap bar between the two devices of every column (tall stacks: latch-up rule, taps within 15 um)."""
        self.name, self.cell, self.bnet = name, cols[0][0].cell, bnet
        self.SPY = 110 if midtap else self.SP
        self.pf = "pfet" in self.cell.kind
        ch = lambda it: it.cell.core[3] - it.cell.core[1]
        H = max(sum(ch(it) for it in col) + self.SPY * (len(col) - 1) for col in cols)
        self.ymid = None
        if midtap:
            hb = {ch(col[0]) for col in cols}; assert len(hb) == 1 and all(len(col) == 2 for col in cols)
            self.ymid = hb.pop() + self.SPY // 2
        self.insts, x = [], 0
        for col in cols:
            w = max(it.cell.core[2] - it.cell.core[0] for it in col)
            for j, it in enumerate(col):
                c = it.cell.core
                dx = x + (w - (c[2] - c[0])) // 2 - c[0]
                if len(col) == 1:
                    dy, it.up = (H - (c[3] - c[1])) // 2 - c[1], {"G"}
                elif j == 0:
                    dy, it.up = -c[1], set()
                    assert int(it.cell.params["botc"]), f"{it.name}: bottom device of a stack needs a bottom gate contact"
                else:
                    dy, it.up = H - c[3], {"G", "S", "D"}
                it.spread = len(col) == 2       # gate, source and drain stubs leave on the same side
                self.insts.append((it, dx, dy))
            x += w + self.SP
        self.W, self.H = x - self.SP, H
        o = self.BW + (36 if self.pf else 0)
        self.box = (-self.MX - o, -self.MY - o, self.W + self.MX + o, H + self.MY + o)
        self.nets = {f"{p}#{i}": n for i, (it, _, _) in enumerate(self.insts) for p, n in it.nets.items() if p != "B"}
        self.nets["B"] = bnet
        self.up = {f"{p}#{i}" for i, (it, _, _) in enumerate(self.insts) for p in it.up if p != "B"}
        self.gap = 280 if self.pf else 80

    def placements(self):
        return [(it.cell, it.name, dx, dy) for it, dx, dy in self.insts]

    def paint(self):
        """Ring shapes: (layer, x1, y1, x2, y2)."""
        x0, y0, x1, y1 = -self.MX, -self.MY, self.W + self.MX, self.H + self.MY; b = self.BW
        tap = "nsubdiff" if self.pf else "psubdiff"; R = []
        for l in (tap, "locali"):                # continuous ring
            R += [(l, x0 - b, y0 - b, x0, y1 + b), (l, x1, y0 - b, x1 + b, y1 + b),
                  (l, x0 - b, y0 - b, x1 + b, y0), (l, x0 - b, y1, x1 + b, y1 + b)]
        c = 62                                   # contacts stop short of the corners, as in the PDK's own rings
        R += [(tap + "cont", x0 - b, y0 + c, x0, y1 - c), (tap + "cont", x1, y0 + c, x1 + b, y1 - c),
              (tap + "cont", x0 + c, y0 - b, x1 - c, y0), (tap + "cont", x0 + c, y1, x1 - c, y1 + b)]
        for ya, yb in ((y0 - b, y0), (y1, y1 + b)):
            R += [("viali", x0 + 12, ya, x1 - 12, yb), ("metal1", x0 - b, ya - 6, x1 + b, yb + 6)]
        if self.ymid is not None:
            ya, yb = self.ymid - b // 2, self.ymid - b // 2 + b
            R += [(tap, x0, ya, x1, yb), ("locali", x0, ya, x1, yb), (tap + "cont", x0 + c, ya, x1 - c, yb)]
        if self.pf:
            R.append(("nwell", *self.box))
        return R

    def lands(self, port):
        if port == "B":                         # both ends of the bottom bar
            yc = -self.MY - self.BW // 2
            return [(x, yc - 38, yc + 38, [("via1", x - 26, yc - 26, x + 26, yc + 26), ("metal1", x - 26, yc - 34, x + 26, yc + 34)])
                    for x in (-self.MX - 6, self.W + self.MX + 6)]
        p, i = port.split("#"); it, dx, dy = self.insts[int(i)]
        return [(x + dx, a + dy, b + dy, [(l, x1 + dx, y1 + dy, x2 + dx, y2 + dy) for l, x1, y1, x2, y2 in sh])
                for x, a, b, sh in it.lands(p)]


class Stack:
    """Capacitors stacked vertically as one row item. Ports are 'C1#i', 'C2#i' for element i (bottom = 0).
    Elements whose stubs go down must be below the ones whose stubs go up when their nets differ."""
    def __init__(self, insts):
        self.insts, self.gap, self.cell = insts, insts[0].gap, insts[0].cell
        self.nets = {f"{p}#{i}": n for i, it in enumerate(insts) for p, n in it.nets.items()}
        self.up = {f"{p}#{i}" for i, it in enumerate(insts) for p in it.up}
        self.dy, y = [], 0
        for i in insts:
            self.dy.append(y - i.box[1]); y += i.box[3] - i.box[1]
        self.box = (min(i.box[0] for i in insts), 0, max(i.box[2] for i in insts), y)

    def placements(self):
        return [(i.cell, i.name, 0, dy) for i, dy in zip(self.insts, self.dy)]

    def lands(self, port):
        p, i = port.split("#"); it, dy = self.insts[int(i)], self.dy[int(i)]
        return [(x, a + dy, b + dy, [(l, x1, y1 + dy, x2, y2 + dy) for l, x1, y1, x2, y2 in sh]) for x, a, b, sh in it.lands(p)]


class Grid:
    """PNP cells abutted in a 2-D array (rows listed bottom first). Ports are 'E#i', 'B#i', 'C#i'.
    All bases and collectors must share one net; emitter stubs of different nets in a column get their own x slot."""
    STEP, SLOTS = 1288, (575, 660, 745)

    def __init__(self, rows):
        self.insts = [(it, c * self.STEP, r * self.STEP) for r, row in enumerate(rows) for c, it in enumerate(row)]
        self.colslots = []                              # per column: {slot x: emitter net or None}
        for c in range(len(rows[0])):
            col = [row[c] for row in rows]; nets = sorted({it.nets["E"] for it in col} - {"vss"})
            assert len(nets) <= 2 and any(it.nets["E"] == "vss" for it in col), nets
            slot = dict(zip(nets, (self.SLOTS[0], self.SLOTS[2]))); slot["vss"] = self.SLOTS[1]
            for it in col:
                it.ex = slot[it.nets["E"]]
            self.colslots.append({x: next((n for n, sx in slot.items() if sx == x), None) for x in self.SLOTS})
        assert len({it.nets[p] for it, _, _ in self.insts for p in "BC"}) == 1
        self.nets = {f"{p}#{i}": n for i, (it, _, _) in enumerate(self.insts) for p, n in it.nets.items()}
        self.up, self.gap, self.cell = set(self.nets), 200, rows[0][0].cell
        b = self.cell.box
        self.box = (b[0], b[1], b[2] + (len(rows[0]) - 1) * self.STEP, b[3] + (len(rows) - 1) * self.STEP)
        self.bnet = "vss"
        # metal4 trunks stay off the inner columns (the matched devices); the outer columns are dummies
        self.notrunk = [(b[0] + self.STEP, b[2] + (len(rows[0]) - 2) * self.STEP)]

    def placements(self):
        return [(it.cell, it.name, dx, dy) for it, dx, dy in self.insts]

    def paint(self):
        """Equal metal2 over every cell: each of the three emitter slots of every column is a full-height strip. A slot
        with no emitter net in its column is tied to the vss strip (middle slot) by a bar at the bottom of the array."""
        y1, y2 = self.box[1] + 60, self.box[3] - 60; out = []
        for c, slots in enumerate(self.colslots):
            for x, net in slots.items():
                X = c * self.STEP + x
                out.append(("metal2", X - 28, y1, X + 28, y2, net or "vss"))
                if net is None:
                    out.append(("metal2", min(X, c * self.STEP + self.SLOTS[1]) - 28, y1, max(X, c * self.STEP + self.SLOTS[1]) + 28, y1 + 56, "vss"))
        return out

    def lands(self, port):
        p, i = port.split("#"); it, dx, dy = self.insts[int(i)]
        return [(x + dx, a + dy, b + dy, [(l, x1 + dx, y1 + dy, x2 + dx, y2 + dy) for l, x1, y1, x2, y2 in sh])
                for x, a, b, sh in it.lands(p)]


class Spacer:
    """Empty space in a row (width in units)."""
    def __init__(self, width):
        self.box, self.nets, self.up, self.gap, self.cell = (0, 0, width, 100), {}, set(), 0, type("C", (), {"kind": "spacer"})

    def placements(self):
        return []


class RArr:
    """A resistor array cell (one guard ring, nx stripes). pairs[i] = (net at top end, net at bottom end)."""
    def __init__(self, name, kind, l, pairs, bnet="vss"):
        self.name = name
        self.cell = device(f"res_xhigh_po_{kind}", l=l, nx=len(pairs), guard=1, viagb=100)
        self.nets = {"B": bnet}
        for i, (a, b) in enumerate(pairs):
            self.nets[f"R1_{i}"] = a; self.nets[f"R2_{i}"] = b
        self.up = {f"R1_{i}" for i in range(len(pairs))}
        self.gap, self.box = 140, self.cell.box

    def placements(self):
        return [(self.cell, self.name, 0, 0)]

    _via1 = Inst._via1

    def lands(self, port):
        x, y = self.cell.ports[port]
        if port == "B":
            x = self.cell.m1_at(x, y)[2] - 46
        return [self._via1(x, y)]


class Block:
    def __init__(self, name, rows, ports, noisy=(), power=(), edge=()):
        """noisy: full-swing nets. Their tracks get their own rows at the outer edge of each channel half, separated
        from signal tracks by the supply tracks plus one empty pitch, and their trunks keep 4 um from signal trunks."""
        # power: nets whose trunk becomes a 1.2 um full-height metal4 stripe (the tile's power stripes land on them)
        # edge: nets brought out as a metal3 stub on the left edge (self.edge_y gives the track centre)
        self.name, self.rows, self.ports, self.noisy = name, rows, ports, set(noisy)
        self.power, self.edge, self.edge_y, self.trunkx = tuple(power), tuple(edge), {}, {}
        self.rects, self.uses, self.labels, self.cur = {}, [], [], None

    def r(self, layer, x1, y1, x2, y2, net=None):
        self.rects.setdefault(layer, []).append((x1, y1, x2, y2, net or self.cur))

    def shorts(self):
        """Own routing shapes of different nets that touch or are closer than the layer spacing."""
        sp = dict(metal1=28, metal2=28, metal3=60, metal4=60, locali=34)
        grp = dict(viali=("locali", "metal1"), via1=("metal1", "metal2"), via2=("metal2", "metal3"), via3=("metal3", "metal4"))
        by = {}
        for layer, rs in self.rects.items():
            for m in grp.get(layer, (layer,)):
                by.setdefault(m, []).extend(rs)
        bad = []
        for m, rs in by.items():
            if m not in sp:
                continue
            rs = sorted(rs); d = sp[m]
            for i, a in enumerate(rs):
                for b in rs[i + 1:]:
                    if b[0] >= a[2] + d:
                        break
                    if a[4] != b[4] and b[1] < a[3] + d and a[1] < b[3] + d:
                        bad.append((m, a, b))
        return bad

    def build(self):
        need = set()                    # one-channel nets that could not share a track and need a trunk after all
        while True:
            self.rects, self.uses, self.labels = {}, [], []
            more = self._build(need)
            if not more:
                return self
            need |= more

    def _build(self, need):
        rows = self.rows; R = len(rows)
        xpos = []
        for row in rows:
            x = 0; xs = []
            for i, it in enumerate(row):
                if i:
                    x += max(it.gap, row[i - 1].gap)
                xs.append(x - it.box[0]); x += it.box[2] - it.box[0]
            xpos.append(xs)
        width = max(xs[-1] + row[-1].box[2] for xs, row in zip(xpos, rows))
        # terminals per channel half: (k, 'lo') from row k-1 going up, (k, 'up') from row k going down
        half = {}
        for k, row in enumerate(rows):
            for it, x0 in zip(row, xpos[k]):
                for port, net in it.nets.items():
                    key = (k + 1, "lo") if port in it.up else (k, "up")
                    for land in it.lands(port):
                        half.setdefault(key, {}).setdefault(net, []).append((k, x0, it, land))
        # trunks: one vertical metal4 per net that appears in more than one channel half; avoid capacitors
        nets = {}
        for key, d in half.items():
            for net, t in d.items():
                nets.setdefault(net, []).append(key)
        # (row, x1, x2, extra margin left / right for a power trunk): no trunk between x1 and x2 in that row
        keep = [(k, x0 + it.box[0] - 120, x0 + it.box[2] + 120, 500, 200) for k, row in enumerate(rows) for it, x0 in zip(row, xpos[k])
                if "cap" in it.cell.kind]
        keep += [(k, x0 + a - 60, x0 + b_ + 60, 260, 260) for k, row in enumerate(rows) for it, x0 in zip(row, xpos[k])
                 for a, b_ in getattr(it, "notrunk", ())]
        placed, trunkx = [], {}
        multi = lambda n: len({k for k, _ in nets[n]}) > 1 or n in need or n in self.power or n in ("vdd", "vss") or n in self.noisy
        order = sorted((n for n, ks in nets.items() if (len(ks) > 1 or n in self.power) and multi(n)), key=lambda n: (n not in self.power, -len(nets[n])))
        for net in order:
            ks = [k for k, _ in nets[net]]; k1, k2 = (0, R) if net in self.power else (min(ks), max(ks))
            xs = sorted(x0 + land[0] for key in nets[net] for _, x0, it, land in half[key][net])
            want = xs[len(xs) // 2] // 20 * 20 + 110
            def ok(x):
                if x < 60 or x > width + 400:
                    return False
                for px, a, b, pn in placed:
                    if a <= k2 and k1 <= b:
                        quiet = {net, pn} & {"vdd", "vss"} or (net in self.noisy) == (pn in self.noisy)
                        d = 180 if quiet else 800
                        if net in self.power or pn in self.power:
                            d = 400 if net in self.power and pn in self.power else 260
                        if abs(x - px) < d:
                            return False
                pw = net in self.power
                if any(k1 <= kr < k2 and xa - (ml if pw else 0) < x < xb + (mr if pw else 0) for kr, xa, xb, ml, mr in keep):
                    return False
                # metal2 columns of other nets in the channels where this trunk lands are not a conflict (other layer)
                return True
            x = next(want + d for i in range(4000) for d in (i * 20, -i * 20) if ok(want + d))
            trunkx[net] = x; placed.append((x, k1, k2, net))
        # ---- tracks ----
        # Every net gets one horizontal metal3 track per channel. A net with terminals on both sides of a channel shares one
        # track in the middle zone when no two stubs would collide; otherwise it gets a track in each half and joins on
        # its trunk. Quiet nets with terminals on one side only go over the transistors (rows made of Ring items) first.
        def interval(net, terms):
            xs = [x0 + land[0] for _, x0, it, land in terms] + ([trunkx[net]] if net in trunkx else [])
            if net in self.power:
                xs += [trunkx[net] - 60, trunkx[net] + 60]
            x1, x2 = min(xs) - 50, max(xs) + 50
            return x1, max(x2, x1 + 260)

        def pack(ivs, cap=None):
            """Left-edge packing. ivs: (x1, x2, net). Returns ({net: row}, rows used, nets that did not fit in cap rows)."""
            ends, at, over = [], {}, []
            for x1, x2, net in sorted(ivs):
                i = next((i for i, e in enumerate(ends) if e + 120 <= x1), None)
                if i is None:
                    if cap is not None and len(ends) >= cap:
                        over.append(net); continue
                    ends.append(x2); i = len(ends) - 1
                else:
                    ends[i] = x2
                at[net] = i
            return at, len(ends), over

        def band(k):
            """Over-the-cell zones of row k in row coordinates: (lowest track y, highest track y, {ring: (bottom-band limit,
            top-band limit)}). A net's track must not cross from one device of a stack into the other in the rings where the
            net has terminals; rings it merely passes over do not limit it."""
            if not (0 <= k < R) or not all(isinstance(it, Ring) for it in rows[k]):
                return None
            h = max(it.box[3] - it.box[1] for it in rows[k]); lim = {}
            for it in rows[k]:
                o = -it.box[1]; b, t = it.H // 2, it.H // 2
                for sub, dx, dy in it.insts:
                    if "S" in sub.up:                       # top device of a stack: the bottom band stays below it
                        b = min(b, dy + sub.cell.core[1])
                    elif not sub.up:                        # bottom device of a stack: the top band stays above it
                        t = max(t, dy + sub.cell.core[3])
                lim[id(it)] = (o + b - 50, o + t + 50)
            return 40, h - 40, lim

        def pack_oc(ivs, allowed):
            """Left-edge packing where net n may only use rows 0 .. allowed[n]-1. Returns {net: row}."""
            ends, at = [], {}
            for x1, x2, net in sorted(ivs):
                i = next((i for i, e in enumerate(ends) if e + 120 <= x1 and i < allowed[net]), None)
                if i is None:
                    if len(ends) >= allowed[net]:
                        continue
                    ends.append(x2); i = len(ends) - 1
                else:
                    ends[i] = x2
                at[net] = i
            return at

        stubx = lambda terms: [x0 + land[0] for _, x0, it, land in terms]
        y = 0; rowy = []; segs = []; edge_done = set(); pend = []; more = set()    # segs: (net, terms, x1, x2, ty, layer)
        for k in range(R + 1):
            lo, up = half.get((k, "lo"), {}), half.get((k, "up"), {})
            cls = lambda n: 0 if n in self.noisy else 1 if n in ("vdd", "vss") else 2
            # nets on both sides: one shared track in the middle zone if the stubs allow it
            mid = []                                          # rows bottom to top, each a list of (x1, x2, net)
            m1ok = lambda n: n not in trunkx and n not in self.edge
            for net in sorted((n for n in lo if n in up and cls(n) == 2), key=lambda n: interval(n, lo[n] + up[n])):
                x1, x2 = interval(net, lo[net] + up[net]); mylo, myup = stubx(lo[net]), stubx(up[net])
                clash = lambda a, b: any(abs(p - q_) < 90 for p in a for q_ in b)
                def fits(r):                                  # row r (len(mid) = a new top row)
                    same = mid[r] if r < len(mid) else []
                    if any(a - 120 < x2 and x1 < b + 120 for a, b, n in same if m1ok(n) == m1ok(net)):
                        return False
                    if any(clash(stubx(up[n]), mylo) or clash(myup, stubx(lo[n])) for _, _, n in same):
                        return False
                    below = [n for row_ in mid[:r] for _, _, n in row_]; above = [n for row_ in mid[r + 1:] for _, _, n in row_]
                    return not any(clash(stubx(up[n]), mylo) for n in below) and not any(clash(myup, stubx(lo[n])) for n in above)
                r = next((r for r in range(len(mid) + 1) if fits(r)), None)
                if r is None:
                    if net not in trunkx:
                        more.add(net)
                    continue
                if r == len(mid):
                    mid.append([])
                mid[r].append((x1, x2, net))
            shared = {n for row_ in mid for _, _, n in row_}
            ch = {}                                           # (zone, group) -> packing
            for hname, d, kb in (("lo", lo, k - 1), ("up", up, k)):
                rest = {n: t for n, t in d.items() if n not in shared}
                shield = "vss" if "vss" in rest else "vdd"
                bz = band(kb); oc = {}
                if bz:
                    a, b, lim = bz
                    quiet = [(*interval(n, t), n) for n, t in rest.items() if cls(n) == 2 and n not in self.edge]
                    if hname == "lo":       # top band of the row below: rows count down from b
                        allowed = {n: (b - max(lim[id(it)][1] for _, _, it, _ in rest[n])) // PITCH + 1 for _, _, n in quiet}
                    else:                   # bottom band of the row above: rows count up from a
                        allowed = {n: (min(lim[id(it)][0] for _, _, it, _ in rest[n]) - a) // PITCH + 1 for _, _, n in quiet}
                    oc = pack_oc(quiet, allowed)
                    for n, r in oc.items():
                        x1, x2 = interval(n, rest[n])
                        pend.append((n, rest[n], x1, x2, kb, (b - r * PITCH) if hname == "lo" else (a + r * PITCH)))
                for n, t in rest.items():
                    if n in oc:
                        continue
                    x1, x2 = interval(n, t)
                    if n in self.edge and n not in edge_done:
                        edge_done.add(n); x1 = -EDGE
                    c = cls(n)
                    if c == 1 and (n != shield or not any(cls(m) == 0 for m in rest)):
                        c = 2                                 # only one supply track per half acts as the shield
                    ch.setdefault((hname, c), []).append((x1, x2, n))
            y += MARG; n0 = len(segs)
            zs = {str(z): len(set(pack(v)[0].values())) for z, v in ch.items()}; zs["mid"] = len(mid)
            zs["oc"] = len({p_[5] for p_ in pend if p_[4] in (k - 1, k)}); self.zstat = getattr(self, "zstat", {}); self.zstat[k] = zs
            order = [("lo", 0), ("lo", 1), ("lo", 2), "mid", ("up", 2), ("up", 1), ("up", 0)]
            for z in order:
                if z == "mid":
                    for row_ in mid:
                        for x1, x2, n in row_:
                            segs.append((n, lo[n] + up[n], x1, x2, y, "metal1" if m1ok(n) else "metal3"))
                        y += PITCH
                    continue
                ivs = ch.get(z, [])
                if not ivs:
                    continue
                d = lo if z[0] == "lo" else up
                if z[1] == 1:                                 # supply tracks span the channel: they shield the full-swing rows
                    ivs = [(min(x1, 0), max(x2, width), n) for x1, x2, n in ivs]
                low = [v for v in ivs if z[1] == 2 and m1ok(v[2])]        # trunk-less signals go on metal1 under the metal3 tracks
                at, nrow, _ = pack([v for v in ivs if v not in low]); at1, nrow1, _ = pack(low)
                for x1, x2, n in ivs:
                    lay1 = (x1, x2, n) in low
                    segs.append((n, d[n], x1, x2, y + (at1 if lay1 else at)[n] * PITCH, "metal1" if lay1 else "metal3"))
                nrow = max(nrow, nrow1)
                y += nrow * PITCH
                if z[1] == 0 and not ch.get((z[0], 1)) and (ch.get((z[0], 2)) or mid):
                    y += PITCH                                # no supply track to shield: one empty pitch
            y += (MARG - PITCH) if len(segs) > n0 else -MARG + 100
            if k < R:
                rowy.append(y)
                for n, t, x1, x2, kb, off in [p_ for p_ in pend if p_[4] == k]:
                    segs.append((n, t, x1, x2, y + off, "metal3"))
                y += max(it.box[3] - it.box[1] for it in rows[k])
            for n, t, x1, x2, kb, off in [p_ for p_ in pend if p_[4] == k - 1]:
                pass
        # top bands of each row were queued with their row index: resolve those whose row came earlier
        done = {(sg[0], id(sg[1])) for sg in segs}
        for n, t, x1, x2, kb, off in pend:
            if (n, id(t)) not in done:
                segs.append((n, t, x1, x2, rowy[kb] + off, "metal3"))
        self.height, self.width = y, max(width, max(trunkx.values(), default=0) + 60)
        self.info = dict(rows=[(round((rowy[k]) / U, 1), round(max(it.box[3] - it.box[1] for it in rows[k]) / U, 1),
                                round((xpos[k][-1] + rows[k][-1].box[2]) / U, 1)) for k in range(R)], trunks=len(trunkx), segs=len(segs))
        for k, row in enumerate(rows):
            for it, x0 in zip(row, xpos[k]):
                for cell, name, dx, dy in it.placements():
                    self.uses.append((cell, name, x0 + dx, rowy[k] - it.box[1] + dy))
                for layer, a, b_, c_, d, *pn in getattr(it, "paint", lambda: [])():
                    Y0 = rowy[k] - it.box[1]
                    self.r(layer, x0 + a, Y0 + b_, x0 + c_, Y0 + d, pn[0] if pn else it.bnet)
        ty_of = {}
        for net, terms, x1, x2, ty, tl in segs:
            self.cur = net; ty_of.setdefault(net, []).append(ty)
            for rk, x0, it, (lx, ylo, yhi, shapes) in terms:
                X, Y0 = x0 + lx, rowy[rk] - it.box[1]
                for layer, a, b_, c_, d in shapes:
                    self.r(layer, x0 + a, Y0 + b_, x0 + c_, Y0 + d)
                self.r("metal2", X - 28, min(Y0 + ylo, ty - 46), X + 28, max(Y0 + yhi, ty + 46))
                if tl == "metal3":
                    self.r("via2", X - 28, ty - 28, X + 28, ty + 28)
                else:
                    self.r("via1", X - 26, ty - 26, X + 26, ty + 26)
            self.r(tl, x1, ty - TW // 2, x2, ty + TW // 2)
            if x1 == -EDGE:
                self.edge_y[net] = ty
            if net in trunkx:
                tx = trunkx[net]
                for dx in ((-52, 52) if net in self.power else (0,)):
                    self.r("via3", tx + dx - 32, ty - 32, tx + dx + 32, ty + 32)
                self.r("metal4", tx - 40, ty - 40, tx + 40, ty + 40)
            if not any(l[1] == net for l in self.labels):      # every net is labelled so extraction keeps its name
                self.labels.append((tl, net, x1, ty - TW // 2, x1 + 60, ty + TW // 2))
        for net, tx in trunkx.items():
            self.cur = net
            if net in self.power:
                self.r("metal4", tx - 120, 0, tx + 120, self.height)
            else:
                self.r("metal4", tx - 40, min(ty_of[net]) - 40, tx + 40, max(ty_of[net]) + 40)
        self.trunkx = trunkx
        return more

    def write(self, outdir):
        outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
        L = ["magic", "tech sky130A", "magscale 1 2", "timestamp 0"]
        for layer, rs in self.rects.items():
            L.append(f"<< {layer} >>"); L += [f"rect {a} {b} {c} {d}" for a, b, c, d, _ in rs]
        for cell, name, x, y in self.uses:
            b = cell.box
            L += [f"use {cell.name}  {name}", "timestamp 0", f"transform 1 0 {x} 0 1 {y}", f"box {b[0]} {b[1]} {b[2]} {b[3]}"]
            dst = outdir / f"{cell.name}.mag"
            if not cell.lib:          # always refreshed: a stale copy would keep old properties (mask hints)
                dst.write_text((DEVDIR / f"{cell.name}.mag").read_text())
        L.append("<< labels >>")
        for i, (layer, net, a, b, c, d) in enumerate(sorted(self.labels, key=lambda l: l[1] not in self.ports)):
            L += [f"rlabel {layer} {a} {b} {c} {d} 0 {net}"] + ([f"port {self.ports.index(net) + 1} nsew"] if net in self.ports else [])
        L.append("<< end >>")
        (outdir / f"{self.name}.mag").write_text("\n".join(L) + "\n")
        return outdir / f"{self.name}.mag"


def drc(name, cwd):
    out = magic(f"load {name}\nselect top cell\ndrc euclidean on\ndrc style drc(full)\ndrc check\ndrc catchup\n"
                f"set r [drc listall why]\nforeach {{why boxes}} $r {{puts \"DRC [llength $boxes] :: $why :: [lrange $boxes 0 2]\"}}\n"
                f"puts \"DRCTOTAL [drc list count total]\"", cwd)
    return [l for l in out.splitlines() if l.startswith("DRC")]


def extract(name, cwd):
    out = magic(f"load {name}\nextract all\next2spice lvs\next2spice -o {name}.lvs.spice", cwd)
    return out


def lvs(name, ref, cwd, refname=None):
    r = subprocess.run(["netgen", "-batch", "lvs", f"{name}.lvs.spice {name}", f"{ref} {refname or name}",
                        f"{PDK}/libs.tech/netgen/sky130A_setup.tcl", f"{name}.lvs.log"], cwd=cwd, env=ENV,
                       capture_output=True, text=True, timeout=600)
    log = (Path(cwd) / f"{name}.lvs.log").read_text()
    return log


def flat_rects(name, cwd, ox=0, oy=0, out=None):
    """All paint of a cell hierarchy as {layer: [rects]} (translation-only placements)."""
    out = {} if out is None else out
    f = Path(cwd) / f"{name}.mag"
    if not f.exists():
        f = DEVDIR / f"{name}.mag"
    if not f.exists():
        f = Path(f"{PDK}/libs.ref/sky130_fd_pr/mag/{name}.mag")
    layer, use = None, None
    for ln in f.read_text().splitlines():
        p = ln.split()
        if ln.startswith("<<"):
            layer = p[1]
        elif p and p[0] == "rect" and layer not in ("checkpaint", "labels", "properties"):
            out.setdefault(layer, []).append((int(p[1]) + ox, int(p[2]) + oy, int(p[3]) + ox, int(p[4]) + oy))
        elif p and p[0] == "use":
            use = p[1]
        elif p and p[0] == "transform" and use:
            flat_rects(use, cwd, ox + int(p[3]), oy + int(p[6]), out); use = None
    return out


COLORS = [("nwell", "#e8e8d0", 1), ("pwell", "#f4f4f4", 1), ("diff", "#7fbf7f", 1), ("poly", "#d04040", 1), ("res", "#c060c0", 1),
          ("locali", "#a0a0c8", .8), ("metal1", "#5080d0", .7), ("metal2", "#d070b0", .6), ("metal3", "#30a0a0", .55),
          ("mimcap", "#806000", .5), ("metal4", "#e09020", .45)]


def render(name, cwd, png, title=""):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PatchCollection
    from matplotlib.patches import Rectangle
    fl = flat_rects(name, cwd)
    xs = [v for rs in fl.values() for r in rs for v in (r[0], r[2])]; ys = [v for rs in fl.values() for r in rs for v in (r[1], r[3])]
    w, h = (max(xs) - min(xs)) / U, (max(ys) - min(ys)) / U
    sc = min(22 / w, 14 / h)
    fig, ax = plt.subplots(figsize=(w * sc + 1, h * sc + 1))
    def cls(l):
        if l in ("nwell", "pwell", "locali", "metal1", "metal2", "metal3", "metal4"): return l
        if "mimcap" in l: return "mimcap"
        if "diff" in l or "mos" in l or "fet" in l: return "diff"
        if "xpoly" in l or "rpoly" in l: return "res"
        if "poly" in l: return "poly"
    for key, col, al in COLORS:
        ps = [Rectangle((r[0] / U, r[1] / U), (r[2] - r[0]) / U, (r[3] - r[1]) / U) for l, rs in fl.items() if cls(l) == key for r in rs]
        ax.add_collection(PatchCollection(ps, facecolor=col, edgecolor="none", alpha=al))
    ax.set_xlim(min(xs) / U - 1, max(xs) / U + 1); ax.set_ylim(min(ys) / U - 1, max(ys) / U + 1); ax.set_aspect("equal")
    ax.set_xlabel("um"); ax.set_ylabel("um"); ax.set_title(title or f"{name}: {w:.0f} x {h:.0f} um")
    fig.savefig(png, dpi=130, bbox_inches="tight"); plt.close(fig)


def resolve(lib_text, subckt, params):
    """One .subckt from a generated .lib with every {expression} evaluated (for LVS)."""
    body = re.search(rf"^\.subckt {subckt}\b.*?^\.ends", lib_text, re.M | re.S).group(0)
    return re.sub(r"\{([^}]*)\}", lambda m: f"{eval(m.group(1), {}, params):g}", body) + "\n"


PINS = {"fet": "DGSB", "res": ("R1", "R2", "B"), "cap": ("C1", "C2"), "pnp": ("C", "B", "E")}


def parse_subckt(text):
    """Devices of a resolved .subckt: list of (name, model, nets, params)."""
    out = []
    for ln in text.splitlines():
        t = ln.split()
        if not t or not t[0].startswith("X"):
            continue
        mi = next(i for i, x in enumerate(t) if x.startswith("sky130_fd_pr__"))
        par = {k: float(v) for k, v in (x.split("=") for x in t[mi + 1:])}
        m = int(par.pop("m", 1))
        for i in range(m):
            out.append((t[0] + (f"_{i}" if m > 1 else ""), t[mi][14:], t[1:mi], par))
    return out


def make_inst(name, model, nets, par, nf=1, up=None, ring=True):
    if "fet" in model:
        mk = nfet if "nfet" in model else pfet
        w = par["w"] / nf
        cell = mk(f"{w:g}", f"{par['l']:g}", nf, lvt="lvt" in model, ring=ring); pins = PINS["fet"]
    elif "res" in model:
        cell = rpoly(f"{par['l']:g}", model[-4:]); pins = PINS["res"]
    elif "cap" in model:
        cell = mim(f"{par['w']:g}"); pins = PINS["cap"]
    else:
        cell = pnp(); pins = PINS["pnp"]
    return Inst(name, cell, dict(zip(pins, nets)), up)


def flatten(lib_text, top, params, prefix="", netmap=None):
    """Flat, fully evaluated device lines of a subcircuit (child subcircuits expanded, m=N kept on the line)."""
    m = re.search(rf"^\.subckt {top}\b(.*?)$(.*?)^\.ends", lib_text, re.M | re.S)
    head = m.group(1).split(); ports = [h for h in head if "=" not in h]
    scope = {**{h.split("=")[0]: float(h.split("=")[1]) for h in head if "=" in h}, **params}
    ev = lambda x: re.sub(r"\{([^}]*)\}", lambda q: f"{eval(q.group(1), {}, scope):g}", x)
    netmap = netmap or {p: p for p in ports}
    nn = lambda n: netmap.get(n, prefix + n)
    lines = []
    for ln in m.group(2).splitlines():
        t = ev(ln).split()
        if not t or not t[0].startswith("X"):
            continue
        mi = next(i for i, x in enumerate(t) if "=" in x) if any("=" in x for x in t) else len(t)
        model, nets, pars = t[mi - 1], t[1:mi - 1], t[mi:]
        if model.startswith("sky130_fd_pr__"):
            lines.append(" ".join([prefix + t[0] if not prefix else "X" + prefix + t[0][1:]] + [nn(n) for n in nets] + [model] + pars))
        else:
            cm = re.search(rf"^\.subckt {model}\b(.*?)$", lib_text, re.M).group(1).split()
            cports = [h for h in cm if "=" not in h]
            child = {**params, **{p.split("=")[0]: float(p.split("=")[1]) for p in pars}}
            lines += flatten(lib_text, model, child, prefix + t[0][1:] + "_", dict(zip(cports, [nn(n) for n in nets])))[1]
    return ports, lines


def flat_subckt(lib_text, top, params):
    ports, lines = flatten(lib_text, top, params)
    return f".subckt {top} {' '.join(ports)}\n" + "\n".join(lines) + "\n.ends\n"


def pex(name, cwd):
    """Extracted netlist with parasitic capacitance (no resistance): <name>.pex.spice"""
    return magic(f"load {name}\nextract all\next2spice lvs\next2spice cthresh 0.01\next2spice -o {name}.pex.spice", cwd)


def pex_rc(name, cwd, tol=10):
    """Extracted netlist with parasitic resistance and capacitance: <name>.rcx.spice.
    The cell is flattened first (magic's resistance extraction works on one cell), then renamed back."""
    flat = name + "_flat"
    out = magic(f"load {name}\nselect top cell\nflatten {flat}\nload {flat}\nselect top cell\nextract all\n"
                f"ext2sim labels on\next2sim\nextresist tolerance {tol}\nextresist all\n"
                f"ext2spice lvs\next2spice cthresh 0.01\next2spice extresist on\next2spice -o {name}.rcx.spice", cwd, timeout=3000)
    f = Path(cwd) / f"{name}.rcx.spice"
    f.write_text(re.sub(rf"\b{flat}\b", name, f.read_text()))
    return out
