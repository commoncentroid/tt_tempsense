"""Tile floorplan shared by the digital macro's pin template and the tile assembly. All numbers in um.
python3 -I tile_plan.py   writes digital/pins.def (pin template for LibreLane's FP_DEF_TEMPLATE)"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
TOPCELL = re.search(r'(?m)^\s*top_module:\s*"([^"]+)"', (ROOT / "info.yaml").read_text()).group(1)   # single source: info.yaml
TILE_W, TILE_H = 334.88, 225.76
MX, MY, MW, MH = 1.0, 6.0, 84.0, 206.0            # digital macro origin and size
AX, AY = 87.3, 3.0                                # analog block origin
STRAP_Y = MY + MH + 1.0                           # metal3 strap that ties uio_oe high (the OE_LOW pins go to ground on a strap at TRACK0, left of the tracks)
TRACK0, TPITCH = STRAP_Y + 0.9, 0.7               # metal3 tracks above the macro (15 tracks)
OE_LOW = [3]                                      # uio pins that are inputs: uio_oe tied to ground
info = json.loads((ROOT / "mag" / "analog" / "tile_info.json").read_text())
tdef = (ROOT / "def" / "tt_block_2x2_pg.def").read_text()
TPIN = {m[0]: int(m[1]) / 1000 for m in re.findall(r"- (\S+) \+ NET.*?PLACED \( (\d+) \d+ \)", tdef, re.S)}     # tile pin centre x
bus = lambda n: [f"{n}[{i}]" for i in range(8)]
# macro pin -> tile pin
MAP = {f"uio[{i}]": f"uio_out[{i}]" for i in range(8)} | {f"seg[{i}]": f"uo_out[{i}]" for i in range(8)} | \
      {f"ui_in[{i}]": f"ui_in[{i}]" for i in range(8)} | {"rst_n": "rst_n", "clk": "clk", "test_en": "uio_in[3]"}
STRAIGHT = [p for p in MAP if MX + 1.5 < TPIN[MAP[p]] < MX + MW - 1.5]            # tile pin is directly above the macro
JOG = sorted((p for p in MAP if p not in STRAIGHT), key=lambda p: TPIN[MAP[p]])     # nearest tile pin first = lowest track
NORTH = {p: TPIN[MAP[p]] - MX for p in STRAIGHT} | {p: 51.0 - 1.84 * i for i, p in enumerate(JOG)}      # macro x
TRACK = {p: TRACK0 + TPITCH * i for i, p in enumerate(JOG)}                         # tile y of each jogged net's track
EAST = {n: AY + info["edge_y"][n] / 200 - MY for n in ("chop", "bs", "comp")}       # macro y
EAST["valid"] = 20.06
OUTS = [p for p in MAP if p.startswith(("uio", "seg"))] + ["chop", "bs", "valid"]

if __name__ == "__main__":
    L = ['VERSION 5.8 ;', 'DIVIDERCHAR "/" ;', 'BUSBITCHARS "[]" ;', 'DESIGN tsense_digital ;', 'UNITS DISTANCE MICRONS 1000 ;',
         f'DIEAREA ( 0 0 ) ( {int(MW * 1000)} {int(MH * 1000)} ) ;', f'PINS {len(NORTH) + len(EAST)} ;']
    d = lambda p: "OUTPUT" if p in OUTS else "INPUT"
    for p, x in NORTH.items():
        L.append(f'- {p} + NET {p} + DIRECTION {d(p)} + USE SIGNAL\n  + PORT\n    + LAYER met2 ( -150 -400 ) ( 150 400 )\n'
                 f'    + PLACED ( {round(x * 1000)} {int(MH * 1000) - 400} ) N ;')
    for p, y in EAST.items():
        L.append(f'- {p} + NET {p} + DIRECTION {d(p)} + USE SIGNAL\n  + PORT\n    + LAYER met3 ( -400 -150 ) ( 400 150 )\n'
                 f'    + PLACED ( {int(MW * 1000) - 400} {round(y * 1000)} ) N ;')
    L += ['END PINS', 'END DESIGN']
    (ROOT / "digital" / "pins.def").write_text("\n".join(L) + "\n")
    print("straight", len(STRAIGHT), "jogged", len(JOG), "top track", max(TRACK.values()), "east", EAST)
