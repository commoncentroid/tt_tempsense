// Co-simulation testbench: the real digital block (src/tsense_digital.v) around a behavioural modulator, run for
// seconds of chip time. Records what the demo board's microcontroller would see on the pins, for firmware/cosim/cosim.py:
//   ser.txt   every change of uio[4] (serial reading):  "<time ns> <level>"
//   bs.txt    uio[1] once per modulator sample, one character each; first sample time and period are in meta.txt
//   conv.txt  ground truth, one line per conversion:      "<time ns> <tq, 0.1/256 degC> <trim>"
// Plusargs: +out=<dir> +mu=<ones density at t=0> +slope=<mu per second> +dchop=<mu difference between chop phases>
//           +noise=<sigma of mu per clock> +trim=<-32..31> +test_en=<0|1> +secs=<run time>
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst_n = 0, comp = 0, test_en = 0;
  reg [7:0] ui_in = 0;
  wire bs, valid; wire [7:0] seg, uio;
  real mu0, slope, dchop, noise, secs, mu, integ = 0.0;
  integer trim, ten, seed = 12345, fs, fbs, fc, fm, nbs = 0;
  string out;

  tsense_digital dut (.clk(clk), .rst_n(rst_n), .comp(comp), .ui_in(ui_in), .test_en(test_en),
                      .bs(bs), .chop(), .seg(seg), .uio(uio), .valid(valid));
  always #50 clk = ~clk;                       // 10 MHz

  // modulator: bs = 0 adds I_PTAT, bs = 1 removes I_CTAT; (mu - bs) per sample of 8 clocks
  always @(negedge clk) if (rst_n) begin
    mu = mu0 + slope * ($realtime * 1e-9) + (dut.chop ? 0.5 : -0.5) * dchop + noise * $dist_normal(seed, 0, 1000000) / 1.0e6;
    integ = integ + (mu - (bs ? 1.0 : 0.0)) / 8.0;
    comp  = (integ >= 0.0);
  end

  always @(uio[4]) if (fs) $fwrite(fs, "%0d %b\n", $time, uio[4]);
  always @(negedge clk) if (dut.rst_i && dut.pre == 0) begin       // half a clock after bs can change
    if (nbs == 0) $fwrite(fm, "bs_t0_ns %0d\nbs_period_ns 800\n", $time);
    $fwrite(fbs, "%b", uio[1]); nbs = nbs + 1;
  end
  always @(posedge clk) if (dut.t10_new) $fwrite(fc, "%0d %0d %0d\n", $time, $signed(dut.tq), $signed(ui_in[7:2]));

  initial begin
    if (!$value$plusargs("out=%s", out)) out = ".";
    if (!$value$plusargs("mu=%f", mu0)) mu0 = 0.5;
    if (!$value$plusargs("slope=%f", slope)) slope = 0.0;
    if (!$value$plusargs("dchop=%f", dchop)) dchop = 0.0;
    if (!$value$plusargs("noise=%f", noise)) noise = 0.0;
    if (!$value$plusargs("secs=%f", secs)) secs = 1.0;
    if (!$value$plusargs("trim=%d", trim)) trim = 0;
    if (!$value$plusargs("test_en=%d", ten)) ten = 0;
    ui_in = {trim[5:0], 1'b0, 1'b1}; test_en = ten[0];
    fs = $fopen({out, "/ser.txt"}, "w"); fbs = $fopen({out, "/bs.txt"}, "w");
    fc = $fopen({out, "/conv.txt"}, "w"); fm = $fopen({out, "/meta.txt"}, "w");
    $fwrite(fs, "0 %b\n", uio[4]);
    #1000 rst_n = 1;
    $fwrite(fm, "reset_release_ns 1000\n");
    #(secs * 1.0e9);
    $fclose(fs); $fclose(fbs); $fclose(fc); $fclose(fm);
    $finish;
  end
endmodule
