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
