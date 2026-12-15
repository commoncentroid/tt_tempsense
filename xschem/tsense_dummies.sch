v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {Layout dummies tied to the supplies (array edges of the matched groups)} -760 -320 0 0 0.5 0.5 {}
N -760 -200 -560 -200 {}
N -760 200 490 200 {}
N -600 -130 -600 -200 {}
N -600 -100 -600 -130 {}
N -640 -100 -640 -200 {}
N -600 -70 -560 -70 {}
N -560 -70 -560 -200 {}
N -400 130 -400 200 {}
N -400 100 -400 130 {}
N -440 100 -440 200 {}
N -400 70 -360 70 {}
N -360 70 -360 200 {}
N -250 130 -250 200 {}
N -250 100 -250 130 {}
N -290 100 -290 200 {}
N -250 70 -210 70 {}
N -210 70 -210 200 {}
N -100 130 -100 200 {}
N -100 100 -100 130 {}
N -140 100 -140 200 {}
N -100 70 -60 70 {}
N -60 70 -60 200 {}
N 60 130 60 200 {}
N 20 100 20 200 {}
N 60 70 100 70 {}
N 100 70 100 200 {}
N 220 70 250 70 {}
N 250 70 250 200 {}
N 220 130 220 200 {}
N 200 100 200 200 {}
N 340 70 370 70 {}
N 370 70 370 200 {}
N 340 130 340 200 {}
N 320 100 320 200 {}
N 460 70 490 70 {}
N 490 70 490 200 {}
N 460 130 460 200 {}
N 440 100 440 200 {}
C {devices/iopin.sym} -760 -200 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} -760 200 0 1 {name=p_vss lab=vss}
C {sky130_fd_pr/pfet_01v8_lvt.sym} -620 -100 0 0 {name=Mdp L=4 W=2 nf=1 mult=6 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -420 100 0 0 {name=Mdn0 L=4 W=2 nf=1 mult=4 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -270 100 0 0 {name=Mdn1 L=1 W=4 nf=1 mult=4 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -120 100 0 0 {name=Mdn2 L=2 W=4 nf=1 mult=16 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pnp_05v5.sym} 40 100 0 0 {name=Qd model=pnp_05v5_W3p40L3p40 m=14 spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 220 100 0 0 {name=Rd0 L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=2}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 340 100 0 0 {name=Rd1 L=12.5 model=res_xhigh_po_0p69 spiceprefix=X mult=2}
C {sky130_fd_pr/res_xhigh_po_2p85.sym} 460 100 0 0 {name=Rd2 L=98 model=res_xhigh_po_2p85 spiceprefix=X mult=2}
