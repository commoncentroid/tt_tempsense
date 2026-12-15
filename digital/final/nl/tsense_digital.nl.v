module tsense_digital (bs,
    chop,
    clk,
    comp,
    rst_n,
    test_en,
    valid,
    seg,
    ui_in,
    uio);
 output bs;
 output chop;
 input clk;
 input comp;
 input rst_n;
 input test_en;
 output valid;
 output [7:0] seg;
 input [7:0] ui_in;
 output [7:0] uio;

 wire _0000_;
 wire _0001_;
 wire _0002_;
 wire _0003_;
 wire _0004_;
 wire _0005_;
 wire _0006_;
 wire _0007_;
 wire _0008_;
 wire _0009_;
 wire _0010_;
 wire _0011_;
 wire _0012_;
 wire _0013_;
 wire _0014_;
 wire _0015_;
 wire _0016_;
 wire _0017_;
 wire _0018_;
 wire _0019_;
 wire _0020_;
 wire _0021_;
 wire _0022_;
 wire _0023_;
 wire _0024_;
 wire _0025_;
 wire _0026_;
 wire _0027_;
 wire _0028_;
 wire _0029_;
 wire _0030_;
 wire _0031_;
 wire _0032_;
 wire _0033_;
 wire _0034_;
 wire _0035_;
 wire _0036_;
 wire _0037_;
 wire _0038_;
 wire _0039_;
 wire _0040_;
 wire _0041_;
 wire _0042_;
 wire _0043_;
 wire _0044_;
 wire _0045_;
 wire _0046_;
 wire _0047_;
 wire _0048_;
 wire _0049_;
 wire _0050_;
 wire _0051_;
 wire _0052_;
 wire _0053_;
 wire _0054_;
 wire _0055_;
 wire _0056_;
 wire _0057_;
 wire _0058_;
 wire _0059_;
 wire _0060_;
 wire _0061_;
 wire _0062_;
 wire _0063_;
 wire _0064_;
 wire _0065_;
 wire _0066_;
 wire _0067_;
 wire _0068_;
 wire _0069_;
 wire _0070_;
 wire _0071_;
 wire _0072_;
 wire _0073_;
 wire _0074_;
 wire _0075_;
 wire _0076_;
 wire _0077_;
 wire _0078_;
 wire _0079_;
 wire _0080_;
 wire _0081_;
 wire _0082_;
 wire _0083_;
 wire _0084_;
 wire _0085_;
 wire _0086_;
 wire _0087_;
 wire _0088_;
 wire _0089_;
 wire _0090_;
 wire _0091_;
 wire _0092_;
 wire _0093_;
 wire _0094_;
 wire _0095_;
 wire _0096_;
 wire _0097_;
 wire _0098_;
 wire _0099_;
 wire _0100_;
 wire _0101_;
 wire _0102_;
 wire _0103_;
 wire _0104_;
 wire _0105_;
 wire _0106_;
 wire _0107_;
 wire _0108_;
 wire _0109_;
 wire _0110_;
 wire _0111_;
 wire _0112_;
 wire _0113_;
 wire _0114_;
 wire _0115_;
 wire _0116_;
 wire _0117_;
 wire _0118_;
 wire _0119_;
 wire _0120_;
 wire _0121_;
 wire _0122_;
 wire _0123_;
 wire _0124_;
 wire _0125_;
 wire _0126_;
 wire _0127_;
 wire _0128_;
 wire _0129_;
 wire _0130_;
 wire _0131_;
 wire _0132_;
 wire _0133_;
 wire _0134_;
 wire _0135_;
 wire _0136_;
 wire _0137_;
 wire _0138_;
 wire _0139_;
 wire _0140_;
 wire _0141_;
 wire _0142_;
 wire _0143_;
 wire _0144_;
 wire _0145_;
 wire _0146_;
 wire _0147_;
 wire _0148_;
 wire _0149_;
 wire _0150_;
 wire _0151_;
 wire _0152_;
 wire _0153_;
 wire _0154_;
 wire _0155_;
 wire _0156_;
 wire _0157_;
 wire _0158_;
 wire _0159_;
 wire _0160_;
 wire _0161_;
 wire _0162_;
 wire _0163_;
 wire _0164_;
 wire _0165_;
 wire _0166_;
 wire _0167_;
 wire _0168_;
 wire _0169_;
 wire _0170_;
 wire _0171_;
 wire _0172_;
 wire _0173_;
 wire _0174_;
 wire _0175_;
 wire _0176_;
 wire _0177_;
 wire _0178_;
 wire _0179_;
 wire _0180_;
 wire _0181_;
 wire _0182_;
 wire _0183_;
 wire _0184_;
 wire _0185_;
 wire _0186_;
 wire _0187_;
 wire _0188_;
 wire _0189_;
 wire _0190_;
 wire _0191_;
 wire _0192_;
 wire _0193_;
 wire _0194_;
 wire _0195_;
 wire _0196_;
 wire _0197_;
 wire _0198_;
 wire _0199_;
 wire _0200_;
 wire _0201_;
 wire _0202_;
 wire _0203_;
 wire _0204_;
 wire _0205_;
 wire _0206_;
 wire _0207_;
 wire _0208_;
 wire _0209_;
 wire _0210_;
 wire _0211_;
 wire _0212_;
 wire _0213_;
 wire _0214_;
 wire _0215_;
 wire _0216_;
 wire _0217_;
 wire _0218_;
 wire _0219_;
 wire _0220_;
 wire _0221_;
 wire _0222_;
 wire _0223_;
 wire _0224_;
 wire _0225_;
 wire _0226_;
 wire _0227_;
 wire _0228_;
 wire _0229_;
 wire _0230_;
 wire _0231_;
 wire _0232_;
 wire _0233_;
 wire _0234_;
 wire _0235_;
 wire _0236_;
 wire _0237_;
 wire _0238_;
 wire _0239_;
 wire _0240_;
 wire _0241_;
 wire _0242_;
 wire _0243_;
 wire _0244_;
 wire _0245_;
 wire _0246_;
 wire _0247_;
 wire _0248_;
 wire _0249_;
 wire _0250_;
 wire _0251_;
 wire _0252_;
 wire _0253_;
 wire _0254_;
 wire _0255_;
 wire _0256_;
 wire _0257_;
 wire _0258_;
 wire _0259_;
 wire _0260_;
 wire _0261_;
 wire _0262_;
 wire _0263_;
 wire _0264_;
 wire _0265_;
 wire _0266_;
 wire _0267_;
 wire _0268_;
 wire _0269_;
 wire _0270_;
 wire _0271_;
 wire _0272_;
 wire _0273_;
 wire _0274_;
 wire _0275_;
 wire _0276_;
 wire _0277_;
 wire _0278_;
 wire _0279_;
 wire _0280_;
 wire _0281_;
 wire _0282_;
 wire _0283_;
 wire _0284_;
 wire _0285_;
 wire _0286_;
 wire _0287_;
 wire _0288_;
 wire _0289_;
 wire _0290_;
 wire _0291_;
 wire _0292_;
 wire _0293_;
 wire _0294_;
 wire _0295_;
 wire _0296_;
 wire _0297_;
 wire _0298_;
 wire _0299_;
 wire _0300_;
 wire _0301_;
 wire _0302_;
 wire _0303_;
 wire _0304_;
 wire _0305_;
 wire _0306_;
 wire _0307_;
 wire _0308_;
 wire _0309_;
 wire _0310_;
 wire _0311_;
 wire _0312_;
 wire _0313_;
 wire _0314_;
 wire _0315_;
 wire _0316_;
 wire _0317_;
 wire _0318_;
 wire _0319_;
 wire _0320_;
 wire _0321_;
 wire _0322_;
 wire _0323_;
 wire _0324_;
 wire _0325_;
 wire _0326_;
 wire _0327_;
 wire _0328_;
 wire _0329_;
 wire _0330_;
 wire _0331_;
 wire _0332_;
 wire _0333_;
 wire _0334_;
 wire _0335_;
 wire _0336_;
 wire _0337_;
 wire _0338_;
 wire _0339_;
 wire _0340_;
 wire _0341_;
 wire _0342_;
 wire _0343_;
 wire _0344_;
 wire _0345_;
 wire _0346_;
 wire _0347_;
 wire _0348_;
 wire _0349_;
 wire _0350_;
 wire _0351_;
 wire _0352_;
 wire _0353_;
 wire _0354_;
 wire _0355_;
 wire _0356_;
 wire _0357_;
 wire _0358_;
 wire _0359_;
 wire _0360_;
 wire _0361_;
 wire _0362_;
 wire _0363_;
 wire _0364_;
 wire _0365_;
 wire _0366_;
 wire _0367_;
 wire _0368_;
 wire _0369_;
 wire _0370_;
 wire _0371_;
 wire _0372_;
 wire _0373_;
 wire _0374_;
 wire _0375_;
 wire _0376_;
 wire _0377_;
 wire _0378_;
 wire _0379_;
 wire _0380_;
 wire _0381_;
 wire _0382_;
 wire _0383_;
 wire _0384_;
 wire _0385_;
 wire _0386_;
 wire _0387_;
 wire _0388_;
 wire _0389_;
 wire _0390_;
 wire _0391_;
 wire _0392_;
 wire _0393_;
 wire _0394_;
 wire _0395_;
 wire _0396_;
 wire _0397_;
 wire _0398_;
 wire _0399_;
 wire _0400_;
 wire _0401_;
 wire _0402_;
 wire _0403_;
 wire _0404_;
 wire _0405_;
 wire _0406_;
 wire _0407_;
 wire _0408_;
 wire _0409_;
 wire _0410_;
 wire _0411_;
 wire _0412_;
 wire _0413_;
 wire _0414_;
 wire _0415_;
 wire _0416_;
 wire _0417_;
 wire _0418_;
 wire _0419_;
 wire _0420_;
 wire _0421_;
 wire _0422_;
 wire _0423_;
 wire _0424_;
 wire _0425_;
 wire _0426_;
 wire _0427_;
 wire _0428_;
 wire _0429_;
 wire _0430_;
 wire _0431_;
 wire _0432_;
 wire _0433_;
 wire _0434_;
 wire _0435_;
 wire _0436_;
 wire _0437_;
 wire _0438_;
 wire _0439_;
 wire _0440_;
 wire _0441_;
 wire _0442_;
 wire _0443_;
 wire _0444_;
 wire _0445_;
 wire _0446_;
 wire _0447_;
 wire _0448_;
 wire _0449_;
 wire _0450_;
 wire _0451_;
 wire _0452_;
 wire _0453_;
 wire _0454_;
 wire _0455_;
 wire _0456_;
 wire _0457_;
 wire _0458_;
 wire _0459_;
 wire _0460_;
 wire _0461_;
 wire _0462_;
 wire _0463_;
 wire _0464_;
 wire _0465_;
 wire _0466_;
 wire _0467_;
 wire _0468_;
 wire _0469_;
 wire _0470_;
 wire _0471_;
 wire _0472_;
 wire _0473_;
 wire _0474_;
 wire _0475_;
 wire _0476_;
 wire _0477_;
 wire _0478_;
 wire _0479_;
 wire _0480_;
 wire _0481_;
 wire _0482_;
 wire _0483_;
 wire _0484_;
 wire _0485_;
 wire _0486_;
 wire _0487_;
 wire _0488_;
 wire _0489_;
 wire _0490_;
 wire _0491_;
 wire _0492_;
 wire _0493_;
 wire _0494_;
 wire _0495_;
 wire _0496_;
 wire _0497_;
 wire _0498_;
 wire _0499_;
 wire _0500_;
 wire _0501_;
 wire _0502_;
 wire _0503_;
 wire _0504_;
 wire _0505_;
 wire _0506_;
 wire _0507_;
 wire _0508_;
 wire _0509_;
 wire _0510_;
 wire _0511_;
 wire _0512_;
 wire _0513_;
 wire _0514_;
 wire _0515_;
 wire _0516_;
 wire _0517_;
 wire _0518_;
 wire _0519_;
 wire _0520_;
 wire _0521_;
 wire _0522_;
 wire _0523_;
 wire _0524_;
 wire _0525_;
 wire _0526_;
 wire _0527_;
 wire _0528_;
 wire _0529_;
 wire _0530_;
 wire _0531_;
 wire _0532_;
 wire _0533_;
 wire _0534_;
 wire _0535_;
 wire _0536_;
 wire _0537_;
 wire _0538_;
 wire _0539_;
 wire _0540_;
 wire _0541_;
 wire _0542_;
 wire _0543_;
 wire _0544_;
 wire _0545_;
 wire _0546_;
 wire _0547_;
 wire _0548_;
 wire _0549_;
 wire _0550_;
 wire _0551_;
 wire _0552_;
 wire _0553_;
 wire _0554_;
 wire _0555_;
 wire _0556_;
 wire _0557_;
 wire _0558_;
 wire _0559_;
 wire _0560_;
 wire _0561_;
 wire _0562_;
 wire _0563_;
 wire _0564_;
 wire _0565_;
 wire _0566_;
 wire _0567_;
 wire _0568_;
 wire _0569_;
 wire _0570_;
 wire _0571_;
 wire _0572_;
 wire _0573_;
 wire _0574_;
 wire _0575_;
 wire _0576_;
 wire _0577_;
 wire _0578_;
 wire _0579_;
 wire _0580_;
 wire _0581_;
 wire _0582_;
 wire _0583_;
 wire _0584_;
 wire _0585_;
 wire _0586_;
 wire _0587_;
 wire _0588_;
 wire _0589_;
 wire _0590_;
 wire _0591_;
 wire _0592_;
 wire _0593_;
 wire _0594_;
 wire _0595_;
 wire _0596_;
 wire _0597_;
 wire _0598_;
 wire _0599_;
 wire _0600_;
 wire _0601_;
 wire _0602_;
 wire _0603_;
 wire _0604_;
 wire _0605_;
 wire _0606_;
 wire _0607_;
 wire _0608_;
 wire _0609_;
 wire _0610_;
 wire clknet_0_clk;
 wire \acc[10] ;
 wire \acc[11] ;
 wire \acc[12] ;
 wire \acc[13] ;
 wire \acc[14] ;
 wire \acc[15] ;
 wire \acc[16] ;
 wire \acc[17] ;
 wire \acc[18] ;
 wire \acc[19] ;
 wire \acc[1] ;
 wire \acc[20] ;
 wire \acc[21] ;
 wire \acc[22] ;
 wire \acc[23] ;
 wire \acc[24] ;
 wire \acc[25] ;
 wire \acc[26] ;
 wire \acc[27] ;
 wire \acc[28] ;
 wire \acc[29] ;
 wire \acc[2] ;
 wire \acc[3] ;
 wire \acc[4] ;
 wire \acc[5] ;
 wire \acc[6] ;
 wire \acc[7] ;
 wire \acc[8] ;
 wire \acc[9] ;
 wire \bcd[0] ;
 wire \bcd[10] ;
 wire \bcd[11] ;
 wire \bcd[12] ;
 wire \bcd[13] ;
 wire \bcd[14] ;
 wire \bcd[15] ;
 wire \bcd[1] ;
 wire \bcd[2] ;
 wire \bcd[3] ;
 wire \bcd[4] ;
 wire \bcd[5] ;
 wire \bcd[6] ;
 wire \bcd[7] ;
 wire \bcd[8] ;
 wire \bcd[9] ;
 wire \bin[0] ;
 wire \bin[10] ;
 wire \bin[1] ;
 wire \bin[2] ;
 wire \bin[3] ;
 wire \bin[4] ;
 wire \bin[5] ;
 wire \bin[6] ;
 wire \bin[7] ;
 wire \bin[8] ;
 wire \bin[9] ;
 wire net1;
 wire net2;
 wire \comp_s[0] ;
 wire \comp_s[1] ;
 wire \cyc[0] ;
 wire \cyc[10] ;
 wire \cyc[11] ;
 wire \cyc[13] ;
 wire \cyc[14] ;
 wire \cyc[15] ;
 wire \cyc[1] ;
 wire \cyc[2] ;
 wire \cyc[3] ;
 wire \cyc[4] ;
 wire \cyc[5] ;
 wire \cyc[6] ;
 wire \cyc[7] ;
 wire \cyc[8] ;
 wire \cyc[9] ;
 wire \d_l[0] ;
 wire \d_l[10] ;
 wire \d_l[11] ;
 wire \d_l[12] ;
 wire \d_l[13] ;
 wire \d_l[14] ;
 wire \d_l[15] ;
 wire \d_l[1] ;
 wire \d_l[2] ;
 wire \d_l[3] ;
 wire \d_l[4] ;
 wire \d_l[5] ;
 wire \d_l[6] ;
 wire \d_l[7] ;
 wire \d_l[8] ;
 wire \d_l[9] ;
 wire dd_busy;
 wire \dd_cnt[0] ;
 wire \dd_cnt[1] ;
 wire \dd_cnt[2] ;
 wire \dd_cnt[3] ;
 wire \digits[0] ;
 wire \digits[10] ;
 wire \digits[11] ;
 wire \digits[12] ;
 wire \digits[13] ;
 wire \digits[1] ;
 wire \digits[2] ;
 wire \digits[3] ;
 wire \digits[4] ;
 wire \digits[5] ;
 wire \digits[6] ;
 wire \digits[7] ;
 wire \digits[8] ;
 wire \digits[9] ;
 wire \frame[10] ;
 wire \frame[11] ;
 wire \frame[12] ;
 wire \frame[13] ;
 wire \frame[14] ;
 wire \frame[16] ;
 wire \frame[17] ;
 wire \frame[18] ;
 wire \frame[19] ;
 wire \frame[20] ;
 wire \frame[21] ;
 wire \frame[22] ;
 wire \frame[24] ;
 wire \frame[25] ;
 wire \frame[26] ;
 wire \frame[27] ;
 wire \frame[28] ;
 wire \frame[29] ;
 wire \frame[30] ;
 wire \frame[6] ;
 wire \frame[8] ;
 wire \frame[9] ;
 wire neg;
 wire neg_l;
 wire neg_r;
 wire \pre[0] ;
 wire \pre[1] ;
 wire \pre[2] ;
 wire rst_i;
 wire \rst_s[0] ;
 wire net3;
 wire net4;
 wire net5;
 wire net6;
 wire net7;
 wire net8;
 wire net9;
 wire net10;
 wire ser;
 wire ser_next;
 wire \slot[0] ;
 wire \slot[1] ;
 wire \slot[2] ;
 wire t10_new;
 wire tenths_l;
 wire \tick[0] ;
 wire \tick[10] ;
 wire \tick[11] ;
 wire \tick[12] ;
 wire \tick[13] ;
 wire \tick[14] ;
 wire \tick[15] ;
 wire \tick[16] ;
 wire \tick[17] ;
 wire \tick[18] ;
 wire \tick[19] ;
 wire \tick[1] ;
 wire \tick[20] ;
 wire \tick[21] ;
 wire \tick[2] ;
 wire \tick[3] ;
 wire \tick[4] ;
 wire \tick[5] ;
 wire \tick[6] ;
 wire \tick[7] ;
 wire \tick[8] ;
 wire \tick[9] ;
 wire net11;
 wire net12;
 wire net13;
 wire net88;
 wire net14;
 wire net89;
 wire net90;
 wire net91;
 wire net15;
 wire valid_l;
 wire net16;
 wire net17;
 wire net18;
 wire net19;
 wire net20;
 wire net21;
 wire net22;
 wire net23;
 wire net24;
 wire net25;
 wire net26;
 wire net27;
 wire net28;
 wire net29;
 wire net30;
 wire net31;
 wire net32;
 wire net33;
 wire net34;
 wire net35;
 wire net36;
 wire net37;
 wire net38;
 wire net39;
 wire net40;
 wire net41;
 wire net42;
 wire net43;
 wire net44;
 wire net45;
 wire net46;
 wire net47;
 wire net48;
 wire net49;
 wire net50;
 wire net51;
 wire net52;
 wire net53;
 wire net54;
 wire net55;
 wire net56;
 wire net57;
 wire net58;
 wire net59;
 wire net60;
 wire net61;
 wire net62;
 wire net63;
 wire net64;
 wire net65;
 wire net66;
 wire net67;
 wire net68;
 wire net69;
 wire net70;
 wire net71;
 wire net72;
 wire net73;
 wire net74;
 wire net75;
 wire net76;
 wire net77;
 wire net78;
 wire net79;
 wire net80;
 wire net81;
 wire net82;
 wire net83;
 wire net84;
 wire net85;
 wire net86;
 wire net87;
 wire net;
 wire clknet_4_0_0_clk;
 wire clknet_4_1_0_clk;
 wire clknet_4_2_0_clk;
 wire clknet_4_3_0_clk;
 wire clknet_4_4_0_clk;
 wire clknet_4_5_0_clk;
 wire clknet_4_6_0_clk;
 wire clknet_4_7_0_clk;
 wire clknet_4_8_0_clk;
 wire clknet_4_9_0_clk;
 wire clknet_4_10_0_clk;
 wire clknet_4_11_0_clk;
 wire clknet_4_12_0_clk;
 wire clknet_4_13_0_clk;
 wire clknet_4_14_0_clk;
 wire clknet_4_15_0_clk;
 wire clknet_5_0__leaf_clk;
 wire clknet_5_1__leaf_clk;
 wire clknet_5_2__leaf_clk;
 wire clknet_5_3__leaf_clk;
 wire clknet_5_4__leaf_clk;
 wire clknet_5_5__leaf_clk;
 wire clknet_5_6__leaf_clk;
 wire clknet_5_7__leaf_clk;
 wire clknet_5_8__leaf_clk;
 wire clknet_5_9__leaf_clk;
 wire clknet_5_10__leaf_clk;
 wire clknet_5_11__leaf_clk;
 wire clknet_5_12__leaf_clk;
 wire clknet_5_13__leaf_clk;
 wire clknet_5_14__leaf_clk;
 wire clknet_5_15__leaf_clk;
 wire clknet_5_16__leaf_clk;
 wire clknet_5_17__leaf_clk;
 wire clknet_5_18__leaf_clk;
 wire clknet_5_19__leaf_clk;
 wire clknet_5_20__leaf_clk;
 wire clknet_5_21__leaf_clk;
 wire clknet_5_22__leaf_clk;
 wire clknet_5_23__leaf_clk;
 wire clknet_5_24__leaf_clk;
 wire clknet_5_25__leaf_clk;
 wire clknet_5_26__leaf_clk;
 wire clknet_5_27__leaf_clk;
 wire clknet_5_28__leaf_clk;
 wire clknet_5_29__leaf_clk;
 wire clknet_5_30__leaf_clk;
 wire clknet_5_31__leaf_clk;
 wire net92;
 wire net93;
 wire net94;
 wire net95;
 wire net96;
 wire net97;
 wire net98;
 wire net99;
 wire net100;
 wire net101;
 wire net102;
 wire net103;
 wire net104;
 wire net105;
 wire net106;
 wire net107;
 wire net108;
 wire net109;
 wire net110;
 wire net111;
 wire net112;
 wire net113;
 wire net114;
 wire net115;
 wire net116;
 wire net117;
 wire net118;
 wire net119;
 wire net120;
 wire net121;
 wire net122;
 wire net123;
 wire net124;
 wire net125;
 wire net126;
 wire net127;
 wire net128;
 wire net129;
 wire net130;
 wire net131;
 wire net132;
 wire net133;
 wire net134;
 wire net135;
 wire net136;
 wire net137;
 wire net138;
 wire net139;
 wire net140;
 wire net141;
 wire net142;
 wire net143;
 wire net144;
 wire net145;
 wire net146;
 wire net147;
 wire net148;
 wire net149;
 wire net150;
 wire net151;
 wire net152;
 wire net153;
 wire net154;
 wire net155;
 wire net156;
 wire net157;
 wire net158;
 wire net159;
 wire net160;
 wire net161;
 wire net162;
 wire net163;
 wire net164;
 wire net165;
 wire net166;
 wire net167;
 wire net168;
 wire net169;
 wire net170;
 wire net171;
 wire net172;
 wire net173;
 wire net174;
 wire net175;
 wire net176;
 wire net177;
 wire net178;
 wire net179;
 wire net180;
 wire net181;
 wire net182;
 wire net183;
 wire net184;
 wire net185;
 wire net186;

 sky130_fd_sc_hd__diode_2 ANTENNA_1 (.DIODE(_0013_));
 sky130_fd_sc_hd__diode_2 ANTENNA__0620__A (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0621__A (.DIODE(ui_in[6]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0627__A (.DIODE(test_en));
 sky130_fd_sc_hd__diode_2 ANTENNA__0628__A (.DIODE(test_en));
 sky130_fd_sc_hd__diode_2 ANTENNA__0628__B (.DIODE(comp));
 sky130_fd_sc_hd__diode_2 ANTENNA__0629__A_N (.DIODE(ui_in[1]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0630__A_N (.DIODE(ui_in[1]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0658__A1 (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0662__A1 (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0667__A (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0668__A (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0678__A1 (.DIODE(ui_in[6]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0679__A3 (.DIODE(ui_in[7]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0913__B2 (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0918__A (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0923__A_N (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0923__B (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0924__A_N (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0924__B (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0925__A (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0926__B1 (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0931__A (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0931__B (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0932__A (.DIODE(ui_in[3]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0932__B (.DIODE(ui_in[2]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0934__A (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0945__A (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0946__A (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0954__A1 (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0954__A2 (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0954__B1 (.DIODE(ui_in[7]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0955__A (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0955__B (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0956__A (.DIODE(ui_in[7]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0968__A1 (.DIODE(ui_in[5]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0968__A2 (.DIODE(ui_in[4]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0968__B1 (.DIODE(ui_in[7]));
 sky130_fd_sc_hd__diode_2 ANTENNA__0987__A (.DIODE(ui_in[7]));
 sky130_fd_sc_hd__diode_2 ANTENNA__1030__A1 (.DIODE(ui_in[0]));
 sky130_fd_sc_hd__diode_2 ANTENNA__1397__D (.DIODE(comp));
 sky130_fd_sc_hd__diode_2 ANTENNA__1402__RESET_B (.DIODE(rst_n));
 sky130_fd_sc_hd__diode_2 ANTENNA__1403__RESET_B (.DIODE(rst_n));
 sky130_fd_sc_hd__diode_2 ANTENNA_clkbuf_0_clk_A (.DIODE(clk));
 sky130_fd_sc_hd__fill_1 FILLER_0_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_0_57 ();
 sky130_fd_sc_hd__decap_3 FILLER_10_136 ();
 sky130_fd_sc_hd__fill_1 FILLER_10_139 ();
 sky130_fd_sc_hd__decap_3 FILLER_10_148 ();
 sky130_fd_sc_hd__fill_1 FILLER_10_15 ();
 sky130_fd_sc_hd__fill_1 FILLER_10_151 ();
 sky130_fd_sc_hd__fill_2 FILLER_10_26 ();
 sky130_fd_sc_hd__decap_3 FILLER_10_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_11_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_11_35 ();
 sky130_fd_sc_hd__decap_3 FILLER_11_53 ();
 sky130_fd_sc_hd__fill_1 FILLER_12_139 ();
 sky130_fd_sc_hd__decap_3 FILLER_12_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_12_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_12_50 ();
 sky130_fd_sc_hd__fill_1 FILLER_12_53 ();
 sky130_fd_sc_hd__decap_3 FILLER_12_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_12_88 ();
 sky130_fd_sc_hd__fill_2 FILLER_13_136 ();
 sky130_fd_sc_hd__decap_3 FILLER_13_153 ();
 sky130_fd_sc_hd__fill_1 FILLER_13_156 ();
 sky130_fd_sc_hd__fill_2 FILLER_13_165 ();
 sky130_fd_sc_hd__fill_2 FILLER_13_40 ();
 sky130_fd_sc_hd__decap_3 FILLER_13_52 ();
 sky130_fd_sc_hd__fill_1 FILLER_13_55 ();
 sky130_fd_sc_hd__decap_3 FILLER_14_136 ();
 sky130_fd_sc_hd__fill_1 FILLER_14_139 ();
 sky130_fd_sc_hd__fill_1 FILLER_14_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_14_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_14_51 ();
 sky130_fd_sc_hd__decap_3 FILLER_14_81 ();
 sky130_fd_sc_hd__fill_1 FILLER_14_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_15_111 ();
 sky130_fd_sc_hd__fill_2 FILLER_15_165 ();
 sky130_fd_sc_hd__fill_2 FILLER_15_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_15_73 ();
 sky130_fd_sc_hd__fill_1 FILLER_15_95 ();
 sky130_fd_sc_hd__decap_3 FILLER_16_137 ();
 sky130_fd_sc_hd__fill_1 FILLER_16_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_16_63 ();
 sky130_fd_sc_hd__decap_3 FILLER_16_81 ();
 sky130_fd_sc_hd__fill_1 FILLER_16_94 ();
 sky130_fd_sc_hd__fill_1 FILLER_17_121 ();
 sky130_fd_sc_hd__decap_3 FILLER_17_143 ();
 sky130_fd_sc_hd__fill_1 FILLER_17_166 ();
 sky130_fd_sc_hd__fill_1 FILLER_17_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_18_117 ();
 sky130_fd_sc_hd__decap_3 FILLER_18_17 ();
 sky130_fd_sc_hd__decap_3 FILLER_18_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_18_50 ();
 sky130_fd_sc_hd__fill_1 FILLER_18_6 ();
 sky130_fd_sc_hd__fill_1 FILLER_18_72 ();
 sky130_fd_sc_hd__fill_2 FILLER_18_94 ();
 sky130_fd_sc_hd__fill_2 FILLER_19_110 ();
 sky130_fd_sc_hd__decap_3 FILLER_19_53 ();
 sky130_fd_sc_hd__fill_1 FILLER_1_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_1_66 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_115 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_131 ();
 sky130_fd_sc_hd__decap_3 FILLER_20_25 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_34 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_43 ();
 sky130_fd_sc_hd__decap_3 FILLER_20_64 ();
 sky130_fd_sc_hd__fill_1 FILLER_20_67 ();
 sky130_fd_sc_hd__fill_2 FILLER_20_93 ();
 sky130_fd_sc_hd__decap_3 FILLER_21_113 ();
 sky130_fd_sc_hd__fill_1 FILLER_21_116 ();
 sky130_fd_sc_hd__fill_2 FILLER_21_126 ();
 sky130_fd_sc_hd__fill_2 FILLER_21_139 ();
 sky130_fd_sc_hd__decap_3 FILLER_21_162 ();
 sky130_fd_sc_hd__fill_2 FILLER_21_165 ();
 sky130_fd_sc_hd__fill_1 FILLER_21_55 ();
 sky130_fd_sc_hd__fill_1 FILLER_21_96 ();
 sky130_fd_sc_hd__decap_3 FILLER_22_102 ();
 sky130_fd_sc_hd__decap_3 FILLER_22_128 ();
 sky130_fd_sc_hd__fill_1 FILLER_22_131 ();
 sky130_fd_sc_hd__decap_3 FILLER_22_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_22_27 ();
 sky130_fd_sc_hd__fill_2 FILLER_22_50 ();
 sky130_fd_sc_hd__fill_2 FILLER_22_73 ();
 sky130_fd_sc_hd__fill_1 FILLER_22_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_23_108 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_111 ();
 sky130_fd_sc_hd__decap_3 FILLER_23_163 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_166 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_22 ();
 sky130_fd_sc_hd__decap_3 FILLER_23_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_57 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_6 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_69 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_79 ();
 sky130_fd_sc_hd__fill_1 FILLER_23_90 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_131 ();
 sky130_fd_sc_hd__decap_3 FILLER_24_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_24_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_24_44 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_47 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_78 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_24_93 ();
 sky130_fd_sc_hd__decap_3 FILLER_25_100 ();
 sky130_fd_sc_hd__fill_2 FILLER_25_103 ();
 sky130_fd_sc_hd__fill_1 FILLER_25_113 ();
 sky130_fd_sc_hd__fill_2 FILLER_25_14 ();
 sky130_fd_sc_hd__decap_3 FILLER_25_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_25_85 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_110 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_138 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_26 ();
 sky130_fd_sc_hd__fill_1 FILLER_26_29 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_44 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_55 ();
 sky130_fd_sc_hd__fill_2 FILLER_26_80 ();
 sky130_fd_sc_hd__fill_2 FILLER_27_110 ();
 sky130_fd_sc_hd__fill_2 FILLER_27_125 ();
 sky130_fd_sc_hd__fill_2 FILLER_27_148 ();
 sky130_fd_sc_hd__fill_1 FILLER_27_166 ();
 sky130_fd_sc_hd__decap_3 FILLER_27_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_27_32 ();
 sky130_fd_sc_hd__decap_3 FILLER_27_35 ();
 sky130_fd_sc_hd__fill_1 FILLER_27_50 ();
 sky130_fd_sc_hd__decap_3 FILLER_27_57 ();
 sky130_fd_sc_hd__fill_1 FILLER_27_60 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_102 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_105 ();
 sky130_fd_sc_hd__fill_1 FILLER_28_15 ();
 sky130_fd_sc_hd__fill_2 FILLER_28_26 ();
 sky130_fd_sc_hd__fill_1 FILLER_28_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_28_48 ();
 sky130_fd_sc_hd__fill_1 FILLER_28_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_93 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_96 ();
 sky130_fd_sc_hd__decap_3 FILLER_28_99 ();
 sky130_fd_sc_hd__decap_3 FILLER_29_102 ();
 sky130_fd_sc_hd__decap_3 FILLER_29_105 ();
 sky130_fd_sc_hd__fill_1 FILLER_29_108 ();
 sky130_fd_sc_hd__decap_3 FILLER_29_126 ();
 sky130_fd_sc_hd__fill_1 FILLER_29_129 ();
 sky130_fd_sc_hd__fill_1 FILLER_29_166 ();
 sky130_fd_sc_hd__decap_3 FILLER_29_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_29_42 ();
 sky130_fd_sc_hd__fill_1 FILLER_29_88 ();
 sky130_fd_sc_hd__fill_1 FILLER_2_144 ();
 sky130_fd_sc_hd__decap_3 FILLER_2_154 ();
 sky130_fd_sc_hd__fill_2 FILLER_2_157 ();
 sky130_fd_sc_hd__decap_3 FILLER_2_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_2_27 ();
 sky130_fd_sc_hd__fill_1 FILLER_2_70 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_134 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_137 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_141 ();
 sky130_fd_sc_hd__fill_1 FILLER_30_144 ();
 sky130_fd_sc_hd__fill_2 FILLER_30_15 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_153 ();
 sky130_fd_sc_hd__fill_2 FILLER_30_156 ();
 sky130_fd_sc_hd__fill_1 FILLER_30_166 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_25 ();
 sky130_fd_sc_hd__decap_3 FILLER_30_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_30_83 ();
 sky130_fd_sc_hd__fill_2 FILLER_30_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_31_102 ();
 sky130_fd_sc_hd__decap_3 FILLER_31_105 ();
 sky130_fd_sc_hd__decap_3 FILLER_31_108 ();
 sky130_fd_sc_hd__fill_1 FILLER_31_111 ();
 sky130_fd_sc_hd__fill_2 FILLER_31_121 ();
 sky130_fd_sc_hd__fill_2 FILLER_31_144 ();
 sky130_fd_sc_hd__fill_2 FILLER_31_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_31_30 ();
 sky130_fd_sc_hd__fill_1 FILLER_31_33 ();
 sky130_fd_sc_hd__fill_1 FILLER_31_90 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_100 ();
 sky130_fd_sc_hd__fill_2 FILLER_32_103 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_162 ();
 sky130_fd_sc_hd__fill_2 FILLER_32_165 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_25 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_41 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_44 ();
 sky130_fd_sc_hd__fill_1 FILLER_32_47 ();
 sky130_fd_sc_hd__fill_2 FILLER_32_6 ();
 sky130_fd_sc_hd__fill_2 FILLER_32_82 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_32_88 ();
 sky130_fd_sc_hd__decap_3 FILLER_32_97 ();
 sky130_fd_sc_hd__decap_3 FILLER_33_102 ();
 sky130_fd_sc_hd__fill_1 FILLER_33_105 ();
 sky130_fd_sc_hd__decap_3 FILLER_33_113 ();
 sky130_fd_sc_hd__fill_2 FILLER_33_123 ();
 sky130_fd_sc_hd__fill_2 FILLER_33_50 ();
 sky130_fd_sc_hd__fill_1 FILLER_33_66 ();
 sky130_fd_sc_hd__fill_1 FILLER_33_75 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_12 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_141 ();
 sky130_fd_sc_hd__fill_2 FILLER_34_144 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_34_32 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_42 ();
 sky130_fd_sc_hd__fill_1 FILLER_34_45 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_34_9 ();
 sky130_fd_sc_hd__fill_1 FILLER_34_90 ();
 sky130_fd_sc_hd__fill_2 FILLER_35_110 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_113 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_122 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_14 ();
 sky130_fd_sc_hd__fill_2 FILLER_35_146 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_163 ();
 sky130_fd_sc_hd__fill_1 FILLER_35_166 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_17 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_28 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_31 ();
 sky130_fd_sc_hd__decap_3 FILLER_35_42 ();
 sky130_fd_sc_hd__fill_2 FILLER_35_45 ();
 sky130_fd_sc_hd__fill_1 FILLER_35_57 ();
 sky130_fd_sc_hd__fill_1 FILLER_35_6 ();
 sky130_fd_sc_hd__fill_1 FILLER_35_82 ();
 sky130_fd_sc_hd__fill_1 FILLER_36_133 ();
 sky130_fd_sc_hd__decap_3 FILLER_36_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_36_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_36_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_36_37 ();
 sky130_fd_sc_hd__decap_3 FILLER_36_40 ();
 sky130_fd_sc_hd__fill_1 FILLER_36_43 ();
 sky130_fd_sc_hd__fill_1 FILLER_36_65 ();
 sky130_fd_sc_hd__fill_2 FILLER_37_121 ();
 sky130_fd_sc_hd__decap_3 FILLER_37_14 ();
 sky130_fd_sc_hd__fill_2 FILLER_37_165 ();
 sky130_fd_sc_hd__fill_1 FILLER_37_17 ();
 sky130_fd_sc_hd__decap_3 FILLER_37_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_37_51 ();
 sky130_fd_sc_hd__fill_2 FILLER_37_54 ();
 sky130_fd_sc_hd__fill_1 FILLER_37_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_37_78 ();
 sky130_fd_sc_hd__fill_2 FILLER_37_81 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_137 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_15 ();
 sky130_fd_sc_hd__fill_2 FILLER_38_165 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_18 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_38_34 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_45 ();
 sky130_fd_sc_hd__fill_1 FILLER_38_48 ();
 sky130_fd_sc_hd__fill_2 FILLER_38_53 ();
 sky130_fd_sc_hd__fill_1 FILLER_38_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_38_88 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_107 ();
 sky130_fd_sc_hd__fill_2 FILLER_39_110 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_113 ();
 sky130_fd_sc_hd__fill_1 FILLER_39_116 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_14 ();
 sky130_fd_sc_hd__fill_2 FILLER_39_17 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_26 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_32 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_35 ();
 sky130_fd_sc_hd__fill_2 FILLER_39_38 ();
 sky130_fd_sc_hd__fill_1 FILLER_39_55 ();
 sky130_fd_sc_hd__fill_1 FILLER_39_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_39_74 ();
 sky130_fd_sc_hd__fill_2 FILLER_39_77 ();
 sky130_fd_sc_hd__fill_1 FILLER_3_29 ();
 sky130_fd_sc_hd__fill_2 FILLER_3_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_3_38 ();
 sky130_fd_sc_hd__fill_1 FILLER_3_41 ();
 sky130_fd_sc_hd__fill_1 FILLER_3_77 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_115 ();
 sky130_fd_sc_hd__fill_1 FILLER_40_118 ();
 sky130_fd_sc_hd__fill_2 FILLER_40_143 ();
 sky130_fd_sc_hd__fill_2 FILLER_40_153 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_163 ();
 sky130_fd_sc_hd__fill_1 FILLER_40_166 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_18 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_31 ();
 sky130_fd_sc_hd__fill_1 FILLER_40_34 ();
 sky130_fd_sc_hd__fill_1 FILLER_40_6 ();
 sky130_fd_sc_hd__decap_3 FILLER_40_70 ();
 sky130_fd_sc_hd__fill_2 FILLER_40_73 ();
 sky130_fd_sc_hd__fill_2 FILLER_41_117 ();
 sky130_fd_sc_hd__fill_1 FILLER_41_18 ();
 sky130_fd_sc_hd__fill_2 FILLER_41_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_41_57 ();
 sky130_fd_sc_hd__fill_2 FILLER_41_93 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_134 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_22 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_83 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_42_94 ();
 sky130_fd_sc_hd__fill_2 FILLER_43_110 ();
 sky130_fd_sc_hd__fill_2 FILLER_43_165 ();
 sky130_fd_sc_hd__fill_1 FILLER_43_27 ();
 sky130_fd_sc_hd__fill_1 FILLER_43_45 ();
 sky130_fd_sc_hd__decap_3 FILLER_43_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_43_88 ();
 sky130_fd_sc_hd__fill_1 FILLER_44_100 ();
 sky130_fd_sc_hd__fill_1 FILLER_44_139 ();
 sky130_fd_sc_hd__fill_1 FILLER_44_166 ();
 sky130_fd_sc_hd__fill_1 FILLER_44_27 ();
 sky130_fd_sc_hd__fill_2 FILLER_44_33 ();
 sky130_fd_sc_hd__fill_2 FILLER_44_85 ();
 sky130_fd_sc_hd__fill_2 FILLER_45_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_45_34 ();
 sky130_fd_sc_hd__decap_3 FILLER_45_65 ();
 sky130_fd_sc_hd__fill_1 FILLER_45_68 ();
 sky130_fd_sc_hd__decap_3 FILLER_46_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_46_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_46_63 ();
 sky130_fd_sc_hd__fill_2 FILLER_46_74 ();
 sky130_fd_sc_hd__decap_3 FILLER_47_142 ();
 sky130_fd_sc_hd__fill_1 FILLER_47_145 ();
 sky130_fd_sc_hd__fill_2 FILLER_47_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_47_48 ();
 sky130_fd_sc_hd__decap_3 FILLER_47_57 ();
 sky130_fd_sc_hd__fill_2 FILLER_48_149 ();
 sky130_fd_sc_hd__decap_3 FILLER_48_29 ();
 sky130_fd_sc_hd__fill_2 FILLER_48_41 ();
 sky130_fd_sc_hd__fill_1 FILLER_48_59 ();
 sky130_fd_sc_hd__decap_3 FILLER_48_81 ();
 sky130_fd_sc_hd__fill_2 FILLER_49_102 ();
 sky130_fd_sc_hd__decap_3 FILLER_49_113 ();
 sky130_fd_sc_hd__fill_1 FILLER_49_28 ();
 sky130_fd_sc_hd__fill_1 FILLER_49_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_49_57 ();
 sky130_fd_sc_hd__decap_3 FILLER_4_141 ();
 sky130_fd_sc_hd__fill_2 FILLER_4_144 ();
 sky130_fd_sc_hd__fill_1 FILLER_4_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_4_37 ();
 sky130_fd_sc_hd__fill_1 FILLER_4_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_50_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_50_27 ();
 sky130_fd_sc_hd__fill_1 FILLER_50_38 ();
 sky130_fd_sc_hd__fill_1 FILLER_50_85 ();
 sky130_fd_sc_hd__decap_3 FILLER_51_100 ();
 sky130_fd_sc_hd__fill_2 FILLER_51_113 ();
 sky130_fd_sc_hd__fill_2 FILLER_51_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_52_40 ();
 sky130_fd_sc_hd__fill_2 FILLER_53_110 ();
 sky130_fd_sc_hd__fill_2 FILLER_53_99 ();
 sky130_fd_sc_hd__fill_2 FILLER_54_113 ();
 sky130_fd_sc_hd__decap_3 FILLER_54_141 ();
 sky130_fd_sc_hd__decap_3 FILLER_54_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_54_27 ();
 sky130_fd_sc_hd__fill_1 FILLER_54_38 ();
 sky130_fd_sc_hd__decap_3 FILLER_54_80 ();
 sky130_fd_sc_hd__fill_1 FILLER_54_83 ();
 sky130_fd_sc_hd__fill_1 FILLER_54_93 ();
 sky130_fd_sc_hd__fill_2 FILLER_55_110 ();
 sky130_fd_sc_hd__fill_2 FILLER_55_24 ();
 sky130_fd_sc_hd__fill_2 FILLER_55_57 ();
 sky130_fd_sc_hd__fill_1 FILLER_56_115 ();
 sky130_fd_sc_hd__decap_3 FILLER_56_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_56_32 ();
 sky130_fd_sc_hd__fill_1 FILLER_56_94 ();
 sky130_fd_sc_hd__fill_2 FILLER_57_110 ();
 sky130_fd_sc_hd__decap_3 FILLER_57_135 ();
 sky130_fd_sc_hd__decap_3 FILLER_57_3 ();
 sky130_fd_sc_hd__decap_3 FILLER_57_52 ();
 sky130_fd_sc_hd__fill_1 FILLER_57_55 ();
 sky130_fd_sc_hd__fill_2 FILLER_58_104 ();
 sky130_fd_sc_hd__fill_2 FILLER_58_120 ();
 sky130_fd_sc_hd__fill_2 FILLER_58_131 ();
 sky130_fd_sc_hd__fill_1 FILLER_58_27 ();
 sky130_fd_sc_hd__fill_2 FILLER_58_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_58_93 ();
 sky130_fd_sc_hd__decap_3 FILLER_59_131 ();
 sky130_fd_sc_hd__decap_3 FILLER_59_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_59_98 ();
 sky130_fd_sc_hd__fill_2 FILLER_5_155 ();
 sky130_fd_sc_hd__fill_2 FILLER_5_165 ();
 sky130_fd_sc_hd__decap_3 FILLER_5_18 ();
 sky130_fd_sc_hd__fill_1 FILLER_5_21 ();
 sky130_fd_sc_hd__decap_3 FILLER_5_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_5_57 ();
 sky130_fd_sc_hd__fill_2 FILLER_5_89 ();
 sky130_fd_sc_hd__decap_3 FILLER_60_127 ();
 sky130_fd_sc_hd__fill_1 FILLER_60_130 ();
 sky130_fd_sc_hd__fill_2 FILLER_60_138 ();
 sky130_fd_sc_hd__fill_2 FILLER_60_165 ();
 sky130_fd_sc_hd__fill_1 FILLER_60_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_60_3 ();
 sky130_fd_sc_hd__fill_2 FILLER_60_51 ();
 sky130_fd_sc_hd__fill_2 FILLER_60_82 ();
 sky130_fd_sc_hd__decap_3 FILLER_61_113 ();
 sky130_fd_sc_hd__fill_1 FILLER_61_116 ();
 sky130_fd_sc_hd__fill_1 FILLER_61_125 ();
 sky130_fd_sc_hd__decap_3 FILLER_61_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_61_35 ();
 sky130_fd_sc_hd__decap_3 FILLER_62_102 ();
 sky130_fd_sc_hd__fill_1 FILLER_62_112 ();
 sky130_fd_sc_hd__decap_3 FILLER_62_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_62_27 ();
 sky130_fd_sc_hd__decap_3 FILLER_62_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_62_32 ();
 sky130_fd_sc_hd__fill_1 FILLER_62_51 ();
 sky130_fd_sc_hd__fill_1 FILLER_62_92 ();
 sky130_fd_sc_hd__decap_3 FILLER_63_101 ();
 sky130_fd_sc_hd__fill_1 FILLER_63_124 ();
 sky130_fd_sc_hd__decap_3 FILLER_63_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_63_52 ();
 sky130_fd_sc_hd__fill_1 FILLER_63_6 ();
 sky130_fd_sc_hd__fill_2 FILLER_63_74 ();
 sky130_fd_sc_hd__fill_1 FILLER_63_83 ();
 sky130_fd_sc_hd__fill_1 FILLER_64_141 ();
 sky130_fd_sc_hd__decap_3 FILLER_64_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_64_27 ();
 sky130_fd_sc_hd__fill_1 FILLER_64_29 ();
 sky130_fd_sc_hd__fill_1 FILLER_64_69 ();
 sky130_fd_sc_hd__fill_1 FILLER_65_111 ();
 sky130_fd_sc_hd__fill_1 FILLER_65_113 ();
 sky130_fd_sc_hd__fill_1 FILLER_65_146 ();
 sky130_fd_sc_hd__decap_3 FILLER_65_164 ();
 sky130_fd_sc_hd__fill_2 FILLER_65_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_66_93 ();
 sky130_fd_sc_hd__fill_1 FILLER_67_123 ();
 sky130_fd_sc_hd__decap_3 FILLER_67_146 ();
 sky130_fd_sc_hd__fill_2 FILLER_67_165 ();
 sky130_fd_sc_hd__fill_2 FILLER_67_25 ();
 sky130_fd_sc_hd__decap_3 FILLER_67_96 ();
 sky130_fd_sc_hd__fill_1 FILLER_67_99 ();
 sky130_fd_sc_hd__fill_1 FILLER_68_122 ();
 sky130_fd_sc_hd__fill_2 FILLER_68_138 ();
 sky130_fd_sc_hd__fill_1 FILLER_68_141 ();
 sky130_fd_sc_hd__fill_1 FILLER_68_24 ();
 sky130_fd_sc_hd__fill_2 FILLER_68_82 ();
 sky130_fd_sc_hd__fill_1 FILLER_69_145 ();
 sky130_fd_sc_hd__fill_2 FILLER_69_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_69_59 ();
 sky130_fd_sc_hd__fill_1 FILLER_69_69 ();
 sky130_fd_sc_hd__fill_2 FILLER_69_99 ();
 sky130_fd_sc_hd__fill_1 FILLER_6_141 ();
 sky130_fd_sc_hd__decap_3 FILLER_6_162 ();
 sky130_fd_sc_hd__fill_2 FILLER_6_165 ();
 sky130_fd_sc_hd__fill_2 FILLER_6_29 ();
 sky130_fd_sc_hd__decap_3 FILLER_6_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_70_121 ();
 sky130_fd_sc_hd__fill_2 FILLER_70_138 ();
 sky130_fd_sc_hd__fill_2 FILLER_70_165 ();
 sky130_fd_sc_hd__fill_1 FILLER_70_3 ();
 sky130_fd_sc_hd__fill_1 FILLER_70_55 ();
 sky130_fd_sc_hd__fill_1 FILLER_7_145 ();
 sky130_fd_sc_hd__decap_3 FILLER_7_52 ();
 sky130_fd_sc_hd__fill_1 FILLER_7_55 ();
 sky130_fd_sc_hd__decap_3 FILLER_8_116 ();
 sky130_fd_sc_hd__fill_1 FILLER_8_24 ();
 sky130_fd_sc_hd__fill_1 FILLER_8_49 ();
 sky130_fd_sc_hd__fill_2 FILLER_8_85 ();
 sky130_fd_sc_hd__fill_1 FILLER_9_3 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_0_Left_71 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_0_Right_0 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_10_Left_81 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_10_Right_10 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_11_Left_82 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_11_Right_11 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_12_Left_83 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_12_Right_12 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_13_Left_84 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_13_Right_13 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_14_Left_85 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_14_Right_14 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_15_Left_86 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_15_Right_15 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_16_Left_87 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_16_Right_16 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_17_Left_88 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_17_Right_17 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_18_Left_89 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_18_Right_18 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_19_Left_90 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_19_Right_19 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_1_Left_72 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_1_Right_1 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_20_Left_91 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_20_Right_20 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_21_Left_92 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_21_Right_21 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_22_Left_93 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_22_Right_22 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_23_Left_94 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_23_Right_23 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_24_Left_95 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_24_Right_24 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_25_Left_96 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_25_Right_25 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_26_Left_97 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_26_Right_26 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_27_Left_98 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_27_Right_27 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_28_Left_99 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_28_Right_28 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_29_Left_100 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_29_Right_29 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_2_Left_73 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_2_Right_2 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_30_Left_101 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_30_Right_30 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_31_Left_102 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_31_Right_31 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_32_Left_103 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_32_Right_32 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_33_Left_104 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_33_Right_33 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_34_Left_105 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_34_Right_34 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_35_Left_106 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_35_Right_35 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_36_Left_107 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_36_Right_36 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_37_Left_108 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_37_Right_37 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_38_Left_109 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_38_Right_38 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_39_Left_110 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_39_Right_39 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_3_Left_74 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_3_Right_3 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_40_Left_111 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_40_Right_40 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_41_Left_112 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_41_Right_41 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_42_Left_113 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_42_Right_42 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_43_Left_114 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_43_Right_43 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_44_Left_115 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_44_Right_44 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_45_Left_116 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_45_Right_45 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_46_Left_117 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_46_Right_46 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_47_Left_118 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_47_Right_47 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_48_Left_119 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_48_Right_48 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_49_Left_120 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_49_Right_49 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_4_Left_75 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_4_Right_4 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_50_Left_121 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_50_Right_50 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_51_Left_122 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_51_Right_51 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_52_Left_123 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_52_Right_52 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_53_Left_124 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_53_Right_53 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_54_Left_125 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_54_Right_54 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_55_Left_126 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_55_Right_55 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_56_Left_127 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_56_Right_56 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_57_Left_128 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_57_Right_57 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_58_Left_129 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_58_Right_58 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_59_Left_130 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_59_Right_59 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_5_Left_76 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_5_Right_5 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_60_Left_131 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_60_Right_60 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_61_Left_132 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_61_Right_61 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_62_Left_133 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_62_Right_62 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_63_Left_134 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_63_Right_63 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_64_Left_135 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_64_Right_64 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_65_Left_136 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_65_Right_65 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_66_Left_137 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_66_Right_66 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_67_Left_138 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_67_Right_67 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_68_Left_139 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_68_Right_68 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_69_Left_140 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_69_Right_69 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_6_Left_77 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_6_Right_6 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_70_Left_141 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_70_Right_70 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_7_Left_78 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_7_Right_7 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_8_Left_79 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_8_Right_8 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_9_Left_80 ();
 sky130_fd_sc_hd__decap_3 PHY_EDGE_ROW_9_Right_9 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_0_142 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_0_143 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_0_144 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_0_145 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_0_146 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_10_169 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_10_170 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_10_171 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_11_172 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_11_173 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_12_174 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_12_175 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_12_176 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_13_177 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_13_178 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_14_179 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_14_180 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_14_181 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_15_182 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_15_183 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_16_184 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_16_185 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_16_186 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_17_187 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_17_188 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_18_189 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_18_190 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_18_191 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_19_192 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_19_193 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_1_147 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_1_148 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_20_194 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_20_195 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_20_196 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_21_197 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_21_198 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_22_199 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_22_200 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_22_201 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_23_202 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_23_203 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_24_204 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_24_205 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_24_206 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_25_207 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_25_208 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_26_209 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_26_210 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_26_211 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_27_212 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_27_213 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_28_214 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_28_215 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_28_216 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_29_217 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_29_218 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_2_149 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_2_150 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_2_151 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_30_219 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_30_220 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_30_221 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_31_222 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_31_223 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_32_224 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_32_225 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_32_226 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_33_227 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_33_228 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_34_229 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_34_230 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_34_231 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_35_232 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_35_233 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_36_234 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_36_235 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_36_236 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_37_237 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_37_238 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_38_239 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_38_240 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_38_241 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_39_242 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_39_243 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_3_152 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_3_153 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_40_244 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_40_245 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_40_246 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_41_247 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_41_248 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_42_249 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_42_250 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_42_251 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_43_252 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_43_253 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_44_254 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_44_255 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_44_256 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_45_257 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_45_258 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_46_259 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_46_260 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_46_261 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_47_262 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_47_263 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_48_264 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_48_265 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_48_266 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_49_267 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_49_268 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_4_154 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_4_155 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_4_156 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_50_269 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_50_270 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_50_271 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_51_272 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_51_273 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_52_274 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_52_275 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_52_276 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_53_277 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_53_278 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_54_279 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_54_280 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_54_281 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_55_282 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_55_283 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_56_284 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_56_285 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_56_286 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_57_287 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_57_288 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_58_289 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_58_290 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_58_291 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_59_292 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_59_293 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_5_157 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_5_158 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_60_294 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_60_295 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_60_296 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_61_297 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_61_298 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_62_299 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_62_300 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_62_301 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_63_302 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_63_303 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_64_304 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_64_305 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_64_306 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_65_307 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_65_308 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_66_309 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_66_310 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_66_311 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_67_312 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_67_313 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_68_314 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_68_315 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_68_316 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_69_317 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_69_318 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_6_159 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_6_160 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_6_161 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_70_319 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_70_320 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_70_321 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_70_322 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_70_323 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_7_162 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_7_163 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_8_164 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_8_165 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_8_166 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_9_167 ();
 sky130_fd_sc_hd__tapvpwrvgnd_1 TAP_TAPCELL_ROW_9_168 ();
 sky130_fd_sc_hd__inv_2 _0612_ (.A(\acc[6] ),
    .Y(_0169_));
 sky130_fd_sc_hd__inv_2 _0613_ (.A(\acc[9] ),
    .Y(_0170_));
 sky130_fd_sc_hd__inv_2 _0614_ (.A(\acc[10] ),
    .Y(_0171_));
 sky130_fd_sc_hd__inv_2 _0615_ (.A(net146),
    .Y(_0024_));
 sky130_fd_sc_hd__inv_2 _0616_ (.A(\slot[0] ),
    .Y(_0172_));
 sky130_fd_sc_hd__inv_2 _0617_ (.A(net178),
    .Y(_0173_));
 sky130_fd_sc_hd__inv_2 _0618_ (.A(\frame[25] ),
    .Y(_0174_));
 sky130_fd_sc_hd__inv_2 _0619_ (.A(\frame[24] ),
    .Y(_0175_));
 sky130_fd_sc_hd__inv_2 _0620_ (.A(ui_in[5]),
    .Y(_0176_));
 sky130_fd_sc_hd__inv_2 _0621_ (.A(ui_in[6]),
    .Y(_0177_));
 sky130_fd_sc_hd__inv_2 _0622_ (.A(net81),
    .Y(_0178_));
 sky130_fd_sc_hd__inv_2 _0623_ (.A(\d_l[2] ),
    .Y(_0179_));
 sky130_fd_sc_hd__inv_2 _0624_ (.A(\d_l[1] ),
    .Y(_0180_));
 sky130_fd_sc_hd__inv_2 _0625_ (.A(\d_l[6] ),
    .Y(_0181_));
 sky130_fd_sc_hd__inv_2 _0626_ (.A(valid_l),
    .Y(_0182_));
 sky130_fd_sc_hd__and2_2 _0627_ (.A(test_en),
    .B(net1),
    .X(net12));
 sky130_fd_sc_hd__and2_2 _0628_ (.A(test_en),
    .B(comp),
    .X(net13));
 sky130_fd_sc_hd__and2b_2 _0629_ (.A_N(ui_in[1]),
    .B(t10_new),
    .X(_0183_));
 sky130_fd_sc_hd__nand2b_2 _0630_ (.A_N(ui_in[1]),
    .B(t10_new),
    .Y(_0184_));
 sky130_fd_sc_hd__nor2_2 _0631_ (.A(dd_busy),
    .B(net42),
    .Y(_0185_));
 sky130_fd_sc_hd__or2_2 _0632_ (.A(dd_busy),
    .B(net42),
    .X(_0186_));
 sky130_fd_sc_hd__or4b_2 _0633_ (.A(\dd_cnt[1] ),
    .B(\dd_cnt[3] ),
    .C(\dd_cnt[2] ),
    .D_N(\dd_cnt[0] ),
    .X(_0187_));
 sky130_fd_sc_hd__a21o_2 _0634_ (.A1(dd_busy),
    .A2(_0187_),
    .B1(net42),
    .X(_0000_));
 sky130_fd_sc_hd__xor2_2 _0635_ (.A(\pre[0] ),
    .B(net168),
    .X(_0025_));
 sky130_fd_sc_hd__and3_2 _0636_ (.A(\pre[0] ),
    .B(\pre[1] ),
    .C(\pre[2] ),
    .X(_0188_));
 sky130_fd_sc_hd__nand3_2 _0637_ (.A(\pre[0] ),
    .B(\pre[1] ),
    .C(\pre[2] ),
    .Y(_0189_));
 sky130_fd_sc_hd__a21oi_2 _0638_ (.A1(\pre[0] ),
    .A2(\pre[1] ),
    .B1(net163),
    .Y(_0190_));
 sky130_fd_sc_hd__nor2_2 _0639_ (.A(net40),
    .B(_0190_),
    .Y(_0026_));
 sky130_fd_sc_hd__and4_2 _0640_ (.A(\pre[0] ),
    .B(\pre[1] ),
    .C(\pre[2] ),
    .D(\cyc[0] ),
    .X(_0191_));
 sky130_fd_sc_hd__and2_2 _0641_ (.A(\cyc[1] ),
    .B(_0191_),
    .X(_0192_));
 sky130_fd_sc_hd__and4_2 _0642_ (.A(\cyc[1] ),
    .B(\cyc[2] ),
    .C(\cyc[3] ),
    .D(_0191_),
    .X(_0193_));
 sky130_fd_sc_hd__nand2_2 _0643_ (.A(\cyc[4] ),
    .B(_0193_),
    .Y(_0194_));
 sky130_fd_sc_hd__and4_2 _0644_ (.A(\cyc[4] ),
    .B(\cyc[5] ),
    .C(\cyc[6] ),
    .D(_0193_),
    .X(_0195_));
 sky130_fd_sc_hd__nand2_2 _0645_ (.A(net84),
    .B(\cyc[8] ),
    .Y(_0196_));
 sky130_fd_sc_hd__and4_2 _0646_ (.A(net84),
    .B(\cyc[8] ),
    .C(\cyc[9] ),
    .D(_0195_),
    .X(_0197_));
 sky130_fd_sc_hd__nand2_2 _0647_ (.A(\cyc[11] ),
    .B(net82),
    .Y(_0198_));
 sky130_fd_sc_hd__and4_2 _0648_ (.A(\cyc[10] ),
    .B(\cyc[11] ),
    .C(net83),
    .D(_0197_),
    .X(_0199_));
 sky130_fd_sc_hd__and4_2 _0649_ (.A(\cyc[13] ),
    .B(\cyc[14] ),
    .C(\cyc[15] ),
    .D(_0199_),
    .X(_0001_));
 sky130_fd_sc_hd__or3_2 _0650_ (.A(\cyc[13] ),
    .B(\cyc[14] ),
    .C(\cyc[15] ),
    .X(_0200_));
 sky130_fd_sc_hd__or2_2 _0651_ (.A(net84),
    .B(\cyc[8] ),
    .X(_0201_));
 sky130_fd_sc_hd__nand2b_2 _0652_ (.A_N(net82),
    .B(\cyc[11] ),
    .Y(_0202_));
 sky130_fd_sc_hd__nand2b_2 _0653_ (.A_N(\cyc[11] ),
    .B(net82),
    .Y(_0203_));
 sky130_fd_sc_hd__inv_2 _0654_ (.A(_0203_),
    .Y(_0204_));
 sky130_fd_sc_hd__nand2_2 _0655_ (.A(_0202_),
    .B(_0203_),
    .Y(_0205_));
 sky130_fd_sc_hd__inv_2 _0656_ (.A(_0205_),
    .Y(_0206_));
 sky130_fd_sc_hd__o22a_2 _0657_ (.A1(net82),
    .A2(\frame[17] ),
    .B1(\frame[9] ),
    .B2(_0203_),
    .X(_0207_));
 sky130_fd_sc_hd__o21ai_2 _0658_ (.A1(ui_in[3]),
    .A2(_0205_),
    .B1(_0207_),
    .Y(_0208_));
 sky130_fd_sc_hd__nor2_2 _0659_ (.A(\cyc[11] ),
    .B(net82),
    .Y(_0209_));
 sky130_fd_sc_hd__or2_2 _0660_ (.A(\cyc[11] ),
    .B(net82),
    .X(_0210_));
 sky130_fd_sc_hd__o22a_2 _0661_ (.A1(net82),
    .A2(\frame[16] ),
    .B1(\frame[8] ),
    .B2(_0203_),
    .X(_0211_));
 sky130_fd_sc_hd__o21ai_2 _0662_ (.A1(ui_in[2]),
    .A2(_0205_),
    .B1(_0211_),
    .Y(_0212_));
 sky130_fd_sc_hd__a221o_2 _0663_ (.A1(\cyc[8] ),
    .A2(_0208_),
    .B1(_0212_),
    .B2(net84),
    .C1(_0209_),
    .X(_0213_));
 sky130_fd_sc_hd__and2_2 _0664_ (.A(_0196_),
    .B(_0201_),
    .X(_0214_));
 sky130_fd_sc_hd__a221o_2 _0665_ (.A1(\cyc[8] ),
    .A2(_0174_),
    .B1(_0175_),
    .B2(net84),
    .C1(_0210_),
    .X(_0215_));
 sky130_fd_sc_hd__and3_2 _0666_ (.A(_0213_),
    .B(_0214_),
    .C(_0215_),
    .X(_0216_));
 sky130_fd_sc_hd__or2_2 _0667_ (.A(ui_in[5]),
    .B(_0205_),
    .X(_0217_));
 sky130_fd_sc_hd__or2_2 _0668_ (.A(ui_in[4]),
    .B(_0205_),
    .X(_0218_));
 sky130_fd_sc_hd__xnor2_2 _0669_ (.A(\cyc[9] ),
    .B(_0201_),
    .Y(_0219_));
 sky130_fd_sc_hd__o221a_2 _0670_ (.A1(net82),
    .A2(\frame[18] ),
    .B1(\frame[10] ),
    .B2(_0203_),
    .C1(_0210_),
    .X(_0220_));
 sky130_fd_sc_hd__a221o_2 _0671_ (.A1(\frame[26] ),
    .A2(_0209_),
    .B1(_0218_),
    .B2(_0220_),
    .C1(_0196_),
    .X(_0221_));
 sky130_fd_sc_hd__o221a_2 _0672_ (.A1(net82),
    .A2(\frame[19] ),
    .B1(\frame[11] ),
    .B2(_0203_),
    .C1(_0210_),
    .X(_0222_));
 sky130_fd_sc_hd__a221o_2 _0673_ (.A1(\frame[27] ),
    .A2(_0209_),
    .B1(_0217_),
    .B2(_0222_),
    .C1(_0201_),
    .X(_0223_));
 sky130_fd_sc_hd__and4bb_2 _0674_ (.A_N(_0216_),
    .B_N(_0219_),
    .C(_0221_),
    .D(_0223_),
    .X(_0224_));
 sky130_fd_sc_hd__o21a_2 _0675_ (.A1(\cyc[9] ),
    .A2(_0201_),
    .B1(\cyc[10] ),
    .X(_0225_));
 sky130_fd_sc_hd__or2_2 _0676_ (.A(\frame[12] ),
    .B(_0203_),
    .X(_0226_));
 sky130_fd_sc_hd__o221a_2 _0677_ (.A1(\frame[20] ),
    .A2(_0202_),
    .B1(_0210_),
    .B2(\frame[28] ),
    .C1(_0226_),
    .X(_0227_));
 sky130_fd_sc_hd__o211a_2 _0678_ (.A1(ui_in[6]),
    .A2(_0198_),
    .B1(_0227_),
    .C1(net84),
    .X(_0228_));
 sky130_fd_sc_hd__mux4_2 _0679_ (.A0(\frame[29] ),
    .A1(\frame[21] ),
    .A2(\frame[13] ),
    .A3(ui_in[7]),
    .S0(\cyc[11] ),
    .S1(net82),
    .X(_0229_));
 sky130_fd_sc_hd__and2_2 _0680_ (.A(\cyc[8] ),
    .B(_0229_),
    .X(_0230_));
 sky130_fd_sc_hd__or3b_2 _0681_ (.A(_0228_),
    .B(_0230_),
    .C_N(_0214_),
    .X(_0231_));
 sky130_fd_sc_hd__and3b_2 _0682_ (.A_N(net83),
    .B(\frame[22] ),
    .C(\cyc[11] ),
    .X(_0232_));
 sky130_fd_sc_hd__a221o_2 _0683_ (.A1(\frame[14] ),
    .A2(_0204_),
    .B1(_0206_),
    .B2(\frame[6] ),
    .C1(_0232_),
    .X(_0233_));
 sky130_fd_sc_hd__a21oi_2 _0684_ (.A1(net84),
    .A2(_0178_),
    .B1(_0210_),
    .Y(_0234_));
 sky130_fd_sc_hd__a31o_2 _0685_ (.A1(net84),
    .A2(_0210_),
    .A3(_0233_),
    .B1(_0234_),
    .X(_0235_));
 sky130_fd_sc_hd__o211a_2 _0686_ (.A1(_0214_),
    .A2(_0235_),
    .B1(_0231_),
    .C1(_0219_),
    .X(_0236_));
 sky130_fd_sc_hd__o32a_2 _0687_ (.A1(\cyc[9] ),
    .A2(\cyc[10] ),
    .A3(_0201_),
    .B1(_0224_),
    .B2(_0236_),
    .X(_0237_));
 sky130_fd_sc_hd__or3_2 _0688_ (.A(_0200_),
    .B(_0225_),
    .C(_0237_),
    .X(ser_next));
 sky130_fd_sc_hd__nor3_2 _0689_ (.A(\slot[2] ),
    .B(\slot[1] ),
    .C(\slot[0] ),
    .Y(_0238_));
 sky130_fd_sc_hd__or3_2 _0690_ (.A(\slot[2] ),
    .B(\slot[1] ),
    .C(_0172_),
    .X(_0239_));
 sky130_fd_sc_hd__and2b_2 _0691_ (.A_N(\slot[2] ),
    .B(\slot[1] ),
    .X(_0240_));
 sky130_fd_sc_hd__nand2_2 _0692_ (.A(_0172_),
    .B(_0240_),
    .Y(_0241_));
 sky130_fd_sc_hd__or2_2 _0693_ (.A(\d_l[9] ),
    .B(\d_l[10] ),
    .X(_0242_));
 sky130_fd_sc_hd__or2_2 _0694_ (.A(\d_l[11] ),
    .B(_0242_),
    .X(_0243_));
 sky130_fd_sc_hd__nor2_2 _0695_ (.A(\d_l[9] ),
    .B(\d_l[8] ),
    .Y(_0244_));
 sky130_fd_sc_hd__o31a_2 _0696_ (.A1(\d_l[8] ),
    .A2(_0241_),
    .A3(_0243_),
    .B1(_0239_),
    .X(_0245_));
 sky130_fd_sc_hd__or2_2 _0697_ (.A(\d_l[13] ),
    .B(\d_l[14] ),
    .X(_0246_));
 sky130_fd_sc_hd__inv_2 _0698_ (.A(_0246_),
    .Y(_0247_));
 sky130_fd_sc_hd__nor2_2 _0699_ (.A(\d_l[13] ),
    .B(\d_l[12] ),
    .Y(_0248_));
 sky130_fd_sc_hd__or4_2 _0700_ (.A(\d_l[12] ),
    .B(\d_l[15] ),
    .C(_0245_),
    .D(_0246_),
    .X(_0249_));
 sky130_fd_sc_hd__a211o_2 _0701_ (.A1(\slot[2] ),
    .A2(tenths_l),
    .B1(\slot[0] ),
    .C1(\slot[1] ),
    .X(_0250_));
 sky130_fd_sc_hd__a22oi_2 _0702_ (.A1(neg_l),
    .A2(_0238_),
    .B1(_0249_),
    .B2(_0250_),
    .Y(_0251_));
 sky130_fd_sc_hd__a21oi_2 _0703_ (.A1(\tick[20] ),
    .A2(\tick[21] ),
    .B1(_0251_),
    .Y(_0252_));
 sky130_fd_sc_hd__nand3_2 _0704_ (.A(\tick[1] ),
    .B(\tick[0] ),
    .C(\tick[2] ),
    .Y(_0253_));
 sky130_fd_sc_hd__and4_2 _0705_ (.A(\tick[1] ),
    .B(\tick[0] ),
    .C(\tick[3] ),
    .D(\tick[2] ),
    .X(_0254_));
 sky130_fd_sc_hd__and3_2 _0706_ (.A(\tick[5] ),
    .B(\tick[4] ),
    .C(_0254_),
    .X(_0255_));
 sky130_fd_sc_hd__and4_2 _0707_ (.A(\tick[5] ),
    .B(\tick[4] ),
    .C(\tick[6] ),
    .D(_0254_),
    .X(_0256_));
 sky130_fd_sc_hd__and3_2 _0708_ (.A(\tick[8] ),
    .B(\tick[7] ),
    .C(_0256_),
    .X(_0257_));
 sky130_fd_sc_hd__and4_2 _0709_ (.A(\tick[9] ),
    .B(\tick[8] ),
    .C(\tick[7] ),
    .D(_0256_),
    .X(_0258_));
 sky130_fd_sc_hd__and3_2 _0710_ (.A(\tick[11] ),
    .B(\tick[10] ),
    .C(_0258_),
    .X(_0259_));
 sky130_fd_sc_hd__and4_2 _0711_ (.A(\tick[12] ),
    .B(\tick[11] ),
    .C(\tick[10] ),
    .D(_0258_),
    .X(_0260_));
 sky130_fd_sc_hd__and2_2 _0712_ (.A(\tick[13] ),
    .B(_0260_),
    .X(_0261_));
 sky130_fd_sc_hd__and3_2 _0713_ (.A(\tick[13] ),
    .B(\tick[14] ),
    .C(_0260_),
    .X(_0262_));
 sky130_fd_sc_hd__and2_2 _0714_ (.A(\tick[15] ),
    .B(_0262_),
    .X(_0263_));
 sky130_fd_sc_hd__and3_2 _0715_ (.A(\tick[15] ),
    .B(\tick[16] ),
    .C(_0262_),
    .X(_0264_));
 sky130_fd_sc_hd__and4_2 _0716_ (.A(\tick[13] ),
    .B(\tick[12] ),
    .C(\tick[14] ),
    .D(_0259_),
    .X(_0265_));
 sky130_fd_sc_hd__and4_2 _0717_ (.A(\tick[19] ),
    .B(\tick[18] ),
    .C(\tick[17] ),
    .D(\tick[16] ),
    .X(_0266_));
 sky130_fd_sc_hd__and3_2 _0718_ (.A(\tick[15] ),
    .B(_0265_),
    .C(_0266_),
    .X(_0267_));
 sky130_fd_sc_hd__o21bai_2 _0719_ (.A1(_0251_),
    .A2(_0267_),
    .B1_N(_0252_),
    .Y(_0268_));
 sky130_fd_sc_hd__and2b_2 _0720_ (.A_N(\tick[0] ),
    .B(net20),
    .X(_0002_));
 sky130_fd_sc_hd__a21boi_2 _0721_ (.A1(\tick[1] ),
    .A2(\tick[0] ),
    .B1_N(net20),
    .Y(_0269_));
 sky130_fd_sc_hd__o21a_2 _0722_ (.A1(\tick[1] ),
    .A2(\tick[0] ),
    .B1(_0269_),
    .X(_0013_));
 sky130_fd_sc_hd__a21o_2 _0723_ (.A1(\tick[1] ),
    .A2(\tick[0] ),
    .B1(\tick[2] ),
    .X(_0270_));
 sky130_fd_sc_hd__and3_2 _0724_ (.A(_0253_),
    .B(net20),
    .C(_0270_),
    .X(_0016_));
 sky130_fd_sc_hd__a31o_2 _0725_ (.A1(\tick[1] ),
    .A2(\tick[0] ),
    .A3(\tick[2] ),
    .B1(\tick[3] ),
    .X(_0271_));
 sky130_fd_sc_hd__and3b_2 _0726_ (.A_N(_0254_),
    .B(net20),
    .C(_0271_),
    .X(_0017_));
 sky130_fd_sc_hd__o21ai_2 _0727_ (.A1(\tick[4] ),
    .A2(_0254_),
    .B1(net20),
    .Y(_0272_));
 sky130_fd_sc_hd__a21oi_2 _0728_ (.A1(net115),
    .A2(_0254_),
    .B1(_0272_),
    .Y(_0018_));
 sky130_fd_sc_hd__a21o_2 _0729_ (.A1(\tick[4] ),
    .A2(_0254_),
    .B1(\tick[5] ),
    .X(_0273_));
 sky130_fd_sc_hd__and3b_2 _0730_ (.A_N(_0255_),
    .B(net20),
    .C(_0273_),
    .X(_0019_));
 sky130_fd_sc_hd__o21ai_2 _0731_ (.A1(net165),
    .A2(_0255_),
    .B1(net20),
    .Y(_0274_));
 sky130_fd_sc_hd__nor2_2 _0732_ (.A(_0256_),
    .B(_0274_),
    .Y(_0020_));
 sky130_fd_sc_hd__o21ai_2 _0733_ (.A1(\tick[7] ),
    .A2(_0256_),
    .B1(net20),
    .Y(_0275_));
 sky130_fd_sc_hd__a21oi_2 _0734_ (.A1(net125),
    .A2(_0256_),
    .B1(_0275_),
    .Y(_0021_));
 sky130_fd_sc_hd__a21o_2 _0735_ (.A1(\tick[7] ),
    .A2(_0256_),
    .B1(\tick[8] ),
    .X(_0276_));
 sky130_fd_sc_hd__and3b_2 _0736_ (.A_N(_0257_),
    .B(net20),
    .C(_0276_),
    .X(_0022_));
 sky130_fd_sc_hd__o21ai_2 _0737_ (.A1(net157),
    .A2(_0257_),
    .B1(net20),
    .Y(_0277_));
 sky130_fd_sc_hd__nor2_2 _0738_ (.A(_0258_),
    .B(_0277_),
    .Y(_0023_));
 sky130_fd_sc_hd__o21ai_2 _0739_ (.A1(\tick[10] ),
    .A2(_0258_),
    .B1(_0268_),
    .Y(_0278_));
 sky130_fd_sc_hd__a21oi_2 _0740_ (.A1(net113),
    .A2(_0258_),
    .B1(_0278_),
    .Y(_0003_));
 sky130_fd_sc_hd__a21o_2 _0741_ (.A1(\tick[10] ),
    .A2(_0258_),
    .B1(\tick[11] ),
    .X(_0279_));
 sky130_fd_sc_hd__and3b_2 _0742_ (.A_N(_0259_),
    .B(net21),
    .C(_0279_),
    .X(_0004_));
 sky130_fd_sc_hd__or2_2 _0743_ (.A(\tick[12] ),
    .B(_0259_),
    .X(_0280_));
 sky130_fd_sc_hd__and3b_2 _0744_ (.A_N(_0260_),
    .B(net21),
    .C(_0280_),
    .X(_0005_));
 sky130_fd_sc_hd__or2_2 _0745_ (.A(\tick[13] ),
    .B(_0260_),
    .X(_0281_));
 sky130_fd_sc_hd__and3b_2 _0746_ (.A_N(_0261_),
    .B(net21),
    .C(_0281_),
    .X(_0006_));
 sky130_fd_sc_hd__or2_2 _0747_ (.A(\tick[14] ),
    .B(_0261_),
    .X(_0282_));
 sky130_fd_sc_hd__and3b_2 _0748_ (.A_N(_0262_),
    .B(net21),
    .C(_0282_),
    .X(_0007_));
 sky130_fd_sc_hd__nor2_2 _0749_ (.A(net25),
    .B(_0263_),
    .Y(_0283_));
 sky130_fd_sc_hd__o21a_2 _0750_ (.A1(net154),
    .A2(_0262_),
    .B1(_0283_),
    .X(_0008_));
 sky130_fd_sc_hd__or2_2 _0751_ (.A(\tick[16] ),
    .B(_0263_),
    .X(_0284_));
 sky130_fd_sc_hd__and3b_2 _0752_ (.A_N(_0264_),
    .B(net21),
    .C(_0284_),
    .X(_0009_));
 sky130_fd_sc_hd__and2_2 _0753_ (.A(\tick[17] ),
    .B(_0264_),
    .X(_0285_));
 sky130_fd_sc_hd__a21oi_2 _0754_ (.A1(\tick[17] ),
    .A2(_0264_),
    .B1(net25),
    .Y(_0286_));
 sky130_fd_sc_hd__o21a_2 _0755_ (.A1(net171),
    .A2(_0264_),
    .B1(_0286_),
    .X(_0010_));
 sky130_fd_sc_hd__or2_2 _0756_ (.A(\tick[18] ),
    .B(_0285_),
    .X(_0287_));
 sky130_fd_sc_hd__nand2_2 _0757_ (.A(\tick[18] ),
    .B(_0285_),
    .Y(_0288_));
 sky130_fd_sc_hd__and3_2 _0758_ (.A(net21),
    .B(_0287_),
    .C(_0288_),
    .X(_0011_));
 sky130_fd_sc_hd__a211oi_2 _0759_ (.A1(_0173_),
    .A2(_0288_),
    .B1(_0267_),
    .C1(net25),
    .Y(_0012_));
 sky130_fd_sc_hd__xnor2_2 _0760_ (.A(\tick[20] ),
    .B(_0267_),
    .Y(_0289_));
 sky130_fd_sc_hd__nor2_2 _0761_ (.A(_0251_),
    .B(_0289_),
    .Y(_0014_));
 sky130_fd_sc_hd__a21o_2 _0762_ (.A1(\tick[20] ),
    .A2(_0267_),
    .B1(\tick[21] ),
    .X(_0290_));
 sky130_fd_sc_hd__and2_2 _0763_ (.A(net21),
    .B(_0290_),
    .X(_0015_));
 sky130_fd_sc_hd__and2_2 _0764_ (.A(valid_l),
    .B(_0252_),
    .X(_0291_));
 sky130_fd_sc_hd__o21ai_2 _0765_ (.A1(\d_l[2] ),
    .A2(\d_l[1] ),
    .B1(\d_l[3] ),
    .Y(_0292_));
 sky130_fd_sc_hd__and4b_2 _0766_ (.A_N(\slot[1] ),
    .B(_0172_),
    .C(_0292_),
    .D(\slot[2] ),
    .X(_0293_));
 sky130_fd_sc_hd__a21oi_2 _0767_ (.A1(\d_l[2] ),
    .A2(_0180_),
    .B1(\d_l[0] ),
    .Y(_0294_));
 sky130_fd_sc_hd__o21a_2 _0768_ (.A1(\d_l[2] ),
    .A2(\d_l[1] ),
    .B1(\d_l[0] ),
    .X(_0295_));
 sky130_fd_sc_hd__nor2_2 _0769_ (.A(\d_l[0] ),
    .B(\d_l[1] ),
    .Y(_0296_));
 sky130_fd_sc_hd__o31a_2 _0770_ (.A1(\d_l[3] ),
    .A2(_0294_),
    .A3(_0295_),
    .B1(_0293_),
    .X(_0297_));
 sky130_fd_sc_hd__a21oi_2 _0771_ (.A1(\d_l[11] ),
    .A2(_0242_),
    .B1(_0241_),
    .Y(_0298_));
 sky130_fd_sc_hd__and2_2 _0772_ (.A(\d_l[8] ),
    .B(\d_l[10] ),
    .X(_0299_));
 sky130_fd_sc_hd__nor2_2 _0773_ (.A(\d_l[8] ),
    .B(\d_l[10] ),
    .Y(_0300_));
 sky130_fd_sc_hd__o41a_2 _0774_ (.A1(\d_l[9] ),
    .A2(\d_l[11] ),
    .A3(_0299_),
    .A4(_0300_),
    .B1(_0298_),
    .X(_0301_));
 sky130_fd_sc_hd__o21ai_2 _0775_ (.A1(\d_l[6] ),
    .A2(\d_l[5] ),
    .B1(\d_l[7] ),
    .Y(_0302_));
 sky130_fd_sc_hd__and2_2 _0776_ (.A(\slot[0] ),
    .B(_0240_),
    .X(_0303_));
 sky130_fd_sc_hd__and3_2 _0777_ (.A(\slot[0] ),
    .B(_0240_),
    .C(_0302_),
    .X(_0304_));
 sky130_fd_sc_hd__nor2_2 _0778_ (.A(\d_l[6] ),
    .B(\d_l[4] ),
    .Y(_0305_));
 sky130_fd_sc_hd__a211o_2 _0779_ (.A1(\d_l[6] ),
    .A2(\d_l[4] ),
    .B1(\d_l[5] ),
    .C1(\d_l[7] ),
    .X(_0306_));
 sky130_fd_sc_hd__o21a_2 _0780_ (.A1(_0305_),
    .A2(_0306_),
    .B1(_0304_),
    .X(_0307_));
 sky130_fd_sc_hd__a21oi_2 _0781_ (.A1(\d_l[15] ),
    .A2(_0246_),
    .B1(_0239_),
    .Y(_0308_));
 sky130_fd_sc_hd__a22oi_2 _0782_ (.A1(\d_l[12] ),
    .A2(_0247_),
    .B1(_0248_),
    .B2(\d_l[14] ),
    .Y(_0309_));
 sky130_fd_sc_hd__o21a_2 _0783_ (.A1(\d_l[15] ),
    .A2(_0309_),
    .B1(_0308_),
    .X(_0310_));
 sky130_fd_sc_hd__o41a_2 _0784_ (.A1(_0297_),
    .A2(_0301_),
    .A3(_0307_),
    .A4(_0310_),
    .B1(_0291_),
    .X(net3));
 sky130_fd_sc_hd__nand2_2 _0785_ (.A(\d_l[13] ),
    .B(\d_l[12] ),
    .Y(_0311_));
 sky130_fd_sc_hd__nand3b_2 _0786_ (.A_N(_0248_),
    .B(_0311_),
    .C(\d_l[14] ),
    .Y(_0312_));
 sky130_fd_sc_hd__nand2_2 _0787_ (.A(\d_l[0] ),
    .B(\d_l[1] ),
    .Y(_0313_));
 sky130_fd_sc_hd__and2_2 _0788_ (.A(\d_l[2] ),
    .B(_0313_),
    .X(_0314_));
 sky130_fd_sc_hd__or3b_2 _0789_ (.A(_0179_),
    .B(_0296_),
    .C_N(_0313_),
    .X(_0315_));
 sky130_fd_sc_hd__nor2_2 _0790_ (.A(\d_l[4] ),
    .B(\d_l[5] ),
    .Y(_0316_));
 sky130_fd_sc_hd__nand2_2 _0791_ (.A(\d_l[4] ),
    .B(\d_l[5] ),
    .Y(_0317_));
 sky130_fd_sc_hd__nand2_2 _0792_ (.A(\d_l[6] ),
    .B(_0317_),
    .Y(_0318_));
 sky130_fd_sc_hd__o21a_2 _0793_ (.A1(_0316_),
    .A2(_0318_),
    .B1(_0304_),
    .X(_0319_));
 sky130_fd_sc_hd__nand2_2 _0794_ (.A(\d_l[9] ),
    .B(\d_l[8] ),
    .Y(_0320_));
 sky130_fd_sc_hd__nand2_2 _0795_ (.A(\d_l[10] ),
    .B(_0320_),
    .Y(_0321_));
 sky130_fd_sc_hd__o21a_2 _0796_ (.A1(_0244_),
    .A2(_0321_),
    .B1(_0298_),
    .X(_0322_));
 sky130_fd_sc_hd__a221o_2 _0797_ (.A1(_0308_),
    .A2(_0312_),
    .B1(_0315_),
    .B2(_0293_),
    .C1(_0319_),
    .X(_0323_));
 sky130_fd_sc_hd__o21a_2 _0798_ (.A1(_0322_),
    .A2(_0323_),
    .B1(_0291_),
    .X(net4));
 sky130_fd_sc_hd__nand2_2 _0799_ (.A(\d_l[5] ),
    .B(_0305_),
    .Y(_0324_));
 sky130_fd_sc_hd__or3b_2 _0800_ (.A(\d_l[12] ),
    .B(\d_l[14] ),
    .C_N(\d_l[13] ),
    .X(_0325_));
 sky130_fd_sc_hd__a22o_2 _0801_ (.A1(_0304_),
    .A2(_0324_),
    .B1(_0325_),
    .B2(_0308_),
    .X(_0326_));
 sky130_fd_sc_hd__nand2_2 _0802_ (.A(\d_l[9] ),
    .B(_0300_),
    .Y(_0327_));
 sky130_fd_sc_hd__or3_2 _0803_ (.A(\d_l[2] ),
    .B(\d_l[0] ),
    .C(_0180_),
    .X(_0328_));
 sky130_fd_sc_hd__a22o_2 _0804_ (.A1(_0298_),
    .A2(_0327_),
    .B1(_0328_),
    .B2(_0293_),
    .X(_0329_));
 sky130_fd_sc_hd__o21a_2 _0805_ (.A1(_0326_),
    .A2(_0329_),
    .B1(_0291_),
    .X(net5));
 sky130_fd_sc_hd__and4b_2 _0806_ (.A_N(\d_l[15] ),
    .B(\d_l[14] ),
    .C(\d_l[13] ),
    .D(\d_l[12] ),
    .X(_0330_));
 sky130_fd_sc_hd__inv_2 _0807_ (.A(_0330_),
    .Y(_0331_));
 sky130_fd_sc_hd__o31a_2 _0808_ (.A1(_0179_),
    .A2(\d_l[3] ),
    .A3(_0313_),
    .B1(_0297_),
    .X(_0332_));
 sky130_fd_sc_hd__or2_2 _0809_ (.A(_0181_),
    .B(_0317_),
    .X(_0333_));
 sky130_fd_sc_hd__o21a_2 _0810_ (.A1(\d_l[7] ),
    .A2(_0333_),
    .B1(_0307_),
    .X(_0334_));
 sky130_fd_sc_hd__or3b_2 _0811_ (.A(_0320_),
    .B(\d_l[11] ),
    .C_N(\d_l[10] ),
    .X(_0335_));
 sky130_fd_sc_hd__a221o_2 _0812_ (.A1(_0310_),
    .A2(_0331_),
    .B1(_0335_),
    .B2(_0301_),
    .C1(_0334_),
    .X(_0336_));
 sky130_fd_sc_hd__o21a_2 _0813_ (.A1(_0332_),
    .A2(_0336_),
    .B1(_0291_),
    .X(net6));
 sky130_fd_sc_hd__or3b_2 _0814_ (.A(\d_l[12] ),
    .B(\d_l[15] ),
    .C_N(\d_l[13] ),
    .X(_0337_));
 sky130_fd_sc_hd__o21a_2 _0815_ (.A1(\d_l[12] ),
    .A2(_0246_),
    .B1(_0337_),
    .X(_0338_));
 sky130_fd_sc_hd__o2bb2a_2 _0816_ (.A1_N(_0293_),
    .A2_N(_0294_),
    .B1(_0338_),
    .B2(_0239_),
    .X(_0339_));
 sky130_fd_sc_hd__o21ai_2 _0817_ (.A1(_0181_),
    .A2(\d_l[5] ),
    .B1(_0304_),
    .Y(_0340_));
 sky130_fd_sc_hd__mux2_1 _0818_ (.A0(\d_l[10] ),
    .A1(\d_l[11] ),
    .S(\d_l[9] ),
    .X(_0341_));
 sky130_fd_sc_hd__o32a_2 _0819_ (.A1(\d_l[8] ),
    .A2(_0241_),
    .A3(_0341_),
    .B1(_0340_),
    .B2(\d_l[4] ),
    .X(_0342_));
 sky130_fd_sc_hd__a21boi_2 _0820_ (.A1(_0339_),
    .A2(_0342_),
    .B1_N(_0291_),
    .Y(net7));
 sky130_fd_sc_hd__o31a_2 _0821_ (.A1(\d_l[3] ),
    .A2(_0296_),
    .A3(_0314_),
    .B1(_0293_),
    .X(_0343_));
 sky130_fd_sc_hd__or3b_2 _0822_ (.A(\d_l[11] ),
    .B(_0244_),
    .C_N(_0321_),
    .X(_0344_));
 sky130_fd_sc_hd__a211o_2 _0823_ (.A1(\d_l[14] ),
    .A2(_0311_),
    .B1(_0248_),
    .C1(\d_l[15] ),
    .X(_0345_));
 sky130_fd_sc_hd__or3b_2 _0824_ (.A(\d_l[7] ),
    .B(_0316_),
    .C_N(_0318_),
    .X(_0346_));
 sky130_fd_sc_hd__a22o_2 _0825_ (.A1(_0308_),
    .A2(_0345_),
    .B1(_0346_),
    .B2(_0304_),
    .X(_0347_));
 sky130_fd_sc_hd__a211o_2 _0826_ (.A1(_0298_),
    .A2(_0344_),
    .B1(_0347_),
    .C1(_0343_),
    .X(_0348_));
 sky130_fd_sc_hd__and3_2 _0827_ (.A(valid_l),
    .B(_0252_),
    .C(_0348_),
    .X(net8));
 sky130_fd_sc_hd__or3_2 _0828_ (.A(\d_l[6] ),
    .B(\d_l[5] ),
    .C(\d_l[7] ),
    .X(_0349_));
 sky130_fd_sc_hd__a31o_2 _0829_ (.A1(_0302_),
    .A2(_0333_),
    .A3(_0349_),
    .B1(_0182_),
    .X(_0350_));
 sky130_fd_sc_hd__a211o_2 _0830_ (.A1(_0179_),
    .A2(\d_l[1] ),
    .B1(\d_l[3] ),
    .C1(_0314_),
    .X(_0351_));
 sky130_fd_sc_hd__o211a_2 _0831_ (.A1(\d_l[15] ),
    .A2(_0246_),
    .B1(_0308_),
    .C1(_0331_),
    .X(_0352_));
 sky130_fd_sc_hd__a31o_2 _0832_ (.A1(_0243_),
    .A2(_0298_),
    .A3(_0335_),
    .B1(_0352_),
    .X(_0353_));
 sky130_fd_sc_hd__a211o_2 _0833_ (.A1(_0293_),
    .A2(_0351_),
    .B1(_0353_),
    .C1(_0238_),
    .X(_0354_));
 sky130_fd_sc_hd__a32o_2 _0834_ (.A1(_0252_),
    .A2(_0303_),
    .A3(_0350_),
    .B1(_0354_),
    .B2(_0291_),
    .X(net9));
 sky130_fd_sc_hd__and3_2 _0835_ (.A(tenths_l),
    .B(_0291_),
    .C(_0303_),
    .X(net10));
 sky130_fd_sc_hd__or4_2 _0836_ (.A(\cyc[0] ),
    .B(\cyc[1] ),
    .C(\cyc[2] ),
    .D(\cyc[3] ),
    .X(_0355_));
 sky130_fd_sc_hd__or3_2 _0837_ (.A(\cyc[4] ),
    .B(\cyc[5] ),
    .C(\cyc[6] ),
    .X(_0356_));
 sky130_fd_sc_hd__or4_2 _0838_ (.A(_0200_),
    .B(_0210_),
    .C(_0355_),
    .D(_0356_),
    .X(_0357_));
 sky130_fd_sc_hd__nor4_1 _0839_ (.A(\cyc[9] ),
    .B(\cyc[10] ),
    .C(_0201_),
    .D(_0357_),
    .Y(_0358_));
 sky130_fd_sc_hd__and2_2 _0840_ (.A(net41),
    .B(net30),
    .X(_0359_));
 sky130_fd_sc_hd__nand2_2 _0841_ (.A(net40),
    .B(net30),
    .Y(_0360_));
 sky130_fd_sc_hd__and3_2 _0842_ (.A(net85),
    .B(net40),
    .C(net30),
    .X(_0361_));
 sky130_fd_sc_hd__a22oi_2 _0843_ (.A1(net87),
    .A2(net40),
    .B1(_0360_),
    .B2(\acc[1] ),
    .Y(_0362_));
 sky130_fd_sc_hd__nor2_2 _0844_ (.A(net38),
    .B(net30),
    .Y(_0363_));
 sky130_fd_sc_hd__or2_2 _0845_ (.A(net37),
    .B(net30),
    .X(_0364_));
 sky130_fd_sc_hd__a31oi_2 _0846_ (.A1(net87),
    .A2(net177),
    .A3(net28),
    .B1(_0362_),
    .Y(_0027_));
 sky130_fd_sc_hd__nand4_2 _0847_ (.A(net87),
    .B(\acc[2] ),
    .C(\acc[1] ),
    .D(net40),
    .Y(_0365_));
 sky130_fd_sc_hd__a31o_2 _0848_ (.A1(net87),
    .A2(\acc[1] ),
    .A3(net40),
    .B1(\acc[2] ),
    .X(_0366_));
 sky130_fd_sc_hd__and3_2 _0849_ (.A(_0360_),
    .B(_0365_),
    .C(_0366_),
    .X(_0028_));
 sky130_fd_sc_hd__nand2b_2 _0850_ (.A_N(\acc[3] ),
    .B(_0365_),
    .Y(_0367_));
 sky130_fd_sc_hd__nand4_2 _0851_ (.A(net87),
    .B(\acc[3] ),
    .C(\acc[2] ),
    .D(\acc[1] ),
    .Y(_0368_));
 sky130_fd_sc_hd__o211a_2 _0852_ (.A1(net38),
    .A2(_0368_),
    .B1(_0367_),
    .C1(_0360_),
    .X(_0029_));
 sky130_fd_sc_hd__nand4_2 _0853_ (.A(net85),
    .B(\acc[4] ),
    .C(net40),
    .D(_0368_),
    .Y(_0369_));
 sky130_fd_sc_hd__a31o_2 _0854_ (.A1(net85),
    .A2(net40),
    .A3(_0368_),
    .B1(\acc[4] ),
    .X(_0370_));
 sky130_fd_sc_hd__a31o_2 _0855_ (.A1(_0360_),
    .A2(_0369_),
    .A3(_0370_),
    .B1(_0361_),
    .X(_0030_));
 sky130_fd_sc_hd__nand2_2 _0856_ (.A(net85),
    .B(\acc[4] ),
    .Y(_0371_));
 sky130_fd_sc_hd__nand2_2 _0857_ (.A(net85),
    .B(\acc[5] ),
    .Y(_0372_));
 sky130_fd_sc_hd__or2_2 _0858_ (.A(net85),
    .B(\acc[5] ),
    .X(_0373_));
 sky130_fd_sc_hd__nand2_2 _0859_ (.A(_0372_),
    .B(_0373_),
    .Y(_0374_));
 sky130_fd_sc_hd__and3_2 _0860_ (.A(_0368_),
    .B(_0371_),
    .C(_0374_),
    .X(_0375_));
 sky130_fd_sc_hd__a21o_2 _0861_ (.A1(_0368_),
    .A2(_0371_),
    .B1(_0374_),
    .X(_0376_));
 sky130_fd_sc_hd__and3b_2 _0862_ (.A_N(_0375_),
    .B(_0376_),
    .C(net28),
    .X(_0377_));
 sky130_fd_sc_hd__a211o_2 _0863_ (.A1(net147),
    .A2(net37),
    .B1(_0361_),
    .C1(_0377_),
    .X(_0031_));
 sky130_fd_sc_hd__a31o_2 _0864_ (.A1(_0368_),
    .A2(_0371_),
    .A3(_0372_),
    .B1(net37),
    .X(_0378_));
 sky130_fd_sc_hd__a31o_2 _0865_ (.A1(_0368_),
    .A2(_0371_),
    .A3(_0372_),
    .B1(_0169_),
    .X(_0379_));
 sky130_fd_sc_hd__nand2_2 _0866_ (.A(_0169_),
    .B(_0378_),
    .Y(_0380_));
 sky130_fd_sc_hd__o211a_2 _0867_ (.A1(net37),
    .A2(_0379_),
    .B1(_0380_),
    .C1(_0360_),
    .X(_0032_));
 sky130_fd_sc_hd__nand2_2 _0868_ (.A(net85),
    .B(\acc[7] ),
    .Y(_0381_));
 sky130_fd_sc_hd__or2_2 _0869_ (.A(net85),
    .B(\acc[7] ),
    .X(_0382_));
 sky130_fd_sc_hd__and3_2 _0870_ (.A(_0379_),
    .B(_0381_),
    .C(_0382_),
    .X(_0383_));
 sky130_fd_sc_hd__a21oi_2 _0871_ (.A1(_0381_),
    .A2(_0382_),
    .B1(_0379_),
    .Y(_0384_));
 sky130_fd_sc_hd__o21a_2 _0872_ (.A1(_0383_),
    .A2(_0384_),
    .B1(net28),
    .X(_0385_));
 sky130_fd_sc_hd__a211o_2 _0873_ (.A1(net150),
    .A2(net37),
    .B1(_0361_),
    .C1(_0385_),
    .X(_0033_));
 sky130_fd_sc_hd__nand2_2 _0874_ (.A(_0379_),
    .B(_0381_),
    .Y(_0386_));
 sky130_fd_sc_hd__nand2_2 _0875_ (.A(net86),
    .B(\acc[8] ),
    .Y(_0387_));
 sky130_fd_sc_hd__or2_2 _0876_ (.A(net85),
    .B(\acc[8] ),
    .X(_0388_));
 sky130_fd_sc_hd__nand2_2 _0877_ (.A(_0387_),
    .B(_0388_),
    .Y(_0389_));
 sky130_fd_sc_hd__xnor2_2 _0878_ (.A(_0386_),
    .B(_0389_),
    .Y(_0390_));
 sky130_fd_sc_hd__and2_2 _0879_ (.A(\acc[8] ),
    .B(net37),
    .X(_0391_));
 sky130_fd_sc_hd__a211o_2 _0880_ (.A1(net28),
    .A2(_0390_),
    .B1(_0391_),
    .C1(_0361_),
    .X(_0034_));
 sky130_fd_sc_hd__and3_2 _0881_ (.A(_0379_),
    .B(_0381_),
    .C(_0387_),
    .X(_0392_));
 sky130_fd_sc_hd__xnor2_2 _0882_ (.A(\acc[9] ),
    .B(_0392_),
    .Y(_0393_));
 sky130_fd_sc_hd__a22o_2 _0883_ (.A1(\acc[9] ),
    .A2(net37),
    .B1(net28),
    .B2(_0393_),
    .X(_0035_));
 sky130_fd_sc_hd__and3b_2 _0884_ (.A_N(_0392_),
    .B(\acc[10] ),
    .C(\acc[9] ),
    .X(_0394_));
 sky130_fd_sc_hd__a311o_2 _0885_ (.A1(_0379_),
    .A2(_0381_),
    .A3(_0387_),
    .B1(_0171_),
    .C1(_0170_),
    .X(_0395_));
 sky130_fd_sc_hd__o21a_2 _0886_ (.A1(_0170_),
    .A2(_0392_),
    .B1(_0171_),
    .X(_0396_));
 sky130_fd_sc_hd__nor2_2 _0887_ (.A(_0394_),
    .B(_0396_),
    .Y(_0397_));
 sky130_fd_sc_hd__a22o_2 _0888_ (.A1(net160),
    .A2(net37),
    .B1(net28),
    .B2(_0397_),
    .X(_0036_));
 sky130_fd_sc_hd__xnor2_2 _0889_ (.A(net85),
    .B(\acc[11] ),
    .Y(_0398_));
 sky130_fd_sc_hd__xnor2_2 _0890_ (.A(_0395_),
    .B(_0398_),
    .Y(_0399_));
 sky130_fd_sc_hd__nor2_2 _0891_ (.A(_0364_),
    .B(_0399_),
    .Y(_0400_));
 sky130_fd_sc_hd__a211o_2 _0892_ (.A1(\acc[11] ),
    .A2(net37),
    .B1(_0361_),
    .C1(_0400_),
    .X(_0037_));
 sky130_fd_sc_hd__xor2_2 _0893_ (.A(net86),
    .B(\acc[12] ),
    .X(_0401_));
 sky130_fd_sc_hd__a21oi_2 _0894_ (.A1(net86),
    .A2(\acc[11] ),
    .B1(_0394_),
    .Y(_0402_));
 sky130_fd_sc_hd__xnor2_2 _0895_ (.A(_0401_),
    .B(_0402_),
    .Y(_0403_));
 sky130_fd_sc_hd__a21o_2 _0896_ (.A1(\acc[12] ),
    .A2(net37),
    .B1(_0361_),
    .X(_0404_));
 sky130_fd_sc_hd__a21o_2 _0897_ (.A1(net28),
    .A2(_0403_),
    .B1(_0404_),
    .X(_0038_));
 sky130_fd_sc_hd__o21ai_2 _0898_ (.A1(\acc[11] ),
    .A2(\acc[12] ),
    .B1(net86),
    .Y(_0405_));
 sky130_fd_sc_hd__a21boi_2 _0899_ (.A1(_0395_),
    .A2(_0405_),
    .B1_N(\acc[13] ),
    .Y(_0406_));
 sky130_fd_sc_hd__and3b_2 _0900_ (.A_N(\acc[13] ),
    .B(_0395_),
    .C(_0405_),
    .X(_0407_));
 sky130_fd_sc_hd__nor2_2 _0901_ (.A(_0406_),
    .B(_0407_),
    .Y(_0408_));
 sky130_fd_sc_hd__a22o_2 _0902_ (.A1(net166),
    .A2(net38),
    .B1(net28),
    .B2(_0408_),
    .X(_0039_));
 sky130_fd_sc_hd__nand2_2 _0903_ (.A(\acc[14] ),
    .B(_0406_),
    .Y(_0409_));
 sky130_fd_sc_hd__or2_2 _0904_ (.A(\acc[14] ),
    .B(_0406_),
    .X(_0410_));
 sky130_fd_sc_hd__and2_2 _0905_ (.A(_0409_),
    .B(_0410_),
    .X(_0411_));
 sky130_fd_sc_hd__a22o_2 _0906_ (.A1(\acc[14] ),
    .A2(net38),
    .B1(net28),
    .B2(_0411_),
    .X(_0040_));
 sky130_fd_sc_hd__xnor2_2 _0907_ (.A(\acc[15] ),
    .B(_0409_),
    .Y(_0412_));
 sky130_fd_sc_hd__o22a_2 _0908_ (.A1(\acc[15] ),
    .A2(net40),
    .B1(_0364_),
    .B2(_0412_),
    .X(_0041_));
 sky130_fd_sc_hd__nand4_2 _0909_ (.A(\acc[13] ),
    .B(\acc[14] ),
    .C(\acc[15] ),
    .D(\acc[16] ),
    .Y(_0413_));
 sky130_fd_sc_hd__a21oi_2 _0910_ (.A1(_0395_),
    .A2(_0405_),
    .B1(_0413_),
    .Y(_0414_));
 sky130_fd_sc_hd__a31o_2 _0911_ (.A1(\acc[14] ),
    .A2(\acc[15] ),
    .A3(_0406_),
    .B1(\acc[16] ),
    .X(_0415_));
 sky130_fd_sc_hd__and2b_2 _0912_ (.A_N(_0414_),
    .B(_0415_),
    .X(_0416_));
 sky130_fd_sc_hd__a22o_2 _0913_ (.A1(\acc[16] ),
    .A2(net39),
    .B1(_0359_),
    .B2(ui_in[2]),
    .X(_0417_));
 sky130_fd_sc_hd__a21o_2 _0914_ (.A1(net29),
    .A2(_0416_),
    .B1(_0417_),
    .X(_0042_));
 sky130_fd_sc_hd__and2_2 _0915_ (.A(\acc[17] ),
    .B(_0414_),
    .X(_0418_));
 sky130_fd_sc_hd__nor2_2 _0916_ (.A(\acc[17] ),
    .B(_0414_),
    .Y(_0419_));
 sky130_fd_sc_hd__nor2_2 _0917_ (.A(_0418_),
    .B(_0419_),
    .Y(_0420_));
 sky130_fd_sc_hd__nor2_2 _0918_ (.A(ui_in[3]),
    .B(_0360_),
    .Y(_0421_));
 sky130_fd_sc_hd__a221o_2 _0919_ (.A1(net179),
    .A2(net39),
    .B1(net29),
    .B2(_0420_),
    .C1(_0421_),
    .X(_0043_));
 sky130_fd_sc_hd__and3_2 _0920_ (.A(\acc[17] ),
    .B(\acc[18] ),
    .C(_0414_),
    .X(_0422_));
 sky130_fd_sc_hd__nor2_2 _0921_ (.A(\acc[18] ),
    .B(_0418_),
    .Y(_0423_));
 sky130_fd_sc_hd__nor2_2 _0922_ (.A(_0422_),
    .B(_0423_),
    .Y(_0424_));
 sky130_fd_sc_hd__nand2b_2 _0923_ (.A_N(ui_in[2]),
    .B(ui_in[4]),
    .Y(_0425_));
 sky130_fd_sc_hd__nand2b_2 _0924_ (.A_N(ui_in[4]),
    .B(ui_in[2]),
    .Y(_0426_));
 sky130_fd_sc_hd__nand3_2 _0925_ (.A(ui_in[3]),
    .B(_0425_),
    .C(_0426_),
    .Y(_0427_));
 sky130_fd_sc_hd__a21o_2 _0926_ (.A1(_0425_),
    .A2(_0426_),
    .B1(ui_in[3]),
    .X(_0428_));
 sky130_fd_sc_hd__and3_2 _0927_ (.A(_0359_),
    .B(_0427_),
    .C(_0428_),
    .X(_0429_));
 sky130_fd_sc_hd__a221o_2 _0928_ (.A1(net175),
    .A2(net39),
    .B1(net29),
    .B2(_0424_),
    .C1(_0429_),
    .X(_0044_));
 sky130_fd_sc_hd__and3_2 _0929_ (.A(\acc[17] ),
    .B(\acc[18] ),
    .C(\acc[19] ),
    .X(_0430_));
 sky130_fd_sc_hd__xor2_2 _0930_ (.A(\acc[19] ),
    .B(_0422_),
    .X(_0431_));
 sky130_fd_sc_hd__and2_2 _0931_ (.A(ui_in[3]),
    .B(ui_in[2]),
    .X(_0432_));
 sky130_fd_sc_hd__nor2_2 _0932_ (.A(ui_in[3]),
    .B(ui_in[2]),
    .Y(_0433_));
 sky130_fd_sc_hd__nor2_2 _0933_ (.A(_0432_),
    .B(_0433_),
    .Y(_0434_));
 sky130_fd_sc_hd__xnor2_2 _0934_ (.A(ui_in[5]),
    .B(_0434_),
    .Y(_0435_));
 sky130_fd_sc_hd__and2_2 _0935_ (.A(_0425_),
    .B(_0427_),
    .X(_0436_));
 sky130_fd_sc_hd__or2_2 _0936_ (.A(_0435_),
    .B(_0436_),
    .X(_0437_));
 sky130_fd_sc_hd__nand2_2 _0937_ (.A(_0435_),
    .B(_0436_),
    .Y(_0438_));
 sky130_fd_sc_hd__a21o_2 _0938_ (.A1(_0437_),
    .A2(_0438_),
    .B1(_0360_),
    .X(_0439_));
 sky130_fd_sc_hd__o221a_2 _0939_ (.A1(\acc[19] ),
    .A2(net41),
    .B1(_0364_),
    .B2(_0431_),
    .C1(_0439_),
    .X(_0045_));
 sky130_fd_sc_hd__and2_2 _0940_ (.A(\acc[20] ),
    .B(_0430_),
    .X(_0440_));
 sky130_fd_sc_hd__and2_2 _0941_ (.A(_0414_),
    .B(_0440_),
    .X(_0441_));
 sky130_fd_sc_hd__a21oi_2 _0942_ (.A1(_0414_),
    .A2(_0430_),
    .B1(\acc[20] ),
    .Y(_0442_));
 sky130_fd_sc_hd__nor2_2 _0943_ (.A(_0441_),
    .B(_0442_),
    .Y(_0443_));
 sky130_fd_sc_hd__o21ba_2 _0944_ (.A1(_0176_),
    .A2(_0433_),
    .B1_N(_0432_),
    .X(_0444_));
 sky130_fd_sc_hd__nor2_2 _0945_ (.A(ui_in[4]),
    .B(_0444_),
    .Y(_0445_));
 sky130_fd_sc_hd__xnor2_2 _0946_ (.A(ui_in[4]),
    .B(_0444_),
    .Y(_0446_));
 sky130_fd_sc_hd__nor2_2 _0947_ (.A(_0177_),
    .B(_0446_),
    .Y(_0447_));
 sky130_fd_sc_hd__xnor2_2 _0948_ (.A(_0177_),
    .B(_0446_),
    .Y(_0448_));
 sky130_fd_sc_hd__nor2_2 _0949_ (.A(_0437_),
    .B(_0448_),
    .Y(_0449_));
 sky130_fd_sc_hd__a21o_2 _0950_ (.A1(_0437_),
    .A2(_0448_),
    .B1(_0360_),
    .X(_0450_));
 sky130_fd_sc_hd__nor2_2 _0951_ (.A(_0449_),
    .B(_0450_),
    .Y(_0451_));
 sky130_fd_sc_hd__a221o_2 _0952_ (.A1(net159),
    .A2(net39),
    .B1(net29),
    .B2(_0443_),
    .C1(_0451_),
    .X(_0046_));
 sky130_fd_sc_hd__xor2_2 _0953_ (.A(\acc[21] ),
    .B(_0441_),
    .X(_0452_));
 sky130_fd_sc_hd__o21ai_2 _0954_ (.A1(ui_in[5]),
    .A2(ui_in[4]),
    .B1(ui_in[7]),
    .Y(_0453_));
 sky130_fd_sc_hd__xor2_2 _0955_ (.A(ui_in[5]),
    .B(ui_in[4]),
    .X(_0454_));
 sky130_fd_sc_hd__xnor2_2 _0956_ (.A(ui_in[7]),
    .B(_0454_),
    .Y(_0455_));
 sky130_fd_sc_hd__o21ba_2 _0957_ (.A1(_0445_),
    .A2(_0447_),
    .B1_N(_0455_),
    .X(_0456_));
 sky130_fd_sc_hd__or3b_2 _0958_ (.A(_0445_),
    .B(_0447_),
    .C_N(_0455_),
    .X(_0457_));
 sky130_fd_sc_hd__and2b_2 _0959_ (.A_N(_0456_),
    .B(_0457_),
    .X(_0458_));
 sky130_fd_sc_hd__or2_2 _0960_ (.A(_0449_),
    .B(_0458_),
    .X(_0459_));
 sky130_fd_sc_hd__a22o_2 _0961_ (.A1(\acc[21] ),
    .A2(net39),
    .B1(net29),
    .B2(_0452_),
    .X(_0460_));
 sky130_fd_sc_hd__a21oi_2 _0962_ (.A1(_0449_),
    .A2(_0458_),
    .B1(_0360_),
    .Y(_0461_));
 sky130_fd_sc_hd__a21o_2 _0963_ (.A1(_0459_),
    .A2(_0461_),
    .B1(_0460_),
    .X(_0047_));
 sky130_fd_sc_hd__a21oi_2 _0964_ (.A1(\acc[21] ),
    .A2(_0441_),
    .B1(\acc[22] ),
    .Y(_0462_));
 sky130_fd_sc_hd__and3_2 _0965_ (.A(\acc[21] ),
    .B(\acc[22] ),
    .C(_0441_),
    .X(_0463_));
 sky130_fd_sc_hd__nor2_2 _0966_ (.A(_0462_),
    .B(_0463_),
    .Y(_0464_));
 sky130_fd_sc_hd__a21o_2 _0967_ (.A1(_0449_),
    .A2(_0457_),
    .B1(_0456_),
    .X(_0465_));
 sky130_fd_sc_hd__a21o_2 _0968_ (.A1(ui_in[5]),
    .A2(ui_in[4]),
    .B1(ui_in[7]),
    .X(_0466_));
 sky130_fd_sc_hd__nand2_2 _0969_ (.A(_0453_),
    .B(_0466_),
    .Y(_0467_));
 sky130_fd_sc_hd__xnor2_2 _0970_ (.A(_0177_),
    .B(_0467_),
    .Y(_0468_));
 sky130_fd_sc_hd__a21oi_2 _0971_ (.A1(_0465_),
    .A2(_0468_),
    .B1(_0360_),
    .Y(_0469_));
 sky130_fd_sc_hd__o21a_2 _0972_ (.A1(_0465_),
    .A2(_0468_),
    .B1(_0469_),
    .X(_0470_));
 sky130_fd_sc_hd__a221o_2 _0973_ (.A1(net174),
    .A2(net39),
    .B1(net29),
    .B2(_0464_),
    .C1(_0470_),
    .X(_0048_));
 sky130_fd_sc_hd__and3_2 _0974_ (.A(\acc[21] ),
    .B(\acc[22] ),
    .C(\acc[23] ),
    .X(_0471_));
 sky130_fd_sc_hd__and3_2 _0975_ (.A(_0414_),
    .B(_0440_),
    .C(_0471_),
    .X(_0472_));
 sky130_fd_sc_hd__o21ba_2 _0976_ (.A1(\acc[23] ),
    .A2(_0463_),
    .B1_N(_0472_),
    .X(_0473_));
 sky130_fd_sc_hd__and2b_2 _0977_ (.A_N(net30),
    .B(_0473_),
    .X(_0474_));
 sky130_fd_sc_hd__mux2_1 _0978_ (.A0(_0453_),
    .A1(_0466_),
    .S(_0177_),
    .X(_0475_));
 sky130_fd_sc_hd__nand3_2 _0979_ (.A(_0465_),
    .B(_0468_),
    .C(_0475_),
    .Y(_0476_));
 sky130_fd_sc_hd__a21o_2 _0980_ (.A1(_0465_),
    .A2(_0468_),
    .B1(_0475_),
    .X(_0477_));
 sky130_fd_sc_hd__a31o_2 _0981_ (.A1(net30),
    .A2(_0476_),
    .A3(_0477_),
    .B1(_0189_),
    .X(_0478_));
 sky130_fd_sc_hd__o22a_2 _0982_ (.A1(net143),
    .A2(net41),
    .B1(_0474_),
    .B2(_0478_),
    .X(_0049_));
 sky130_fd_sc_hd__and4_2 _0983_ (.A(\acc[24] ),
    .B(_0414_),
    .C(_0440_),
    .D(_0471_),
    .X(_0479_));
 sky130_fd_sc_hd__nor2_2 _0984_ (.A(\acc[24] ),
    .B(_0472_),
    .Y(_0480_));
 sky130_fd_sc_hd__or2_2 _0985_ (.A(_0479_),
    .B(_0480_),
    .X(_0481_));
 sky130_fd_sc_hd__nor2_2 _0986_ (.A(net30),
    .B(_0481_),
    .Y(_0482_));
 sky130_fd_sc_hd__and4_2 _0987_ (.A(ui_in[7]),
    .B(net30),
    .C(_0476_),
    .D(_0477_),
    .X(_0483_));
 sky130_fd_sc_hd__or2_2 _0988_ (.A(\acc[24] ),
    .B(net41),
    .X(_0484_));
 sky130_fd_sc_hd__o31a_2 _0989_ (.A1(net39),
    .A2(_0482_),
    .A3(_0483_),
    .B1(_0484_),
    .X(_0050_));
 sky130_fd_sc_hd__xnor2_2 _0990_ (.A(\acc[25] ),
    .B(_0479_),
    .Y(_0485_));
 sky130_fd_sc_hd__nor2_2 _0991_ (.A(net31),
    .B(_0485_),
    .Y(_0486_));
 sky130_fd_sc_hd__or2_2 _0992_ (.A(\acc[25] ),
    .B(net41),
    .X(_0487_));
 sky130_fd_sc_hd__o31a_2 _0993_ (.A1(net39),
    .A2(_0483_),
    .A3(_0486_),
    .B1(_0487_),
    .X(_0051_));
 sky130_fd_sc_hd__nand2_2 _0994_ (.A(net148),
    .B(net39),
    .Y(_0488_));
 sky130_fd_sc_hd__and3_2 _0995_ (.A(\acc[25] ),
    .B(\acc[26] ),
    .C(_0479_),
    .X(_0489_));
 sky130_fd_sc_hd__a21oi_2 _0996_ (.A1(\acc[25] ),
    .A2(_0479_),
    .B1(\acc[26] ),
    .Y(_0490_));
 sky130_fd_sc_hd__nor2_2 _0997_ (.A(_0489_),
    .B(_0490_),
    .Y(_0491_));
 sky130_fd_sc_hd__nor2_2 _0998_ (.A(net30),
    .B(_0491_),
    .Y(_0492_));
 sky130_fd_sc_hd__o31ai_2 _0999_ (.A1(net39),
    .A2(_0483_),
    .A3(_0492_),
    .B1(_0488_),
    .Y(_0052_));
 sky130_fd_sc_hd__xor2_2 _1000_ (.A(\acc[27] ),
    .B(_0489_),
    .X(_0493_));
 sky130_fd_sc_hd__a22o_2 _1001_ (.A1(\acc[27] ),
    .A2(net38),
    .B1(net28),
    .B2(_0493_),
    .X(_0053_));
 sky130_fd_sc_hd__nand3_2 _1002_ (.A(\acc[27] ),
    .B(\acc[28] ),
    .C(_0489_),
    .Y(_0494_));
 sky130_fd_sc_hd__a21o_2 _1003_ (.A1(\acc[27] ),
    .A2(_0489_),
    .B1(\acc[28] ),
    .X(_0495_));
 sky130_fd_sc_hd__and2_2 _1004_ (.A(_0494_),
    .B(_0495_),
    .X(_0496_));
 sky130_fd_sc_hd__o22a_2 _1005_ (.A1(net164),
    .A2(net40),
    .B1(_0364_),
    .B2(_0496_),
    .X(_0054_));
 sky130_fd_sc_hd__xnor2_2 _1006_ (.A(\acc[29] ),
    .B(_0494_),
    .Y(_0497_));
 sky130_fd_sc_hd__o22a_2 _1007_ (.A1(net172),
    .A2(net41),
    .B1(_0364_),
    .B2(_0497_),
    .X(_0055_));
 sky130_fd_sc_hd__or2_2 _1008_ (.A(_0172_),
    .B(net21),
    .X(_0498_));
 sky130_fd_sc_hd__xnor2_2 _1009_ (.A(net185),
    .B(net21),
    .Y(_0056_));
 sky130_fd_sc_hd__a2bb2o_2 _1010_ (.A1_N(_0239_),
    .A2_N(net21),
    .B1(_0498_),
    .B2(\slot[1] ),
    .X(_0057_));
 sky130_fd_sc_hd__mux2_1 _1011_ (.A0(_0240_),
    .A1(\slot[2] ),
    .S(_0498_),
    .X(_0058_));
 sky130_fd_sc_hd__nor4b_2 _1012_ (.A(\slot[1] ),
    .B(_0172_),
    .C(_0268_),
    .D_N(\slot[2] ),
    .Y(_0499_));
 sky130_fd_sc_hd__mux2_1 _1013_ (.A0(\d_l[0] ),
    .A1(net138),
    .S(net16),
    .X(_0059_));
 sky130_fd_sc_hd__mux2_1 _1014_ (.A0(\d_l[1] ),
    .A1(net133),
    .S(net16),
    .X(_0060_));
 sky130_fd_sc_hd__mux2_1 _1015_ (.A0(\d_l[2] ),
    .A1(net132),
    .S(net16),
    .X(_0061_));
 sky130_fd_sc_hd__mux2_1 _1016_ (.A0(\d_l[3] ),
    .A1(net111),
    .S(net17),
    .X(_0062_));
 sky130_fd_sc_hd__mux2_1 _1017_ (.A0(\d_l[4] ),
    .A1(net105),
    .S(net17),
    .X(_0063_));
 sky130_fd_sc_hd__mux2_1 _1018_ (.A0(\d_l[5] ),
    .A1(net97),
    .S(net17),
    .X(_0064_));
 sky130_fd_sc_hd__mux2_1 _1019_ (.A0(\d_l[6] ),
    .A1(net100),
    .S(net19),
    .X(_0065_));
 sky130_fd_sc_hd__mux2_1 _1020_ (.A0(\d_l[7] ),
    .A1(net103),
    .S(net19),
    .X(_0066_));
 sky130_fd_sc_hd__mux2_1 _1021_ (.A0(\d_l[8] ),
    .A1(net121),
    .S(net19),
    .X(_0067_));
 sky130_fd_sc_hd__mux2_1 _1022_ (.A0(\d_l[9] ),
    .A1(net139),
    .S(net19),
    .X(_0068_));
 sky130_fd_sc_hd__mux2_1 _1023_ (.A0(\d_l[10] ),
    .A1(net108),
    .S(net19),
    .X(_0069_));
 sky130_fd_sc_hd__mux2_1 _1024_ (.A0(\d_l[11] ),
    .A1(net110),
    .S(net19),
    .X(_0070_));
 sky130_fd_sc_hd__mux2_1 _1025_ (.A0(\d_l[12] ),
    .A1(net122),
    .S(net17),
    .X(_0071_));
 sky130_fd_sc_hd__mux2_1 _1026_ (.A0(\d_l[13] ),
    .A1(net98),
    .S(net17),
    .X(_0072_));
 sky130_fd_sc_hd__mux2_1 _1027_ (.A0(\d_l[14] ),
    .A1(net96),
    .S(net17),
    .X(_0073_));
 sky130_fd_sc_hd__mux2_1 _1028_ (.A0(\d_l[15] ),
    .A1(net99),
    .S(net17),
    .X(_0074_));
 sky130_fd_sc_hd__mux2_1 _1029_ (.A0(neg_l),
    .A1(net106),
    .S(net18),
    .X(_0075_));
 sky130_fd_sc_hd__mux2_1 _1030_ (.A0(net155),
    .A1(ui_in[0]),
    .S(net19),
    .X(_0076_));
 sky130_fd_sc_hd__mux2_1 _1031_ (.A0(net167),
    .A1(net15),
    .S(net19),
    .X(_0077_));
 sky130_fd_sc_hd__and2_2 _1032_ (.A(dd_busy),
    .B(_0184_),
    .X(_0500_));
 sky130_fd_sc_hd__nand2_2 _1033_ (.A(dd_busy),
    .B(_0184_),
    .Y(_0501_));
 sky130_fd_sc_hd__mux2_1 _1034_ (.A0(_0186_),
    .A1(_0501_),
    .S(net184),
    .X(_0106_));
 sky130_fd_sc_hd__or2_2 _1035_ (.A(_0187_),
    .B(_0106_),
    .X(_0502_));
 sky130_fd_sc_hd__nand2b_2 _1036_ (.A_N(net15),
    .B(net26),
    .Y(_0078_));
 sky130_fd_sc_hd__and2_2 _1037_ (.A(net80),
    .B(\frame[22] ),
    .X(_0503_));
 sky130_fd_sc_hd__and2_2 _1038_ (.A(\frame[21] ),
    .B(net80),
    .X(_0504_));
 sky130_fd_sc_hd__nand2_2 _1039_ (.A(\frame[16] ),
    .B(net80),
    .Y(_0505_));
 sky130_fd_sc_hd__o21ai_2 _1040_ (.A1(\frame[17] ),
    .A2(\frame[16] ),
    .B1(net80),
    .Y(_0506_));
 sky130_fd_sc_hd__o31a_2 _1041_ (.A1(\frame[17] ),
    .A2(\frame[16] ),
    .A3(\frame[18] ),
    .B1(net81),
    .X(_0507_));
 sky130_fd_sc_hd__o41a_2 _1042_ (.A1(\frame[17] ),
    .A2(\frame[16] ),
    .A3(\frame[19] ),
    .A4(\frame[18] ),
    .B1(net81),
    .X(_0508_));
 sky130_fd_sc_hd__a21oi_2 _1043_ (.A1(\frame[20] ),
    .A2(net80),
    .B1(_0508_),
    .Y(_0509_));
 sky130_fd_sc_hd__a211o_2 _1044_ (.A1(\frame[20] ),
    .A2(net80),
    .B1(_0504_),
    .C1(_0508_),
    .X(_0510_));
 sky130_fd_sc_hd__a2111o_2 _1045_ (.A1(\frame[20] ),
    .A2(net80),
    .B1(_0503_),
    .C1(_0504_),
    .D1(_0508_),
    .X(_0511_));
 sky130_fd_sc_hd__or2_2 _1046_ (.A(\frame[24] ),
    .B(_0511_),
    .X(_0512_));
 sky130_fd_sc_hd__nand2_2 _1047_ (.A(net80),
    .B(_0512_),
    .Y(_0513_));
 sky130_fd_sc_hd__o21a_2 _1048_ (.A1(\frame[25] ),
    .A2(_0512_),
    .B1(net80),
    .X(_0514_));
 sky130_fd_sc_hd__xnor2_2 _1049_ (.A(\frame[26] ),
    .B(_0514_),
    .Y(_0515_));
 sky130_fd_sc_hd__o31a_2 _1050_ (.A1(\frame[25] ),
    .A2(\frame[26] ),
    .A3(_0512_),
    .B1(net80),
    .X(_0516_));
 sky130_fd_sc_hd__o41ai_2 _1051_ (.A1(\frame[25] ),
    .A2(\frame[27] ),
    .A3(\frame[26] ),
    .A4(_0512_),
    .B1(net81),
    .Y(_0517_));
 sky130_fd_sc_hd__xnor2_2 _1052_ (.A(\frame[27] ),
    .B(_0516_),
    .Y(_0518_));
 sky130_fd_sc_hd__xnor2_2 _1053_ (.A(_0174_),
    .B(_0513_),
    .Y(_0519_));
 sky130_fd_sc_hd__xnor2_2 _1054_ (.A(_0175_),
    .B(_0511_),
    .Y(_0520_));
 sky130_fd_sc_hd__xor2_2 _1055_ (.A(\frame[22] ),
    .B(_0510_),
    .X(_0521_));
 sky130_fd_sc_hd__xnor2_2 _1056_ (.A(\frame[21] ),
    .B(_0509_),
    .Y(_0522_));
 sky130_fd_sc_hd__xor2_2 _1057_ (.A(\frame[19] ),
    .B(_0507_),
    .X(_0523_));
 sky130_fd_sc_hd__xnor2_2 _1058_ (.A(\frame[18] ),
    .B(_0506_),
    .Y(_0524_));
 sky130_fd_sc_hd__xnor2_2 _1059_ (.A(\frame[17] ),
    .B(_0505_),
    .Y(_0525_));
 sky130_fd_sc_hd__xor2_2 _1060_ (.A(\frame[20] ),
    .B(_0508_),
    .X(_0526_));
 sky130_fd_sc_hd__a41o_2 _1061_ (.A1(\frame[16] ),
    .A2(_0523_),
    .A3(_0524_),
    .A4(_0525_),
    .B1(_0526_),
    .X(_0527_));
 sky130_fd_sc_hd__o211a_2 _1062_ (.A1(_0522_),
    .A2(_0527_),
    .B1(_0520_),
    .C1(_0521_),
    .X(_0528_));
 sky130_fd_sc_hd__o21ai_2 _1063_ (.A1(\frame[28] ),
    .A2(_0517_),
    .B1(_0528_),
    .Y(_0529_));
 sky130_fd_sc_hd__or4_2 _1064_ (.A(_0515_),
    .B(_0518_),
    .C(_0519_),
    .D(_0529_),
    .X(_0530_));
 sky130_fd_sc_hd__nand2_2 _1065_ (.A(\frame[28] ),
    .B(_0517_),
    .Y(_0531_));
 sky130_fd_sc_hd__mux2_1 _1066_ (.A0(_0178_),
    .A1(\frame[28] ),
    .S(\frame[29] ),
    .X(_0532_));
 sky130_fd_sc_hd__and3_2 _1067_ (.A(net43),
    .B(_0531_),
    .C(_0532_),
    .X(_0533_));
 sky130_fd_sc_hd__and2_2 _1068_ (.A(_0530_),
    .B(_0533_),
    .X(_0534_));
 sky130_fd_sc_hd__nand2_2 _1069_ (.A(_0530_),
    .B(_0533_),
    .Y(_0535_));
 sky130_fd_sc_hd__o221a_2 _1070_ (.A1(net170),
    .A2(net42),
    .B1(_0535_),
    .B2(\frame[16] ),
    .C1(_0501_),
    .X(_0079_));
 sky130_fd_sc_hd__o22a_2 _1071_ (.A1(\bin[0] ),
    .A2(net42),
    .B1(_0525_),
    .B2(_0535_),
    .X(_0536_));
 sky130_fd_sc_hd__mux2_1 _1072_ (.A0(net119),
    .A1(_0536_),
    .S(_0186_),
    .X(_0080_));
 sky130_fd_sc_hd__o22a_2 _1073_ (.A1(\bin[1] ),
    .A2(net42),
    .B1(_0524_),
    .B2(_0535_),
    .X(_0537_));
 sky130_fd_sc_hd__mux2_1 _1074_ (.A0(net118),
    .A1(_0537_),
    .S(_0186_),
    .X(_0081_));
 sky130_fd_sc_hd__o22a_2 _1075_ (.A1(\bin[2] ),
    .A2(net42),
    .B1(_0523_),
    .B2(_0535_),
    .X(_0538_));
 sky130_fd_sc_hd__mux2_1 _1076_ (.A0(net117),
    .A1(_0538_),
    .S(_0186_),
    .X(_0082_));
 sky130_fd_sc_hd__a22o_2 _1077_ (.A1(net117),
    .A2(_0184_),
    .B1(_0526_),
    .B2(_0534_),
    .X(_0539_));
 sky130_fd_sc_hd__mux2_1 _1078_ (.A0(net127),
    .A1(_0539_),
    .S(_0186_),
    .X(_0083_));
 sky130_fd_sc_hd__a221o_2 _1079_ (.A1(net127),
    .A2(_0184_),
    .B1(_0522_),
    .B2(_0534_),
    .C1(net35),
    .X(_0540_));
 sky130_fd_sc_hd__o21a_2 _1080_ (.A1(net152),
    .A2(_0186_),
    .B1(_0540_),
    .X(_0084_));
 sky130_fd_sc_hd__nor2_2 _1081_ (.A(_0521_),
    .B(_0535_),
    .Y(_0541_));
 sky130_fd_sc_hd__a21oi_2 _1082_ (.A1(dd_busy),
    .A2(\bin[5] ),
    .B1(net43),
    .Y(_0542_));
 sky130_fd_sc_hd__a2bb2o_2 _1083_ (.A1_N(_0541_),
    .A2_N(_0542_),
    .B1(net173),
    .B2(net35),
    .X(_0085_));
 sky130_fd_sc_hd__nor2_2 _1084_ (.A(_0520_),
    .B(_0535_),
    .Y(_0543_));
 sky130_fd_sc_hd__a21oi_2 _1085_ (.A1(dd_busy),
    .A2(\bin[6] ),
    .B1(net43),
    .Y(_0544_));
 sky130_fd_sc_hd__a2bb2o_2 _1086_ (.A1_N(_0543_),
    .A2_N(_0544_),
    .B1(net153),
    .B2(net35),
    .X(_0086_));
 sky130_fd_sc_hd__o2bb2a_2 _1087_ (.A1_N(_0519_),
    .A2_N(_0534_),
    .B1(\bin[7] ),
    .B2(net43),
    .X(_0545_));
 sky130_fd_sc_hd__mux2_1 _1088_ (.A0(net112),
    .A1(_0545_),
    .S(_0186_),
    .X(_0087_));
 sky130_fd_sc_hd__o2bb2a_2 _1089_ (.A1_N(_0515_),
    .A2_N(_0533_),
    .B1(\bin[8] ),
    .B2(net43),
    .X(_0546_));
 sky130_fd_sc_hd__mux2_1 _1090_ (.A0(net120),
    .A1(_0546_),
    .S(_0186_),
    .X(_0088_));
 sky130_fd_sc_hd__o2bb2a_2 _1091_ (.A1_N(_0518_),
    .A2_N(_0533_),
    .B1(\bin[9] ),
    .B2(net43),
    .X(_0547_));
 sky130_fd_sc_hd__mux2_1 _1092_ (.A0(net104),
    .A1(_0547_),
    .S(_0186_),
    .X(_0089_));
 sky130_fd_sc_hd__a22o_2 _1093_ (.A1(\bcd[0] ),
    .A2(net35),
    .B1(net33),
    .B2(net104),
    .X(_0090_));
 sky130_fd_sc_hd__nor2_2 _1094_ (.A(\bcd[0] ),
    .B(\bcd[1] ),
    .Y(_0548_));
 sky130_fd_sc_hd__or2_2 _1095_ (.A(\bcd[0] ),
    .B(\bcd[1] ),
    .X(_0549_));
 sky130_fd_sc_hd__a21oi_2 _1096_ (.A1(\bcd[2] ),
    .A2(_0549_),
    .B1(\bcd[3] ),
    .Y(_0550_));
 sky130_fd_sc_hd__or2_2 _1097_ (.A(\bcd[0] ),
    .B(_0550_),
    .X(_0551_));
 sky130_fd_sc_hd__nand2_2 _1098_ (.A(\bcd[0] ),
    .B(_0550_),
    .Y(_0552_));
 sky130_fd_sc_hd__nand2_2 _1099_ (.A(_0551_),
    .B(_0552_),
    .Y(_0553_));
 sky130_fd_sc_hd__a22o_2 _1100_ (.A1(net176),
    .A2(net35),
    .B1(net33),
    .B2(_0553_),
    .X(_0091_));
 sky130_fd_sc_hd__a22o_2 _1101_ (.A1(\bcd[3] ),
    .A2(_0548_),
    .B1(_0551_),
    .B2(\bcd[1] ),
    .X(_0554_));
 sky130_fd_sc_hd__a22o_2 _1102_ (.A1(net129),
    .A2(net35),
    .B1(net33),
    .B2(_0554_),
    .X(_0092_));
 sky130_fd_sc_hd__and2_2 _1103_ (.A(\bcd[3] ),
    .B(_0549_),
    .X(_0555_));
 sky130_fd_sc_hd__mux2_1 _1104_ (.A0(_0555_),
    .A1(_0548_),
    .S(\bcd[2] ),
    .X(_0556_));
 sky130_fd_sc_hd__a22o_2 _1105_ (.A1(net131),
    .A2(net36),
    .B1(net33),
    .B2(_0556_),
    .X(_0093_));
 sky130_fd_sc_hd__a21oi_2 _1106_ (.A1(\bcd[2] ),
    .A2(_0555_),
    .B1(_0550_),
    .Y(_0557_));
 sky130_fd_sc_hd__a22o_2 _1107_ (.A1(\bcd[4] ),
    .A2(net36),
    .B1(net33),
    .B2(_0557_),
    .X(_0094_));
 sky130_fd_sc_hd__nor2_2 _1108_ (.A(\bcd[4] ),
    .B(\bcd[5] ),
    .Y(_0558_));
 sky130_fd_sc_hd__or2_2 _1109_ (.A(\bcd[4] ),
    .B(\bcd[5] ),
    .X(_0559_));
 sky130_fd_sc_hd__a21oi_2 _1110_ (.A1(\bcd[6] ),
    .A2(_0559_),
    .B1(\bcd[7] ),
    .Y(_0560_));
 sky130_fd_sc_hd__or2_2 _1111_ (.A(\bcd[4] ),
    .B(_0560_),
    .X(_0561_));
 sky130_fd_sc_hd__nand2_2 _1112_ (.A(\bcd[4] ),
    .B(_0560_),
    .Y(_0562_));
 sky130_fd_sc_hd__nand2_2 _1113_ (.A(_0561_),
    .B(_0562_),
    .Y(_0563_));
 sky130_fd_sc_hd__a22o_2 _1114_ (.A1(net135),
    .A2(net36),
    .B1(net33),
    .B2(_0563_),
    .X(_0095_));
 sky130_fd_sc_hd__a22o_2 _1115_ (.A1(\bcd[7] ),
    .A2(_0558_),
    .B1(_0561_),
    .B2(\bcd[5] ),
    .X(_0564_));
 sky130_fd_sc_hd__a22o_2 _1116_ (.A1(\bcd[6] ),
    .A2(net36),
    .B1(net34),
    .B2(_0564_),
    .X(_0096_));
 sky130_fd_sc_hd__and2_2 _1117_ (.A(\bcd[7] ),
    .B(_0559_),
    .X(_0565_));
 sky130_fd_sc_hd__mux2_1 _1118_ (.A0(_0565_),
    .A1(_0558_),
    .S(\bcd[6] ),
    .X(_0566_));
 sky130_fd_sc_hd__a22o_2 _1119_ (.A1(net124),
    .A2(net36),
    .B1(net34),
    .B2(_0566_),
    .X(_0097_));
 sky130_fd_sc_hd__a21oi_2 _1120_ (.A1(\bcd[6] ),
    .A2(_0565_),
    .B1(_0560_),
    .Y(_0567_));
 sky130_fd_sc_hd__a22o_2 _1121_ (.A1(\bcd[8] ),
    .A2(net36),
    .B1(net34),
    .B2(_0567_),
    .X(_0098_));
 sky130_fd_sc_hd__nor2_2 _1122_ (.A(\bcd[8] ),
    .B(\bcd[9] ),
    .Y(_0568_));
 sky130_fd_sc_hd__or2_2 _1123_ (.A(\bcd[8] ),
    .B(\bcd[9] ),
    .X(_0569_));
 sky130_fd_sc_hd__a21oi_2 _1124_ (.A1(\bcd[10] ),
    .A2(_0569_),
    .B1(\bcd[11] ),
    .Y(_0570_));
 sky130_fd_sc_hd__or2_2 _1125_ (.A(\bcd[8] ),
    .B(_0570_),
    .X(_0571_));
 sky130_fd_sc_hd__nand2_2 _1126_ (.A(\bcd[8] ),
    .B(_0570_),
    .Y(_0572_));
 sky130_fd_sc_hd__nand2_2 _1127_ (.A(_0571_),
    .B(_0572_),
    .Y(_0573_));
 sky130_fd_sc_hd__a22o_2 _1128_ (.A1(net180),
    .A2(net36),
    .B1(net34),
    .B2(_0573_),
    .X(_0099_));
 sky130_fd_sc_hd__a22o_2 _1129_ (.A1(\bcd[11] ),
    .A2(_0568_),
    .B1(_0571_),
    .B2(\bcd[9] ),
    .X(_0574_));
 sky130_fd_sc_hd__a22o_2 _1130_ (.A1(\bcd[10] ),
    .A2(net36),
    .B1(net34),
    .B2(_0574_),
    .X(_0100_));
 sky130_fd_sc_hd__and2_2 _1131_ (.A(\bcd[11] ),
    .B(_0569_),
    .X(_0575_));
 sky130_fd_sc_hd__mux2_1 _1132_ (.A0(_0575_),
    .A1(_0568_),
    .S(\bcd[10] ),
    .X(_0576_));
 sky130_fd_sc_hd__a22o_2 _1133_ (.A1(net123),
    .A2(_0185_),
    .B1(net34),
    .B2(_0576_),
    .X(_0101_));
 sky130_fd_sc_hd__a21oi_2 _1134_ (.A1(\bcd[10] ),
    .A2(_0575_),
    .B1(_0570_),
    .Y(_0577_));
 sky130_fd_sc_hd__a22o_2 _1135_ (.A1(\bcd[12] ),
    .A2(net35),
    .B1(net33),
    .B2(_0577_),
    .X(_0102_));
 sky130_fd_sc_hd__nor2_2 _1136_ (.A(\bcd[12] ),
    .B(\bcd[13] ),
    .Y(_0578_));
 sky130_fd_sc_hd__o21a_2 _1137_ (.A1(\bcd[12] ),
    .A2(\bcd[13] ),
    .B1(\bcd[14] ),
    .X(_0579_));
 sky130_fd_sc_hd__o21bai_2 _1138_ (.A1(\bcd[15] ),
    .A2(_0579_),
    .B1_N(\bcd[12] ),
    .Y(_0580_));
 sky130_fd_sc_hd__or3b_2 _1139_ (.A(\bcd[14] ),
    .B(\bcd[15] ),
    .C_N(\bcd[12] ),
    .X(_0581_));
 sky130_fd_sc_hd__nand2_2 _1140_ (.A(_0580_),
    .B(_0581_),
    .Y(_0582_));
 sky130_fd_sc_hd__a22o_2 _1141_ (.A1(\bcd[13] ),
    .A2(net35),
    .B1(net33),
    .B2(_0582_),
    .X(_0103_));
 sky130_fd_sc_hd__a22o_2 _1142_ (.A1(\bcd[15] ),
    .A2(_0578_),
    .B1(_0580_),
    .B2(\bcd[13] ),
    .X(_0583_));
 sky130_fd_sc_hd__a22o_2 _1143_ (.A1(net134),
    .A2(net35),
    .B1(net33),
    .B2(_0583_),
    .X(_0104_));
 sky130_fd_sc_hd__o21a_2 _1144_ (.A1(\bcd[12] ),
    .A2(\bcd[13] ),
    .B1(\bcd[15] ),
    .X(_0584_));
 sky130_fd_sc_hd__o21ba_2 _1145_ (.A1(\bcd[14] ),
    .A2(_0584_),
    .B1_N(_0579_),
    .X(_0585_));
 sky130_fd_sc_hd__a22o_2 _1146_ (.A1(net128),
    .A2(net35),
    .B1(net33),
    .B2(_0585_),
    .X(_0105_));
 sky130_fd_sc_hd__o21a_2 _1147_ (.A1(\dd_cnt[0] ),
    .A2(net36),
    .B1(\dd_cnt[1] ),
    .X(_0586_));
 sky130_fd_sc_hd__or3b_2 _1148_ (.A(\dd_cnt[0] ),
    .B(\dd_cnt[1] ),
    .C_N(dd_busy),
    .X(_0587_));
 sky130_fd_sc_hd__or3b_2 _1149_ (.A(net42),
    .B(_0586_),
    .C_N(_0587_),
    .X(_0107_));
 sky130_fd_sc_hd__or2_2 _1150_ (.A(\dd_cnt[2] ),
    .B(_0587_),
    .X(_0588_));
 sky130_fd_sc_hd__nand2_2 _1151_ (.A(\dd_cnt[2] ),
    .B(_0587_),
    .Y(_0589_));
 sky130_fd_sc_hd__a21oi_2 _1152_ (.A1(_0588_),
    .A2(_0589_),
    .B1(net42),
    .Y(_0108_));
 sky130_fd_sc_hd__a21oi_2 _1153_ (.A1(net109),
    .A2(_0588_),
    .B1(net42),
    .Y(_0590_));
 sky130_fd_sc_hd__o21ai_2 _1154_ (.A1(net109),
    .A2(_0588_),
    .B1(_0590_),
    .Y(_0109_));
 sky130_fd_sc_hd__mux2_1 _1155_ (.A0(net81),
    .A1(net101),
    .S(_0184_),
    .X(_0110_));
 sky130_fd_sc_hd__mux2_1 _1156_ (.A0(net104),
    .A1(net138),
    .S(net26),
    .X(_0111_));
 sky130_fd_sc_hd__mux2_1 _1157_ (.A0(_0553_),
    .A1(net133),
    .S(net26),
    .X(_0112_));
 sky130_fd_sc_hd__mux2_1 _1158_ (.A0(_0554_),
    .A1(net132),
    .S(net26),
    .X(_0113_));
 sky130_fd_sc_hd__mux2_1 _1159_ (.A0(_0556_),
    .A1(net111),
    .S(net27),
    .X(_0114_));
 sky130_fd_sc_hd__mux2_1 _1160_ (.A0(_0557_),
    .A1(net105),
    .S(net26),
    .X(_0115_));
 sky130_fd_sc_hd__mux2_1 _1161_ (.A0(_0563_),
    .A1(net97),
    .S(net26),
    .X(_0116_));
 sky130_fd_sc_hd__mux2_1 _1162_ (.A0(_0564_),
    .A1(net100),
    .S(net27),
    .X(_0117_));
 sky130_fd_sc_hd__mux2_1 _1163_ (.A0(_0566_),
    .A1(net103),
    .S(net27),
    .X(_0118_));
 sky130_fd_sc_hd__mux2_1 _1164_ (.A0(_0567_),
    .A1(net121),
    .S(net27),
    .X(_0119_));
 sky130_fd_sc_hd__mux2_1 _1165_ (.A0(_0573_),
    .A1(net139),
    .S(net27),
    .X(_0120_));
 sky130_fd_sc_hd__mux2_1 _1166_ (.A0(_0574_),
    .A1(net108),
    .S(net27),
    .X(_0121_));
 sky130_fd_sc_hd__mux2_1 _1167_ (.A0(_0576_),
    .A1(net110),
    .S(net27),
    .X(_0122_));
 sky130_fd_sc_hd__mux2_1 _1168_ (.A0(_0577_),
    .A1(net122),
    .S(net26),
    .X(_0123_));
 sky130_fd_sc_hd__mux2_1 _1169_ (.A0(_0582_),
    .A1(net98),
    .S(net26),
    .X(_0124_));
 sky130_fd_sc_hd__mux2_1 _1170_ (.A0(_0583_),
    .A1(net96),
    .S(net26),
    .X(_0125_));
 sky130_fd_sc_hd__mux2_1 _1171_ (.A0(_0585_),
    .A1(net99),
    .S(net26),
    .X(_0126_));
 sky130_fd_sc_hd__mux2_1 _1172_ (.A0(net101),
    .A1(neg),
    .S(net27),
    .X(_0127_));
 sky130_fd_sc_hd__mux2_1 _1173_ (.A0(net1),
    .A1(net95),
    .S(net41),
    .X(_0128_));
 sky130_fd_sc_hd__nor2_2 _1174_ (.A(net156),
    .B(net41),
    .Y(_0591_));
 sky130_fd_sc_hd__nor2_2 _1175_ (.A(_0191_),
    .B(_0591_),
    .Y(_0129_));
 sky130_fd_sc_hd__nor2_2 _1176_ (.A(net182),
    .B(_0191_),
    .Y(_0592_));
 sky130_fd_sc_hd__nor2_2 _1177_ (.A(_0192_),
    .B(_0592_),
    .Y(_0130_));
 sky130_fd_sc_hd__xor2_2 _1178_ (.A(net145),
    .B(_0192_),
    .X(_0131_));
 sky130_fd_sc_hd__a31o_2 _1179_ (.A1(\cyc[1] ),
    .A2(\cyc[2] ),
    .A3(_0191_),
    .B1(\cyc[3] ),
    .X(_0593_));
 sky130_fd_sc_hd__and2b_2 _1180_ (.A_N(_0193_),
    .B(_0593_),
    .X(_0132_));
 sky130_fd_sc_hd__or2_2 _1181_ (.A(\cyc[4] ),
    .B(_0193_),
    .X(_0594_));
 sky130_fd_sc_hd__and2_2 _1182_ (.A(_0194_),
    .B(_0594_),
    .X(_0133_));
 sky130_fd_sc_hd__xnor2_2 _1183_ (.A(net144),
    .B(_0194_),
    .Y(_0134_));
 sky130_fd_sc_hd__a31o_2 _1184_ (.A1(\cyc[4] ),
    .A2(\cyc[5] ),
    .A3(_0193_),
    .B1(\cyc[6] ),
    .X(_0595_));
 sky130_fd_sc_hd__and2b_2 _1185_ (.A_N(_0195_),
    .B(_0595_),
    .X(_0135_));
 sky130_fd_sc_hd__xor2_2 _1186_ (.A(net84),
    .B(_0195_),
    .X(_0136_));
 sky130_fd_sc_hd__a21oi_2 _1187_ (.A1(net84),
    .A2(_0195_),
    .B1(\cyc[8] ),
    .Y(_0596_));
 sky130_fd_sc_hd__and3_2 _1188_ (.A(\cyc[7] ),
    .B(\cyc[8] ),
    .C(_0195_),
    .X(_0597_));
 sky130_fd_sc_hd__nor2_2 _1189_ (.A(_0596_),
    .B(_0597_),
    .Y(_0137_));
 sky130_fd_sc_hd__nor2_2 _1190_ (.A(\cyc[9] ),
    .B(_0597_),
    .Y(_0598_));
 sky130_fd_sc_hd__and4_2 _1191_ (.A(\cyc[7] ),
    .B(\cyc[8] ),
    .C(\cyc[9] ),
    .D(_0195_),
    .X(_0599_));
 sky130_fd_sc_hd__nor2_2 _1192_ (.A(_0598_),
    .B(_0599_),
    .Y(_0138_));
 sky130_fd_sc_hd__xor2_2 _1193_ (.A(net186),
    .B(_0599_),
    .X(_0139_));
 sky130_fd_sc_hd__a21oi_2 _1194_ (.A1(\cyc[10] ),
    .A2(_0599_),
    .B1(\cyc[11] ),
    .Y(_0600_));
 sky130_fd_sc_hd__and3_2 _1195_ (.A(\cyc[10] ),
    .B(\cyc[11] ),
    .C(_0599_),
    .X(_0601_));
 sky130_fd_sc_hd__nor2_2 _1196_ (.A(_0600_),
    .B(_0601_),
    .Y(_0140_));
 sky130_fd_sc_hd__nor2_2 _1197_ (.A(net83),
    .B(_0601_),
    .Y(_0602_));
 sky130_fd_sc_hd__and2_2 _1198_ (.A(net83),
    .B(_0601_),
    .X(_0603_));
 sky130_fd_sc_hd__nor2_2 _1199_ (.A(_0602_),
    .B(_0603_),
    .Y(_0141_));
 sky130_fd_sc_hd__xor2_2 _1200_ (.A(net161),
    .B(_0199_),
    .X(_0142_));
 sky130_fd_sc_hd__a21oi_2 _1201_ (.A1(\cyc[13] ),
    .A2(_0199_),
    .B1(net183),
    .Y(_0604_));
 sky130_fd_sc_hd__and3_2 _1202_ (.A(\cyc[13] ),
    .B(\cyc[14] ),
    .C(_0603_),
    .X(_0605_));
 sky130_fd_sc_hd__nor2_2 _1203_ (.A(_0604_),
    .B(_0605_),
    .Y(_0143_));
 sky130_fd_sc_hd__nor2_2 _1204_ (.A(net181),
    .B(_0605_),
    .Y(_0606_));
 sky130_fd_sc_hd__and2_2 _1205_ (.A(\cyc[15] ),
    .B(_0605_),
    .X(_0607_));
 sky130_fd_sc_hd__nor2_2 _1206_ (.A(_0606_),
    .B(_0607_),
    .Y(_0144_));
 sky130_fd_sc_hd__mux2_1 _1207_ (.A0(net141),
    .A1(_0390_),
    .S(net22),
    .X(_0145_));
 sky130_fd_sc_hd__mux2_1 _1208_ (.A0(net142),
    .A1(_0393_),
    .S(net22),
    .X(_0146_));
 sky130_fd_sc_hd__mux2_1 _1209_ (.A0(net149),
    .A1(_0397_),
    .S(net22),
    .X(_0147_));
 sky130_fd_sc_hd__nand2_2 _1210_ (.A(net22),
    .B(_0399_),
    .Y(_0608_));
 sky130_fd_sc_hd__o21a_2 _1211_ (.A1(net151),
    .A2(net22),
    .B1(_0608_),
    .X(_0148_));
 sky130_fd_sc_hd__mux2_1 _1212_ (.A0(net140),
    .A1(_0403_),
    .S(net22),
    .X(_0149_));
 sky130_fd_sc_hd__mux2_1 _1213_ (.A0(net136),
    .A1(_0408_),
    .S(net22),
    .X(_0150_));
 sky130_fd_sc_hd__mux2_1 _1214_ (.A0(net137),
    .A1(_0411_),
    .S(net22),
    .X(_0151_));
 sky130_fd_sc_hd__mux2_1 _1215_ (.A0(net130),
    .A1(_0412_),
    .S(net22),
    .X(_0152_));
 sky130_fd_sc_hd__mux2_1 _1216_ (.A0(\frame[16] ),
    .A1(_0416_),
    .S(net23),
    .X(_0153_));
 sky130_fd_sc_hd__mux2_1 _1217_ (.A0(\frame[17] ),
    .A1(_0420_),
    .S(net23),
    .X(_0154_));
 sky130_fd_sc_hd__mux2_1 _1218_ (.A0(\frame[18] ),
    .A1(_0424_),
    .S(net24),
    .X(_0155_));
 sky130_fd_sc_hd__mux2_1 _1219_ (.A0(\frame[19] ),
    .A1(_0431_),
    .S(net24),
    .X(_0156_));
 sky130_fd_sc_hd__mux2_1 _1220_ (.A0(\frame[20] ),
    .A1(_0443_),
    .S(net24),
    .X(_0157_));
 sky130_fd_sc_hd__mux2_1 _1221_ (.A0(\frame[21] ),
    .A1(_0452_),
    .S(net24),
    .X(_0158_));
 sky130_fd_sc_hd__mux2_1 _1222_ (.A0(\frame[22] ),
    .A1(_0464_),
    .S(net24),
    .X(_0159_));
 sky130_fd_sc_hd__mux2_1 _1223_ (.A0(net158),
    .A1(_0473_),
    .S(net24),
    .X(_0160_));
 sky130_fd_sc_hd__nand2_2 _1224_ (.A(net24),
    .B(_0481_),
    .Y(_0609_));
 sky130_fd_sc_hd__o21a_2 _1225_ (.A1(\frame[25] ),
    .A2(net24),
    .B1(_0609_),
    .X(_0161_));
 sky130_fd_sc_hd__nand2_2 _1226_ (.A(net23),
    .B(_0485_),
    .Y(_0610_));
 sky130_fd_sc_hd__o21a_2 _1227_ (.A1(\frame[26] ),
    .A2(net23),
    .B1(_0610_),
    .X(_0162_));
 sky130_fd_sc_hd__mux2_1 _1228_ (.A0(\frame[27] ),
    .A1(_0491_),
    .S(net23),
    .X(_0163_));
 sky130_fd_sc_hd__mux2_1 _1229_ (.A0(\frame[28] ),
    .A1(_0493_),
    .S(net22),
    .X(_0164_));
 sky130_fd_sc_hd__mux2_1 _1230_ (.A0(net162),
    .A1(_0496_),
    .S(_0607_),
    .X(_0165_));
 sky130_fd_sc_hd__mux2_1 _1231_ (.A0(net81),
    .A1(_0497_),
    .S(_0607_),
    .X(_0166_));
 sky130_fd_sc_hd__dfrtp_2 _1232_ (.CLK(clknet_5_1__leaf_clk),
    .D(_0027_),
    .RESET_B(net45),
    .Q(\acc[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1233_ (.CLK(clknet_5_1__leaf_clk),
    .D(_0028_),
    .RESET_B(net45),
    .Q(\acc[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1234_ (.CLK(clknet_5_1__leaf_clk),
    .D(_0029_),
    .RESET_B(net45),
    .Q(\acc[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1235_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0030_),
    .RESET_B(net47),
    .Q(\acc[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1236_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0031_),
    .RESET_B(net47),
    .Q(\acc[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1237_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0032_),
    .RESET_B(net47),
    .Q(\acc[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1238_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0033_),
    .RESET_B(net47),
    .Q(\acc[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1239_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0034_),
    .RESET_B(net47),
    .Q(\acc[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1240_ (.CLK(clknet_5_8__leaf_clk),
    .D(_0035_),
    .RESET_B(net49),
    .Q(\acc[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1241_ (.CLK(clknet_5_8__leaf_clk),
    .D(_0036_),
    .RESET_B(net49),
    .Q(\acc[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1242_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0037_),
    .RESET_B(net47),
    .Q(\acc[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1243_ (.CLK(clknet_5_0__leaf_clk),
    .D(_0038_),
    .RESET_B(net47),
    .Q(\acc[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1244_ (.CLK(clknet_5_1__leaf_clk),
    .D(_0039_),
    .RESET_B(net45),
    .Q(\acc[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1245_ (.CLK(clknet_5_3__leaf_clk),
    .D(_0040_),
    .RESET_B(net45),
    .Q(\acc[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1246_ (.CLK(clknet_5_1__leaf_clk),
    .D(_0041_),
    .RESET_B(net45),
    .Q(\acc[15] ));
 sky130_fd_sc_hd__dfrtp_2 _1247_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0042_),
    .RESET_B(net55),
    .Q(\acc[16] ));
 sky130_fd_sc_hd__dfrtp_2 _1248_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0043_),
    .RESET_B(net55),
    .Q(\acc[17] ));
 sky130_fd_sc_hd__dfrtp_2 _1249_ (.CLK(clknet_5_5__leaf_clk),
    .D(_0044_),
    .RESET_B(net55),
    .Q(\acc[18] ));
 sky130_fd_sc_hd__dfrtp_2 _1250_ (.CLK(clknet_5_6__leaf_clk),
    .D(_0045_),
    .RESET_B(net55),
    .Q(\acc[19] ));
 sky130_fd_sc_hd__dfrtp_2 _1251_ (.CLK(clknet_5_7__leaf_clk),
    .D(_0046_),
    .RESET_B(net56),
    .Q(\acc[20] ));
 sky130_fd_sc_hd__dfrtp_2 _1252_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0047_),
    .RESET_B(net64),
    .Q(\acc[21] ));
 sky130_fd_sc_hd__dfrtp_2 _1253_ (.CLK(clknet_5_5__leaf_clk),
    .D(_0048_),
    .RESET_B(net56),
    .Q(\acc[22] ));
 sky130_fd_sc_hd__dfrtp_2 _1254_ (.CLK(clknet_5_5__leaf_clk),
    .D(_0049_),
    .RESET_B(net56),
    .Q(\acc[23] ));
 sky130_fd_sc_hd__dfrtp_2 _1255_ (.CLK(clknet_5_5__leaf_clk),
    .D(_0050_),
    .RESET_B(net55),
    .Q(\acc[24] ));
 sky130_fd_sc_hd__dfrtp_2 _1256_ (.CLK(clknet_5_5__leaf_clk),
    .D(_0051_),
    .RESET_B(net55),
    .Q(\acc[25] ));
 sky130_fd_sc_hd__dfrtp_2 _1257_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0052_),
    .RESET_B(net55),
    .Q(\acc[26] ));
 sky130_fd_sc_hd__dfrtp_2 _1258_ (.CLK(clknet_5_3__leaf_clk),
    .D(_0053_),
    .RESET_B(net51),
    .Q(\acc[27] ));
 sky130_fd_sc_hd__dfrtp_2 _1259_ (.CLK(clknet_5_9__leaf_clk),
    .D(_0054_),
    .RESET_B(net52),
    .Q(\acc[28] ));
 sky130_fd_sc_hd__dfrtp_2 _1260_ (.CLK(clknet_5_9__leaf_clk),
    .D(_0055_),
    .RESET_B(net49),
    .Q(\acc[29] ));
 sky130_fd_sc_hd__dfstp_2 _1261_ (.CLK(clknet_5_31__leaf_clk),
    .D(_0056_),
    .SET_B(net75),
    .Q(\slot[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1262_ (.CLK(clknet_5_31__leaf_clk),
    .D(_0057_),
    .RESET_B(net77),
    .Q(\slot[1] ));
 sky130_fd_sc_hd__dfstp_2 _1263_ (.CLK(clknet_5_31__leaf_clk),
    .D(_0058_),
    .SET_B(net77),
    .Q(\slot[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1264_ (.CLK(clknet_5_27__leaf_clk),
    .D(_0059_),
    .RESET_B(net67),
    .Q(\d_l[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1265_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0060_),
    .RESET_B(net67),
    .Q(\d_l[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1266_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0061_),
    .RESET_B(net76),
    .Q(\d_l[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1267_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0062_),
    .RESET_B(net76),
    .Q(\d_l[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1268_ (.CLK(clknet_5_22__leaf_clk),
    .D(_0063_),
    .RESET_B(net71),
    .Q(\d_l[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1269_ (.CLK(clknet_5_19__leaf_clk),
    .D(_0064_),
    .RESET_B(net71),
    .Q(\d_l[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1270_ (.CLK(clknet_5_22__leaf_clk),
    .D(_0065_),
    .RESET_B(net72),
    .Q(\d_l[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1271_ (.CLK(clknet_5_22__leaf_clk),
    .D(_0066_),
    .RESET_B(net70),
    .Q(\d_l[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1272_ (.CLK(clknet_5_22__leaf_clk),
    .D(_0067_),
    .RESET_B(net72),
    .Q(\d_l[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1273_ (.CLK(clknet_5_23__leaf_clk),
    .D(_0068_),
    .RESET_B(net74),
    .Q(\d_l[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1274_ (.CLK(clknet_5_23__leaf_clk),
    .D(_0069_),
    .RESET_B(net74),
    .Q(\d_l[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1275_ (.CLK(clknet_5_23__leaf_clk),
    .D(_0070_),
    .RESET_B(net74),
    .Q(\d_l[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1276_ (.CLK(clknet_5_17__leaf_clk),
    .D(_0071_),
    .RESET_B(net74),
    .Q(\d_l[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1277_ (.CLK(clknet_5_29__leaf_clk),
    .D(_0072_),
    .RESET_B(net62),
    .Q(\d_l[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1278_ (.CLK(clknet_5_25__leaf_clk),
    .D(_0073_),
    .RESET_B(net62),
    .Q(\d_l[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1279_ (.CLK(clknet_5_29__leaf_clk),
    .D(_0074_),
    .RESET_B(net74),
    .Q(\d_l[15] ));
 sky130_fd_sc_hd__dfrtp_2 _1280_ (.CLK(clknet_5_30__leaf_clk),
    .D(net107),
    .RESET_B(net76),
    .Q(neg_l));
 sky130_fd_sc_hd__dfrtp_2 _1281_ (.CLK(clknet_5_23__leaf_clk),
    .D(_0076_),
    .RESET_B(net74),
    .Q(tenths_l));
 sky130_fd_sc_hd__dfrtp_2 _1282_ (.CLK(clknet_5_31__leaf_clk),
    .D(_0077_),
    .RESET_B(net77),
    .Q(valid_l));
 sky130_fd_sc_hd__dfrtp_2 _1283_ (.CLK(clknet_5_27__leaf_clk),
    .D(_0078_),
    .RESET_B(net67),
    .Q(net15));
 sky130_fd_sc_hd__dfrtp_2 _1284_ (.CLK(clknet_5_6__leaf_clk),
    .D(_0079_),
    .RESET_B(net65),
    .Q(\bin[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1285_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0080_),
    .RESET_B(net64),
    .Q(\bin[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1286_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0081_),
    .RESET_B(net64),
    .Q(\bin[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1287_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0082_),
    .RESET_B(net64),
    .Q(\bin[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1288_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0083_),
    .RESET_B(net65),
    .Q(\bin[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1289_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0084_),
    .RESET_B(net65),
    .Q(\bin[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1290_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0085_),
    .RESET_B(net66),
    .Q(\bin[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1291_ (.CLK(clknet_5_26__leaf_clk),
    .D(_0086_),
    .RESET_B(net66),
    .Q(\bin[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1292_ (.CLK(clknet_5_13__leaf_clk),
    .D(_0087_),
    .RESET_B(net66),
    .Q(\bin[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1293_ (.CLK(clknet_5_13__leaf_clk),
    .D(_0088_),
    .RESET_B(net66),
    .Q(\bin[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1294_ (.CLK(clknet_5_26__leaf_clk),
    .D(_0089_),
    .RESET_B(net66),
    .Q(\bin[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1295_ (.CLK(clknet_5_25__leaf_clk),
    .D(_0090_),
    .RESET_B(net68),
    .Q(\bcd[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1296_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0091_),
    .RESET_B(net68),
    .Q(\bcd[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1297_ (.CLK(clknet_5_29__leaf_clk),
    .D(_0092_),
    .RESET_B(net61),
    .Q(\bcd[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1298_ (.CLK(clknet_5_29__leaf_clk),
    .D(_0093_),
    .RESET_B(net76),
    .Q(\bcd[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1299_ (.CLK(clknet_5_17__leaf_clk),
    .D(_0094_),
    .RESET_B(net71),
    .Q(\bcd[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1300_ (.CLK(clknet_5_17__leaf_clk),
    .D(_0095_),
    .RESET_B(net71),
    .Q(\bcd[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1301_ (.CLK(clknet_5_19__leaf_clk),
    .D(_0096_),
    .RESET_B(net71),
    .Q(\bcd[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1302_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0097_),
    .RESET_B(net71),
    .Q(\bcd[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1303_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0098_),
    .RESET_B(net73),
    .Q(\bcd[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1304_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0099_),
    .RESET_B(net73),
    .Q(\bcd[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1305_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0100_),
    .RESET_B(net73),
    .Q(\bcd[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1306_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0101_),
    .RESET_B(net73),
    .Q(\bcd[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1307_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0102_),
    .RESET_B(net62),
    .Q(\bcd[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1308_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0103_),
    .RESET_B(net62),
    .Q(\bcd[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1309_ (.CLK(clknet_5_19__leaf_clk),
    .D(_0104_),
    .RESET_B(net62),
    .Q(\bcd[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1310_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0105_),
    .RESET_B(net62),
    .Q(\bcd[15] ));
 sky130_fd_sc_hd__dfrtp_2 _1311_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0106_),
    .RESET_B(net64),
    .Q(\dd_cnt[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1312_ (.CLK(clknet_5_25__leaf_clk),
    .D(_0107_),
    .RESET_B(net78),
    .Q(\dd_cnt[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1313_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0108_),
    .RESET_B(net78),
    .Q(\dd_cnt[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1314_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0109_),
    .RESET_B(net64),
    .Q(\dd_cnt[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1315_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0110_),
    .RESET_B(net68),
    .Q(neg_r));
 sky130_fd_sc_hd__dfrtp_2 _1316_ (.CLK(clknet_5_27__leaf_clk),
    .D(_0111_),
    .RESET_B(net67),
    .Q(\digits[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1317_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0112_),
    .RESET_B(net68),
    .Q(\digits[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1318_ (.CLK(clknet_5_28__leaf_clk),
    .D(_0113_),
    .RESET_B(net68),
    .Q(\digits[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1319_ (.CLK(clknet_5_29__leaf_clk),
    .D(_0114_),
    .RESET_B(net76),
    .Q(\digits[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1320_ (.CLK(clknet_5_19__leaf_clk),
    .D(_0115_),
    .RESET_B(net74),
    .Q(\digits[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1321_ (.CLK(clknet_5_17__leaf_clk),
    .D(_0116_),
    .RESET_B(net71),
    .Q(\digits[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1322_ (.CLK(clknet_5_20__leaf_clk),
    .D(_0117_),
    .RESET_B(net71),
    .Q(\digits[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1323_ (.CLK(clknet_5_21__leaf_clk),
    .D(_0118_),
    .RESET_B(net74),
    .Q(\digits[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1324_ (.CLK(clknet_5_22__leaf_clk),
    .D(_0119_),
    .RESET_B(net72),
    .Q(\digits[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1325_ (.CLK(clknet_5_23__leaf_clk),
    .D(_0120_),
    .RESET_B(net72),
    .Q(\digits[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1326_ (.CLK(clknet_5_21__leaf_clk),
    .D(_0121_),
    .RESET_B(net73),
    .Q(\digits[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1327_ (.CLK(clknet_5_21__leaf_clk),
    .D(_0122_),
    .RESET_B(net72),
    .Q(\digits[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1328_ (.CLK(clknet_5_17__leaf_clk),
    .D(_0123_),
    .RESET_B(net71),
    .Q(\digits[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1329_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0124_),
    .RESET_B(net62),
    .Q(\digits[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1330_ (.CLK(clknet_5_19__leaf_clk),
    .D(_0125_),
    .RESET_B(net62),
    .Q(_0167_));
 sky130_fd_sc_hd__dfrtp_2 _1331_ (.CLK(clknet_5_16__leaf_clk),
    .D(_0126_),
    .RESET_B(net62),
    .Q(_0168_));
 sky130_fd_sc_hd__dfrtp_2 _1332_ (.CLK(clknet_5_25__leaf_clk),
    .D(net102),
    .RESET_B(net67),
    .Q(neg));
 sky130_fd_sc_hd__dfrtp_2 _1333_ (.CLK(clknet_5_12__leaf_clk),
    .D(_0128_),
    .RESET_B(net58),
    .Q(net1));
 sky130_fd_sc_hd__dfrtp_2 _1334_ (.CLK(clknet_5_9__leaf_clk),
    .D(_0129_),
    .RESET_B(net49),
    .Q(\cyc[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1335_ (.CLK(clknet_5_8__leaf_clk),
    .D(_0130_),
    .RESET_B(net49),
    .Q(\cyc[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1336_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0131_),
    .RESET_B(net49),
    .Q(\cyc[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1337_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0132_),
    .RESET_B(net50),
    .Q(\cyc[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1338_ (.CLK(clknet_5_11__leaf_clk),
    .D(_0133_),
    .RESET_B(net50),
    .Q(\cyc[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1339_ (.CLK(clknet_5_11__leaf_clk),
    .D(_0134_),
    .RESET_B(net50),
    .Q(\cyc[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1340_ (.CLK(clknet_5_9__leaf_clk),
    .D(_0135_),
    .RESET_B(net52),
    .Q(\cyc[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1341_ (.CLK(clknet_5_12__leaf_clk),
    .D(_0136_),
    .RESET_B(net59),
    .Q(\cyc[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1342_ (.CLK(clknet_5_12__leaf_clk),
    .D(_0137_),
    .RESET_B(net59),
    .Q(\cyc[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1343_ (.CLK(clknet_5_15__leaf_clk),
    .D(_0138_),
    .RESET_B(net59),
    .Q(\cyc[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1344_ (.CLK(clknet_5_15__leaf_clk),
    .D(_0139_),
    .RESET_B(net59),
    .Q(\cyc[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1345_ (.CLK(clknet_5_14__leaf_clk),
    .D(_0140_),
    .RESET_B(net59),
    .Q(\cyc[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1346_ (.CLK(clknet_5_14__leaf_clk),
    .D(_0141_),
    .RESET_B(net52),
    .Q(net2));
 sky130_fd_sc_hd__dfrtp_2 _1347_ (.CLK(clknet_5_14__leaf_clk),
    .D(_0142_),
    .RESET_B(net52),
    .Q(\cyc[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1348_ (.CLK(clknet_5_14__leaf_clk),
    .D(_0143_),
    .RESET_B(net52),
    .Q(\cyc[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1349_ (.CLK(clknet_5_13__leaf_clk),
    .D(_0144_),
    .RESET_B(net52),
    .Q(\cyc[15] ));
 sky130_fd_sc_hd__dfrtp_2 _1350_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0145_),
    .RESET_B(net47),
    .Q(\frame[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1351_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0146_),
    .RESET_B(net48),
    .Q(\frame[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1352_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0147_),
    .RESET_B(net47),
    .Q(\frame[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1353_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0148_),
    .RESET_B(net45),
    .Q(\frame[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1354_ (.CLK(clknet_5_2__leaf_clk),
    .D(_0149_),
    .RESET_B(net45),
    .Q(\frame[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1355_ (.CLK(clknet_5_3__leaf_clk),
    .D(_0150_),
    .RESET_B(net45),
    .Q(\frame[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1356_ (.CLK(clknet_5_3__leaf_clk),
    .D(_0151_),
    .RESET_B(net44),
    .Q(\frame[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1357_ (.CLK(clknet_5_6__leaf_clk),
    .D(_0152_),
    .RESET_B(net79),
    .Q(\frame[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1358_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0153_),
    .RESET_B(net55),
    .Q(\frame[16] ));
 sky130_fd_sc_hd__dfrtp_2 _1359_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0154_),
    .RESET_B(net55),
    .Q(\frame[17] ));
 sky130_fd_sc_hd__dfrtp_2 _1360_ (.CLK(clknet_5_7__leaf_clk),
    .D(_0155_),
    .RESET_B(net57),
    .Q(\frame[18] ));
 sky130_fd_sc_hd__dfrtp_2 _1361_ (.CLK(clknet_5_6__leaf_clk),
    .D(_0156_),
    .RESET_B(net54),
    .Q(\frame[19] ));
 sky130_fd_sc_hd__dfrtp_2 _1362_ (.CLK(clknet_5_7__leaf_clk),
    .D(_0157_),
    .RESET_B(net56),
    .Q(\frame[20] ));
 sky130_fd_sc_hd__dfrtp_2 _1363_ (.CLK(clknet_5_18__leaf_clk),
    .D(_0158_),
    .RESET_B(net64),
    .Q(\frame[21] ));
 sky130_fd_sc_hd__dfrtp_2 _1364_ (.CLK(clknet_5_7__leaf_clk),
    .D(_0159_),
    .RESET_B(net57),
    .Q(\frame[22] ));
 sky130_fd_sc_hd__dfrtp_2 _1365_ (.CLK(clknet_5_7__leaf_clk),
    .D(_0160_),
    .RESET_B(net57),
    .Q(\frame[24] ));
 sky130_fd_sc_hd__dfrtp_2 _1366_ (.CLK(clknet_5_6__leaf_clk),
    .D(_0161_),
    .RESET_B(net57),
    .Q(\frame[25] ));
 sky130_fd_sc_hd__dfrtp_2 _1367_ (.CLK(clknet_5_4__leaf_clk),
    .D(_0162_),
    .RESET_B(net57),
    .Q(\frame[26] ));
 sky130_fd_sc_hd__dfrtp_2 _1368_ (.CLK(clknet_5_14__leaf_clk),
    .D(_0163_),
    .RESET_B(net59),
    .Q(\frame[27] ));
 sky130_fd_sc_hd__dfrtp_2 _1369_ (.CLK(clknet_5_3__leaf_clk),
    .D(_0164_),
    .RESET_B(net51),
    .Q(\frame[28] ));
 sky130_fd_sc_hd__dfrtp_2 _1370_ (.CLK(clknet_5_13__leaf_clk),
    .D(_0165_),
    .RESET_B(net52),
    .Q(\frame[29] ));
 sky130_fd_sc_hd__dfrtp_2 _1371_ (.CLK(clknet_5_9__leaf_clk),
    .D(_0166_),
    .RESET_B(net52),
    .Q(\frame[30] ));
 sky130_fd_sc_hd__dfrtp_2 _1372_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0002_),
    .RESET_B(net50),
    .Q(\tick[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1373_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0013_),
    .RESET_B(net50),
    .Q(\tick[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1374_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0016_),
    .RESET_B(net50),
    .Q(\tick[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1375_ (.CLK(clknet_5_10__leaf_clk),
    .D(_0017_),
    .RESET_B(net50),
    .Q(\tick[3] ));
 sky130_fd_sc_hd__dfrtp_2 _1376_ (.CLK(clknet_5_11__leaf_clk),
    .D(net116),
    .RESET_B(net50),
    .Q(\tick[4] ));
 sky130_fd_sc_hd__dfrtp_2 _1377_ (.CLK(clknet_5_11__leaf_clk),
    .D(_0019_),
    .RESET_B(net53),
    .Q(\tick[5] ));
 sky130_fd_sc_hd__dfrtp_2 _1378_ (.CLK(clknet_5_11__leaf_clk),
    .D(_0020_),
    .RESET_B(net53),
    .Q(\tick[6] ));
 sky130_fd_sc_hd__dfrtp_2 _1379_ (.CLK(clknet_5_12__leaf_clk),
    .D(net126),
    .RESET_B(net59),
    .Q(\tick[7] ));
 sky130_fd_sc_hd__dfrtp_2 _1380_ (.CLK(clknet_5_15__leaf_clk),
    .D(_0022_),
    .RESET_B(net59),
    .Q(\tick[8] ));
 sky130_fd_sc_hd__dfrtp_2 _1381_ (.CLK(clknet_5_12__leaf_clk),
    .D(_0023_),
    .RESET_B(net59),
    .Q(\tick[9] ));
 sky130_fd_sc_hd__dfrtp_2 _1382_ (.CLK(clknet_5_15__leaf_clk),
    .D(net114),
    .RESET_B(net60),
    .Q(\tick[10] ));
 sky130_fd_sc_hd__dfrtp_2 _1383_ (.CLK(clknet_5_12__leaf_clk),
    .D(_0004_),
    .RESET_B(net66),
    .Q(\tick[11] ));
 sky130_fd_sc_hd__dfrtp_2 _1384_ (.CLK(clknet_5_26__leaf_clk),
    .D(_0005_),
    .RESET_B(net66),
    .Q(\tick[12] ));
 sky130_fd_sc_hd__dfrtp_2 _1385_ (.CLK(clknet_5_26__leaf_clk),
    .D(_0006_),
    .RESET_B(net69),
    .Q(\tick[13] ));
 sky130_fd_sc_hd__dfrtp_2 _1386_ (.CLK(clknet_5_26__leaf_clk),
    .D(_0007_),
    .RESET_B(net69),
    .Q(\tick[14] ));
 sky130_fd_sc_hd__dfrtp_2 _1387_ (.CLK(clknet_5_27__leaf_clk),
    .D(_0008_),
    .RESET_B(net69),
    .Q(\tick[15] ));
 sky130_fd_sc_hd__dfrtp_2 _1388_ (.CLK(clknet_5_27__leaf_clk),
    .D(_0009_),
    .RESET_B(net69),
    .Q(\tick[16] ));
 sky130_fd_sc_hd__dfrtp_2 _1389_ (.CLK(clknet_5_30__leaf_clk),
    .D(_0010_),
    .RESET_B(net69),
    .Q(\tick[17] ));
 sky130_fd_sc_hd__dfrtp_2 _1390_ (.CLK(clknet_5_30__leaf_clk),
    .D(_0011_),
    .RESET_B(net76),
    .Q(\tick[18] ));
 sky130_fd_sc_hd__dfrtp_2 _1391_ (.CLK(clknet_5_30__leaf_clk),
    .D(_0012_),
    .RESET_B(net76),
    .Q(\tick[19] ));
 sky130_fd_sc_hd__dfrtp_2 _1392_ (.CLK(clknet_5_30__leaf_clk),
    .D(_0014_),
    .RESET_B(net76),
    .Q(\tick[20] ));
 sky130_fd_sc_hd__dfrtp_2 _1393_ (.CLK(clknet_5_31__leaf_clk),
    .D(_0015_),
    .RESET_B(net76),
    .Q(\tick[21] ));
 sky130_fd_sc_hd__dfstp_2 _1394_ (.CLK(clknet_5_13__leaf_clk),
    .D(ser_next),
    .SET_B(net60),
    .Q(ser));
 sky130_fd_sc_hd__dfrtp_2 _1395_ (.CLK(clknet_5_25__leaf_clk),
    .D(_0000_),
    .RESET_B(net64),
    .Q(dd_busy));
 sky130_fd_sc_hd__dfrtp_2 _1396_ (.CLK(clknet_5_24__leaf_clk),
    .D(_0001_),
    .RESET_B(net64),
    .Q(t10_new));
 sky130_fd_sc_hd__dfrtp_2 _1397_ (.CLK(clknet_5_26__leaf_clk),
    .D(comp),
    .RESET_B(net69),
    .Q(\comp_s[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1398_ (.CLK(clknet_5_15__leaf_clk),
    .D(net92),
    .RESET_B(net60),
    .Q(\comp_s[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1399_ (.CLK(clknet_5_8__leaf_clk),
    .D(_0024_),
    .RESET_B(net49),
    .Q(\pre[0] ));
 sky130_fd_sc_hd__dfrtp_2 _1400_ (.CLK(clknet_5_8__leaf_clk),
    .D(net169),
    .RESET_B(net49),
    .Q(\pre[1] ));
 sky130_fd_sc_hd__dfrtp_2 _1401_ (.CLK(clknet_5_8__leaf_clk),
    .D(_0026_),
    .RESET_B(net49),
    .Q(\pre[2] ));
 sky130_fd_sc_hd__dfrtp_2 _1402_ (.CLK(clknet_5_21__leaf_clk),
    .D(net91),
    .RESET_B(rst_n),
    .Q(\rst_s[0] ));
 sky130_fd_sc_hd__conb_1 _1402__91 (.HI(net91));
 sky130_fd_sc_hd__dfrtp_2 _1403_ (.CLK(clknet_5_21__leaf_clk),
    .D(net94),
    .RESET_B(rst_n),
    .Q(rst_i));
 sky130_fd_sc_hd__buf_2 _1409_ (.A(net15),
    .X(net11));
 sky130_fd_sc_hd__buf_2 _1410_ (.A(ser),
    .X(net14));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_0_clk (.A(clk),
    .X(clknet_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_0_0_clk (.A(clknet_0_clk),
    .X(clknet_4_0_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_10_0_clk (.A(clknet_0_clk),
    .X(clknet_4_10_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_11_0_clk (.A(clknet_0_clk),
    .X(clknet_4_11_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_12_0_clk (.A(clknet_0_clk),
    .X(clknet_4_12_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_13_0_clk (.A(clknet_0_clk),
    .X(clknet_4_13_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_14_0_clk (.A(clknet_0_clk),
    .X(clknet_4_14_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_15_0_clk (.A(clknet_0_clk),
    .X(clknet_4_15_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_1_0_clk (.A(clknet_0_clk),
    .X(clknet_4_1_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_2_0_clk (.A(clknet_0_clk),
    .X(clknet_4_2_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_3_0_clk (.A(clknet_0_clk),
    .X(clknet_4_3_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_4_0_clk (.A(clknet_0_clk),
    .X(clknet_4_4_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_5_0_clk (.A(clknet_0_clk),
    .X(clknet_4_5_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_6_0_clk (.A(clknet_0_clk),
    .X(clknet_4_6_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_7_0_clk (.A(clknet_0_clk),
    .X(clknet_4_7_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_8_0_clk (.A(clknet_0_clk),
    .X(clknet_4_8_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_4_9_0_clk (.A(clknet_0_clk),
    .X(clknet_4_9_0_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_0__f_clk (.A(clknet_4_0_0_clk),
    .X(clknet_5_0__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_10__f_clk (.A(clknet_4_5_0_clk),
    .X(clknet_5_10__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_11__f_clk (.A(clknet_4_5_0_clk),
    .X(clknet_5_11__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_12__f_clk (.A(clknet_4_6_0_clk),
    .X(clknet_5_12__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_13__f_clk (.A(clknet_4_6_0_clk),
    .X(clknet_5_13__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_14__f_clk (.A(clknet_4_7_0_clk),
    .X(clknet_5_14__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_15__f_clk (.A(clknet_4_7_0_clk),
    .X(clknet_5_15__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_16__f_clk (.A(clknet_4_8_0_clk),
    .X(clknet_5_16__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_17__f_clk (.A(clknet_4_8_0_clk),
    .X(clknet_5_17__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_18__f_clk (.A(clknet_4_9_0_clk),
    .X(clknet_5_18__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_19__f_clk (.A(clknet_4_9_0_clk),
    .X(clknet_5_19__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_1__f_clk (.A(clknet_4_0_0_clk),
    .X(clknet_5_1__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_20__f_clk (.A(clknet_4_10_0_clk),
    .X(clknet_5_20__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_21__f_clk (.A(clknet_4_10_0_clk),
    .X(clknet_5_21__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_22__f_clk (.A(clknet_4_11_0_clk),
    .X(clknet_5_22__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_23__f_clk (.A(clknet_4_11_0_clk),
    .X(clknet_5_23__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_24__f_clk (.A(clknet_4_12_0_clk),
    .X(clknet_5_24__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_25__f_clk (.A(clknet_4_12_0_clk),
    .X(clknet_5_25__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_26__f_clk (.A(clknet_4_13_0_clk),
    .X(clknet_5_26__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_27__f_clk (.A(clknet_4_13_0_clk),
    .X(clknet_5_27__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_28__f_clk (.A(clknet_4_14_0_clk),
    .X(clknet_5_28__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_29__f_clk (.A(clknet_4_14_0_clk),
    .X(clknet_5_29__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_2__f_clk (.A(clknet_4_1_0_clk),
    .X(clknet_5_2__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_30__f_clk (.A(clknet_4_15_0_clk),
    .X(clknet_5_30__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_31__f_clk (.A(clknet_4_15_0_clk),
    .X(clknet_5_31__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_3__f_clk (.A(clknet_4_1_0_clk),
    .X(clknet_5_3__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_4__f_clk (.A(clknet_4_2_0_clk),
    .X(clknet_5_4__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_5__f_clk (.A(clknet_4_2_0_clk),
    .X(clknet_5_5__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_6__f_clk (.A(clknet_4_3_0_clk),
    .X(clknet_5_6__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_7__f_clk (.A(clknet_4_3_0_clk),
    .X(clknet_5_7__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_8__f_clk (.A(clknet_4_4_0_clk),
    .X(clknet_5_8__leaf_clk));
 sky130_fd_sc_hd__clkbuf_16 clkbuf_5_9__f_clk (.A(clknet_4_4_0_clk),
    .X(clknet_5_9__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload0 (.A(clknet_5_1__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload1 (.A(clknet_5_3__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload10 (.A(clknet_5_27__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload11 (.A(clknet_5_29__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload12 (.A(clknet_5_30__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload2 (.A(clknet_5_5__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload3 (.A(clknet_5_9__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload4 (.A(clknet_5_11__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload5 (.A(clknet_5_13__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload6 (.A(clknet_5_17__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload7 (.A(clknet_5_19__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload8 (.A(clknet_5_21__leaf_clk));
 sky130_fd_sc_hd__clkbuf_4 clkload9 (.A(clknet_5_25__leaf_clk));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout16 (.A(net18),
    .X(net16));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout18 (.A(_0499_),
    .X(net18));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout20 (.A(_0268_),
    .X(net20));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout21 (.A(_0268_),
    .X(net21));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout22 (.A(net24),
    .X(net22));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout23 (.A(net24),
    .X(net23));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout24 (.A(_0001_),
    .X(net24));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout26 (.A(net27),
    .X(net26));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout27 (.A(_0502_),
    .X(net27));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout28 (.A(_0363_),
    .X(net28));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout29 (.A(_0363_),
    .X(net29));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout30 (.A(net32),
    .X(net30));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout33 (.A(_0500_),
    .X(net33));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout34 (.A(_0500_),
    .X(net34));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout35 (.A(net36),
    .X(net35));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout36 (.A(_0185_),
    .X(net36));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout37 (.A(_0189_),
    .X(net37));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout38 (.A(_0189_),
    .X(net38));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout39 (.A(_0189_),
    .X(net39));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout40 (.A(net41),
    .X(net40));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout41 (.A(_0188_),
    .X(net41));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout42 (.A(_0183_),
    .X(net42));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout43 (.A(_0183_),
    .X(net43));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout44 (.A(net46),
    .X(net44));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout46 (.A(net79),
    .X(net46));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout48 (.A(net53),
    .X(net48));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout50 (.A(net53),
    .X(net50));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout51 (.A(net53),
    .X(net51));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout53 (.A(net79),
    .X(net53));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout54 (.A(net57),
    .X(net54));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout56 (.A(net60),
    .X(net56));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout58 (.A(net60),
    .X(net58));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout60 (.A(net79),
    .X(net60));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout61 (.A(net63),
    .X(net61));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout63 (.A(net78),
    .X(net63));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout65 (.A(net69),
    .X(net65));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout67 (.A(net69),
    .X(net67));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout69 (.A(net78),
    .X(net69));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout70 (.A(net74),
    .X(net70));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout72 (.A(net74),
    .X(net72));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout74 (.A(net77),
    .X(net74));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout75 (.A(net77),
    .X(net75));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout77 (.A(net78),
    .X(net77));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout78 (.A(net79),
    .X(net78));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout79 (.A(net93),
    .X(net79));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout80 (.A(net81),
    .X(net80));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout81 (.A(\frame[30] ),
    .X(net81));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout82 (.A(net83),
    .X(net82));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout83 (.A(net2),
    .X(net83));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout84 (.A(\cyc[7] ),
    .X(net84));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout85 (.A(net86),
    .X(net85));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout86 (.A(net87),
    .X(net86));
 sky130_fd_sc_hd__clkdlybuf4s25_1 fanout87 (.A(net1),
    .X(net87));
 sky130_fd_sc_hd__dlygate4sd3_1 hold100 (.A(\digits[6] ),
    .X(net100));
 sky130_fd_sc_hd__dlygate4sd3_1 hold101 (.A(neg_r),
    .X(net101));
 sky130_fd_sc_hd__dlygate4sd3_1 hold102 (.A(_0127_),
    .X(net102));
 sky130_fd_sc_hd__dlygate4sd3_1 hold103 (.A(\digits[7] ),
    .X(net103));
 sky130_fd_sc_hd__dlygate4sd3_1 hold104 (.A(\bin[10] ),
    .X(net104));
 sky130_fd_sc_hd__dlygate4sd3_1 hold105 (.A(\digits[4] ),
    .X(net105));
 sky130_fd_sc_hd__dlygate4sd3_1 hold106 (.A(neg),
    .X(net106));
 sky130_fd_sc_hd__dlygate4sd3_1 hold107 (.A(_0075_),
    .X(net107));
 sky130_fd_sc_hd__dlygate4sd3_1 hold108 (.A(\digits[10] ),
    .X(net108));
 sky130_fd_sc_hd__dlygate4sd3_1 hold109 (.A(\dd_cnt[3] ),
    .X(net109));
 sky130_fd_sc_hd__dlygate4sd3_1 hold110 (.A(\digits[11] ),
    .X(net110));
 sky130_fd_sc_hd__dlygate4sd3_1 hold111 (.A(\digits[3] ),
    .X(net111));
 sky130_fd_sc_hd__dlygate4sd3_1 hold112 (.A(\bin[8] ),
    .X(net112));
 sky130_fd_sc_hd__dlygate4sd3_1 hold113 (.A(\tick[10] ),
    .X(net113));
 sky130_fd_sc_hd__dlygate4sd3_1 hold114 (.A(_0003_),
    .X(net114));
 sky130_fd_sc_hd__dlygate4sd3_1 hold115 (.A(\tick[4] ),
    .X(net115));
 sky130_fd_sc_hd__dlygate4sd3_1 hold116 (.A(_0018_),
    .X(net116));
 sky130_fd_sc_hd__dlygate4sd3_1 hold117 (.A(\bin[3] ),
    .X(net117));
 sky130_fd_sc_hd__dlygate4sd3_1 hold118 (.A(\bin[2] ),
    .X(net118));
 sky130_fd_sc_hd__dlygate4sd3_1 hold119 (.A(\bin[1] ),
    .X(net119));
 sky130_fd_sc_hd__dlygate4sd3_1 hold120 (.A(\bin[9] ),
    .X(net120));
 sky130_fd_sc_hd__dlygate4sd3_1 hold121 (.A(\digits[8] ),
    .X(net121));
 sky130_fd_sc_hd__dlygate4sd3_1 hold122 (.A(\digits[12] ),
    .X(net122));
 sky130_fd_sc_hd__dlygate4sd3_1 hold123 (.A(\bcd[11] ),
    .X(net123));
 sky130_fd_sc_hd__dlygate4sd3_1 hold124 (.A(\bcd[7] ),
    .X(net124));
 sky130_fd_sc_hd__dlygate4sd3_1 hold125 (.A(\tick[7] ),
    .X(net125));
 sky130_fd_sc_hd__dlygate4sd3_1 hold126 (.A(_0021_),
    .X(net126));
 sky130_fd_sc_hd__dlygate4sd3_1 hold127 (.A(\bin[4] ),
    .X(net127));
 sky130_fd_sc_hd__dlygate4sd3_1 hold128 (.A(\bcd[15] ),
    .X(net128));
 sky130_fd_sc_hd__dlygate4sd3_1 hold129 (.A(\bcd[2] ),
    .X(net129));
 sky130_fd_sc_hd__dlygate4sd3_1 hold130 (.A(\frame[14] ),
    .X(net130));
 sky130_fd_sc_hd__dlygate4sd3_1 hold131 (.A(\bcd[3] ),
    .X(net131));
 sky130_fd_sc_hd__dlygate4sd3_1 hold132 (.A(\digits[2] ),
    .X(net132));
 sky130_fd_sc_hd__dlygate4sd3_1 hold133 (.A(\digits[1] ),
    .X(net133));
 sky130_fd_sc_hd__dlygate4sd3_1 hold134 (.A(\bcd[14] ),
    .X(net134));
 sky130_fd_sc_hd__dlygate4sd3_1 hold135 (.A(\bcd[5] ),
    .X(net135));
 sky130_fd_sc_hd__dlygate4sd3_1 hold136 (.A(\frame[12] ),
    .X(net136));
 sky130_fd_sc_hd__dlygate4sd3_1 hold137 (.A(\frame[13] ),
    .X(net137));
 sky130_fd_sc_hd__dlygate4sd3_1 hold138 (.A(\digits[0] ),
    .X(net138));
 sky130_fd_sc_hd__dlygate4sd3_1 hold139 (.A(\digits[9] ),
    .X(net139));
 sky130_fd_sc_hd__dlygate4sd3_1 hold140 (.A(\frame[11] ),
    .X(net140));
 sky130_fd_sc_hd__dlygate4sd3_1 hold141 (.A(\frame[6] ),
    .X(net141));
 sky130_fd_sc_hd__dlygate4sd3_1 hold142 (.A(\frame[8] ),
    .X(net142));
 sky130_fd_sc_hd__dlygate4sd3_1 hold143 (.A(\acc[23] ),
    .X(net143));
 sky130_fd_sc_hd__dlygate4sd3_1 hold144 (.A(\cyc[5] ),
    .X(net144));
 sky130_fd_sc_hd__dlygate4sd3_1 hold145 (.A(\cyc[2] ),
    .X(net145));
 sky130_fd_sc_hd__dlygate4sd3_1 hold146 (.A(\pre[0] ),
    .X(net146));
 sky130_fd_sc_hd__dlygate4sd3_1 hold147 (.A(\acc[5] ),
    .X(net147));
 sky130_fd_sc_hd__dlygate4sd3_1 hold148 (.A(\acc[26] ),
    .X(net148));
 sky130_fd_sc_hd__dlygate4sd3_1 hold149 (.A(\frame[9] ),
    .X(net149));
 sky130_fd_sc_hd__dlygate4sd3_1 hold150 (.A(\acc[7] ),
    .X(net150));
 sky130_fd_sc_hd__dlygate4sd3_1 hold151 (.A(\frame[10] ),
    .X(net151));
 sky130_fd_sc_hd__dlygate4sd3_1 hold152 (.A(\bin[5] ),
    .X(net152));
 sky130_fd_sc_hd__dlygate4sd3_1 hold153 (.A(\bin[7] ),
    .X(net153));
 sky130_fd_sc_hd__dlygate4sd3_1 hold154 (.A(\tick[15] ),
    .X(net154));
 sky130_fd_sc_hd__dlygate4sd3_1 hold155 (.A(tenths_l),
    .X(net155));
 sky130_fd_sc_hd__dlygate4sd3_1 hold156 (.A(\cyc[0] ),
    .X(net156));
 sky130_fd_sc_hd__dlygate4sd3_1 hold157 (.A(\tick[9] ),
    .X(net157));
 sky130_fd_sc_hd__dlygate4sd3_1 hold158 (.A(\frame[24] ),
    .X(net158));
 sky130_fd_sc_hd__dlygate4sd3_1 hold159 (.A(\acc[20] ),
    .X(net159));
 sky130_fd_sc_hd__dlygate4sd3_1 hold160 (.A(\acc[10] ),
    .X(net160));
 sky130_fd_sc_hd__dlygate4sd3_1 hold161 (.A(\cyc[13] ),
    .X(net161));
 sky130_fd_sc_hd__dlygate4sd3_1 hold162 (.A(\frame[29] ),
    .X(net162));
 sky130_fd_sc_hd__dlygate4sd3_1 hold163 (.A(\pre[2] ),
    .X(net163));
 sky130_fd_sc_hd__dlygate4sd3_1 hold164 (.A(\acc[28] ),
    .X(net164));
 sky130_fd_sc_hd__dlygate4sd3_1 hold165 (.A(\tick[6] ),
    .X(net165));
 sky130_fd_sc_hd__dlygate4sd3_1 hold166 (.A(\acc[13] ),
    .X(net166));
 sky130_fd_sc_hd__dlygate4sd3_1 hold167 (.A(valid_l),
    .X(net167));
 sky130_fd_sc_hd__dlygate4sd3_1 hold168 (.A(\pre[1] ),
    .X(net168));
 sky130_fd_sc_hd__dlygate4sd3_1 hold169 (.A(_0025_),
    .X(net169));
 sky130_fd_sc_hd__dlygate4sd3_1 hold170 (.A(\bin[0] ),
    .X(net170));
 sky130_fd_sc_hd__dlygate4sd3_1 hold171 (.A(\tick[17] ),
    .X(net171));
 sky130_fd_sc_hd__dlygate4sd3_1 hold172 (.A(\acc[29] ),
    .X(net172));
 sky130_fd_sc_hd__dlygate4sd3_1 hold173 (.A(\bin[6] ),
    .X(net173));
 sky130_fd_sc_hd__dlygate4sd3_1 hold174 (.A(\acc[22] ),
    .X(net174));
 sky130_fd_sc_hd__dlygate4sd3_1 hold175 (.A(\acc[18] ),
    .X(net175));
 sky130_fd_sc_hd__dlygate4sd3_1 hold176 (.A(\bcd[1] ),
    .X(net176));
 sky130_fd_sc_hd__dlygate4sd3_1 hold177 (.A(\acc[1] ),
    .X(net177));
 sky130_fd_sc_hd__dlygate4sd3_1 hold178 (.A(\tick[19] ),
    .X(net178));
 sky130_fd_sc_hd__dlygate4sd3_1 hold179 (.A(\acc[17] ),
    .X(net179));
 sky130_fd_sc_hd__dlygate4sd3_1 hold180 (.A(\bcd[9] ),
    .X(net180));
 sky130_fd_sc_hd__dlygate4sd3_1 hold181 (.A(\cyc[15] ),
    .X(net181));
 sky130_fd_sc_hd__dlygate4sd3_1 hold182 (.A(\cyc[1] ),
    .X(net182));
 sky130_fd_sc_hd__dlygate4sd3_1 hold183 (.A(\cyc[14] ),
    .X(net183));
 sky130_fd_sc_hd__dlygate4sd3_1 hold184 (.A(\dd_cnt[0] ),
    .X(net184));
 sky130_fd_sc_hd__dlygate4sd3_1 hold185 (.A(\slot[0] ),
    .X(net185));
 sky130_fd_sc_hd__dlygate4sd3_1 hold186 (.A(\cyc[10] ),
    .X(net186));
 sky130_fd_sc_hd__dlygate4sd3_1 hold92 (.A(\comp_s[0] ),
    .X(net92));
 sky130_fd_sc_hd__dlygate4sd3_1 hold93 (.A(rst_i),
    .X(net93));
 sky130_fd_sc_hd__dlygate4sd3_1 hold94 (.A(\rst_s[0] ),
    .X(net94));
 sky130_fd_sc_hd__dlygate4sd3_1 hold95 (.A(\comp_s[1] ),
    .X(net95));
 sky130_fd_sc_hd__dlygate4sd3_1 hold96 (.A(_0167_),
    .X(net96));
 sky130_fd_sc_hd__dlygate4sd3_1 hold97 (.A(\digits[5] ),
    .X(net97));
 sky130_fd_sc_hd__dlygate4sd3_1 hold98 (.A(\digits[13] ),
    .X(net98));
 sky130_fd_sc_hd__dlygate4sd3_1 hold99 (.A(_0168_),
    .X(net99));
 sky130_fd_sc_hd__buf_2 load_slew17 (.A(net16),
    .X(net17));
 sky130_fd_sc_hd__buf_4 load_slew19 (.A(net18),
    .X(net19));
 sky130_fd_sc_hd__clkbuf_4 load_slew45 (.A(net44),
    .X(net45));
 sky130_fd_sc_hd__clkbuf_4 load_slew49 (.A(net48),
    .X(net49));
 sky130_fd_sc_hd__clkbuf_4 load_slew52 (.A(net51),
    .X(net52));
 sky130_fd_sc_hd__buf_4 load_slew55 (.A(net54),
    .X(net55));
 sky130_fd_sc_hd__clkbuf_2 load_slew57 (.A(net56),
    .X(net57));
 sky130_fd_sc_hd__buf_4 load_slew59 (.A(net58),
    .X(net59));
 sky130_fd_sc_hd__clkbuf_4 load_slew62 (.A(net61),
    .X(net62));
 sky130_fd_sc_hd__buf_2 load_slew66 (.A(net65),
    .X(net66));
 sky130_fd_sc_hd__clkbuf_2 load_slew68 (.A(net67),
    .X(net68));
 sky130_fd_sc_hd__clkbuf_4 load_slew71 (.A(net70),
    .X(net71));
 sky130_fd_sc_hd__clkbuf_2 load_slew73 (.A(net72),
    .X(net73));
 sky130_fd_sc_hd__buf_4 load_slew76 (.A(net75),
    .X(net76));
 sky130_fd_sc_hd__clkbuf_2 max_cap25 (.A(_0251_),
    .X(net25));
 sky130_fd_sc_hd__clkdlybuf4s25_1 max_cap31 (.A(net32),
    .X(net31));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output1 (.A(net1),
    .X(bs));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output10 (.A(net10),
    .X(seg[7]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output11 (.A(net11),
    .X(uio[0]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output12 (.A(net12),
    .X(uio[1]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output13 (.A(net13),
    .X(uio[2]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output14 (.A(net14),
    .X(uio[4]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output15 (.A(net15),
    .X(valid));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output2 (.A(net2),
    .X(chop));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output3 (.A(net3),
    .X(seg[0]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output4 (.A(net4),
    .X(seg[1]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output5 (.A(net5),
    .X(seg[2]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output6 (.A(net6),
    .X(seg[3]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output7 (.A(net7),
    .X(seg[4]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output8 (.A(net8),
    .X(seg[5]));
 sky130_fd_sc_hd__clkdlybuf4s25_1 output9 (.A(net9),
    .X(seg[6]));
 sky130_fd_sc_hd__conb_1 tsense_digital (.LO(net));
 sky130_fd_sc_hd__conb_1 tsense_digital_88 (.LO(net88));
 sky130_fd_sc_hd__conb_1 tsense_digital_89 (.LO(net89));
 sky130_fd_sc_hd__conb_1 tsense_digital_90 (.LO(net90));
 sky130_fd_sc_hd__clkdlybuf4s25_1 wire32 (.A(_0358_),
    .X(net32));
 sky130_fd_sc_hd__clkbuf_4 wire47 (.A(net46),
    .X(net47));
 sky130_fd_sc_hd__clkbuf_4 wire64 (.A(net63),
    .X(net64));
 assign uio[3] = net;
 assign uio[5] = net88;
 assign uio[6] = net89;
 assign uio[7] = net90;
endmodule
