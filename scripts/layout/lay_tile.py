"""Assemble the Tiny Tapeout tile: template pins + digital macro + analog block + pin wiring + power stripes.
python3 -I lay_tile.py [nolvs]   -> mag/tile/<top>.mag, gds/<top>.gds, lef/<top>.lef"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lay import magic, PDK, U
import tile_plan as P
ROOT = P.ROOT; OUT = ROOT / "mag" / "tile"; TOP = P.TOPCELL
T = []                                               # magic commands
q = lambda v: f"{round(v * 200) / 200:.3f}um"       # 5 nm grid


def paint(layer, x1, y1, x2, y2):
    T.append(f"box {q(x1)} {q(y1)} {q(x2)} {q(y2)}; paint {layer}")


def via(layer, x, y):                                # via2: metal2-metal3, via3: metal3-metal4
    h = 0.14 if layer == "via2" else 0.16
    paint(layer, x - h, y - h, x + h, y + h)


def stripe(name, x1, x2):
    T.append(f"box {q(x1)} 5um {q(x2)} 220.76um; paint met4; label {name} FreeSans 0.25u -met4; port make; "
             f"port use {'ground' if name == 'VGND' else 'power'}; port class bidirectional; port connections n s e w")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    # no analog pins -> digital pin template (no ua pins)
    T.append(f"gds read {ROOT / 'digital' / 'final' / 'gds' / 'tsense_digital.gds'}")
    T.append(f"def read {ROOT / 'def' / 'tt_block_2x2_pg.def'}")
    T.append(f"cellname rename tt_um_template {TOP}; load {TOP}; select top cell; addpath {ROOT / 'mag' / 'analog'}")
    T.append(f"box position {q(P.MX)} {q(P.MY)}; getcell tsense_digital child 0 0")
    T.append(f"box position {q(P.AX)} {q(P.AY)}; getcell tsense_analog child 0 0")
    ytop = P.MY + P.MH; PINY = 224.9
    for p in P.STRAIGHT:                             # tile pin directly above the macro pin
        x = P.TPIN[P.MAP[p]]; y = ytop + 0.45
        paint("met2", x - 0.14, ytop - 0.3, x + 0.14, y + 0.2); via("via2", x, y)
        paint("met3", x - 0.4, y - 0.175, x + 0.4, y + 0.175); via("via3", x, y)
        paint("met4", x - 0.2, y - 0.2, x + 0.2, y + 0.2); paint("met4", x - 0.15, y, x + 0.15, PINY)
    for p in P.JOG:                                  # metal2 up from the macro, metal3 track, metal4 down from the tile pin
        xm, xt, y = P.MX + P.NORTH[p], P.TPIN[P.MAP[p]], P.TRACK[p]
        paint("met2", xm - 0.14, ytop - 0.3, xm + 0.14, y + 0.23); via("via2", xm, y)
        paint("met3", xm - 0.4, y - 0.175, xt + 0.4, y + 0.175); via("via3", xt, y)
        paint("met4", xt - 0.2, y - 0.2, xt + 0.2, y + 0.2); paint("met4", xt - 0.15, y, xt + 0.15, PINY)
    # uio_oe = 1: pins strapped to the macro's VDPWR stripe, except the input pins (P.OE_LOW), strapped to its VGND stripe
    lef = (ROOT / "digital" / "final" / "lef" / "tsense_digital.lef").read_text()
    pw = {n: [float(v) for v in re.search(rf"PIN {n}\b.*?LAYER met4 ;\s+RECT ([\d. ]+);", lef, re.S).group(1).split()] for n in ("VDPWR", "VGND")}
    xv = P.MX + (pw["VDPWR"][0] + pw["VDPWR"][2]) / 2; y = P.STRAP_Y
    oe = [P.TPIN[f"uio_oe[{i}]"] for i in range(8)]
    paint("met3", xv - 0.5, y - 0.175, max(oe) + 0.4, y + 0.175)
    xg = P.MX + (pw["VGND"][0] + pw["VGND"][2]) / 2; yg = P.TRACK0       # ground strap for the input pins' uio_oe
    for i, x in enumerate(oe):
        yy = yg if i in P.OE_LOW else y
        via("via3", x, yy); paint("met4", x - 0.2, yy - 0.2, x + 0.2, yy + 0.2); paint("met4", x - 0.15, yy, x + 0.15, PINY)
    for dx in (-0.3, 0.3):
        via("via3", xv + dx, y)
    if P.OE_LOW:
        xr = max(oe[i] for i in P.OE_LOW) + 0.4
        assert xr + 0.35 < min(P.MX + P.NORTH[p] - 0.4 for p in P.JOG[:1]), "ground strap would touch the first jog track"
        paint("met3", xg - 0.5, yg - 0.175, xr, yg + 0.175)
        for dx in (-0.3, 0.3):
            via("via3", xg + dx, yg)
    for n, y in P.EAST.items():                      # macro east pins meet the analog block's left-edge stubs
        if n != "valid":
            paint("met3", P.MX + P.MW - 0.5, P.MY + y - 0.15, P.AX - 0.5, P.MY + y + 0.15)
    for n in ("VDPWR", "VGND"):
        stripe(n, P.MX + pw[n][0], P.MX + pw[n][2])
    # Analog stripes: 1.2 um port stripe on the block's trunk plus tile metal 4 widening it to AW um (user request), except
    # where the block has metal 4 of another net next to the trunk (y ranges from tile_info "near", +-0.45 um).
    AW = 3.0
    for n, a in (("VDPWR", "vdd"), ("VGND", "vss")):
        x = P.AX + P.info["power"][a] / U
        stripe(n, x - 0.6, x + 0.6)
        y = 5.0
        for y1, y2 in sorted((P.AY + y1 / U - 0.45, P.AY + y2 / U + 0.45) for y1, y2 in P.info.get("near", {}).get(a, [])) + [(220.76, 0)]:
            if y1 - y > 1.0:
                paint("met4", x - AW / 2, y, x + AW / 2, min(y1, 220.76))
            y = max(y, y2)
    (ROOT / "gds").mkdir(exist_ok=True); (ROOT / "lef").mkdir(exist_ok=True)
    T.append(f"save {TOP}; select top cell; drc style drc(full); drc check; drc catchup; set n [drc list count total]; puts \"DRCTOTAL $n\"")
    T.append("foreach {w l} [drc listall why] {puts \"DRC [llength $l] $w [lrange $l 0 2]\"}")
    T.append(f"lef write {ROOT / 'lef' / (TOP + '.lef')} -hide -pinonly")
    T.append("extract all; ext2spice lvs; ext2spice -o " + TOP + ".lvs.spice")
    out = magic("\n".join(T), OUT, timeout=3000)
    print("\n".join(l[:300] for l in out.splitlines() if l.startswith(("DRC", "Error", "error")) or "rror" in l[:40])[:6000])
    # GDS in a second session: the macro is loaded read-only so its cells are copied byte for byte from the hardened GDS
    # (magic would otherwise regenerate the standard cells' implant layers, which fails the KLayout front-end deck)
    g = ROOT / 'gds' / (TOP + '.gds'); g.unlink(missing_ok=True)
    magic(f"gds readonly true\ngds read {ROOT / 'digital' / 'final' / 'gds' / 'tsense_digital.gds'}\ngds readonly false\n"
          f"addpath {ROOT / 'mag' / 'analog'}\nload {TOP}\nselect top cell\ngds write {g}", OUT, timeout=3000)
    assert g.exists(), 'GDS not written'


def lvs():
    """Whole tile: extracted layout against the macro's powered netlist + standard-cell library + analog schematic."""
    import subprocess, os
    ext = OUT / f"{TOP}.lvs.spice"
    # the tile's power stripes only meet in the Tiny Tapeout power grid above the tile; magic names the second one VDPWR_uq0
    ext.write_text(ext.read_text().replace("VDPWR_uq0", "VDPWR"))
    b8 = lambda n: f"[7:0] {n}"
    (OUT / "ref_top.v").write_text(f"""module {TOP} (clk, ena, rst_n, ui_in, uio_in, uio_out, uo_out, VDPWR, VGND);
  input clk, ena, rst_n; input {b8('ui_in')}; input {b8('uio_in')}; output {b8('uio_out')}; output {b8('uo_out')};
  inout VDPWR, VGND;
  wire bs, chop, comp, valid;
  tsense_digital tsense_digital_0 (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(uio_in[3]), .bs(bs), .chop(chop), .seg(uo_out),
    .uio(uio_out), .valid(valid), .VDPWR(VDPWR), .VGND(VGND));
  tsense_analog tsense_analog_0 (.vdd(VDPWR), .vss(VGND), .chop(chop), .bs(bs), .comp(comp));
endmodule
""")
    (OUT / "lvs.tcl").write_text(f"""set c [readnet spice {PDK}/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice]
readnet spice {ROOT}/mag/analog/ref.spice $c
readnet verilog {ROOT}/digital/final/pnl/tsense_digital.pnl.v $c
readnet verilog ref_top.v $c
lvs "{TOP}.lvs.spice {TOP}" "$c {TOP}" {PDK}/libs.tech/netgen/sky130A_setup.tcl {TOP}.lvs.log
""")
    env = dict(os.environ, PATH="/opt/eda/bin:" + os.environ["PATH"])
    subprocess.run(["netgen", "-batch", "source", "lvs.tcl"], cwd=OUT, env=env, capture_output=True, text=True, timeout=3000)
    log = (OUT / f"{TOP}.lvs.log").read_text().splitlines()
    print("\n".join(l[:200] for l in log if "Final result" in l or "Netlists" in l or "mismatch" in l.lower() or "do not match" in l)[-3000:])


if __name__ == "__main__":
    if "lvsonly" not in sys.argv:
        build()
    if "nolvs" not in sys.argv:
        lvs()
