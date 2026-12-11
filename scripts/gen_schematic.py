#!/usr/bin/env python3
"""Generate the xschem files for the StrongARM latch comparator.

Writes (next to this script's parent directory, in xschem/):
  strongarm_latch.sch  - comparator schematic (9 MOSFETs + 4 parasitic caps)
  strongarm_latch.sym  - symbol so the comparator can be instantiated
  strongarm_tb.sch     - testbench (sources, models, .tran, plots, .meas)

Only the Python standard library is used.
Usage:  python3 scripts/gen_schematic.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "xschem"
HEADER = ["v {xschem version=3.4.4 file_version=1.2}", "G {}", "K {}", "V {}", "S {}", "E {}"]


class Sheet:
    def __init__(self):
        self.wires, self.comps, self.texts = [], [], []

    def wire(self, x1, y1, x2, y2):
        self.wires.append(f"N {x1} {y1} {x2} {y2} {{}}")

    def comp(self, sym, x, y, rot, flip, props):
        self.comps.append(f"C {{{sym}}} {x} {y} {rot} {flip} {{{props}}}")

    def text(self, x, y, s, size=0.4):
        self.texts.append(f"T {{{s}}} {x} {y} 0 0 {size} {size} {{}}")

    def label(self, x, y, net, name, flip=0):
        # lab_pin: pin sits exactly at (x, y); flip=1 puts the text to the right
        self.comp("lab_pin.sym", x, y, 0, flip, f"name={name} sig_type=std_logic lab={net}")

    def write(self, path):
        body = HEADER + self.texts + self.wires + self.comps
        Path(path).write_text("\n".join(body) + "\n")


# ------------------------------------------------------------------ comparator
def hwire(sh, y, xs):
    """Horizontal wire at y, split at every x in xs so each junction is a wire endpoint."""
    xs = sorted(set(xs))
    for a, b in zip(xs, xs[1:]):
        sh.wire(a, y, b, y)


def vwire(sh, x, ys):
    ys = sorted(set(ys))
    for a, b in zip(ys, ys[1:]):
        sh.wire(x, a, x, b)


def mos_gate_bulk(sh, kind, name, x, y, g):
    """Place a 4-terminal MOSFET at (x, y) and add gate-label and bulk-label stubs.
    nmos4: drain (x+20,y-30) top, source (x+20,y+30) bottom
    pmos4: source (x+20,y-30) top, drain (x+20,y+30) bottom ; gate (x-20,y), bulk (x+20,y)."""
    sym = "nmos4.sym" if kind == "n" else "pmos4.sym"
    sh.comp(sym, x, y, 0, 0, f"name={name} model={'nmos' if kind == 'n' else 'pmos'} w=1u l=0.18u m=1")
    sh.wire(x - 20, y, x - 60, y)
    sh.label(x - 60, y, g, f"l_{name}_g")
    sh.wire(x + 20, y, x + 80, y)
    sh.label(x + 80, y, "VSS" if kind == "n" else "VDD", f"l_{name}_bk", flip=1)


def comparator():
    sh = Sheet()
    sh.text(-300, -480, "StrongARM latch comparator", 0.8)
    sh.text(-300, -430, "9 MOSFETs (generic level-1 models, W/L = 1u/0.18u) + 4 parasitic node caps", 0.35)

    X = {"FN": 0, "OUTN": 260, "OUTP": 520, "FP": 780}      # column origins
    RAIL, YP, YN, YT = -300, -200, 0, 140                  # VDD rail, PMOS row, NMOS row, TAIL wire
    YMID = (YP + YN) // 2                                    # node label height (between PMOS and NMOS)
    pins = {k: v + 20 for k, v in X.items()}                 # x of every drain/source wire

    # VDD rail with supply symbol on the left; every PMOS source ties up to it
    sh.comp("vdd.sym", -60, RAIL, 0, 0, "name=vdd1 lab=VDD")
    hwire(sh, RAIL, [-60] + list(pins.values()))

    cols = [("FN", "MP1", "MN1", "CLK", "INP"), ("OUTN", "MP3", "MN3", "OUTP", "FP"),
            ("OUTP", "MP4", "MN4", "OUTN", "FN"), ("FP", "MP2", "MN2", "CLK", "INN")]
    for node, pm, nm, gp, gn in cols:
        x = X[node]
        mos_gate_bulk(sh, "p", pm, x, YP, gp)
        mos_gate_bulk(sh, "n", nm, x, YN, gn)
        sh.wire(pins[node], YP - 30, pins[node], RAIL)                # PMOS source -> VDD rail
        vwire(sh, pins[node], [YP + 30, YMID, YN - 30])             # PMOS drain -> NMOS drain
        sh.label(pins[node], YMID, node, f"l_node_{node.lower()}")

    # TAIL: input-pair sources (FN and FP columns) joined by one wire, MTAIL in the middle
    xt = (pins["FN"] + pins["FP"]) // 2                           # 410
    vwire(sh, pins["FN"], [YN + 30, YT])
    vwire(sh, pins["FP"], [YN + 30, YT])
    hwire(sh, YT, [pins["FN"], (pins["FN"] + xt) // 2, xt, pins["FP"]])
    sh.label((pins["FN"] + xt) // 2, YT, "TAIL", "l_tail")
    mos_gate_bulk(sh, "n", "MTAIL", xt - 20, YT + 60, "CLK")
    sh.wire(xt, YT, xt, YT + 60 - 30)                              # TAIL -> MTAIL drain
    sh.wire(xt, YT + 90, xt, YT + 120)                             # MTAIL source -> ground
    sh.comp("gnd.sym", xt, YT + 120, 0, 0, "name=gnd1 lab=VSS")

    # sense-NMOS sources go straight to local grounds
    for k, node in enumerate(["OUTN", "OUTP"]):
        sh.wire(pins[node], YN + 30, pins[node], YN + 70)
        sh.comp("gnd.sym", pins[node], YN + 70, 0, 0, f"name=gnd{k+2} lab=VSS")

    # I/O pins (ipin/opin: pin point at x,y ; body drawn to the left/right of it)
    for i, (net, y) in enumerate([("CLK", -200), ("INP", 0), ("INN", 60)]):
        sh.comp("ipin.sym", -260, y, 0, 0, f"name=p{i+1} lab={net}")
        sh.wire(-260, y, -190, y)
        sh.label(-190, y, net, f"lp_{net.lower()}_in")
    for i, (net, y) in enumerate([("OUTN", -120), ("OUTP", -60)]):
        sh.comp("opin.sym", 1100, y, 0, 0, f"name=p{i+4} lab={net}")
        sh.wire(1030, y, 1100, y)
        sh.label(1030, y, net, f"lp_{net.lower()}_out")

    # parasitic node capacitors (value in farads, to VSS), connected through net labels
    sh.text(250, 330, "parasitic node caps (routing + gate loading estimate)", 0.3)
    for k, (net, val, nm) in enumerate([("FN", "8f", "CFN"), ("FP", "8f", "CFP"),
                                          ("OUTP", "12f", "COP"), ("OUTN", "12f", "CON")]):
        x, y = 280 + 150 * k, 440
        sh.comp("capa.sym", x, y, 0, 0, f"name={nm} m=1 value={val}")
        sh.wire(x, y - 30, x, y - 60)
        sh.label(x, y - 60, net, f"l_{nm}_p")
        sh.wire(x, y + 30, x, y + 60)
        sh.label(x, y + 60, "VSS", f"l_{nm}_m")
    return sh


# ------------------------------------------------------------------ symbol
def symbol():
    pins_in = [("CLK", -30), ("INP", 0), ("INN", 30)]
    pins_out = [("OUTN", -15), ("OUTP", 15)]
    L = ["v {xschem version=3.4.4 file_version=1.2}", "G {}",
         'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}',
         "V {}", "S {}", "E {}",
         "L 4 -60 -50 60 -50 {}", "L 4 60 -50 60 50 {}", "L 4 60 50 -60 50 {}", "L 4 -60 50 -60 -50 {}"]
    for n, y in pins_in:
        L.append(f"L 4 -80 {y} -60 {y} {{}}")
        L.append(f"B 5 -82.5 {y-2.5} -77.5 {y+2.5} {{name={n} dir=in}}")
        L.append(f"T {{{n}}} -55 {y-5} 0 0 0.2 0.2 {{}}")
    for n, y in pins_out:
        L.append(f"L 4 60 {y} 80 {y} {{}}")
        L.append(f"B 5 77.5 {y-2.5} 82.5 {y+2.5} {{name={n} dir=out}}")
        L.append(f"T {{{n}}} 55 {y-5} 0 1 0.2 0.2 {{}}")
    L.append("T {@symname} 0 -68 0 0 0.3 0.3 {hcenter=true}")
    L.append("T {@name} 65 -45 0 0 0.2 0.2 {}")
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ testbench
MODELS = (".model nmos nmos level=1 vto=0.4 kp=200u lambda=0.02\n"
          ".model pmos pmos level=1 vto=-0.4 kp=80u lambda=0.02")

SIMCMDS = """.options reltol=1e-6 vntol=1e-9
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
.endc"""


def vsrc(sh, x, y, name, value, net):
    sh.comp("vsource.sym", x, y, 0, 0, f'name={name} value="{value}"')
    sh.wire(x, y - 30, x, y - 60)
    sh.label(x, y - 60, net, f"l_{name}")
    sh.wire(x, y + 30, x, y + 60)
    sh.comp("gnd.sym", x, y + 60, 0, 0, f"name=g_{name} lab=GND")


def testbench():
    sh = Sheet()
    sh.text(-300, -250, "StrongARM latch comparator - testbench", 0.7)
    sh.text(-300, -200, "inputs change only while CLK is low; evaluate windows: 5-15n, 25-35n, 45-55n", 0.3)
    # DUT on the right, connected through net labels
    sh.comp("strongarm_latch.sym", 900, 0, 0, 0, "name=x1")
    for net, y in [("CLK", -30), ("INP", 0), ("INN", 30)]:
        sh.wire(820, y, 780, y)
        sh.label(780, y, net, f"l_dut_{net.lower()}")
    for net, y in [("OUTN", -15), ("OUTP", 15)]:
        sh.wire(980, y, 1020, y)
        sh.label(1020, y, net, f"l_dut_{net.lower()}", flip=1)
    # stimulus sources stacked in a column so their long value strings run into free space
    srcs = [("VVDD", "1.8", "VDD"), ("VVSS", "0", "VSS"),
            ("VCLK", "PULSE(0 1.8 5n 0.1n 0.1n 10n 20n)", "CLK"),
            ("VINP", "PWL(0n 0.95 15n 0.95 16n 0.85 35n 0.85 36n 0.91 55n 0.91 65n 0.91)", "INP"),
            ("VINN", "PWL(0n 0.85 15n 0.85 16n 0.95 35n 0.95 36n 0.89 55n 0.89 65n 0.89)", "INN")]
    for k, (name, val, net) in enumerate(srcs):
        vsrc(sh, -300, 160 * k, name, val, net)
    sh.comp("code_shown.sym", 520, 170, 0, 0, f'name=MODELS only_toplevel=true value="{MODELS}"')
    sh.comp("code_shown.sym", 520, 300, 0, 0, f'name=SIM only_toplevel=true value="{SIMCMDS}"')
    return sh


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    comparator().write(OUT / "strongarm_latch.sch")
    (OUT / "strongarm_latch.sym").write_text(symbol())
    testbench().write(OUT / "strongarm_tb.sch")
    print("wrote", *(p.name for p in sorted(OUT.glob("strongarm_*"))))
