v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Chopped OTA core (tail current source is on the front-end sheet)} -640 -460 0 0 0.5 0.5 {}
T {chopb = 1: phase a (inp on Mp1, Mn1 is the diode, out = d2)
chop = 1:  phase b (inputs and load roles exchanged)} -640 580 0 0 0.3 0.3 {}
T {input chopper} -480 -300 0 0 0.25 0.25 {layer=8}
T {output chopper} 60 60 0 0 0.25 0.25 {layer=8}
T {well dummies} -60 -130 0 0 0.2 0.2 {layer=8}
N -100 -330 0 -330 {}
N 0 -330 0 -240 {}
N -200 -240 200 -240 {}
N -200 -240 -200 -220 {}
N -200 -190 -200 -220 {}
N 200 -240 200 -220 {}
N 200 -190 200 -220 {}
N 0 -240 0 -220 {}
N 0 -190 0 -220 {}
N -40 -190 -40 -240 {}
N 0 -160 40 -160 {}
N 40 -160 40 -240 {}
N -200 -160 -200 -60 {}
N -200 -60 -200 300 {}
N -200 -60 -20 -60 {}
N -20 -60 -20 10 {}
N 200 -160 200 -60 {}
N 200 -60 200 300 {}
N 200 -60 20 -60 {}
N 20 -60 20 10 {}
N -160 330 -20 330 {}
N -20 330 160 330 {}
N -20 130 -20 330 {}
N 20 130 20 200 {}
N 20 200 480 200 {}
N -200 360 -200 420 {}
N -200 330 -200 360 {}
N 200 360 200 420 {}
N 200 330 200 360 {}
N -640 420 200 420 {}
N -60 50 -340 50 {}
N -340 50 -340 480 {}
N -60 70 -300 70 {}
N -300 70 -300 420 {}
N -60 90 -260 90 {}
N -260 90 -260 520 {}
N -640 -230 -480 -230 {}
N -640 -190 -480 -190 {}
N -360 -190 -240 -190 {}
N -360 -230 -320 -230 {}
N -320 -230 -320 -260 {}
N -320 -260 280 -260 {}
N 280 -260 280 -190 {}
N 280 -190 240 -190 {}
N -440 -150 -440 480 {}
N -420 -150 -420 420 {}
N -400 -150 -400 520 {}
N -640 480 -340 480 {}
N -640 520 -260 520 {}
C {devices/ipin.sym} -640 -190 0 0 {name=p_inp lab=inp}
C {devices/ipin.sym} -640 -230 0 0 {name=p_inn lab=inn}
C {devices/opin.sym} 480 200 0 0 {name=p_out lab=out}
C {devices/iopin.sym} -100 -330 0 1 {name=p_tail lab=tail}
C {devices/iopin.sym} -640 420 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} -640 520 0 0 {name=p_chop lab=chop}
C {devices/ipin.sym} -640 480 0 0 {name=p_chopb lab=chopb}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -220 -190 0 0 {name=Mp1 L=2 W=20 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 220 -190 0 1 {name=Mp2 L=2 W=20 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -20 -190 0 0 {name=Mdum L=2 W=10 nf=1 mult=2 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -180 330 0 1 {name=Mn1 L=2 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 180 330 0 0 {name=Mn2 L=2 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {chopper.sym} 0 70 1 0 {name=xco}
C {devices/lab_wire.sym} -120 -60 0 0 {name=l7 sig_type=std_logic lab=d1}
C {devices/lab_wire.sym} 120 -60 0 0 {name=l8 sig_type=std_logic lab=d2}
C {devices/lab_wire.sym} 90 330 0 0 {name=l9 sig_type=std_logic lab=ng}
C {chopper.sym} -420 -210 0 0 {name=xci}
C {devices/lab_wire.sym} -300 -190 0 0 {name=l15 sig_type=std_logic lab=g1}
C {devices/lab_wire.sym} 150 -260 0 0 {name=l16 sig_type=std_logic lab=g2}
