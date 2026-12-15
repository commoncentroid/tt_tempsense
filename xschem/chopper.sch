v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Chopper / current-steering switch} -300 -330 0 0 0.5 0.5 {}
T {straight = 1:  in1 - out1,  in2 - out2
cross = 1:      in1 - out2,  in2 - out1} -300 340 0 0 0.3 0.3 {}
N -300 -150 -200 -150 {}
N -200 -150 -30 -150 {}
N -200 -150 -200 -60 {}
N -200 -60 -30 -60 {}
N -300 150 -140 150 {}
N -140 150 -30 150 {}
N -140 150 -140 60 {}
N -140 60 -30 60 {}
N 30 -150 200 -150 {}
N 200 -150 300 -150 {}
N 30 60 200 60 {}
N 200 60 200 -150 {}
N 30 150 140 150 {}
N 140 150 300 150 {}
N 30 -60 140 -60 {}
N 140 -60 140 150 {}
N -300 0 0 0 {}
N 0 -20 0 0 {}
N 0 0 0 20 {}
N -300 -230 0 -230 {}
N 0 -230 0 -190 {}
N 0 -230 260 -230 {}
N 260 -230 260 230 {}
N 260 230 0 230 {}
N 0 230 0 190 {}
N -300 300 -240 300 {}
C {devices/iopin.sym} -300 -150 0 0 {name=p_in1 lab=in1}
C {devices/iopin.sym} -300 150 0 0 {name=p_in2 lab=in2}
C {devices/iopin.sym} 300 -150 0 0 {name=p_out1 lab=out1}
C {devices/iopin.sym} 300 150 0 0 {name=p_out2 lab=out2}
C {devices/ipin.sym} -300 -230 0 0 {name=p_straight lab=straight}
C {devices/ipin.sym} -300 0 0 0 {name=p_cross lab=cross}
C {devices/iopin.sym} -300 300 0 1 {name=p_vss lab=vss}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 0 -170 1 0 {name=M1 L=0.5 W=1 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 0 170 3 0 {name=M2 L=0.5 W=1 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 0 -40 3 0 {name=M3 L=0.5 W=1 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 0 40 1 0 {name=M4 L=0.5 W=1 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 0 -150 0 1 {name=l10 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 0 150 0 1 {name=l11 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 0 -60 0 1 {name=l12 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 0 60 0 1 {name=l13 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} -240 300 0 1 {name=l15 sig_type=std_logic lab=vss}
