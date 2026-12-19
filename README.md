![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg)

# Bandgap temperature sensor for Tiny Tapeout (sky130, TTSKY27a)

A bandgap temperature sensor with a first-order sigma-delta converter. It shows degrees Celsius on the
demo board's 7-segment display and sends each reading on a serial pin. Custom analog layout plus a
hardened digital block in a 2x2 tile; top module `tt_um_commoncentroid_tempsense`.

- [Project documentation: how it works, how to test, pinout](docs/info.md)
- [Design notes: decisions, checks and simulation results](DESIGN_NOTES.md)
- `gds/`, `lef/`: the submitted layout. `scripts/layout/`: the generator that draws it. `xschem/`: schematics.
- `firmware/`, `enclosure/`: optional OLED readout and printed case for the demo board.

Accuracy figures are from simulation only; there is no silicon yet.

## Checking the OLED firmware without the board

`firmware/tempsense_oled.py` has not run on hardware yet. Three checks run on a computer instead. They need
Python 3 with numpy and matplotlib, and Icarus Verilog (`iverilog`, `vvp`) for the co-simulation.

**Quick test** (seconds): the frame decoder, noise, drift and chop calculations, and that every screen fits.

```bash
python3 firmware/host_test.py
```

**Chip-to-firmware co-simulation** (about six minutes): runs the real digital block (`src/tsense_digital.v`) around a
modelled modulator for several seconds of chip time, records the serial and bitstream pins, then runs the unmodified
firmware against stand-in UART, PIO, SPI display and board models. It checks every number on every screen update
against what was put into the chip, in three scenarios, and prints `PASS` or the failed checks.

```bash
python3 firmware/cosim/cosim.py
```

The pin recordings go into `firmware/cosim/run/` (not kept in git) and the last screens into
`firmware/cosim/cosim_screens.png`. After a change to the firmware only, the recordings can be reused, which takes
a few seconds:

```bash
python3 firmware/cosim/cosim.py --reuse
```

Run it in full again after changing the Verilog, `firmware/cosim/tb_cosim.v`, or a scenario at the top of `cosim.py`.

**Board calls and pin numbers against the Tiny Tapeout SDK**: download the demo-board SDK once, then run the check.

```bash
git clone --recurse-submodules https://github.com/TinyTapeout/tt-micropython-firmware firmware/sdk_download/tt-micropython-firmware
```

```bash
python3 firmware/cosim/check_sdk.py
```

None of this covers real pin timing, the OLED wiring, or how fast MicroPython runs on the board; those are marked
`CHECK` in the firmware.

## What is Tiny Tapeout?

Tiny Tapeout is an educational project that aims to make it easier and cheaper than ever to get your digital designs manufactured on a real chip.

To learn more and get started, visit https://tinytapeout.com.

## Analog projects

For specifications and instructions, see the [analog specs page](https://tinytapeout.com/specs/analog/).

## Enable GitHub actions to build the results page

- [Enabling GitHub Pages](https://tinytapeout.com/faq/#my-github-action-is-failing-on-the-pages-part)

## Resources

- [FAQ](https://tinytapeout.com/faq/)
- [Digital design lessons](https://tinytapeout.com/digital_design/)
- [Learn how semiconductors work](https://tinytapeout.com/siliwiz/)
- [Join the community](https://tinytapeout.com/discord)

## What next?

- [Submit your design to the next shuttle](https://app.tinytapeout.com/).
- Edit [this README](README.md) and explain your design, how it works, and how to test it.
- Share your project on your social network of choice:
  - LinkedIn [#tinytapeout](https://www.linkedin.com/search/results/content/?keywords=%23tinytapeout) [@TinyTapeout](https://www.linkedin.com/company/100708654/)
  - Mastodon [#tinytapeout](https://chaos.social/tags/tinytapeout) [@matthewvenn](https://chaos.social/@matthewvenn)
  - X (formerly Twitter) [#tinytapeout](https://twitter.com/hashtag/tinytapeout) [@tinytapeout](https://twitter.com/tinytapeout)
  - Bluesky [@tinytapeout.com](https://bsky.app/profile/tinytapeout.com)
