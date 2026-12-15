/*
 * Copyright (c) 2026 commoncentroid
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

// Layout is custom (see scripts/layout): digital macro src/tsense_digital.v (hardened in digital/) + analog block.
// This file only declares the pins; uio_oe is tied in metal: high for all pins except uio[3], which is low (input).
// uio[4] = serial reading, uio[0] = valid; uio[3] = test enable input: when 1, uio[1] = bs and uio[2] = comp; others 0.
module tt_um_commoncentroid_tempsense (
    input  wire       VGND,
    input  wire       VDPWR,    // 1.8v power supply
//    input  wire       VAPWR,    // 3.3v power supply
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    inout  wire [7:0] ua,       // Analog pins, only ua[5:0] can be used
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

endmodule
