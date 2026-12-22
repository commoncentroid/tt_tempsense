# Design notes — bandgap temperature sensor (target: Tiny Tapeout TTSKY27a, sky130A)

## Current status (2026-12-21) - read this first
This file is a chronological log. The sections below record how the design got here; where an older section disagrees
with this summary, this summary and the later sections are right.

| Item | Current value | Where |
|---|---|---|
| Tile | 2x2 Tiny Tapeout tile, 334.88 x 225.76 um; analog block 232 x 210 um, digital macro 84 x 206 um; DRC 0, whole-tile LVS match | results/layout_tile.png, scripts/layout/ |
| Circuit | PTAT/CTAT current generator with chopped OTAs and DEM, first-order current-steering sigma-delta, tails on the VBT rail, two-stage comparator, supply filter 400 ohm / 51 pF | scripts/gen_fe.py, gen_sd.py; results/sch_sdm.png |
| Conversion | 10 MHz clock, 1.25 MHz samples, 2^16 samples = 52.4 ms; T = 657.8 mu - 298.6; chop 152.6 Hz | src/tsense_digital.v |
| Nominal error | -0.35..+0.18 C, -40..125 C (closed loop, no trim) | "Headroom audit and fix" |
| Corners | schematic front end, 27 cases, after trim: worst 0.80 C; extracted layout, 5 corners x 1.62/1.98 V, untrimmed: 0.64 C | results/pvt_corners.npz, layout_corners.txt |
| Mismatch, extracted layout | 160 chips (32 seeds x tt 1.8 V and four corners): after one-point trim worst 1.75 C, median 0.7-0.8 C, about +-2 C at 3 sigma in the worst corner | results/layout_mc.txt, layout_mcc.txt |
| Loop stability | schematic >= 69.3 / 57.6 deg, extracted layout >= 62.4 / 52.1 deg (PTAT loop / VBE-to-current loop), 5 corners x 1.62-1.98 V x -40..125 C, both chopper phases | results/loopgain_*.txt |
| Noise of one reading | 19 mK rms at 25 C typical (26 at -40 C, 12 at 125 C); 15-29 mK over process corners at 25 C, 39 mK worst (sf, -40 C); no supply dependence; layout = schematic within 1 %; the modulator adds 0.4 mK | results/noise*.json, noise_corners.txt |
| Supply current | analog 42 uA at 25 C (33-55 uA over temperature); logic estimate 0.26 mW at 10 MHz | |
| Output coupling | -0.010 C per mV of supply ripple that follows the bitstream (sensitivity only; keep uio[3] low for accuracy readings) | results/pad_coupling.txt |
| Not done | nothing measured: no silicon, firmware not run on the board | |

## Architecture
(Status column as of the first schematic pass; see the table above for today's state.)
| Block | File | Status |
|---|---|---|
| PTAT core (1:8 PNP, chopped OTA1, DEM mirror, current-sensing start-up) | sim/tsense_fe.lib (from scripts/gen_fe.py) | transistor level; corners + Monte Carlo done |
| VBE-to-current (chopped OTA2, M4, R2) | sim/tsense_fe.lib | transistor level; corners + Monte Carlo done |
| Chopper / DEM switches (20 low-Vt NMOS 1/0.5, driven by chop / chopb) | sim/tsense_fe.lib (`tsense_fe`) | transistor level; static phases in corners + Monte Carlo, live toggling checked on 6 chips |
| Sigma-delta integrator, comparator, current steering | — | behavioral model only (scripts/sd_model.py) |
| Decimator, °C conversion, BCD, 7-seg sequencer, chop clock | src/tsense_digital.v | RTL + testbench pass; ~833 sky130_fd_sc_hd cells, 8100 µm² |
| Top-level analog layout (2x2 tile) | — | not started |

Figures: results/arch_system.png, results/arch_frontend.png, results/pvt_summary.png, results/sch_sdm.png (modulator,
redrawn 2026-12-21 for the VBT tails and two-stage comparator), results/layout_tile.png (redrawn 2026-12-21 from the
current layout by scripts/layout/render_tile.py).

## Front-end sizes (scripts/gen_fe.py SIZES)
- R1 = 4, R2 = 48 units of xhigh_po_2p85, 24.5 µm long.
- Every VG / VG2 mirror device and both OTA tails: pfet_01v8_lvt 4/4 with a 290 kΩ source resistor
  (xhigh_po_0p69, 100 µm; ≈0.24 V drop). Low-Vt is needed for headroom with the degeneration.
- OTA: lvt PMOS pair 20/2 in its own well, lvt NMOS load 8/2; drives an lvt NMOS (16/2) that pulls a PMOS diode.
  OTA2 tail is half current (L×2); Mdrv2 has 150 kΩ source degeneration.
- Compensation: Cc1 = 40×40 µm MIM (≈3.2 pF) at vn1, Cc2 = 50×50 µm (≈5 pF) at vn2.

## Results (current design, real chopper switches)
- Nominal (tt, 1.8 V): I_PTAT 0.60…1.03 µA, I_CTAT 0.93…0.57 µA over −40…125 °C.
  T10 = (count·6588 >> 16) − 2984; peak error 0.30 °C. Real vs ideal switches: 0.005 °C shift.
- Live chopping (scripts/chop_dynamic.py; chop toggling every 409.6 µs, 1 ns edges, nominal + 5 mismatch seeds,
  −40/27/125 °C): time-averaged reading differs from the static two-phase average by ≤ 0.010 °C.
- Loop stability (scripts/loopgain.py, 5 corners × 1.62/1.8/1.98 V × −40/27/125 °C, all 45 points per loop solved):
  PTAT loop phase margin ≥ 69.3°, VBE-to-current loop ≥ 57.6° (results/loopgain_corners.txt for 1.8 V, regenerated
  2026-12-21 for the current design, and results/loopgain_supply.txt for 1.62/1.98 V; the pre-redesign file
  loopgain_switched.txt, 64.8° / 55.6°, was removed). Layout figures are in "Headroom audit and fix" below.
- Corners (9 corners × 3 supplies, chopped, one-point trim at 25 °C): max 0.80 °C (ss, 1.62 V) on the current design.
  Before the headroom redesign: median worst error 0.59 °C, max 1.83 °C (sf, 1.62 V, −40 °C; an amplifier headroom limit).
  Two 1.62 V slow-corner runs settle slowly at −40/−25 °C (>0.1 % drift between 80 and 100 µs).
- Monte Carlo (200 chips, tt_mm, 1.8 V), worst error per chip over −40…125 °C after trim:
  | | spread at 25 °C before trim | median | 90th pct | max |
  |---|---|---|---|---|
  | chopped | σ 2.4 °C | 0.78 °C | 1.31 °C | 1.88 °C |
  | not chopped | σ 10.2 °C | 2.5 °C | 5.8 °C | 21.0 °C |
  Chopping is required. Trim used: −6.5…+5 °C (available ±16 °C in 0.5 °C steps). Rerun 2026-12-21 on the current
  schematic (run_pvt.py mc 200, 200/200 clean; spread taken at the 20 °C grid point; results/pvt_mc*.npz and
  results/pvt_summary.png regenerated). Before the headroom redesign: σ 2.2 / 10.9, median 0.72 / 2.7, max 2.26 / 22.3.
  (Mismatch draws differ from the ideal-switch run, so compare statistics, not individual chips.)

## Simulation notes
- One power-up transient per temperature (DC sweeps give non-physical solutions); gear, 50 ns step, reltol 1e-4.
  AC loop-gain decks take their operating point from a power-up transient (wrnodev → .nodeset).
  Looser settings put ~0.5 % of power-ups on an impossible state (VG at −1 V); run_pvt.py flags any rail below ground.
- Monte Carlo seed must be `.options seed=N` in the deck.

## Known risks / to do
1. chopb must be generated (inverter) and the chop/chopb skew is not modelled; the sigma-delta must spend equal
   time in both phases. Cold, 1.62 V, slow-NMOS corner is the accuracy limit (1.8 °C).
2. Sigma-delta at transistor level: integrator OTA, clocked comparator, current-steering switches.
3. Slow settling at 1.62 V, slow corner, below −25 °C; check start-up time there once the modulator exists.
4. No layout yet: resistor and PNP matching assume common-centroid layout; parasitics not extracted.
5. Digital macro must be hardened (LibreLane; needs Docker or GitHub Actions) and placed inside the analog layout.
6. 7-segment mapping uo_out[0..7] = a..g, dp is assumed from the demo board convention; confirm.
7. Top module name needs the GitHub username.

## Sigma-delta modulator (scripts/gen_sd.py -> sim/tsense_sdm.lib, schematic results/sch_sdm.png)
First-order, continuous-time, charge balancing. bs=0: I_PTAT into summing node S; bs=1: I_CTAT pulled out of S
through a 1:1 degenerated NMOS mirror whose devices are exchanged by chop. Idle current goes to dummy node D,
held at vcm by a unity-gain buffer. Ones-density mu = I_PTAT/(I_PTAT+I_CTAT). vcm = VBE of a 4th PNP.
Integrator and buffer: 5-T PMOS-input OTA (pair 40/1, load 8/2, tail 2 x 8 x I_PTAT ~ 13 uA); Cint MIM 63x63 (~8 pF),
Cd MIM 20x20. Comparator: NMOS pair 8/1, PMOS mirror 4/1, ~6 uA tail, two inverters. Sample rate clk/8 = 1.25 MHz
(RTL DIV_LOG=3, 2-flop synchroniser); conversion 2^16 samples = 52 ms.

Full-chain results (front end + modulator, both chop phases averaged, 1024-sample windows, scripts/sweep_sdm.py):
- Nominal, 12 temperatures: +-0.33 C with K1=6578, K0=2986 (results/sdm_fit.json; now in src/tsense_digital.v).
- Modulator's own error: +0.33 C at -40 to +0.69 C at 125 C, spread <0.1 C over corners and mismatch; absorbed by the fit.
- Corners (5 x 1.62/1.98 V x -40/25/125 C): max 1.54 C (sf, 1.62 V, -40 C: the front-end headroom limit), median 0.60 C.
- Mismatch, 24 chips, 1.8 V: 2.1 C sigma before trim; after one-point trim at 25 C median 0.83, max 1.58 C;
  trim range -5.0..+3.5 C. Single chop phase modulator error is -2.4..+3.4 C (NMOS mirror mismatch), so chop is required.
- vint stays within 0.33..0.95 V; S ripple <= 34 mV, D ripple <= 29 mV.
Not covered: noise, a real flip-flop sampling comp (ideal sampler, 210 ns early), full 65536-sample conversion,
chopb generation/skew, layout parasitics.

## Layout (scripts/layout/, output in mag/)
Scripted flow, all batch: `python3 -I scripts/layout/lay_analog.py` regenerates mag/analog/tsense_analog.mag, runs magic
DRC (full deck), extracts, and runs netgen LVS against mag/analog/ref.spice (flattened from the two simulated .lib files
plus a chop -> chopb inverter). `lay.py` holds the generator: PDK device cells from magic's generators, rows of devices,
metal2 stubs -> metal3 tracks in channels (left-edge packed) -> metal4 trunks. `lay_sdm.py` / `test_ota.py` are smaller checks.
Status: tsense_analog (front end + modulator, 155 devices) is 190 x 214 um, magic DRC 0, LVS "match uniquely".
Netlist changes made for layout (sims before this used the old values):
- MIM caps split into units <= 30 um (generator limit): Cint 9 x 21x21, Cc1 4 x 20x20, Cc2 4 x 25x25.
- R1/R2 now 1 and 12 units of 98 um x 2.85 um (were 4 and 48 units of 24.5 um), one 13-stripe array, R1 in the middle.
- Inverter devices widened to >= 1 um so they can be contacted; wide FETs drawn with 2 or 4 fingers.
- 290 k and 36 k resistors drawn as shared-ring arrays (1.17 um pitch); single 0.69 um resistors need an RPM mask hint.
Not done: Tiny Tapeout tile frame/pins/power straps, digital macro (yosys estimate 8,500 um2 of cells, 166 flops),
top-level wiring, parasitic extraction + re-simulation, matching-driven placement (no dummies, no common centroid),
wide power routing, antenna/density checks, klayout DRC decks used by the TT precheck.
Post-layout check (scripts/run_pex.py, C-only extraction, tt 1.8 V, 512-sample windows, results/pex_vs_sch.txt):
schematic reads -40.34 / 25.06 / 124.77 C; extracted layout reads -39.27 / 26.37 / 125.65 C (mean of both chop phases),
i.e. a +0.9..+1.3 C shift, mostly constant, and the two chop phases now differ by 0.4-0.6 C. Cause not yet identified
(candidates: bs/bsb coupling into the summing node, the real chopb inverter). Loop still healthy (vint 0.35..0.94 V, S ripple <= 29 mV).

### Matching-driven placement (added after the first pass; supersedes the size/status above)
tsense_analog is now 235 x 209 um, 155 devices + 36 dummies, magic DRC 0, LVS match (dummies are in mag/analog/ref.spice).
- PNPs: 5x5 abutted array. Q1 centre, the eight Q2 around it, Q3 and Q4 mid-left/mid-right of the outer ring, 14 dummies (all terminals to vss).
- R1/R2: one 15-stripe array: dummy, R2 x6, R1, R2 x6, dummy. Series links alternate top/bottom between neighbours.
- 290 k and 36 k degeneration arrays: dummy stripe at each end; M1 M2 M3 Mop, M4 Moc and Mna Mnb resistors are neighbours.
- PMOS mirrors: M1 M2 M3 Mop as halves in D A B C D' D' C B A D order; M4 Moc as A B B A; dummies (to vdd) at both ends.
- Front-end OTA input pairs and NMOS loads, the integrator input pair and the I_CTAT sink mirror: halves in A B B A between dummies
  (input-pair dummies sit on the tail net because the pair is in its own well).
Not common-centroid: the degeneration resistors themselves (single stripes), buffer/comparator pairs, capacitors (no ratio needed).
Each transistor still has its own guard ring, so "common centroid" here is centroid placement of separate cells, not an interdigitated shared-diffusion array.

## Tile template (def/tt_analog_2x2.def, from TinyTapeout/tt-support-tools tech/sky130A/def/analog)
Die 334.88 x 225.76 um. All digital pins are met4, on the top edge, x = 30.8 .. 146.7 um (uio_oe, uio_out, uo_out,
uio_in, ui_in, rst_n, clk, ena from left to right). ua[7:0] on the bottom edge (unused). Power: user-drawn vertical
met4 stripes VDPWR/VGND from y = 5 to 220.76 um, >= 1.2 um wide (def/magic_init_project.tcl shows the recipe).
Floorplan implication: analog block is 235 x 209, so the digital macro gets a ~95 um wide column on the left
(about 20,000 um2 for 8,500 um2 of cells); the 19 input pins at x = 97..147 sit above the analog block and need
routing room over its top-left corner (the short switch row should move to the right to free it).
Post-layout check of the matched layout (results/pex_vs_sch.txt, tt 1.8 V, 512-sample windows, mean of both chop phases):
-39.06 / 26.07 / 125.36 C vs schematic -40.34 / 25.06 / 124.77 C, i.e. +1.28 / +1.01 / +0.59 C; chop phases differ by 0.6-0.9 C.
Cause still not identified. (An earlier failed run was a deck bug: extracted port order changed; now read from the netlist.)

### Post-layout shift: cause and fix (scripts/pex_bisect.py, results/pex_bisect*.txt)
The ~1 C post-layout shift was coupling of 2-3.4 fF from full-swing nets onto current-setting nodes: comparator output o2 ->
sink-mirror gate line ictat_o (-0.72 C when removed), inverter output o3 -> vg rail (-0.31 C), o2 -> vn2 (-0.10 C),
bs -> ictat_o (+0.61 C, opposite sign), bsb -> sink-mirror source sna (the whole chop-phase difference). Pure loading had no effect.
Sensitivity is about 0.2-0.3 C per fF: each edge injects C x 1.8 V, the mirror copies it, and a sample is only ~1.15 pC.
0.35 C of the shift is not wiring (remains with every parasitic C removed: split devices, dummies, junction areas, chopb inverter).
Fix (router + placement, no circuit change): Block(noisy=[bs, m_bsb, comp, m_o2, m_o3, chop, chopb]) puts those tracks at the
outer edge of each channel half behind the supply tracks (or one empty pitch), keeps their trunks 4 um from signal trunks;
comparator and inverters moved to the far end of the NMOS row; switches folded into the three FET rows.
Current layout: 246.6 x 207.6 um, DRC 0, LVS match; highest routing in the leftmost 60 um is at 205.7 um.
  pex T= -40  reading a  -39.84  b  -39.85  mean  -39.84  err +0.16  vint 0.72..0.93  s_pp 2
  pex T=  25  reading a   25.45  b   25.34  mean   25.40  err +0.40  vint 0.57..0.80  s_pp 2
  pex T= 125  reading a  124.78  b  124.76  mean  124.77  err -0.23  vint 0.35..0.59  s_pp 2

### Digital macro hardening (digital/, LibreLane 3.0.17 in Docker via colima)
`digital/harden.sh` runs the flow (needs `colima start`); config in digital/config.yaml, results copied to digital/final (GDS, LEF, netlists, metrics).
Macro tsense_digital 84 x 206 um, routing met1-met3, vertical met4 power stripes VDPWR/VGND. 803 logic cells (166 flops), logic 10,350 um2.
It only fits with port-input buffering and cell padding off and a 50 ps hold margin (82 x 200 and 82 x 204 failed detailed placement).
Result: routing DRC 0, magic DRC 0, klayout DRC 0, LVS 0 errors, antenna 0; setup slack 71 ns, hold slack 0.055 ns (worst corner).
Open: 140 max-slew violations at ss/100C/1.6V only (fanout buffers, 0.94 ns vs 0.75 ns limit; none at tt or ff), 1 max-fanout on the clock root (16 vs 10).
North pins are evenly spaced in tile order, NOT yet at the tile pins' x positions; uio_oe is not driven by the macro (tie at tile level).
Lint: 8 width warnings in tsense_digital.v (benign truncation/extension).

### Tile assembly (scripts/layout/tile_plan.py, lay_tile.py -> gds/, lef/)
Floorplan (um): digital macro 84 x 206 at (1, 6); analog block 246.6 x 209 at (87.3, 3). `tile_plan.py` is the single source for
positions and writes the macro's pin template digital/pins.def (FP_DEF_TEMPLATE); `lay_tile.py` reads the TT template DEF,
places both blocks, draws the wiring, runs DRC, writes GDS/LEF and runs whole-tile LVS. Rebuild order:
lay_analog.py -> tile_plan.py -> digital/harden.sh (copy runs/<last>/final to digital/final) -> lay_tile.py.
- 12 tile pins sit directly above their macro pins (via stack); 14 use met2 up / met3 track / met4 down in the 12.7 um above the macro.
- bs, chop, comp: macro east pins at the y of the analog block's left-edge met3 stubs, joined straight across the gap.
- uio_oe[7:0] strapped in met3 to the macro's VDPWR stripe (all uio are outputs). uio_in, ena, ua are unconnected.
- Power: met4 stripes y = 5..220.76: VDPWR x 19.28-20.88 and 194.35-195.55, VGND x 22.58-24.18 and 185.95-187.15.
  The analog stripes are the analog block's own vdd/vss trunks (1.2 um, full height). The two VDPWR stripes meet only in the TT grid.
- Macro routes on met1-met4 (met4 needed after the pins were clustered at the top right).
Checks: magic DRC(full) 0 on the tile; netgen LVS "Circuits match uniquely" for the whole tile (macro powered netlist + sky130_fd_sc_hd
spice + analog ref.spice; VDPWR_uq0 renamed to VDPWR in the extracted netlist; property note on sky130_fd_sc_hd__diode_2 only).
Not done: TT precheck (klayout decks, pin/boundary checks), docs/info.md, GitHub username in the top module name, tile-level PEX.
  tile-version analog block: pex T= -40  reading a  -39.60  b  -39.71  mean  -39.65  err +0.35  vint 0.72..0.93  s_pp 2
  tile-version analog block: pex T=  25  reading a   26.01  b   25.75  mean   25.88  err +0.88  vint 0.57..0.80  s_pp 2
  tile-version analog block: pex T= 125  reading a  124.98  b  124.98  mean  124.98  err -0.02  vint 0.35..0.59  s_pp 2

### Analog compaction and re-route (shared guard rings)
User direction: one guard ring around each matched array, devices inside not individually ringed, as compact as possible.
- lay.py `Ring`: FET cells generated with guard=0, placed in columns of one device or two stacked devices (bottom: all stubs
  down, top: all stubs up) inside one tap ring / one well. Stacked nf=1 devices need |D.x| >= 60 (no l=0.15) and the bottom one a
  bottom gate contact (l >= 0.4). 14 rings in two rows; row B (mostly NMOS) and row A (PMOS).
- Matching: mirrors M1/M2/M3/Mop and M4/Moc, all amplifier loads, comparator pair, sink mirror Mna/Mnb = halves cross-coupled in two
  rows with dummy columns at both ends (cc2; the two PMOS mirror groups share the dummy column between them); input pairs = A B B A
  in one row between dummies (cc1); each chopper's four switches a 2 x 2 block. No dummy rows above/below (every unit faces the ring
  on one side). Not dummied: tails Ti/Tb/Tc0, bias mirrors Md1 Mys A1_Mt Md2 Mcm0 Mbp0 A2_Mt, capacitors.
- Placement left to right: modulator | front-end amplifiers | mirrors, tails, bias; passive row reordered to match
  (Cint | Cc | PNP | R short | R chain | R long).
- Router: a net on both sides of a channel shares one track in a middle zone (stub-collision check, else two tracks + trunk);
  quiet one-sided nets run over the transistor rows (limit per net = the rings it connects to); trunk-less nets use metal1
  under the metal3 tracks; one supply shield track per half next to the full-swing rows; one-channel nets get no trunk.
Result: tsense_analog 239.0 x 172.8 um (was 246.6 x 209.0), 155 devices + 58 dummies, DRC(full) 0, LVS unique match.
No full-swing -> vg/vg2 coupling above 0.6 fF (was 2.4 fF bs-vg); remaining 1.0-1.4 fF are bs/chop to their own switch nodes.
Tile rebuilt (macro re-hardened for the new edge-pin heights): DRC 0, whole-tile LVS match. Free tile area ~17,000 um2 (22 %),
of which ~11,000 um2 is one L-shaped piece above the analog block.

### RC extraction of the analog block (lay.pex_rc; run_pex.py kinds=fcx,rcx)
Flatten -> extract -> ext2sim -> `extresist all` -> ext2spice with `extresist on` (mag/analog/tsense_analog.rcx.spice); the same
flat cell without extresist gives tsense_analog.fcx.spice for a like-for-like C-only comparison. Run the steps from a script file
(the one-shot chained call stalled). Magic extracted R on 47 of 126 nets (39 written): supplies, vg/vg2, PNP emitter nets,
iptat_o/ictat_o, m_s/m_d/m_vint, bs/chop lines; short local nets are skipped by magic. 9,085 R (8,011 on vss = p-well/substrate sheet
resistance, not a real substrate model; warnings about dummy-resistor terminals on vss), 1,722 C.
Readings, tt 1.8 V, M=512, mean of both chop phases (schematic -40.34 / 25.06 / 124.77):
  hierarchical C only  -39.85 / 25.37 / 124.69      flat C only  -39.85 / 25.37 / 124.74      flat R+C  -39.87 / 25.34 / 124.67
  phase a-b, R+C: +0.17 / +0.10 / +0.17 (C only: +0.12 / +0.03 / +0.03)
=> wiring resistance moves the reading by 0.02-0.07 C. Not covered: R on the skipped nets, tile-level wiring, corners, mismatch.

### Serial readout, OLED display and case (2026-12-13)
- uio changed: the signed whole-degree byte is gone. uio[4] = serial reading (4 bytes 8N1, clk/1024 = 9765.6 baud, byte 0 has bit 7
  set; payload {T[21:0], trim[5:0]}, T in 0.1/256 degC incl. the +0.05 degC display rounding), uio[0] = valid, others 0.
  Bit timing is taken from the conversion counter (no baud divider). uio_oe still all 1 (strap unchanged).
  RTL test (test/run_tb.py, now with a serial receiver): 15 cases PASS. Macro re-hardened: 1146 cells / 12,703 um2 (was 1189 / 13,059),
  route/magic/klayout DRC 0, LVS 0, antenna 0, setup 71.35 ns, hold 0.057 ns, 170 slow-corner slew violations (was 156).
  Tile rebuilt: DRC(full) 0, whole-tile LVS unique match.
- Demo board (TinyTapeout/tt-demo-pcb @ bbf3dd1, RP2350): socket J12 carries five spare MCU pins ADC1..ADC5 (U6 pins 52-56) plus
  3V3/GND -> the display goes there, no chip pins needed. uio[4] = GPIO29 = UART0 RX per the README table.
  Assumed, not verified: ADCn = GPIO(40+n); the Tiny Tapeout MicroPython SDK calls used in the script.
- firmware/tempsense_oled.py: MicroPython, SSD1309 over SPI on J12, 40-pixel digits + lo/hi + mu/trim lines. Not run on hardware;
  firmware/host_test.py checks the frame decoder against the chip's packing and renders screen_preview.png.
- enclosure/: parametric FreeCAD case (base, lid, strap), 90.8 x 90.8 x 37.6 mm, for the Waveshare 2.42" OLED (61.5 x 39.5 board).
  See enclosure/README.md for assumptions. Not printed.

### Hold margin and reset synchroniser (2026-12-13)
- The reported 0.057 ns hold slack (ff, -40 C, 1.95 V) was after 0.25 ns clock uncertainty and 5 % derate; worst paths are toggle
  flip-flops feeding themselves. Cause of the small number: hold-repair target set to 0.05 ns to make the macro fit.
- Reset synchroniser added in tsense_digital.v (rst_s[1:0], async assert, release two clock edges after rst_n); all other
  flip-flops reset from rst_s[1]. RTL tests PASS.
- Hold-repair target: 0.15 / 0.12 / 0.10 ns do not fit (215 / 173 / 145 hold buffers, DPL-0036); 0.08 ns fits (94 buffers).
  Macro: 1194 cells / 13,221 um2; hold slack 0.089 (ff) / 0.286 (tt) / 0.841 (ss) ns, setup 71.37 ns, 0 violations, route/magic/
  klayout DRC 0, LVS 0, antenna 0, 205 slow-corner slew violations. Tile rebuilt: DRC(full) 0, LVS unique match.

### Supply noise from the digital block (scripts/run_supply.py, results/supply_noise_run1..3.txt) - OPEN, no fix in the layout yet
Model (run_sdm.SUPPLY): RC-extracted analog block, 25 C, tt; each rail = shared R (grid + power switch, assumed 20 ohm) + block stripe
(8 ohm); digital block = capacitor (25 pF) drawing charge pulses (<1 ns) at each clock edge / each sample / extra when bs = 1.
Static IR drop: +0.02 C. Macro IR drop (OpenROAD): 0.07 mV.
Components alone: clock-edge 12 pC -0.59 C; per-sample 30 pC -0.29 C; bit-dependent 30 pC -0.07 C (fast spikes get rectified;
bitstream correlation is not the main mechanism).
Realistic split 12/10/10 pC: -0.75 C, a-b -0.21, 480 mV pp at the block (pessimistic: nothing but the macro's own C behind 20 ohm).
Fixes on that case: 50 pF decap alone -0.26 C; filter in the 1.8 V rail only (ground stays direct, it is the substrate):
200 ohm + 100 pF -0.03 C; 400 ohm + 50 pF -0.04 C (x3 noise: -0.18 C; x3 and 50 ohm shared: -0.58 C); 1 k + 20 pF -0.11 C.
Unknowns: Tiny Tapeout grid/power-switch resistance, real digital current shape, ground-path sharing. Only 25 C simulated.

### Supply filter built into the analog block (2026-12-13)
- All analog circuits run from vdda = vdd through XRflt (res_xhigh_po_5p73, l = 1.05, ~400 ohm; 2p85 l=0.5 fails poly.1a) and
  54 decap groups (nfet_01v8, 15 x 8 um fingers, 6480 um2 gate, ~51 pF at 7.9 fF/um2) in one ring on a new top row.
  Ring(midtap=True): tap bar between the two stacked devices (latch-up rule LU.2, taps within 15 um). External vdd reaches only
  the resistor and has its own stripe; vdda and vss keep full-height stripes. Schematic libs in sim/ do not contain the filter;
  mag/analog/ref.spice (LVS reference) does.
- Block 245.8 x 207.4 um (was 239.0 x 172.8), 168 devices + 58 dummies, DRC(full) 0, LVS unique match.
- RC-extracted readings (tt, 1.8 V): -39.95 / 25.30 / 124.60 (schematic -40.34 / 25.06 / 124.77), phase a-b 0.05-0.06 C.
- Supply noise with the filter in the layout (results/supply_noise_run4_filter.txt; ripple column there is at the external pin):
  R only -0.002 C; realistic 12/10/10 pC, 20 ohm shared -0.005 C (was -0.745 without filter); x3 -0.055 C; x3 + 50 ohm -0.241 C.
- Macro re-hardened for the moved edge pins: DRC/LVS/antenna 0, setup 71.44 ns, hold 0.089 ns, 213 slow-corner slew violations.
  Tile rebuilt: DRC(full) 0, whole-tile LVS unique match. Margins: 1.8 um at the right tile edge, block top at y = 210.4.
- harden.sh needs docker really up: check with `docker info`, not by grepping `colima status` ("not running" matches "running").

### Corners, mismatch and start-up on the extracted block with filter (2026-12-13)
scripts/run_layout_checks.py (corners | mc N | startup; kind=rcx or fcx). Untrimmed, nominal schematic fit. Results in
results/layout_corners.txt, layout_mc.txt, layout_startup.txt (+ .json).
- Corners (rcx, 5 corners x 1.62/1.98 V x -40/25/125, M=512): worst |error| 1.16 C (sf 1.62 V -40 C; schematic 1.54),
  ss 1.62 V -40 C -0.76 (schematic -1.20), median 0.33 C, phase a-b <= 0.14 C, vint 0.35..0.94 V. The layout reads ~0.4 C
  higher than schematic at -40 C in all corners, which hides part of the cold low-supply error; supply sensitivity remains.
- Mismatch (fcx = C only, tt_mm, 16 seeds, M=512): sigma 2.11 / 2.11 / 1.99 C at -40/25/125 (schematic, 24 seeds: 2.23 / 2.10 /
  1.94); after a one-point trim at 25 C the residual sigma is 0.27 / 0.35 C at -40 / 125 (schematic 0.46 / 0.55). Worst 4.67 C.
  Unchopped phase difference is large (up to +-38 C), so the result relies on equal time in both chop phases.
- Start-up (rcx, 7 corner/T cases, 5 us and 1 ms supply ramps, M=256): bias rails settle within 100 us of the supply in all
  cases (slowest: ss/sf 1.62 V -40 C), no stuck states. Not covered: ramps slower than 1 ms, non-monotonic supply.

### Gate-level simulation and Tiny Tapeout precheck (2026-12-13)
- test/tb_gl.v + test/run_gl.py: hardened netlist (digital/final/nl) beside the RTL, real display timing (DISP_SHIFT 22,
  ~5.5 s of chip time per case), all outputs compared on every clock. 8 cases (5 temperatures, trim +6/-32, whole degrees):
  0 mismatches, 0 unknowns over 14-22 M clocks each; display, serial frames and trim decode correctly (results/gate_level.txt).
  SDF-annotated runs (iverilog -gspecify -ginterconnect; no timing checks, 33 of ~2500 interconnects not annotated): see below.
- Precheck: precheck/run_precheck.sh (tool cloned to precheck/download/tt-support-tools, commit a329b99; python deps in
  precheck/venv; klayout via precheck/bin/klayout = the copy in the LibreLane container, so docker must be up).
  First run failed 3 of 19 checks; all fixed, now 19/19 pass:
  1. KLayout FEOL/hvtp (121 of 123): magic regenerated the standard cells' implants when writing the tile GDS. lay_tile now
     writes the GDS in a second magic session with the macro loaded `gds readonly`, so its cells are copied byte for byte.
  2. KLayout FEOL urpm width (2): the two single 0.69 um xhigh resistors had MASKHINTS_RPM (86/20, the 300 ohm/sq implant)
     instead of MASKHINTS_URPM (79/20). Magic's rpm.1 check merges both hints, so it never saw it. Fixed in lay.device();
     Block.write now always refreshes the device-cell copies. Extraction is unaffected (implant only).
  3. Pin check: analog_pins = 0 makes the precheck use tt_block_2x2_pg.def (no ua pins). Tile now built on that template
     (def/tt_block_2x2_pg.def); ua removed from the LVS reference top. src/project.v still declares ua (analog template).
     OPEN: confirm with Tiny Tapeout how a custom-layout tile with zero analog pins is classified/priced.
- After the fixes: tile magic DRC(full) 0, whole-tile LVS unique match (conb_1 resistor-length property note only).

### Antenna fix and slow-corner slew review (2026-12-13)
- Antenna (scripts/layout/antenna_tile.sh, magic on the final GDS): 2 violations on met3 jog tracks above the macro (ratios 693
  and 1447, limit 400) feeding macro inputs. Fix: DIODE_ON_PORTS: in (digital/config.yaml). Re-hardened: 1239 cells / 13,377 um2,
  DRC/LVS/antenna 0, setup 71.43 ns, hold 0.089 ns. Tile: DRC 0, LVS match, antenna 0, precheck 19/19, gate-level 8/8 PASS
  (0 mismatches) on the new netlist. SDF-annotated gate runs were stopped (superseded netlist) and not rerun.
- Slew: 202 pins at max_ss_100C_1v60 (157 nom, 135 min; 0 at tt and ff) on 20 internal data nets, 19 of them driven by the
  resizer's fanout buffers (clkdlybuf4s25_1, 10 loads each). Worst 1.056 ns against the flow's 0.75 ns constraint; the library's
  own max_transition is 1.5 ns. No clock, reset, flop-clock or port nets (bs, chop, comp, seg, uio) are involved; setup slack
  is 71 ns. Left as is. Max fanout: ui_in[2..5] (12-16 loads, input buffering off) and the clock root buffer (16).
- SDF-annotated gate-level (final netlist with input diodes; iverilog -gspecify -ginterconnect; corners max_ss_100C_1v60,
  nom_tt_025C_1v80, min_ff_n40C_1v95; full display sequence, 18.2 M clocks each): 0 mismatches vs RTL, 0 unknowns, 0 serial
  framing errors, 0 glitches on bs/chop (monitor in tb_gl.v: two edges < 90 ns apart), display "24.6", 35 serial frames.
  Limits: no setup/hold checks in iverilog; 142 SDF interconnect entries not annotated. Logs: test/gl/sdf_full_*.log.

### Tile-level extraction and simulation (2026-12-13)
- mag/tile_rc/rc.tcl: whole tile flattened with the macro as its LEF abstract (pins only), ports added on bs/chop/comp, C-only
  and R+C netlists (343 devices; 2225 C, 1328 R; no vss resistance network, unlike the block-only rcx). scripts/run_tile.py
  wraps it as tsense_analog with clk toggling at 10 MHz ("quiet") or clk + all 16 outputs toggling every sample ("stress").
- Coupling from the netlist: clk 18.9 fF total, all to rst_n / VGND / pins, none to any analog net (> 0.01 fF); same for the
  other 32 pins. bs -> m_s 1.04 fF (446 fF node), chop -> a/b 1.1-1.4 fF, chop -> ictat_o 1.2 fF.
- Tile vs block, 8 conditions, M=512: R+C differences -0.12..+0.08 C (results/tile_vs_block_rcx.txt); C-only on both sides
  -0.04..+0.09 C with three conditions at 0.000-0.002 (results/tile_vs_block_fcx.txt). Stress = quiet within 0.005 C.
  The non-zero differences have no consistent sign and are the resolution of a 512-sample run (the bit sequence either stays
  identical or diverges); no systematic tile effect is resolved at ~0.1 C. Block rcx has phase a-b ~ +0.05 C, tile ~0
  (the missing vss resistance).

## xschem schematics (analog part)

`xschem/` holds hierarchical schematics of everything except the digital macro, generated by
`scripts/xschem/gen_sch.py` (drawing library `scripts/xschem/xs.py`): `tsense_analog` (top: supply filter, decoupling,
chop inverter, three blocks), `tsense_fe`, `tsense_sdm`, `ota_sw` (chopped OTA core), `ota5`, `chopper`,
`tsense_dummies`. Open with `xschem/open.sh`; pictures in `xschem/img/` (`scripts/xschem/render.sh`).

- All signal nets are wires. Labels are used only for substrate/bulk ties: 22 `vss` labels in total (resistor
  substrate terminals on the vdd side, the four switch bulks inside `chopper`, the two comparator input bulks).
- Differences from the simulation netlists, none electrical: the four-switch groups (input/output choppers, DEM
  switches, current steering) are one shared `chopper` cell; the two modulator OTAs are one `ota5` cell; the OTA tail
  sources (Rs + Mt1/Mt2) sit in the front-end mirror row, because netgen does not pass subcircuit parameters and the
  two tails differ in length; `vg2` is no longer a port of the front end (nothing outside uses it); parallel units are
  drawn once with a multiplier (Q2 m=8, Cint MF=9, Cc MF=4, decoupling, dummies).
- Check: `xschem/lvs/run_lvs.sh` compares the xschem netlist with the layout reference `mag/analog/ref.spice`:
  127 devices, 74 nets, "Circuits match uniquely", no property errors. The layout already matches that reference.
- The pictures are exported without a display, where xschem leaves R=/C= value expressions unevaluated;
  `fixsvg.py` evaluates them for the pictures only. A few of those value texts land away from their device in the
  export (flipped symbols).

### Wider analog power stripes, top name in one place (2026-12-14)
- User request: analog stripes 3 um instead of 1.2 um. lay_tile.py: VDPWR (analog) is 3.0 um over the full height (x 328.45-331.45).
  VGND (analog) is 3.0 um except tile y 124.6-170.5, where it stays 1.2 um: the block has other metal 4 tracks 0.5 um either
  side of its vss trunk there. About 8.5 -> 4.5 ohm end to end (47 mohm/sq assumed). The LEF pin for VGND is still the 1.2 um
  box. Analog block untouched, so the block-level extraction and simulations still apply. A full-width VGND would need the
  block router to reserve a wider power slot (block re-route, re-extraction, post-layout sims again) - not done.
- Tile rebuilt: DRC(full) 0, whole-tile LVS unique match, antenna 0, precheck 19/19.
- Top module name: info.yaml is the only source (tile_plan.py, antenna_tile.sh, run_precheck.sh read it); scripts/set_top.sh
  renames it in info.yaml, src/project.v and the firmware. Rename not done yet (waiting for the GitHub username).
- Fill/density: the precheck has no density check for sky130. Tile densities (klayout, whole tile): diff 20%, poly 25%, li 13%,
  met1 9%, met2 7%, met3 18%, met4 15%. User decision: no fill-block shapes. Fill inside the analog block is not simulated.

## Equal metal over the PNP array (2026-12-14)

Before: metal2 coverage differed between the nine active PNP cells (Q1 19.0 %,
Q2 units 14.6-21.9 %) and a metal4 trunk crossed the centre column (6.2 %).

Changes in the generator:
- `lay.py Grid`: every column carries three full-height metal2 strips at the
  emitter slots (575 / 660 / 745). The vss emitter net always uses the middle
  slot; slots with no net are tied to vss at the bottom, so every cell sees the
  same metal2 pattern whatever it connects to.
- `Grid.notrunk` + `Block` keep-outs: no metal4 trunk is placed over the inner
  three columns (power trunks keep a further 1.3 um away).
- `lay_analog.py` writes the y-ranges where other metal4 runs close to a power
  trunk (`near` in tile_info.json); `lay_tile.py` uses them to narrow the 3 um
  analog stripes automatically (VGND is 1.2 um for tile y 124.6-170.5 um,
  as before). The hardcoded neck is gone.

Result (klayout, drawn metal over each cell):
- inner 3x3 (Q1 and Q2a-h): metal1 23.2 %, metal2 21.9 %, metal3 0, metal4 0,
  identical in all nine cells.
- dummy ring: metal2 21.8-21.9 % in rows 1-4, 14.0 % in the bottom row; metal4
  only over the outer dummy columns (46.9 % left under VGND, 6.2 % right).
- resistors unchanged: no metal2-metal4 over any of the 33 bodies.

Block size, edge pins and power trunk positions did not move, so the digital
macro was not re-hardened.

Checks on the new layout: block DRC 0, block LVS match; tile DRC 0, tile LVS
match, antenna 0 violations, precheck 19/19. Post-layout sims on the new
extraction (previous values in brackets, kept in results/prev_pnp/):
- corners (60 runs, RC): worst |error| 1.21 C (1.16), median 0.32 C (0.33).
- start-up (14 cases): bias nodes at their final value within 100 us in every
  case, readings within 0.3 C of the previous run.
- mismatch (16 runs, C only): sigma 2.12 / 2.11 / 2.01 C (2.11 / 2.11 / 1.99),
  after a 25 C trim 0.27 / 0.35 C, worst 4.67 C (same).

The simulator has no model for the effect of overlying metal on a device, so
these runs show only that the re-route did no harm; the benefit of the equal
coverage cannot be shown in simulation. Not re-run on this block: tile-level
extraction and the supply-noise runs.

## Top module renamed (2026-12-14)

`scripts/set_top.sh tt_um_commoncentroid_tempsense` (GitHub user commoncentroid). Tile rebuilt from the
same analog block and digital macro: DRC(full) 0, LVS "Circuits match uniquely", antenna 0 violations,
precheck all checks pass, RTL testbench PASS. The two "property errors" lines in the tile LVS log are
inside foundry standard cells (diode_2 junction area, conb_1 poly resistor length: extracted value vs
the library netlist), not in our devices or wiring.

## Re-verification of the final layout (2026-12-15)

Run on the final tile (equal PNP metal, 3 um stripes, renamed top). Earlier results kept in results/prev_final/.
- Tile-level (mag/tile_rc re-extracted: 343 devices, 1328 R, 2226 C; scripts/run_tile.py, M=512): tile minus block
  -0.06..+0.09 C with R+C, -0.04..+0.09 C with C only; stress (all 16 outputs toggling every sample) equals quiet within
  0.005 C. Same picture as before: no tile effect resolved at ~0.1 C. rc.log has 13 extresist "not visited" messages (not
  compared with the earlier log, which was overwritten).
- Supply noise (run_supply.py set=4, M=256, results/supply_noise_run5_final.txt): readings with noise 25.17..25.35 C against
  25.30 before the layout change (was 25.06..25.30), i.e. within 0.14 C in all four noise cases. The ideal-supply reference
  itself moved: phase b reads 25.10 (was 25.27), a-b +0.23 (was +0.06); the same condition (tt, 1.8 V, 25 C, block rcx) shows
  a-b +0.14 in the M=512 tile run. Cause not found; the mean moves by < 0.1 C. OPEN, small.
- Gate-level functional (test/run_gl.py): 8/8 cases, 0 mismatches, 0 unknowns, PASS. The SDF-annotated runs were NOT
  repeated (run_gl.py has no sdf mode; those were run by hand on 2026-12-13). Netlist and SDF are unchanged since then.
- Mismatch at corners (new: run_layout_checks.py mcc 8, C-only extraction, 8 seeds x 4 corners x 3 temperatures):
    corner     mean error -40/25/125      sigma             worst   after 25 C trim: sigma -40/125, worst
    ss 1.62    -1.35 -0.29 -0.78     2.55 2.62 2.54     5.04    0.28 / 0.37, 1.39
    sf 1.62    -1.81 -0.24 -0.67     2.74 2.78 2.64     5.82    0.28 / 0.42, 1.99
    fs 1.62    -0.35  0.00  0.09     2.36 2.47 2.43     3.75    0.25 / 0.33, 0.68
    ff 1.98    -0.28 -0.04 -0.65     2.51 2.54 2.50     4.49    0.22 / 0.39, 1.21
  (tt 1.8 V, 16 seeds: sigma 2.1, worst 4.67, after trim 0.27 / 0.35.) Mismatch sigma is 15-30 % larger at the corners and
  the cold low-supply mean shift adds to it, so untrimmed 3 sigma is about -10..+7 C at sf 1.62 V -40 C. The one-point trim
  claim of +-2 C has no margin there (1.99 C seen in 32 samples). Only 8 seeds per corner. docs/info.md updated to say so.

## Test outputs: bs and comp on uio[1], uio[2] (2026-12-15)

Two always-on observation pins, no mode bit: uio[1] = bs (the latched bitstream, 1.25 Mbit/s, the bit the decimator counts
and the one that drives the current switches), uio[2] = comp (the raw comparator output, buffered only, asynchronous).
With these the modulator can be measured without the on-chip decimator, and the comparator can be seen directly.
RTL: `assign uio = {3'b000, ser, 1'b0, comp, bs, valid};` in src/tsense_digital.v. uio_oe is still all ones in metal.
- Macro re-hardened (digital/harden.sh, run RUN_2026-12-15_15-31-46): 1242 cells (+3), 13,384 um2, utilisation 88.6 %, same
  84 x 206 um die and pin positions. Route DRC 0, magic DRC 0, klayout DRC 0, LVS 0, antenna 0. Setup slack 58.4 ns (was
  71.4: comp now has a combinational path to a pin), hold slack 0.088 ns, no setup or hold violations. 197 max-slew and 5
  max-fanout warnings at the slow corners.
- Tile rebuilt: DRC 0, LVS "Circuits match uniquely" (same two foundry-cell property notes), antenna 0, precheck 19/19.
- Gate-level: functional 8/8, 0 mismatches, 0 unknowns. SDF-annotated (new script test/run_gl_sdf.sh, results in
  results/gate_level_sdf.txt), max_ss_100C_1v60 / nom_tt_025C_1v80 / min_ff_n40C_1v95: all read 24.6, 35 serial frames,
  0 bad frames, 0 mismatches, 0 unknowns, 0 glitches.
- Tile-level R+C (mag/tile_rc re-extracted, run_tile.py M=512): tile minus block -0.06..+0.09 C, unchanged from before
  the change; stress (all outputs toggling every sample) equals quiet within 0.001 C.
- Not simulated: comp driving a real pad load. comp is asynchronous, so uio[2] can show short pulses and metastable-looking
  edges; that is the point of the pin, and nothing on chip uses the pad copy.

### Test outputs gated by uio[3] (2026-12-15, later the same day; supersedes "always-on" above)

The always-on version was never committed. Reason for gating: bs toggles in step with the modulator's own decisions, so any
coupling from its pad back into the front end gives an error that depends on the reading and is not removed by chopping or
averaging; the tile-level "stress" simulation only covers wiring inside the tile, not the pad drivers, I/O supply, bond wires
or substrate of the Tiny Tapeout frame. With an enable the effect can also be measured on silicon (reading with it on vs off).
- uio[3] is now an input, test_en (active high). `assign uio = {3'b000, ser, 1'b0, comp & test_en, bs & test_en, valid};`
  test_en is not synchronised (static control; it only gates two pins). No pull-down: the pin must be driven; floating
  high just switches the test outputs on.
- Tile: new macro north pin test_en wired to tile pin uio_in[3] on a 15th metal-3 track (track pitch 0.8 -> 0.7 um to fit
  under the pins). uio_oe[3] is strapped to the macro's VGND stripe on a short metal-3 strap at the first track's height,
  left of the tracks; the other seven uio_oe stay on the VDPWR strap. Checked in the layout with magic getnode: uio_oe[3]
  = VGND, the rest = VDPWR (the tile LVS reference has no uio_oe ports, so LVS alone does not prove this).
- Macro (RUN_2026-12-15_19-33-47): 1269 cells, 13,473 um2, utilisation 89.2 %, route/magic/klayout DRC 0, LVS 0, antenna 0,
  setup slack 58.4 ns, hold slack 0.088 ns, 0 setup/hold violations, 202 max-slew and 5 max-fanout warnings (slow corners).
- Tile: DRC(full) 0, LVS "Circuits match uniquely", antenna 0, precheck passed.
- RTL testbench (tb_tsense.v now toggles test_en and checks uio[2:1] = {comp, bs} when 1, 0 when 0, other unused uio 0): PASS.
- Gate-level (tb_gl.v toggles test_en every 3 ms): functional 8/8, 0 mismatches, 0 unknowns; SDF at ss/tt/ff corners all
  read 24.6, 35 frames, 0 bad, 0 mismatches, 0 unknowns, 0 glitches.
- Tile-level R+C, M=512, re-extracted: tile minus block -0.06..+0.09 C; stress equals quiet within 0.001 C. (Stress drives
  the output pin wires from outside; it is independent of test_en.)

## Supply rail and decap wiring resistance (2026-12-15)

User question from the layout picture: little left-to-right power bussing, thin wiring to the capacitors. Measured from the
R+C extracted block (scripts/rail_resistance.py, resistor network of the vdda and vss nets; one short transient for currents).
- Analog supply current 39 uA (tt, 1.8 V, 25 C). Filter resistor drop 15.7 mV; from the filter node to an OTA device a further
  0.3 mV average; ground at the PNP array 0.7 mV average above the block's ground entry.
- Wiring resistance to source/drain/emitter terminals: vdda median 68 ohm, up to 120 ohm (one 661 ohm: the W/L = 0.42/20
  start-up device's own contact); vss median 32, up to 128 ohm. Body/tap terminals go up to 1-3 kohm (no current).
- Decap series resistance: 9.3-9.5 ohm from the filter node to the vss stripe, of which 6.3 ohm is the filter resistor's own
  hookup (before any branch: it just adds to the 400 ohm), ~2.6 ohm vdda wiring to the 54 gates, ~0.4 ohm source/drain to the
  stripe. So the decap's own ESR is about 3 ohm (zero near 1 GHz with 51 pF). Channel resistance of the 8 um long MOS
  capacitors is not in this number (rough estimate a few ohm for the 54 in parallel).
- A first calculation gave 30 ohm; that used the netlist's vss port as ground, which is a label at the left end of a thin
  bottom track, about 20 ohm away from the stripe. Wrong for the tile. The block-level simulations (run_sdm.py and everything
  built on it) feed ground in at that same point, so they are pessimistic about ground resistance, not optimistic.
- Decision (user): no layout change.

## Mismatch at corners, 32 seeds (2026-12-16)

run_layout_checks.py mcc 32 kind=fcx (C-only extraction, 32 seeds x 4 corners x 3 temperatures x 2 chop phases = 768 runs).
Text in results/layout_mcc.txt; the earlier 8-seed run is kept in results/mcc8/.

    corner     mean error -40/25/125      sigma             worst   after 25 C trim: mean -40/125, sigma -40/125, worst
    ss 1.62    -1.24 -0.27 -0.79     2.54 2.40 2.16     7.90    -0.97 / -0.52,  0.39 / 0.50,  1.74
    sf 1.62    -1.61 -0.18 -0.63     2.63 2.47 2.22     8.45    -1.43 / -0.45,  0.39 / 0.51,  2.10
    fs 1.62    -0.34 -0.02  0.10     2.38 2.27 2.05     6.68    -0.32 / +0.12,  0.36 / 0.48,  1.17
    ff 1.98    -0.19 -0.03 -0.65     2.48 2.32 2.11     6.79    -0.17 / -0.62,  0.38 / 0.50,  1.77

- Untrimmed: sigma 2.3-2.6 C, so about +-7.5 C (3 sigma) around a corner mean that is up to 1.6 C low when cold. Worst seen
  8.45 C (one seed, mc29, is a -6 to -8 C outlier at every corner).
- After a one-point trim at 25 C: the residual is a systematic corner shift (up to -1.43 C at sf 1.62 V -40 C) plus a random
  part with sigma 0.4 C at -40 and 0.5 C at 125 (the 8-seed run had underestimated these as 0.28 / 0.42). Mean - 3 sigma at
  sf 1.62 V -40 C is -2.6 C; ss -2.1; ff at 125 C -2.1; fs within 1.6. Over all 128 chips: worst 2.10, median 0.96, 90 % under
  1.62; 2 of 128 exceed 2.0 C (both sf 1.62 V).
- Conclusion: the +-2 C after-trim claim does not hold at 3 sigma at the slow-N/fast-P low-supply corner. docs/info.md now
  says +-2.5 C (3 sigma, worst corner) with the 128-chip statistics. Trim step quantisation (0.5 C, so +-0.25 C) is not
  included in any of these numbers. No tt run in this set; tt 1.8 V figures are from the 16-seed run above.

## Headroom audit and fix: VBT tail bias, two-stage comparator (2026-12-18)

Supersedes the tail and comparator descriptions and sizes in the sections above. Layout size, device counts and all
simulation results quoted before this section are for the previous revision (commit eb3df9d).

Audit (scripts/headroom.py): closed loop, schematic, operating point of every biased analog FET saved through a
conversion; margin = |Vds| - |Vdsat|, minimum and time average. 31 cases: tt 1.8 V 27 C plus tt/ss/sf/fs/ff x
1.62/1.8/1.98 V x -40/125 C. Old-design table in results/headroom_before.txt, new in results/headroom.txt.

What was wrong:
- Every amplifier tail was a degenerated copy on VG (source resistor + Vdsat below VDD). At sf 1.62 V -40 C the OTA1/OTA2
  tails were 0.13/0.11 V out of saturation and the integrator/buffer tails 0.16 V; also negative at tt and ss 1.62 V -40 C.
- The comparator (NMOS pair, VCM = VBE as common mode) had its tail in triode in every case, nominal included
  (-0.15 V nominal, -0.34 V at fs 125 C; tail current 4.1 uA at 27 C, 1.9-2.7 uA at 125 C).
- Integrator input pair at 0.00-0.01 V at fs 125 C; OTA2 pair 0.05 V.
- Mirrors were fine (>= 0.16 V) and are unchanged.

Changes:
- New bias line vbt in the front end: XMnt (nfet 1/2, gate on the start-up sense node z) copies the sense current into
  XMpt (pfet lvt 8/2 diode, no source resistor). All tails are undegenerated lvt PMOS 8/2 units on vbt: OTA1 one unit,
  OTA2 8/3, integrator 16, buffer 16, comparator 4, comparator second-stage load 2. Tail resistors removed.
  Tail L = 1 was tried and rejected (tail current 7-23 uA over corners against 9.6-16.5 uA with L = 2).
- Comparator: half-size PMOS-input OTA (pair 20/1, load 16/2; + = vint, - = vcm) -> common-source NMOS Mc5 (16/2 lvt) with
  PMOS current-source load Mc6 -> the two existing inverters. Polarity unchanged (comp = 1 when vint < VCM). NMOS bias
  rail (Mbp0, Mbn, Tc0 and their resistors) removed.
- Integrator and buffer loads 8/2 -> 32/2. OTA2 driver Mdrv2 16/2 -> 32/1.
- New ports: tsense_fe ... vg vg2 vbt; tsense_sdm vdd vss ip_in ic_in vg vbt bs chop chopb comp.

Result, worst case of the 31 (time-average margin, V):

    device              before    after    worst case (after)
    OTA1 tail           -0.129   +0.078    sf 1.62 V -40 C
    OTA2 tail           -0.109   +0.090    sf 1.62 V -40 C
    integrator tail     -0.155   +0.035    sf 1.62 V -40 C
    buffer tail         -0.154   +0.036    sf 1.62 V -40 C
    comparator tail     -0.336   +0.055    sf 1.62 V -40 C
    integrator pair     +0.013   +0.104    fs 1.98 V 125 C
    OTA2 pair           +0.048   +0.090    fs 1.62 V 125 C

- Still touching zero instantaneously: integrator output-side pair device (0.000 min, 0.106 average, fs 1.62 V 125 C) and
  the comparator tail/pair during decisions (min -0.03/-0.04 V, average +0.06/+0.09 V). Averages are positive everywhere.
- Margins at sf 1.62 V -40 C are small (35 mV on the integrator tail). Not robust below 1.62 V.

Re-verification on the schematic:
- Front-end corners (run_pvt.py corners, 9 corners x 3 supplies, chopped): after one-point trim median 0.50, 90th
  percentile 0.74, max 0.80 C (was 1.83 at sf 1.62 V -40 C; that point is now -0.63). 25 of 27 clean; ff_ll 1.8 V -40 C is
  a solver artifact (nodes at -0.4 V; with a 7 us supply ramp it gives 0.7095/1.1006 uA, normal), ss_hh 1.62 V -40 C carries
  the slow-settling flag as before.
- Loop gain at 1.8 V, 5 corners x -40/27/125 C: loop 1 PM 69.6-78.0 deg, DC gain 30.8-34.4 dB, crossover 291-477 kHz;
  loop 2 PM 58.1-62.3 deg, DC gain 35.2-43.0 dB, crossover 478-511 kHz.
  Rerun at 1.62 and 1.98 V (2026-12-19, same 5 corners x 3 temperatures, all 60 points solved, results/loopgain_supply.txt):
  1.62 V: loop 1 PM 70.0-78.9 deg, DC gain 30.6-34.3 dB, crossover 268-468 kHz; loop 2 PM 58.5-63.6 deg, 34.8-42.9 dB, 458-497 kHz.
  1.98 V: loop 1 PM 69.3-77.4 deg, DC gain 30.9-34.4 dB, crossover 306-487 kHz; loop 2 PM 57.6-61.5 deg, 35.5-43.0 dB, 486-524 kHz.
  Worst point in every case is ff 125 C. Schematic only.
  Extracted layout (2026-12-20, new script scripts/loopgain_layout.py, R+C netlist, same cuts and measurement, 5 corners x
  1.62/1.8/1.98 V x -40/27/125 C, all 90 points solved, results/loopgain_layout.txt):
  1.62 V: loop 1 PM 63.9-74.6 deg, DC gain 30.7-34.5 dB, crossover 232-404 kHz; loop 2 PM 53.1-62.5 deg, 35.4-43.1 dB, 340-412 kHz.
  1.8 V:  loop 1 PM 63.5-73.1 deg, 30.8-34.5 dB, 256-412 kHz; loop 2 PM 52.7-60.9 deg, 35.7-43.1 dB, 364-419 kHz.
  1.98 V: loop 1 PM 63.1-72.4 deg, 30.9-34.5 dB, 269-419 kHz; loop 2 PM 52.2-60.1 deg, 36.0-43.1 dB, 377-425 kHz.
  Worst points: loop 1 ff 125 C, loop 2 fs 125 C. Against the schematic the layout loses about 5 deg of phase margin and
  the crossover drops by 15-20 % (wiring capacitance on the loop nodes); DC gain is unchanged. Chop phase a only.
  Chop phase b (2026-12-21, `ph=b` on both scripts, all 90 points each): schematic identical to phase a (loop 1 PM
  69.3-78.9 deg, loop 2 57.6-63.6 deg, results/loopgain_phase_b.txt); layout loop 1 PM 62.4-74.5 deg, loop 2 52.1-62.4 deg
  (results/loopgain_layout_phase_b.txt), within 0.7 deg of phase a at the worst points.
  Four 125 C points first solved to a different operating point (the modulator nodes, held with bs = 0, were still moving
  100 us after power-up); the script compares the solved currents with the power-up transient and repeats with a 600 us
  settle when they differ. All four then agree.
- Closed loop (sweep_sdm.py): a refit would give K1 6581 / K0 2987; the RTL constants 6578 / 2986 are kept (digital macro
  not re-hardened). Nominal error -0.35..+0.18 C (was -0.33..+0.21). Corners, untrimmed, 5 x 1.62/1.98 V: max 0.89 C
  (was 1.54); worst ss 1.62 V -40 C -0.89, sf 1.62 V -40 C -0.82. vint 0.31-0.95 V.
- Analog supply current, tt 1.8 V closed loop: 32.8 / 41.5 / 54.8 uA at -40 / 25 / 125 C (was 39 uA at 25 C).

Layout:
- Analog block 232.4 x 209.5 um (was 245.8 x 207.4), 193 devices + 56 dummies. Tails for buffer and comparator sit in a
  new row-B PMOS group, the integrator tail in row A; 8 um wide tail devices in the top row use 2 fingers (as single
  fingers the block grew to 212.8 um and its routing shorted uo_out[1] to ground at the pin tracks above the macro).
- magic DRC 0; block LVS matches uniquely (119 devices, 66 nets); tile DRC 0, whole-tile LVS unique match. Edge pins and
  the digital macro are unchanged. xschem netlist against the layout reference: unique match.
- Post-layout nominal (run_pex.py M=512, tt 1.8 V): schematic -0.42 / +0.16 / -0.34 C, R+C extraction
  +0.04 / +0.33 / -0.44 C at -40 / 25 / 125 C; chop phases differ by up to 0.19 C at 25 C in the extraction.

Post-layout corners, start-up and tile (R+C extraction, run_layout_checks.py corners / startup, run_tile.py; same day):
- Corners, 5 x 1.62/1.98 V x -40/25/125 C, untrimmed, M=512: worst |error| 0.64 C (fs 1.98 V 25 C), median 0.35 C
  (previous layout 1.21 / 0.32). The cold low-supply points are now sf 1.62 V -40 C -0.36 and ss 1.62 V -40 C -0.34
  (were about -1.2 and -0.8). Chop phases differ by at most 0.13 C. vint 0.32-0.93 V, S ripple at most 32 mV.
- Start-up, 14 cases (7 corner/supply/temperature points x 5 us and 1 ms supply ramps, M=256): all start and read within
  0.52 C of the true temperature; first and second half of the conversion agree within 0.35 C; VG and VG2 at their final
  values by 100 us after a 5 us ramp.
- Tile-level extraction against the block alone, 8 cases: difference -0.18..+0.06 C (largest sf 1.62 V -40 C, -0.175;
  previous layout -0.06..+0.09). With the digital stress pattern at tt 1.8 V the reading is the same as quiet to 0.001 C.

Mismatch at corners, 32 seeds, new layout (finished 2026-12-19; run_layout_checks.py mcc 32, 768 runs, about 18 h because
ten 3-6 GB simulations at once pushed the machine into swap). Text in results/layout_mcc.txt.
Note: this run used the R+C extraction (the script default); the 2026-12-16 run on the old layout used kind=fcx (C only).
The seeds are the same numbers but the device lists differ, so chips are not comparable one to one (the old mc29 outlier
is gone; the largest untrimmed error is now 4.9 C against 8.45).

    corner     mean error -40/25/125      sigma             worst   after 25 C trim: mean -40/125, sigma -40/125, worst
    ss 1.62    -1.09 -0.46 -0.93     2.39 2.33 2.20     4.92    -0.64 / -0.47,  0.39 / 0.48,  1.59
    sf 1.62    -1.10 -0.34 -0.75     2.46 2.38 2.25     4.90    -0.76 / -0.41,  0.41 / 0.51,  1.61
    fs 1.62    -0.55 -0.13 -0.21     2.24 2.19 2.08     4.69    -0.42 / -0.07,  0.38 / 0.44,  1.17
    ff 1.98    -0.23 -0.01 -0.65     2.30 2.22 2.13     4.69    -0.22 / -0.64,  0.39 / 0.46,  1.75

- After a one-point trim, all 128 chips: worst 1.75 C (was 2.10), median 0.78 (0.96), 90 % under 1.23 (1.62), none above
  2.0 C (2 before), 4 above 1.5 C (20 before).
- The cold systematic shift at the slow low-supply corners halved: sf 1.62 V -40 C mean after trim -0.76 (was -1.43),
  ss -0.64 (was -0.97). The random part is unchanged (sigma 0.4 at -40 C, 0.5 at 125 C), as expected: the mirrors were
  not touched.
- Mean - 3 sigma after trim: sf 1.62 V -40 C -1.98 (was -2.61), ss -1.80, ff 1.98 V 125 C -2.03 (was -2.12; now the
  limiting corner, set by curvature plus the random part, not by headroom). docs/info.md now says about +-2 C (3 sigma,
  worst corner).
- Untrimmed sigma 2.1-2.5 C (was 2.0-2.6). Chop phases still differ by up to 41 C in single chips before averaging; the
  average is what the numbers above use.
- Still not included: trim step quantisation (+-0.25 C). Noise is covered in its own section below.

Mismatch at the typical corner, new layout (2026-12-21; `run_layout_checks.py mc 32 kind=rcx P=4`, tt_mm 1.8 V, 32 seeds
x 3 temperatures x 2 chop phases = 192 runs, all solved, 5 h 40 min; results/layout_mc.txt and .json, which replace the
16-seed C-only run on the old layout).

    corner     mean error -40/25/125      sigma             worst   after 25 C trim: mean -40/125, sigma -40/125, worst
    tt 1.8     -0.58 -0.23 -0.82     2.33 2.28 2.17     4.61    -0.34 / -0.59,  0.40 / 0.46,  1.68

- After a one-point trim: worst chip 1.68 C, median 0.72, 90 % under 1.16. Mean - 3 sigma: -1.55 C at -40 C, -1.97 C at
  125 C; mean + 3 sigma +0.86 / +0.79. The typical corner sits inside the four corners above (worst there 1.75,
  -2.03 at ff 1.98 V 125 C), so the "about +-2 C (3 sigma, worst corner)" statement stands.
- Trim needed at 25 C: -3.8..+4.6 C over the 32 chips; the trim range is -16..+15.5 C.
- vint 0.31-0.94 V, S ripple at most 29 mV. Chop phases differ by up to 41 C in single chips before averaging.
- run_sdm.py now saves only the signals it reads (.save): a run on the R+C netlist needed about 6 GB with every node
  kept and 0.2 GB now, so runs no longer push the machine into swap. run_layout_checks.py has P= for runs at once.

GitHub workflows have not run on this layout.

## Noise of the reading (simulated 2026-12-19, scripts/run_noise.py)

Method: schematic front end, tt, 1.8 V, ideal chop phases. Small-signal noise analysis in each chop phase with the
output defined as the reading itself, dT = K1/10 * (Ic dIp - Ip dIc)/(Ip + Ic)^2, so correlation between the two
currents is handled by the simulator. Per device, the sign of its gain in each phase (1 A AC test current across it)
splits its noise into a part that passes straight through and a part the chopper moves to the odd chop harmonics.
The result is weighted the way the firmware measures noise (RMS difference of neighbouring 52 ms conversions / sqrt 2).
Quantisation noise of the first-order modulator comes from a direct count model. Per-device shares were checked to
add up to the simulator's total.

| T (C) | devices (mK rms) | of which chopped residue | with the chopper stopped | quantisation | total per conversion | scatter of chart points over 64 s |
|---|---|---|---|---|---|---|
| -40 | 25.8 | 3.6 | 34.1 | 5.0 | 26.3 | 48 |
| 25  | 18.8 | 3.1 | 26.7 | 5.0 | 19.5 | 35 |
| 125 | 11.0 | 2.2 | 17.4 | 5.0 | 12.0 | 20 |

- About 60 % of the device noise power is 1/f noise of Q1 and most of the rest is the eight Q2 devices. The bipolars
  are not chopped (the chopper swaps the op-amp inputs and M1/M2, not the transistors that set dVBE), so this part
  passes straight through and averaging more conversions barely reduces it.
- This rests on the PDK's flicker parameters for the PNP (kf = 4.94e-11, af = 1.30). At 0.77 uA they put the 1/f
  corner of the base current in the hundreds of kHz, which is very high for a bipolar. The model may be pessimistic;
  there is no way to tell before silicon. If it is, the floor is the 5 mK of quantisation plus about 3 mK of chopped
  residue and 1 mK of white noise (white level 0.36 mK/rtHz at 25 C), i.e. about 6 mK.
- The op-amp 1/f noise is removed by the chopper as intended: OTA1's four transistors are the largest MOS
  contributors and appear only in the chopped residue.
- Consequence for the display: the 0.1 C digit is steady. The OLED firmware's noise readout and strip chart (0.2 C
  full scale at its tightest) will show it. Measured noise near 20 mK at room temperature means the model is right;
  near 6 mK means the PNP model is pessimistic.
- Not included: noise of the integrator, comparator and VCM buffer (inside the loop, shaped like quantisation noise),
  switch resistance, supply and substrate noise, digital coupling, other corners. The treatment of
  chopping assumes the loops settle within a small part of a chop phase.

Extracted layout (2026-12-20, `python3 -I scripts/run_noise.py tt 1.8 rcx`, R and C extracted netlist, about 20 min;
results/noise_rcx.json, results/noise_rcx.png). Same method; the output mirror drains are cut out of the modulator's
input nets and measured at a fixed voltage, the chop phase is set by the real chop pin, parasitic resistors count as
noise sources (they are not among the eight largest contributors at any temperature).

| T (C) | device noise, layout (mK) | schematic | chopped residue | chopper stopped | total, layout | schematic |
|---|---|---|---|---|---|---|
| -40 | 25.7 | 25.8 | 3.6 | 34.0 | 26.2 | 26.3 |
| 25 | 18.7 | 18.8 | 3.1 | 26.7 | 19.4 | 19.5 |
| 125 | 10.9 | 11.0 | 2.2 | 17.4 | 12.0 | 12.0 |

- Layout and schematic agree within 1 %; Q1 carries 58-60 % of the device noise power in both. Layout parasitics do not
  change the noise of the reading.
- Solver trap found on the way: with ngspice's KLU solver the operating point of the extracted netlist came out with the
  chop pin at 0 V although it was driven to 1.8 V, so both phases looked identical and chopping appeared to cancel
  nothing (26.7 mK at 25 C, equal to the chopper-stopped figure). The script uses the sparse solver throughout, takes
  the sign of each device's gain from a 0.1 nA DC push, and checks that this run sits at the same operating point as
  the noise run. A direct DC check confirmed that the OTA load devices change sign between phases.
- Still assumptions: quasi-static chopping; integrator and comparator amplifier noise by hand estimate only (below).

Corners and supply (2026-12-20, schematic, `run_noise.py corner vdd`, 5 corners x 1.62/1.8/1.98 V; table in
results/noise_corners.txt, numbers in results/noise_<corner>_<vdd>V.json). Total noise of one conversion, mK rms, at 1.8 V:

| corner | -40 C | 25 C | 125 C | n-well resistance factor in the corner |
|---|---|---|---|---|
| fs | 19.9 | 14.8 | 9.5 | 1.9 |
| ss | 23.5 | 17.3 | 10.9 | 1.3 |
| tt | 26.3 | 19.5 | 12.0 | 1.0 |
| ff | 29.1 | 21.6 | 13.2 | 0.8 |
| sf | 39.3 | 29.5 | 17.8 | 0.42 |

- Supply: no effect. 1.62 V and 1.98 V differ from 1.8 V by less than 0.5 % in every corner.
- Process: a factor of two between fs and sf. The whole change is in the 1/f noise of Q1 and Q2 (Q1 stays at 56-63 % of
  the power); chopped residue (3.1 mK at 25 C) and quantisation (5.0 mK) do not move. The PDK's PNP model scales its
  current gain with the n-well sheet resistance factor (bf ~ factor^0.95), which the fet corner files set as in the table:
  lower gain, more base current, more 1/f noise. So the corner spread is as trustworthy as the PNP 1/f model itself.
- Worst case is sf at -40 C, 39 mK rms: still under half of the 0.1 C display digit.
- Extracted layout (R+C) at tt, 1.62 and 1.98 V (results/noise_rcx_tt_1p62V.json, noise_rcx_tt_1p98V.json): total
  26.2 / 19.4 / 12.0 mK and 26.1 / 19.4 / 12.0 mK at -40 / 25 / 125 C, the same as at 1.8 V and as the schematic to
  within 1 %.
- Extracted layout at the other corners, 1.8 V (2026-12-21, results/noise_rcx_<corner>_1p80V.json), total mK at
  -40 / 25 / 125 C: ss 23.3 / 17.3 / 10.9, ff 28.9 / 21.5 / 13.2, sf 39.1 / 29.3 / 17.8, fs 19.8 / 14.7 / 9.4.
  Each is within 1 % of the schematic value in the table above.
- Modulator (2026-12-21, new script scripts/run_noise_sdm.py, schematic, tt 1.8 V, results/noise_sdm.json). The
  earlier figures stop at the front end's output currents. Here the front end and the modulator are solved together in
  both bitstream states with the summing node held at VCM; each device's gain to the current in S is taken with its sign
  in both states and both chop phases (reading = Ip0 / (Ip0 + Ic1)). Device noise of one conversion, mK rms:

  | T (C) | front end + modulator | front-end devices alone | modulator devices alone |
  |---|---|---|---|
  | -40 | 25.82 | 25.82 | 0.33 |
  | 25 | 18.79 | 18.78 | 0.42 |
  | 125 | 10.94 | 10.93 | 0.51 |

  The front-end part reproduces run_noise.py (25.84 / 18.81 / 10.95), which checks the method. The modulator's part is
  the I_CTAT sink mirror (Mna, Mnb): its 1/f noise is removed by the DEM (through 0.03 mK), what is left is chopped
  residue. VCM reference, switches and dummy buffer are below 0.02 mK. Added in quadrature it changes nothing.
  Not simulated, hand estimates only: (a) integrator and comparator amplifier noise reaches the reading through charge
  on the parasitic capacitance of S, which is bounded over a conversion like quantisation error, and through the
  charge moved when the steering switches toggle between S and D, f_toggle x C x (vS - vD): with 100 fF, 0.6 MHz and
  5 uV rms of low-frequency amplifier noise (both assumed) that is 0.3 pA on 0.8 uA, about 0.1 mK; (b) switch kT/C
  noise, 18 aC per toggle against 0.6 pC per sample, averages to below 0.1 mK over 65536 samples.
- Script changes on the way: results are named by corner and supply; the gain-sign step is repeated until every device
  is done (ngspice ends that deck without a message after about 15 pushes at -40 C; the rest run fine in a new deck).

## Coupling from output switching: sensitivity to bitstream-correlated supply ripple (2026-12-21)
scripts/run_padbounce.py, results/pad_coupling.txt. The pad drivers and their supplies are outside the tile and their
current paths are not known, so this is a sensitivity, not a prediction. The supply at the tile pins is stepped by dV
(5 ns edges) for as long as the feedback bit is 1: the worst kind of disturbance, and what the test outputs could cause
when uio[3] is high and the bitstream drives a pad. R+C netlist, tt 1.8 V, 25 C, M = 512, both chop phases.

    dV while bs = 1     reading (mean of phases)    shift
        0 mV                 25.335
    +5 / -5 mV          25.277 / 25.430         -0.058 / +0.095 C
    +20 / -20 mV        25.122 / 25.512         -0.212 / +0.178 C
    +50 / -50 mV        24.800 / 25.798         -0.534 / +0.463 C

- About -0.010 C per mV, linear from 20 to 50 mV in both directions (the 5 mV points are at the resolution of a
  512-sample run, a few hundredths of a degree). 10 mV of bitstream-correlated ripple is a 0.1 C shift.
- The built-in filter (400 ohm, 51 pF, corner near 8 MHz) does not help against this: the disturbance is at the bitstream
  rate. A constant shift is removed by the one-point trim; the part that changes with temperature (the ones-density
  goes from 0.39 to 0.64) is not.
- With uio[3] low the bitstream does not reach a pad, and the bit-dependent current of the digital block itself was
  covered in "Supply filter built into the analog block" (-0.005 C at the realistic estimate). So: take accuracy
  readings with uio[3] low (the firmware default), and compare low against high on silicon to see the real size.
- Only 25 C and tt. The ripple amplitude on the real chip is unknown.
- Solver: KLU aborted the transient as soon as the supply depended on the bitstream; these runs use sparse
  (run_sdm.SPARSE). The 0 mV sparse reading (25.335) agrees with the KLU reading of the same netlist (25.30) to 0.04 C.

## Stale results regenerated (2026-12-21)
- results/pvt_mc.npz, pvt_mc_nochop.npz, pvt_summary.png: 200-chip schematic Monte Carlo rerun on the current design.
- results/loopgain_corners.txt: 1.8 V, current design. results/loopgain_switched.txt (pre-redesign) removed.
- results/sch_sdm.png: scripts/draw_sdm_schematic.py updated to the current modulator (VBT tails, PMOS-input
  comparator with a second stage, 32/2 loads, inverter sizes).
- results/layout_tile.png: new scripts/layout/render_tile.py draws the tile from the .mag files (analog block,
  digital macro and its standard cells).
