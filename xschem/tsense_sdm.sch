v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {First-order charge-balancing sigma-delta modulator} -1640 -860 0 0 0.6 0.6 {}
T {bs = 0: I_PTAT into the integrator (s), I_CTAT sink on the dummy node (d).   bs = 1: the reverse.} -1640 -800 0 0 0.3 0.3 {}
T {bs inverter} -1480 -240 0 0 0.3 0.3 {layer=8}
T {I_CTAT sink mirror (DEM by chop)} -1120 110 0 0 0.3 0.3 {layer=8}
T {current steering} -580 -180 0 0 0.3 0.3 {layer=8}
T {dummy-node buffer} -280 250 0 0 0.3 0.3 {layer=8}
T {common-mode ref.} 170 560 0 0 0.3 0.3 {layer=8}
T {integrator} 330 30 0 0 0.3 0.3 {layer=8}
T {comparator} 950 80 0 0 0.3 0.3 {layer=8}
T {comparator bias} 1440 300 0 0 0.3 0.3 {layer=8}
T {output buffers} 1640 20 0 0 0.3 0.3 {layer=8}
N -1640 -700 1840 -700 {}
N -1640 760 1840 760 {}
N -1400 -130 -1400 -700 {}
N -1400 130 -1400 760 {}
N -1400 -100 -1400 -130 {}
N -1400 100 -1400 130 {}
N -1400 -70 -1400 0 {}
N -1400 0 -1400 70 {}
N -1440 -100 -1440 0 {}
N -1440 0 -1440 100 {}
N -1640 960 -1500 960 {}
N -1500 960 -480 960 {}
N -480 960 -480 -40 {}
N -1500 960 -1500 0 {}
N -1500 0 -1440 0 {}
N -1400 0 -1320 0 {}
N -1320 0 -1320 920 {}
N -1320 920 -520 920 {}
N -520 920 -520 -40 {}
N -500 -40 -500 760 {}
N -1000 510 -1000 560 {}
N -1000 620 -1000 760 {}
N -980 590 -980 760 {}
N -1000 480 -1060 480 {}
N -1060 480 -1060 760 {}
N -820 510 -820 560 {}
N -820 620 -820 760 {}
N -840 590 -840 760 {}
N -820 480 -760 480 {}
N -760 480 -760 760 {}
N -1250 60 -1100 60 {}
N -1100 60 -930 60 {}
N -930 60 -930 140 {}
N -1100 60 -1100 400 {}
N -1100 400 -910 400 {}
N -910 400 -910 480 {}
N -960 480 -910 480 {}
N -910 480 -860 480 {}
N -930 260 -930 300 {}
N -930 300 -1000 300 {}
N -1000 300 -1000 450 {}
N -890 260 -890 300 {}
N -890 300 -820 300 {}
N -820 300 -820 450 {}
N -890 140 -890 -80 {}
N -890 -80 -560 -80 {}
N -850 180 -680 180 {}
N -680 180 -680 840 {}
N -850 200 -700 200 {}
N -700 200 -700 760 {}
N -850 220 -720 220 {}
N -720 220 -720 880 {}
N -1250 840 -680 840 {}
N -1250 880 -720 880 {}
N -1250 -120 -560 -120 {}
N -440 -80 -400 -80 {}
N -400 -80 -400 20 {}
N -400 20 -400 100 {}
N -400 100 -260 100 {}
N -20 140 20 140 {}
N 20 140 20 20 {}
N 20 20 -400 20 {}
N 20 140 20 400 {}
N 20 460 20 760 {}
N 140 -700 140 -660 {}
N 140 -600 140 -580 {}
N 140 -550 160 -550 {}
N 160 -550 160 -700 {}
N 100 -550 100 -440 {}
N 140 690 140 760 {}
N 100 660 100 760 {}
N 140 -520 140 -40 {}
N 140 -40 140 60 {}
N 140 60 140 300 {}
N 140 300 140 630 {}
N 140 300 -300 300 {}
N -300 300 -300 180 {}
N -300 180 -260 180 {}
N -440 -120 260 -120 {}
N 260 -120 320 -120 {}
N 140 -40 320 -40 {}
N 260 -120 260 -300 {}
N 260 -300 470 -300 {}
N 560 -80 620 -80 {}
N 620 -80 620 -300 {}
N 620 -300 530 -300 {}
N -200 40 -200 -440 {}
N -160 40 -160 -700 {}
N -160 240 -160 760 {}
N 380 -180 380 -440 {}
N 420 -180 420 -700 {}
N 420 20 420 760 {}
N 620 -80 860 -80 {}
N 1020 170 1020 250 {}
N 1020 310 1020 760 {}
N 1040 280 1040 760 {}
N 1020 140 960 140 {}
N 960 140 960 760 {}
N 900 -50 900 0 {}
N 900 0 1020 0 {}
N 1020 0 1140 0 {}
N 1140 0 1140 -50 {}
N 1020 0 1020 110 {}
N 1140 -380 1140 -700 {}
N 1140 -350 1140 -380 {}
N 900 -380 900 -700 {}
N 900 -350 900 -380 {}
N 940 -350 1020 -350 {}
N 1020 -350 1100 -350 {}
N 1020 -350 1020 -260 {}
N 1020 -260 1140 -260 {}
N 1140 -320 1140 -260 {}
N 1140 -260 1140 -110 {}
N 900 -320 900 -200 {}
N 900 -200 900 -110 {}
N 140 60 1240 60 {}
N 1240 60 1240 -80 {}
N 1240 -80 1180 -80 {}
N 1400 -700 1400 -660 {}
N 1400 -600 1400 -580 {}
N 1400 -550 1420 -550 {}
N 1420 -550 1420 -700 {}
N 1360 -550 1360 -440 {}
N 1400 510 1400 560 {}
N 1400 620 1400 760 {}
N 1380 590 1380 760 {}
N 1400 480 1460 480 {}
N 1460 480 1460 760 {}
N 1400 -520 1400 400 {}
N 1400 400 1400 450 {}
N 1360 480 1360 400 {}
N 1360 400 1400 400 {}
N 1060 140 1300 140 {}
N 1300 140 1300 400 {}
N 1300 400 1360 400 {}
N -1250 -440 1360 -440 {}
N 1640 -330 1640 -700 {}
N 1640 -70 1640 760 {}
N 1640 -300 1640 -330 {}
N 1640 -100 1640 -70 {}
N 1640 -270 1640 -200 {}
N 1640 -200 1640 -130 {}
N 1600 -300 1600 -200 {}
N 1600 -200 1600 -100 {}
N 1840 -330 1840 -700 {}
N 1840 -70 1840 760 {}
N 1840 -300 1840 -330 {}
N 1840 -100 1840 -70 {}
N 1840 -270 1840 -200 {}
N 1840 -200 1840 -130 {}
N 1800 -300 1800 -200 {}
N 1800 -200 1800 -100 {}
N 900 -200 1600 -200 {}
N 1640 -200 1800 -200 {}
N 1840 -200 2000 -200 {}
C {devices/iopin.sym} -1640 -700 0 1 {name=p_vdd lab=vdd}
C {devices/iopin.sym} -1640 760 0 1 {name=p_vss lab=vss}
C {devices/iopin.sym} -1250 -120 0 0 {name=p_ip_in lab=ip_in}
C {devices/iopin.sym} -1250 60 0 0 {name=p_ic_in lab=ic_in}
C {devices/ipin.sym} -1250 -440 0 0 {name=p_vg lab=vg}
C {devices/ipin.sym} -1640 960 0 0 {name=p_bs lab=bs}
C {devices/ipin.sym} -1250 880 0 0 {name=p_chop lab=chop}
C {devices/ipin.sym} -1250 840 0 0 {name=p_chopb lab=chopb}
C {devices/opin.sym} 2000 -200 0 0 {name=p_comp lab=comp}
C {sky130_fd_pr/pfet_01v8.sym} -1420 -100 0 0 {name=Mbp L=0.15 W=2 nf=1 mult=1 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} -1420 100 0 0 {name=Mbi L=0.15 W=1 nf=1 mult=1 model=nfet_01v8 spiceprefix=X}
C {chopper.sym} -500 -100 0 0 {name=xsteer}
C {devices/lab_wire.sym} -1000 920 0 0 {name=l6 sig_type=std_logic lab=bsb}
C {chopper.sym} -910 200 3 1 {name=xdem}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -980 480 0 1 {name=Mna L=4 W=4 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} -1000 590 0 1 {name=Rsna L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {sky130_fd_pr/nfet_01v8_lvt.sym} -840 480 0 0 {name=Mnb L=4 W=4 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} -820 590 0 0 {name=Rsnb L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_wire.sym} -1000 370 3 0 {name=l13 sig_type=std_logic lab=da}
C {devices/lab_wire.sym} -820 370 3 0 {name=l14 sig_type=std_logic lab=db}
C {devices/lab_wire.sym} -700 -80 0 0 {name=l15 sig_type=std_logic lab=nn}
C {ota5.sym} -160 140 0 0 {name=xbuf}
C {devices/lab_wire.sym} -340 100 0 0 {name=l20 sig_type=std_logic lab=d}
C {sky130_fd_pr/cap_mim_m3_1.sym} 20 430 0 0 {name=Cd model=cap_mim_m3_1 W=20 L=20 MF=1 spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 140 -630 0 0 {name=RsMcm0 L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_pin.sym} 120 -630 0 0 {name=l23 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 120 -550 0 0 {name=Mcm0 L=4 W=4 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pnp_05v5.sym} 120 660 0 0 {name=Q4 model=pnp_05v5_W3p40L3p40 m=1 spiceprefix=X}
C {devices/lab_wire.sym} 140 450 3 0 {name=l26 sig_type=std_logic lab=vcm}
C {ota5.sym} 420 -80 0 0 {name=xint}
C {devices/lab_wire.sym} -100 -120 0 0 {name=l28 sig_type=std_logic lab=s}
C {sky130_fd_pr/cap_mim_m3_1.sym} 500 -300 3 0 {name=Cint model=cap_mim_m3_1 W=21 L=21 MF=9 spiceprefix=X}
C {devices/lab_wire.sym} 700 -80 0 0 {name=l30 sig_type=std_logic lab=vint}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 880 -80 0 0 {name=Mc2 L=1 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1160 -80 0 1 {name=Mc1 L=1 W=8 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {devices/lab_pin.sym} 900 -80 0 1 {name=l33 sig_type=std_logic lab=vss}
C {devices/lab_pin.sym} 1140 -80 0 0 {name=l34 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1040 140 0 1 {name=Tc0 L=4 W=32 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 1020 280 0 1 {name=RsTc0 L=12.5 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_wire.sym} 1080 0 0 0 {name=l37 sig_type=std_logic lab=tc}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 920 -350 0 1 {name=Mc4 L=1 W=4 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1120 -350 0 0 {name=Mc3 L=1 W=4 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {devices/lab_wire.sym} 1140 -180 3 0 {name=l40 sig_type=std_logic lab=o1}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 1400 -630 0 0 {name=RsMbp0 L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_pin.sym} 1380 -630 0 0 {name=l42 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8_lvt.sym} 1380 -550 0 0 {name=Mbp0 L=4 W=4 nf=1 mult=1 model=pfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/nfet_01v8_lvt.sym} 1380 480 0 0 {name=Mbn L=4 W=4 nf=1 mult=1 model=nfet_01v8_lvt spiceprefix=X}
C {sky130_fd_pr/res_xhigh_po_0p69.sym} 1400 590 0 0 {name=Rsbn L=100 model=res_xhigh_po_0p69 spiceprefix=X mult=1}
C {devices/lab_wire.sym} 1200 140 0 0 {name=l46 sig_type=std_logic lab=vbn}
C {sky130_fd_pr/pfet_01v8.sym} 1620 -300 0 0 {name=Mi1p L=0.5 W=2 nf=1 mult=1 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 1620 -100 0 0 {name=Mi1n L=0.5 W=1 nf=1 mult=1 model=nfet_01v8 spiceprefix=X}
C {sky130_fd_pr/pfet_01v8.sym} 1820 -300 0 0 {name=Mi2p L=0.15 W=2 nf=1 mult=1 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 1820 -100 0 0 {name=Mi2n L=0.15 W=1 nf=1 mult=1 model=nfet_01v8 spiceprefix=X}
C {devices/lab_wire.sym} 1500 -200 0 0 {name=l52 sig_type=std_logic lab=o2}
C {devices/lab_wire.sym} 1720 -200 0 0 {name=l53 sig_type=std_logic lab=o3}
