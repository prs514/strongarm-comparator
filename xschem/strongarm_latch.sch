v {xschem version=3.4.4 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {StrongARM latch comparator} -300 -480 0 0 0.8 0.8 {}
T {9 MOSFETs (generic level-1 models, W/L = 1u/0.18u) + 4 parasitic node caps} -300 -430 0 0 0.35 0.35 {}
T {parasitic node caps (routing + gate loading estimate)} 250 330 0 0 0.3 0.3 {}
N -60 -300 20 -300 {}
N 20 -300 280 -300 {}
N 280 -300 540 -300 {}
N 540 -300 800 -300 {}
N -20 -200 -60 -200 {}
N 20 -200 80 -200 {}
N -20 0 -60 0 {}
N 20 0 80 0 {}
N 20 -230 20 -300 {}
N 20 -170 20 -100 {}
N 20 -100 20 -30 {}
N 240 -200 200 -200 {}
N 280 -200 340 -200 {}
N 240 0 200 0 {}
N 280 0 340 0 {}
N 280 -230 280 -300 {}
N 280 -170 280 -100 {}
N 280 -100 280 -30 {}
N 500 -200 460 -200 {}
N 540 -200 600 -200 {}
N 500 0 460 0 {}
N 540 0 600 0 {}
N 540 -230 540 -300 {}
N 540 -170 540 -100 {}
N 540 -100 540 -30 {}
N 760 -200 720 -200 {}
N 800 -200 860 -200 {}
N 760 0 720 0 {}
N 800 0 860 0 {}
N 800 -230 800 -300 {}
N 800 -170 800 -100 {}
N 800 -100 800 -30 {}
N 20 30 20 140 {}
N 800 30 800 140 {}
N 20 140 215 140 {}
N 215 140 410 140 {}
N 410 140 800 140 {}
N 370 200 330 200 {}
N 410 200 470 200 {}
N 410 140 410 170 {}
N 410 230 410 260 {}
N 280 30 280 70 {}
N 540 30 540 70 {}
N -260 -200 -190 -200 {}
N -260 0 -190 0 {}
N -260 60 -190 60 {}
N 1030 -120 1100 -120 {}
N 1030 -60 1100 -60 {}
N 280 410 280 380 {}
N 280 470 280 500 {}
N 430 410 430 380 {}
N 430 470 430 500 {}
N 580 410 580 380 {}
N 580 470 580 500 {}
N 730 410 730 380 {}
N 730 470 730 500 {}
C {vdd.sym} -60 -300 0 0 {name=vdd1 lab=VDD}
C {pmos4.sym} 0 -200 0 0 {name=MP1 model=pmos w=1u l=0.18u m=1}
C {lab_pin.sym} -60 -200 0 0 {name=l_MP1_g sig_type=std_logic lab=CLK}
C {lab_pin.sym} 80 -200 0 1 {name=l_MP1_bk sig_type=std_logic lab=VDD}
C {nmos4.sym} 0 0 0 0 {name=MN1 model=nmos w=1u l=0.18u m=1}
C {lab_pin.sym} -60 0 0 0 {name=l_MN1_g sig_type=std_logic lab=INP}
C {lab_pin.sym} 80 0 0 1 {name=l_MN1_bk sig_type=std_logic lab=VSS}
C {lab_pin.sym} 20 -100 0 0 {name=l_node_fn sig_type=std_logic lab=FN}
C {pmos4.sym} 260 -200 0 0 {name=MP3 model=pmos w=1u l=0.18u m=1}
C {lab_pin.sym} 200 -200 0 0 {name=l_MP3_g sig_type=std_logic lab=OUTP}
C {lab_pin.sym} 340 -200 0 1 {name=l_MP3_bk sig_type=std_logic lab=VDD}
C {nmos4.sym} 260 0 0 0 {name=MN3 model=nmos w=1u l=0.18u m=1}
C {lab_pin.sym} 200 0 0 0 {name=l_MN3_g sig_type=std_logic lab=FP}
C {lab_pin.sym} 340 0 0 1 {name=l_MN3_bk sig_type=std_logic lab=VSS}
C {lab_pin.sym} 280 -100 0 0 {name=l_node_outn sig_type=std_logic lab=OUTN}
C {pmos4.sym} 520 -200 0 0 {name=MP4 model=pmos w=1u l=0.18u m=1}
C {lab_pin.sym} 460 -200 0 0 {name=l_MP4_g sig_type=std_logic lab=OUTN}
C {lab_pin.sym} 600 -200 0 1 {name=l_MP4_bk sig_type=std_logic lab=VDD}
C {nmos4.sym} 520 0 0 0 {name=MN4 model=nmos w=1u l=0.18u m=1}
C {lab_pin.sym} 460 0 0 0 {name=l_MN4_g sig_type=std_logic lab=FN}
C {lab_pin.sym} 600 0 0 1 {name=l_MN4_bk sig_type=std_logic lab=VSS}
C {lab_pin.sym} 540 -100 0 0 {name=l_node_outp sig_type=std_logic lab=OUTP}
C {pmos4.sym} 780 -200 0 0 {name=MP2 model=pmos w=1u l=0.18u m=1}
C {lab_pin.sym} 720 -200 0 0 {name=l_MP2_g sig_type=std_logic lab=CLK}
C {lab_pin.sym} 860 -200 0 1 {name=l_MP2_bk sig_type=std_logic lab=VDD}
C {nmos4.sym} 780 0 0 0 {name=MN2 model=nmos w=1u l=0.18u m=1}
C {lab_pin.sym} 720 0 0 0 {name=l_MN2_g sig_type=std_logic lab=INN}
C {lab_pin.sym} 860 0 0 1 {name=l_MN2_bk sig_type=std_logic lab=VSS}
C {lab_pin.sym} 800 -100 0 0 {name=l_node_fp sig_type=std_logic lab=FP}
C {lab_pin.sym} 215 140 0 0 {name=l_tail sig_type=std_logic lab=TAIL}
C {nmos4.sym} 390 200 0 0 {name=MTAIL model=nmos w=1u l=0.18u m=1}
C {lab_pin.sym} 330 200 0 0 {name=l_MTAIL_g sig_type=std_logic lab=CLK}
C {lab_pin.sym} 470 200 0 1 {name=l_MTAIL_bk sig_type=std_logic lab=VSS}
C {gnd.sym} 410 260 0 0 {name=gnd1 lab=VSS}
C {gnd.sym} 280 70 0 0 {name=gnd2 lab=VSS}
C {gnd.sym} 540 70 0 0 {name=gnd3 lab=VSS}
C {ipin.sym} -260 -200 0 0 {name=p1 lab=CLK}
C {lab_pin.sym} -190 -200 0 0 {name=lp_clk_in sig_type=std_logic lab=CLK}
C {ipin.sym} -260 0 0 0 {name=p2 lab=INP}
C {lab_pin.sym} -190 0 0 0 {name=lp_inp_in sig_type=std_logic lab=INP}
C {ipin.sym} -260 60 0 0 {name=p3 lab=INN}
C {lab_pin.sym} -190 60 0 0 {name=lp_inn_in sig_type=std_logic lab=INN}
C {opin.sym} 1100 -120 0 0 {name=p4 lab=OUTN}
C {lab_pin.sym} 1030 -120 0 0 {name=lp_outn_out sig_type=std_logic lab=OUTN}
C {opin.sym} 1100 -60 0 0 {name=p5 lab=OUTP}
C {lab_pin.sym} 1030 -60 0 0 {name=lp_outp_out sig_type=std_logic lab=OUTP}
C {capa.sym} 280 440 0 0 {name=CFN m=1 value=8f}
C {lab_pin.sym} 280 380 0 0 {name=l_CFN_p sig_type=std_logic lab=FN}
C {lab_pin.sym} 280 500 0 0 {name=l_CFN_m sig_type=std_logic lab=VSS}
C {capa.sym} 430 440 0 0 {name=CFP m=1 value=8f}
C {lab_pin.sym} 430 380 0 0 {name=l_CFP_p sig_type=std_logic lab=FP}
C {lab_pin.sym} 430 500 0 0 {name=l_CFP_m sig_type=std_logic lab=VSS}
C {capa.sym} 580 440 0 0 {name=COP m=1 value=12f}
C {lab_pin.sym} 580 380 0 0 {name=l_COP_p sig_type=std_logic lab=OUTP}
C {lab_pin.sym} 580 500 0 0 {name=l_COP_m sig_type=std_logic lab=VSS}
C {capa.sym} 730 440 0 0 {name=CON m=1 value=12f}
C {lab_pin.sym} 730 380 0 0 {name=l_CON_p sig_type=std_logic lab=OUTN}
C {lab_pin.sym} 730 500 0 0 {name=l_CON_m sig_type=std_logic lab=VSS}
