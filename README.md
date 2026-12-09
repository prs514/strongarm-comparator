# strongarm-comparator
STRONGARM LATCH COMPARATOR
=========================

TOOLS
-----
Schematic capture: xschem
Circuit simulation: ngspice
Schematic generator: Python
Project: IEEE SSCS Chipathon '26

OVERVIEW
--------
A StrongARM latch comparator designed in xschem and simulated in ngspice,
targeting a 180nm-class process at 1.8 V. The schematic is generated from
Python, so the complete flow (schematic, netlist, transient simulation)
can be rerun from scratch.

Built for the IEEE SSCS Chipathon '26, the open-source IC design contest
"Build It. Test It. Publish It."

WHY THIS COMPARATOR?
--------------------
The design follows the comparator block in the paper:

"Capacitor Mismatch Calibration For SAR ADCs Based On Comparator
Metastability Detection" by Chen, Ma, and Sun.

The paper uses comparator metastability as a measurement tool:

1. When the comparator cannot decide because the inputs are nearly equal,
   a pseudo-random bit PN selects the bit decision.

2. With no capacitor mismatch, both choices produce the same ADC output
   code. With mismatch, the two codes differ, and the difference is
   proportional to the mismatch:

   ΔN / CT = Dout,0 - Dout,1

3. A metastability detector (XNOR + DFF + tunable delay) detects this
   condition, using a conventional StrongARM latch as the comparator.

PAPER RESULTS
-------------
The paper reports Matlab behavioural simulation results for a 12-bit SAR
ADC with 10% capacitor mismatch:

SNDR: 59.2 dB to 73.1 dB
SFDR: 62.7 dB to 97.6 dB

These are the paper's results, not results of this repository.

DESIGN SUMMARY
--------------
Topology:             StrongARM latch comparator
Process:              180nm-class
Supply:               1.8 V
Schematic capture:    xschem (4-terminal nmos4.sym / pmos4.sym,
                      explicit bulk connections)
Simulator:            ngspice (transient)

MEASURED RESULTS
----------------
(To be filled in as measurements are collected.)

Decision delay:             —
Energy per comparison:      —
Input-referred offset:      —
Input-referred noise:       —

DESIGN FLOW
-----------
Python generator -> xschem schematic (.sch) -> Netlist -> ngspice transient simulation

REPOSITORY LAYOUT
-----------------
.
|-- scripts/       Python schematic generator
|-- xschem/        Schematic (.sch) files and symbols
|-- netlist/       Extracted netlists
|-- sim/           ngspice testbenches and run scripts
|-- assets/        Diagrams and plots
|-- README.md

RUNNING THE PROJECT
-------------------
The following commands are placeholders and should be adjusted to match
the actual project files:

1. Generate the schematic:
   python scripts/gen_schematic.py

2. Extract the netlist:
   xschem ...

3. Run the transient simulation:
   ngspice -b sim/tb_comparator.spice

REQUIREMENTS
------------
- xschem
- ngspice
- Python 3
- Device models for the target process

If the device-model licence does not allow redistribution, link to the
models rather than committing them to the repository.

PROJECT STATUS
--------------
[COMPLETED] Schematic generation from Python
[COMPLETED] Netlist extraction and ngspice transient simulation
[COMPLETED] Output reset-stage topology fixed
[COMPLETED] 4-terminal MOSFET symbols with explicit bulk connections

[TODO] Metastability detector (XNOR + DFF + tunable delay) around the comparator
[TODO] Decision delay versus input difference sweep
[TODO] Corner and Monte-Carlo runs

REFERENCE
---------
L. Chen, J. Ma, and N. Sun, "Capacitor Mismatch Calibration For SAR ADCs
Based On Comparator Metastability Detection," IEEE, 2014, pp. 2357-2360.
University of Texas at Austin.

This is an independent implementation of a circuit block used in that
work and is not affiliated with the authors.

LICENSE
-------
To be selected (for example, MIT).
