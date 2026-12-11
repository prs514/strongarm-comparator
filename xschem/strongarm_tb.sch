v {xschem version=3.4.4 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {StrongARM latch comparator - testbench} -300 -250 0 0 0.7 0.7 {}
T {inputs change only while CLK is low; evaluate windows: 5-15n, 25-35n, 45-55n} -300 -200 0 0 0.3 0.3 {}
N 820 -30 780 -30 {}
N 820 0 780 0 {}
N 820 30 780 30 {}
N 980 -15 1020 -15 {}
N 980 15 1020 15 {}
N -300 -30 -300 -60 {}
N -300 30 -300 60 {}
N -300 130 -300 100 {}
N -300 190 -300 220 {}
N -300 290 -300 260 {}
N -300 350 -300 380 {}
N -300 450 -300 420 {}
N -300 510 -300 540 {}
N -300 610 -300 580 {}
N -300 670 -300 700 {}
C {strongarm_latch.sym} 900 0 0 0 {name=x1}
C {lab_pin.sym} 780 -30 0 0 {name=l_dut_clk sig_type=std_logic lab=CLK}
C {lab_pin.sym} 780 0 0 0 {name=l_dut_inp sig_type=std_logic lab=INP}
C {lab_pin.sym} 780 30 0 0 {name=l_dut_inn sig_type=std_logic lab=INN}
C {lab_pin.sym} 1020 -15 0 1 {name=l_dut_outn sig_type=std_logic lab=OUTN}
C {lab_pin.sym} 1020 15 0 1 {name=l_dut_outp sig_type=std_logic lab=OUTP}
C {vsource.sym} -300 0 0 0 {name=VVDD value="1.8"}
C {lab_pin.sym} -300 -60 0 0 {name=l_VVDD sig_type=std_logic lab=VDD}
C {gnd.sym} -300 60 0 0 {name=g_VVDD lab=GND}
C {vsource.sym} -300 160 0 0 {name=VVSS value="0"}
C {lab_pin.sym} -300 100 0 0 {name=l_VVSS sig_type=std_logic lab=VSS}
C {gnd.sym} -300 220 0 0 {name=g_VVSS lab=GND}
C {vsource.sym} -300 320 0 0 {name=VCLK value="PULSE(0 1.8 5n 0.1n 0.1n 10n 20n)"}
C {lab_pin.sym} -300 260 0 0 {name=l_VCLK sig_type=std_logic lab=CLK}
C {gnd.sym} -300 380 0 0 {name=g_VCLK lab=GND}
C {vsource.sym} -300 480 0 0 {name=VINP value="PWL(0n 0.95 15n 0.95 16n 0.85 35n 0.85 36n 0.91 55n 0.91 65n 0.91)"}
C {lab_pin.sym} -300 420 0 0 {name=l_VINP sig_type=std_logic lab=INP}
C {gnd.sym} -300 540 0 0 {name=g_VINP lab=GND}
C {vsource.sym} -300 640 0 0 {name=VINN value="PWL(0n 0.85 15n 0.85 16n 0.95 35n 0.95 36n 0.89 55n 0.89 65n 0.89)"}
C {lab_pin.sym} -300 580 0 0 {name=l_VINN sig_type=std_logic lab=INN}
C {gnd.sym} -300 700 0 0 {name=g_VINN lab=GND}
C {code_shown.sym} 520 170 0 0 {name=MODELS only_toplevel=true value=".model nmos nmos level=1 vto=0.4 kp=200u lambda=0.02
.model pmos pmos level=1 vto=-0.4 kp=80u lambda=0.02"}
C {code_shown.sym} 520 300 0 0 {name=SIM only_toplevel=true value=".options reltol=1e-6 vntol=1e-9
.tran 0.002n 65n
.meas tran t_dec1 TRIG v(clk) VAL=0.9 RISE=1 TARG v(outp) VAL=0.9 RISE=1
.meas tran t_dec2 TRIG v(clk) VAL=0.9 RISE=2 TARG v(outn) VAL=0.9 RISE=1
.meas tran t_dec3 TRIG v(clk) VAL=0.9 RISE=3 TARG v(outp) VAL=0.9 RISE=2
.meas tran outp_ph1 FIND v(outp) AT=14.9n
.meas tran outn_ph1 FIND v(outn) AT=14.9n
.meas tran outp_ph2 FIND v(outp) AT=34.9n
.meas tran outn_ph2 FIND v(outn) AT=34.9n
.meas tran outp_ph3 FIND v(outp) AT=54.9n
.meas tran outn_ph3 FIND v(outn) AT=54.9n
.control
run
wrdata strongarm_tran.dat v(clk) v(inp) v(inn) v(outp) v(outn) v(x1.fn) v(x1.fp) v(x1.tail)
plot v(clk) v(inp) v(inn) title 'clock and inputs' ylabel 'V'
plot v(x1.fn) v(x1.fp) v(x1.tail) title 'internal nodes' ylabel 'V'
plot v(outp) v(outn) title 'comparator outputs' ylabel 'V'
hardcopy strongarm_clk_inputs.ps v(clk) v(inp) v(inn) title 'clock and inputs'
hardcopy strongarm_internal.ps v(x1.fn) v(x1.fp) v(x1.tail) title 'internal nodes'
hardcopy strongarm_outputs.ps v(outp) v(outn) title 'comparator outputs'
.endc"}
