## How it works

A bandgap-style front end makes two currents from substrate PNP transistors:

- **I_PTAT = ΔVBE / R1**, where ΔVBE = (kT/q)·ln 8 comes from a 1:8 PNP pair held at equal currents by an op-amp loop. It rises with absolute temperature.
- **I_CTAT = VBE / R2**, made by a second op-amp forcing a PNP's VBE across R2. It falls with temperature.

A first-order charge-balancing sigma-delta modulator integrates I_PTAT continuously and subtracts I_PTAT + I_CTAT whenever its feedback bit is 1. The density of ones is therefore

    mu = I_PTAT / (I_PTAT + I_CTAT)

which is linear in temperature and depends only on the resistor *ratio* R2/R1, not on the absolute sheet resistance. No external reference is needed: the sum I_PTAT + I_CTAT acts as the converter's reference.

Both op-amps are chopped and the current mirrors are swapped at the same rate, so op-amp offset and mirror mismatch average out over a conversion. The analog part runs from the 1.8 V digital supply through an on-chip RC filter. There are no analog pins.

The digital block samples the modulator at clk/8 (1.25 MHz) and accumulates 2^16 samples per conversion (52 ms at 10 MHz), scaling directly to units of 0.1 °C. Each reading is

- shown one digit at a time on the 7-segment display, about 0.4 s per digit followed by a blank gap, e.g. `-` `4` `0.` `2`;
- sent on a serial pin (`uio[4]`) once per conversion.

### Serial format

4 bytes per reading, 8N1, LSB first, idle high, at clk/1024 = 9765.6 baud for a 10 MHz clock. Byte 0 has bit 7 set, bytes 1 to 3 have it clear, so a receiver can find the start of a frame. The 7 low bits of the four bytes, joined most significant first, give 28 bits:

| Bits | Content |
|---|---|
| 27:6 | temperature, signed, in units of 0.1/256 °C (includes the display's +0.05 °C rounding offset) |
| 5:0 | the trim setting read from `ui[7:2]` |

### Expected accuracy (simulation only, not measured on silicon)

- Untrimmed: about ±7 °C (3 sigma) at nominal process and 1.8 V, dominated by device mismatch. At the slow process corners with a
  1.62 V supply the spread is wider and shifts low when cold: roughly −10 to +7 °C.
- After a single-point trim at room temperature: about ±2 °C over −40 to 125 °C (largest error seen in simulation 2.0 °C, at a slow
  corner, 1.62 V and −40 °C; under 1 °C at nominal).

## How to test

Set the clock to 10 MHz and release reset. The display shows `-` until the first conversion, then cycles through the temperature. `uio[0]` goes high once a reading is available.

- `ui[0]` on: also show the tenths digit.
- `ui[1]` on: hold the displayed reading.
- `ui[7:2]`: signed offset trim in 0.5 °C steps (−16 to +15.5 °C). Put the board next to a reference thermometer, let it settle, and set the trim until the readings agree.

To read the serial output, connect a 3.3 V UART receiver to `uio[4]` at 9766 baud, 8N1 (on the demo board this pin goes to the RP2350's GPIO29, which is UART0 RX), and decode the 4-byte frames described above. The clock must be 10 MHz for this baud rate; the baud rate scales with the clock.

The chip measures its own die temperature, which sits a little above ambient because of self-heating of the whole Tiny Tapeout chip.

## External hardware

None beyond the demo board's 7-segment display. Optional: a UART receiver or logic analyzer on `uio[4]`, or a small display driven by the demo board's microcontroller to show the serial reading.
