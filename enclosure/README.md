# Case for the Tiny Tapeout demo board + 2.42 inch OLED (draft, not printed yet)

Source of dimensions: `download/tt-demo-pcb/tinytapeout-demo.kicad_pcb` (TinyTapeout/tt-demo-pcb, commit bbf3dd1, 2026-08-29,
RP2350 board "tt-etr-dbv3"). Board 85 x 85 mm, corner radius 3.2, two 3.2 mm holes at (4, 81) and (77, 8.5) mm.
The repository's `tinytapeout-demo.step` is an OLDER, different board (104.5 x 81 mm) - used only for typical part heights.

Rebuild: `python3 -I scripts/board_info.py <board.kicad_pcb>` -> `python3 -I scripts/case_params.py` ->
`freecadcmd scripts/make_case.py` -> `python3 -I scripts/render_case.py`. Parameters are at the top of `scripts/make_case.py`.

Outputs in `out/`: base.stl, lid_print_orientation.stl (lid flipped, flat face down), strap.stl, *.step, assembly.step,
check.json, pictures. Outer size 90.8 x 90.8 x 37.6 mm.
Hardware: 2 x M3x40 screw + M3 nut (lid posts clamp the board through its two mounting holes into nut pockets under the base;
37 mm needed, trim or use washers), 2 x M3x6 self-tapping screws for the strap that holds the OLED against the lid.

OLED: Waveshare 2.42inch OLED Module (SSD1309, 128x64), board 61.5 x 39.5 mm, active area 55.01 x 27.49 mm (product page).
It sits glass-first against the lid underside between four corner locators and is held by the strap, so the module's own
mounting holes are not used. It wires to socket J12 (see firmware/tempsense_oled.py).

Assumed, to verify before printing: glass height above the module board (2.0), active area centred on the board, nothing on the
module's back where the strap crosses (move it with STRAP_DY), PMOD sockets overhanging the board edge by about 7 mm (from the old
3D model), part heights, jumper plugs in J12 reaching 22.5 mm above the board, and that the board can be tilted in with the PMOD
sockets going through the wall openings first. The collision check (all 0 mm3) is against simplified box models, not real parts.
The DIP switches and buttons are not reachable with the lid on (the microcontroller can drive the inputs).
