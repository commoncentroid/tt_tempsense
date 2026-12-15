# FreeCAD script (run with freecadcmd): parametric case for the Tiny Tapeout demo board + 2.42 inch OLED in the lid.
# Reads case_params.json (from case_params.py). Writes out/base.step|stl, out/lid.step|stl, out/strap.step|stl, out/assembly.step, out/check.json.
# Frame: x right, y up, origin = board lower-left corner seen from the component side; z = 0 is the underside of the case.
import json, math, os, FreeCAD, Part
from FreeCAD import Vector as V
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(os.path.join(R, "case_params.json")))
os.makedirs(os.path.join(R, "out"), exist_ok=True)

# ---------------- parameters (mm) ----------------
WALL, FLOOR, LID = 2.4, 2.0, 2.0
CLR = 0.5            # gap between board edge and wall
STAND = 4.0          # board underside above the floor (through-hole pins stick out about 1.4)
BT = 1.6             # board thickness
ABOVE = 28.0         # free height above the board's top face (LCD, wiring, breakout board)
SCREW_D, NUT_AF, NUT_T = 3.4, 5.7, 2.8      # M3 clearance hole, nut across flats (+0.2), nut pocket depth
POST_D = 6.5         # lid posts that clamp the board at its two mounting holes
# 2.42" 128x64 OLED module (Waveshare 2.42inch OLED Module: board 61.5 x 39.5, active area 55.01 x 27.49 from the product
# page). MEASURE YOUR MODULE: glass height, where the active area sits on the board, and what is on the back are assumed.
OLED_PCB = (61.5, 39.5)
OLED_WIN = (57.0, 29.5)      # lid window = active area + 1 mm all round
OLED_WIN_OFF = (0.0, 0.0)    # window centre relative to the module board centre (assumed centred)
OLED_GLASS_H = 2.0           # glass face above the module board; the glass rests against the lid underside
OLED_C = (42.5, 52.0)        # module board centre over the demo board
STRAP_DY, STRAP_W, STRAP_T = 10.0, 8.0, 2.5   # retaining strap across the back of the module, offset from its centre
BOSS_DX = OLED_PCB[0] / 2 + 4.5               # strap screw bosses left and right of the module
PILOT = 2.6                                   # pilot hole for M3 self-tapping screws
LIP_T, LIP_H, LIP_GAP = 1.6, 3.0, 0.25
SEG7_WINDOW = True
# ---------------------------------------------------
W, H, RC = P["W"], P["H"], P["rc"]
ZB = FLOOR + STAND            # board underside
ZT = ZB + BT                  # board top face
ZTOP = ZT + ABOVE             # top of the base walls = underside of the lid plate

def rbox(x0, y0, x1, y1, r, z0, h):
    b = Part.makeBox(x1 - x0, y1 - y0, h, V(x0, y0, z0))
    if r > 0:
        e = [e for e in b.Edges if abs(e.Vertexes[0].X - e.Vertexes[1].X) < 1e-6 and abs(e.Vertexes[0].Y - e.Vertexes[1].Y) < 1e-6]
        b = b.makeFillet(r, e)
    return b
box = lambda x0, y0, x1, y1, z0, z1: Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
cyl = lambda x, y, d, z0, z1: Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))
def hexp(x, y, af, z0, z1):
    r = af / math.sqrt(3)
    pts = [V(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i)), z0) for i in range(7)]
    return Part.Face(Part.makePolygon(pts)).extrude(V(0, 0, z1 - z0))

o = CLR + WALL
# ---------------- base ----------------
base = rbox(-o, -o, W + o, H + o, RC + o, 0, ZTOP).cut(rbox(-CLR, -CLR, W + CLR, H + CLR, RC + CLR, FLOOR, ZTOP))
for x, y in P["holes"]: base = base.fuse(cyl(x, y, 7.5, 0, ZB))
for x, y in P["rests"]: base = base.fuse(cyl(x, y, 5.0, 0, ZB))
for x, y in P["holes"]:
    base = base.cut(cyl(x, y, SCREW_D, -1, ZB + 1)).cut(hexp(x, y, NUT_AF, -1, NUT_T))
ux = (P["usb"][0] + P["usb"][2]) / 2
base = base.cut(rbox(ux - 6.5, H, ux + 6.5, H + o + 1, 0, ZT + 1.6 - 3.75, 7.5))            # USB-C plug
for b in P["pmods"]:                                                                    # PMOD sockets poke through the wall
    c = (b[0] + b[2]) / 2
    base = base.cut(box(c - 8.4, -o - 1, c + 8.4, 0.5, ZT - 0.4, ZT + 9.0))
for i in range(7):                                                                      # side vents
    y = 18 + 8 * i
    base = base.cut(box(-o - 1, y - 1, -CLR + 0.5, y + 1, ZT + 9, ZT + 21))
    if not (P["headers"]["J7"][1] - 2 < y < P["headers"]["J7"][3] + 2) or True:
        base = base.cut(box(W + CLR - 0.5, y - 1, W + o + 1, y + 1, ZT + 9, ZT + 21))
base = base.removeSplitter()

# ---------------- lid ----------------
lid = rbox(-o, -o, W + o, H + o, RC + o, ZTOP, LID)
g = CLR - LIP_GAP
lip = rbox(-g, -g, W + g, H + g, RC + g, ZTOP - LIP_H, LIP_H).cut(rbox(-g + LIP_T, -g + LIP_T, W + g - LIP_T, H + g - LIP_T, max(RC + g - LIP_T, 0.5), ZTOP - LIP_H - 1, LIP_H + 2))
lid = lid.fuse(lip)
for x, y in P["holes"]: lid = lid.fuse(cyl(x, y, POST_D, ZT, ZTOP))
cx, cy = OLED_C
hw, hh = OLED_PCB[0] / 2, OLED_PCB[1] / 2
stack = OLED_GLASS_H + 1.6                    # lid underside to the back of the module board
zs = ZTOP - stack
for sx in (-1, 1):                            # corner locators around the module board
    for sy in (-1, 1):
        ox, oy = cx + sx * (hw + 0.3), cy + sy * (hh + 0.3)
        a = box(min(ox, ox + sx * 1.2), min(oy, oy - sy * 6), max(ox, ox + sx * 1.2), max(oy, oy - sy * 6), zs, ZTOP)
        b = box(min(ox, ox - sx * 6), min(oy, oy + sy * 1.2), max(ox, ox - sx * 6), max(oy, oy + sy * 1.2), zs, ZTOP)
        c = box(min(ox, ox + sx * 1.2), min(oy, oy + sy * 1.2), max(ox, ox + sx * 1.2), max(oy, oy + sy * 1.2), zs, ZTOP)
        lid = lid.fuse(a).fuse(b).fuse(c)
bosses = [(cx - BOSS_DX, cy + STRAP_DY), (cx + BOSS_DX, cy + STRAP_DY)]
for x, y in bosses: lid = lid.fuse(cyl(x, y, 7.0, zs, ZTOP))
for x, y in bosses: lid = lid.cut(cyl(x, y, PILOT, zs - 1, ZTOP + LID - 0.8))
strap = rbox(cx - BOSS_DX - 4, cy + STRAP_DY - STRAP_W / 2, cx + BOSS_DX + 4, cy + STRAP_DY + STRAP_W / 2, 2.0, zs - STRAP_T, STRAP_T)
for x, y in bosses: strap = strap.cut(cyl(x, y, SCREW_D, zs - STRAP_T - 1, zs + 1))
for x, y in P["holes"]: lid = lid.cut(cyl(x, y, SCREW_D, ZT - 1, ZTOP + LID + 1))
wx, wy = cx + OLED_WIN_OFF[0], cy + OLED_WIN_OFF[1]
lid = lid.cut(rbox(wx - OLED_WIN[0] / 2, wy - OLED_WIN[1] / 2, wx + OLED_WIN[0] / 2, wy + OLED_WIN[1] / 2, 1.0, ZTOP - 0.5, LID + 1))
if SEG7_WINDOW:
    s = P["seg7"]; lid = lid.cut(rbox(s[0], s[1], s[2], s[3], 1.0, ZTOP - 0.5, LID + 1))
for i in range(7):                                                                      # lid vents below the LCD
    x = 12 + 8 * i
    lid = lid.cut(box(x - 1, 9, x + 1, 29, ZTOP - 0.5, ZTOP + LID + 1))
lid = lid.removeSplitter()

# ---------------- mock-ups for the fit check ----------------
def comp(b, h, below=0.0): return box(b[0], b[1], b[2], b[3], ZT - (BT + below if below else 0), ZT + h)
board = rbox(0, 0, W, H, RC, ZB, BT)
for x, y in P["holes"]: board = board.cut(cyl(x, y, P["hole_d"], ZB - 1, ZT + 1))
parts = [comp(P["carrier"], 7.5), comp(P["dip"], 7.0), comp(P["seg7"], 8.5), comp(P["j12"], 8.5 + 14.0)]   # J12 with jumper plugs in it
parts += [comp(b, 5.0) for b in P["buttons"]]
parts += [comp(b, 8.6, 1.4) for b in P["headers"].values()]
parts += [box(b[0] - 1.27, -7.0, b[2] + 1.27, 5.9, ZT, ZT + 5.2) for b in P["pmods"]]
parts += [box(b[0] - 1.27, b[1] - 1.0, b[2] + 1.27, b[3] + 1.0, ZB - 1.4, ZB) for b in P["pmods"]]
parts += [box(P["usb"][0] - 0.3, P["usb"][1], P["usb"][2] + 0.3, H + 0.3, ZT, ZT + 3.3)]
for p in parts: board = board.fuse(p)
lcd = box(cx - hw, cy - hh, cx + hw, cy + hh, zs, zs + 1.6)                                    # module board
lcd = lcd.fuse(box(cx - 30.25, cy - 18.5, cx + 30.25, cy + 18.5, zs + 1.6, ZTOP))             # glass, resting on the lid underside
lcd = lcd.fuse(box(cx - 10, cy - hh + 1, cx + 10, cy - hh + 7, zs - 8, zs))                   # connector and cable allowance on the back

vol = lambda a, b: round(a.common(b).Volume, 3)
chk = {"base_vs_board": vol(base, board), "lid_vs_board": vol(lid, board), "lid_vs_base": vol(lid, base), "lid_vs_lcd": vol(lid, lcd), "strap_vs_lcd": vol(strap, lcd), "strap_vs_board": vol(strap, board), "strap_vs_lid": vol(strap, lid), "strap_vs_base": vol(strap, base),
       "lcd_vs_board": vol(lcd, board), "lcd_vs_base": vol(lcd, base),
       "outer_mm": [round(W + 2 * o, 1), round(H + 2 * o, 1), round(ZTOP + LID, 1)],
       "oled_back_above_board": round(zs - ZT, 2), "strap_underside_above_board": round(zs - STRAP_T - ZT, 2), "tallest_board_part": 22.5,
       "clamp_screw_length_needed": round(ZTOP + LID - 0.5, 1), "boss_height": round(stack, 2),
       "base_volume_cm3": round(base.Volume / 1000, 1), "lid_volume_cm3": round(lid.Volume / 1000, 1),
       "base_valid": base.isValid(), "lid_valid": lid.isValid(), "base_solids": len(base.Solids), "lid_solids": len(lid.Solids)}
json.dump(chk, open(os.path.join(R, "out", "check.json"), "w"), indent=1)
print("CHECK", json.dumps(chk))
for n, s in (("base", base), ("lid", lid), ("strap", strap)):
    s.exportStep(os.path.join(R, "out", n + ".step")); s.exportStl(os.path.join(R, "out", n + ".stl"))
lidp = lid.copy(); lidp.rotate(V(0, 0, ZTOP + LID), V(1, 0, 0), 180); lidp.translate(V(0, 0, -(ZTOP + LID)))
lidp.exportStl(os.path.join(R, "out", "lid_print_orientation.stl"))
Part.makeCompound([base, lid, strap, board, lcd]).exportStep(os.path.join(R, "out", "assembly.step"))
mesh = {}
for n, s in (("base", base), ("lid", lid), ("strap", strap), ("board", board), ("lcd", lcd)):
    v, f = s.tessellate(0.2); mesh[n] = {"v": [[round(p.x, 3), round(p.y, 3), round(p.z, 3)] for p in v], "f": [list(t) for t in f]}
json.dump(mesh, open(os.path.join(R, "out", "mesh.json"), "w"))
print("DONE")
