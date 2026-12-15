"""Small generator for xschem schematics and symbols (sky130). Coordinates are xschem units (pins of PDK symbols sit on
a 10-unit grid). Every wire is checked: segments must be axis-aligned and every end must land on a pin, a port, a label
or another wire. Device helpers take the position of the channel / body line, not the symbol origin.
Symbol transform (verified against xschem): flip mirrors x first, then rot turns by 90 degrees: rot 1: (x,y)->(-y,x)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "xschem"
PDKX = Path("/opt/pdk/share/pdk/sky130A/libs.tech/xschem")
HEAD = "v {xschem version=3.4.7 file_version=1.2}\nG {}\nK {%s}\nV {}\nS {}\nE {}\n"


def tr(x, y, rot, flip):
    if flip: x = -x
    for _ in range(rot % 4): x, y = -y, x
    return x, y


_pins = {}
def sympins(sym):
    """pin name -> (x, y) of a symbol file (library or project)."""
    if sym not in _pins:
        f = next(p for p in (OUT / sym, PDKX / sym, Path("/opt/eda/share/xschem/xschem_library") / sym) if p.exists())
        d = {}
        for m in re.finditer(r"^B 5 (\S+) (\S+) (\S+) (\S+) \{name=(\S+)", f.read_text(), re.M):
            d[m[5]] = (round((float(m[1]) + float(m[3])) / 2), round((float(m[2]) + float(m[4])) / 2))
        _pins[sym] = d
    return _pins[sym]


class Inst:
    def __init__(self, sym, name, x, y, rot, flip, attrs):
        self.sym, self.name, self.x, self.y, self.rot, self.flip, self.attrs = sym, name, x, y, rot, flip, attrs
        self.pins = {k: (x + tr(px, py, rot, flip)[0], y + tr(px, py, rot, flip)[1]) for k, (px, py) in sympins(sym).items()}
    def __getitem__(self, k): return self.pins[k]
    def line(self):
        a = " ".join(f"{k}={v}" for k, v in self.attrs.items())
        return f"C {{{self.sym}}} {self.x} {self.y} {self.rot} {int(self.flip)} {{name={self.name}{' ' + a if a else ''}}}"


class Sch:
    def __init__(self, name, ports):
        """ports: list of (name, dir) in subcircuit pin order; dir in / out / inout."""
        self.name, self.ports = name, ports
        self.inst, self.wires, self.extra, self.placed = [], [], [], {}
    # ---- primitives
    def add(self, sym, name, x, y, rot=0, flip=0, **attrs):
        i = Inst(sym, name, x, y, rot, flip, attrs); self.inst.append(i); return i
    def wire(self, *pts):
        """polyline; consecutive points must share x or y. Use None-free explicit corners."""
        for a, b in zip(pts, pts[1:]):
            assert a[0] == b[0] or a[1] == b[1], (self.name, "not orthogonal", a, b)
            if a != b: self.wires.append((a[0], a[1], b[0], b[1]))
    def hv(self, a, b): self.wire(a, (b[0], a[1]), b)       # horizontal first
    def vh(self, a, b): self.wire(a, (a[0], b[1]), b)       # vertical first
    def port(self, name, x, y, flip=0, rot=0):
        d = dict(self.ports)[name]
        i = self.add({"in": "devices/ipin.sym", "out": "devices/opin.sym", "inout": "devices/iopin.sym"}[d], f"p_{name}", x, y, rot, flip, lab=name)
        self.placed[name] = i; return (x, y)
    def label(self, name, x, y, rot=0, flip=0):
        """net label on a pin or wire end (used for bulk / substrate terminals only)."""
        self.add("devices/lab_pin.sym", f"l{len(self.inst)}", x, y, rot, flip, sig_type="std_logic", lab=name)
    def netname(self, name, x, y, rot=0, flip=0):
        """names a wire for the netlist and the reader (one per net: not a virtual connection)."""
        self.add("devices/lab_wire.sym", f"l{len(self.inst)}", x, y, rot, flip, sig_type="std_logic", lab=name)
    def text(self, s, x, y, size=0.4, layer=None, rot=0):
        self.extra.append(f"T {{{s}}} {x} {y} {rot} 0 {size} {size} {{{'layer=%d' % layer if layer else ''}}}")
    def frame(self, x1, y1, x2, y2, title=None, layer=4):
        for a in ((x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)):
            self.extra.append(f"L {layer} {a[0]} {a[1]} {a[2]} {a[3]} {{dash=6}}")
        if title: self.text(title, x1 + 10, y1 + 8, 0.35, layer)
    # ---- sky130 devices; (x, y) = centre of the drain-source line
    def fet(self, kind, name, x, y, W, L, mult=1, gate="l", rot=0, **kw):
        """kind e.g. nfet_01v8_lvt. gate: 'l' or 'r' (vertical device), or 'u' / 'd' (horizontal device, channel at y).
        Returns Inst with pins D G S B."""
        a = dict(L=L, W=W, nf=1, mult=mult, model=kind, spiceprefix="X")
        s = f"sky130_fd_pr/{kind}.sym"
        if gate == "l": return self.add(s, name, x - 20, y, 0, 0, **a)
        if gate == "r": return self.add(s, name, x + 20, y, 0, 1, **a)
        if gate == "u": return self.add(s, name, x, y - 20, 1, kw.get("flip", 0), **a)
        if gate == "d": return self.add(s, name, x, y + 20, 3, kw.get("flip", 0), **a)
    def res(self, name, x, y, kind, L, horiz=False, flip=0):
        """vertical: P on top; horizontal: P on the left. Pins P M B."""
        return self.add(f"sky130_fd_pr/res_xhigh_po_{kind}.sym", name, x, y, 3 if horiz else 0, flip, L=L, model=f"res_xhigh_po_{kind}", spiceprefix="X", mult=1)
    def pnp(self, name, x, y, m=1, flip=0):
        """emitter on top at (x, y-30), collector (x, y+30), base at x-40 (x+40 if flipped)."""
        return self.add("sky130_fd_pr/pnp_05v5.sym", name, x + (20 if flip else -20), y, 0, flip, model="pnp_05v5_W3p40L3p40", m=m, spiceprefix="X")
    def cap(self, name, x, y, W, L, MF=1, horiz=False):
        return self.add("sky130_fd_pr/cap_mim_m3_1.sym", name, x, y, 3 if horiz else 0, 0, model="cap_mim_m3_1", W=W, L=L, MF=MF, spiceprefix="X")
    def sub(self, cell, name, x, y, rot=0, flip=0, **attrs): return self.add(f"{cell}.sym", name, x, y, rot, flip, **attrs)
    # ---- checks and output
    def check(self):
        ends = {}
        pts = [p for i in self.inst for p in i.pins.values()]
        def on_wire(p, skip):
            for k, (x1, y1, x2, y2) in enumerate(self.wires):
                if k != skip and min(x1, x2) <= p[0] <= max(x1, x2) and min(y1, y2) <= p[1] <= max(y1, y2): return True
            return False
        bad = []
        for k, (x1, y1, x2, y2) in enumerate(self.wires):
            for p in ((x1, y1), (x2, y2)):
                if p not in pts and not on_wire(p, k): bad.append(("dangling wire end", p))
        for i in self.inst:
            for n, p in i.pins.items():
                others = [q for j in self.inst if j is not i for q in j.pins.values()]
                if not on_wire(p, -1) and p not in others: bad.append(("unconnected pin", i.name, n, p))
        missing = [n for n, _ in self.ports if n not in self.placed]
        return bad + [("port not placed", n) for n in missing]
    def write(self):
        bad = self.check()
        for b in bad: print(f"  [{self.name}] {b}")
        order = [self.placed[n] for n, _ in self.ports if n in self.placed]          # ports first, in pin order
        rest = [i for i in self.inst if i not in order]
        L = [HEAD % "", *self.extra, *[f"N {a} {b} {c} {d} {{}}" for a, b, c, d in dict.fromkeys(self.wires)], *[i.line() for i in order + rest]]
        xs = [v for w in self.wires for v in (w[0], w[2])] + [i.x for i in self.inst] + [int(e.split()[2 if e[0] == "T" else 1].strip("{}") if e[0] != "T" else e.rsplit("}", 2)[1].split()[0]) for e in self.extra if e[0] == "T"]
        ys = [v for w in self.wires for v in (w[1], w[3])] + [i.y for i in self.inst] + [int(e.rsplit("}", 2)[1].split()[1]) for e in self.extra if e[0] == "T"]
        self.bbox = (min(xs) - 160, min(ys) - 80, max(xs) + 160, max(ys) + 100)
        (OUT / f"{self.name}.sch").write_text("\n".join(L).replace("\n\n", "\n") + "\n")
        return len(bad)


def symbol(name, ports, pins, lines=(), texts=(), polys=(), w=None):
    """pins: name -> (x, y, side) with side l/r/t/b for the pin label; ports give order and direction."""
    d = dict(ports)
    L = [HEAD % 'type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n']
    L += [f"L 4 {a} {b} {c} {e} {{}}" for a, b, c, e in lines]
    L += [f"P 4 {len(p)} " + " ".join(f"{x} {y}" for x, y in p) + " {}" for p in polys]
    for n, _ in ports:
        x, y, side = pins[n][:3]
        L.append(f"B 5 {x - 2.5} {y - 2.5} {x + 2.5} {y + 2.5} {{name={n} dir={d[n]}}}")
    for n, v in pins.items():
        x, y, side = v[:3]; lab = v[3] if len(v) > 3 else n
        if lab == "": continue
        if side == "l": L.append(f"T {{{lab}}} {x + 25} {y - 8} 0 0 0.2 0.2 {{}}")
        if side == "r": L.append(f"T {{{lab}}} {x - 25} {y - 8} 0 1 0.2 0.2 {{}}")
        if side == "t": L.append(f"T {{{lab}}} {x + 6} {y + 24} 3 0 0.2 0.2 {{}}")
        if side == "b": L.append(f"T {{{lab}}} {x + 6} {y - 24} 1 1 0.2 0.2 {{}}")   # reads upward from the pin
    L += [f"T {{{s}}} {x} {y} 0 0 {z} {z} {{}}" for s, x, y, z in texts]
    (OUT / f"{name}.sym").write_text("\n".join(L) + "\n"); _pins.pop(f"{name}.sym", None)
