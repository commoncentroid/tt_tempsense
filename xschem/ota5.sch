v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {5-transistor OTA (integrator and dummy-node buffer)} -400 -560 0 0 0.5 0.5 {}
T {well dummies} -60 -50 0 0 0.2 0.2 {layer=8}
N -400 -460 100 -460 {}
N -80 -460 -80 -420 {}
N -80 -360 -80 -340 {}
N -80 -310 -60 -310 {}
N -60 -310 -60 -460 {}
N -120 -310 -120 -220 {}
N -80 -280 -80 -160 {}
N 80 -460 80 -420 {}
N 80 -360 80 -340 {}
N 80 -310 100 -310 {}
N 100 -310 100 -460 {}
N 40 -310 40 -220 {}
N 80 -280 80 -160 {}
N -400 -220 40 -220 {}
N -200 -160 200 -160 {}
N -200 -160 -200 -140 {}
N -200 -110 -200 -140 {}
N 200 -160 200 -140 {}
N 200 -110 200 -140 {}
N 0 -160 0 -140 {}
N 0 -110 0 -140 {}
N -40 -110 -40 -160 {}
N 0 -80 40 -80 {}
N 40 -80 40 -160 {}
N -400 -110 -240 -110 {}
N 400 -110 240 -110 {}
N -200 -80 -200 60 {}
N -200 60 -200 120 {}
N -200 60 -100 60 {}
N -100 60 -100 150 {}
N -160 150 -100 150 {}
N -100 150 160 150 {}
N 200 -80 200 20 {}
N 200 20 200 120 {}
N 200 20 400 20 {}
N -200 180 -200 240 {}
N -200 150 -200 180 {}
N 200 180 200 240 {}
N 200 150 200 180 {}
N -400 240 200 240 {}
C {devices/ipin.sym} -400 -110 0 0 {name=p_inp lab=inp}
C {devices/ipin.sym} 400 -110 0 1 {name=p_inn lab=inn}
C {devices/opin.sym} 400 20 0 0 {name=p_out lab=out}
C {devices/iopin.sym} -400 -460 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} -400 240 0 1 {name=p_vss lab=vss}
C {devices/ipin.sym} -400 -220 0 0 {name=p_vbp lab=vbp}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} -80 -390 0 0 {name=RsT0 L=12.5 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_pin.sym} -100 -390 0 0 {name=l2 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -100 -310 0 0 {name=T0 L=4 W=32 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 80 -390 0 0 {name=RsT1 L=12.5 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_pin.sym} 60 -390 0 0 {name=l5 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 60 -310 0 0 {name=T1 L=4 W=32 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_wire.sym} 130 -160 0 0 {name=l8 sig_type=std_logic lab=tail}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -220 -110 0 0 {name=Mp1 L=1 W=40 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 220 -110 0 1 {name=Mp2 L=1 W=40 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -20 -110 0 0 {name=Mdum L=1 W=20 nf=1 mult=2 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -180 150 0 1 {name=Mn1 L=2 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 180 150 0 0 {name=Mn2 L=2 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
