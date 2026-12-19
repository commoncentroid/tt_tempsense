v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Temperature sensor, analog part (tsense_analog)} -940 -480 0 0 0.6 0.6 {}
T {All analog circuits run from vdda = vdd through 400 ohm and 51 pF. The digital macro (tsense_digital) drives chop and bs and counts comp.} -940 -420 0 0 0.3 0.3 {}
T {supply filter} -945 -250 0 0 0.3 0.3 {layer=8}
T {gate decoupling 51 pF} -700 -345 0 0 0.3 0.3 {layer=8}
T {chop inverter} -330 -150 0 0 0.3 0.3 {layer=8}
N -940 -300 -830 -300 {}
N -770 -300 1240 -300 {}
N -800 -280 -800 300 {}
N -940 300 1240 300 {}
N -680 0 -680 -300 {}
N -640 30 -640 300 {}
N -640 0 -640 30 {}
N -640 -30 -600 -30 {}
N -600 -30 -600 300 {}
N -560 0 -560 -300 {}
N -520 30 -520 300 {}
N -520 0 -520 30 {}
N -520 -30 -480 -30 {}
N -480 -30 -480 300 {}
N -440 0 -440 -300 {}
N -400 30 -400 300 {}
N -400 0 -400 30 {}
N -400 -30 -360 -30 {}
N -360 -30 -360 300 {}
N -200 -130 -200 -300 {}
N -200 130 -200 300 {}
N -200 -100 -200 -130 {}
N -200 100 -200 130 {}
N -200 -70 -200 0 {}
N -200 0 -200 70 {}
N -240 -100 -240 0 {}
N -240 0 -240 100 {}
N 200 -140 200 -300 {}
N 260 140 260 300 {}
N 700 -140 700 -300 {}
N 780 140 780 300 {}
N 1240 -140 1240 -300 {}
N 1240 140 1240 300 {}
N 340 -100 560 -100 {}
N 340 -60 560 -60 {}
N 340 0 560 0 {}
N 340 60 560 60 {}
N -200 0 -140 0 {}
N -140 0 -140 380 {}
N -140 380 140 380 {}
N 140 380 620 380 {}
N 620 380 620 140 {}
N 140 380 140 140 {}
N -940 420 -300 420 {}
N -300 420 180 420 {}
N 180 420 660 420 {}
N 660 420 660 140 {}
N 180 420 180 140 {}
N -300 420 -300 0 {}
N -300 0 -240 0 {}
N -940 460 700 460 {}
N 700 460 700 140 {}
N 840 0 960 0 {}
C {devices/iopin.sym} -940 -300 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} -940 300 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} -940 420 0 0 {name=p_chop lab=chop}
C {devices/ipin.sym} -940 460 0 0 {name=p_bs lab=bs}
C {devices/opin.sym} 960 0 0 0 {name=p_comp lab=comp}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} -800 -300 3 0 {name=Rflt L=1.05 model=res_xhigh_po_5p73 spiceprefix=X mult=1}
C {devices/lab_wire.sym} -100 -300 0 0 {name=l2 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/nfet_01v8.sym} -660 0 0 0 {name=Cdec0 L=8 W=75 nf=1 mult=8 model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} -540 0 0 0 {name=Cdec1 L=8 W=60 nf=1 mult=2 model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} -420 0 0 0 {name=Cdec2 L=8 W=45 nf=1 mult=2 model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/pfet_01v8.sym} -220 -100 0 0 {name=Mcbp L=0.15 W=2 nf=1 mult=1 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} -220 100 0 0 {name=Mcbn L=0.15 W=1 nf=1 mult=1 model=nfet_01v8 spiceprefix=X}
C {tsense_fe.sym} 200 0 0 0 {name=xfe}
C {tsense_sdm.sym} 700 0 0 0 {name=xsdm}
C {tsense_dummies.sym} 1240 0 0 0 {name=xdum}
C {devices/lab_wire.sym} 450 -100 0 0 {name=l12 sig_type=std_logic lab=vbt}
C {devices/lab_wire.sym} 450 -60 0 0 {name=l13 sig_type=std_logic lab=vg}
C {devices/lab_wire.sym} 450 0 0 0 {name=l14 sig_type=std_logic lab=iptat_o}
C {devices/lab_wire.sym} 450 60 0 0 {name=l15 sig_type=std_logic lab=ictat_o}
C {devices/lab_wire.sym} 0 380 0 0 {name=l16 sig_type=std_logic lab=chopb}
