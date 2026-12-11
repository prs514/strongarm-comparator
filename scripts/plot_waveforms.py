#!/usr/bin/env python3
"""Plot the transient simulation -> assets/waveform_transient.png

Run the simulation first (./sim/run_sim.sh); this reads sim/strongarm_tran.dat.
Usage:  python3 scripts/plot_waveforms.py [datfile] [outfile]
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
dat = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "sim" / "strongarm_tran.dat"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "assets" / "waveform_transient.png"

# wrdata layout: (time, value) column pairs in the order written by the testbench
d = np.loadtxt(dat)
t = d[:, 0] * 1e9
clk, inp, inn, outp, outn, fn, fp, tail = (d[:, 2 * i + 1] for i in range(8))

BLUE, CORAL, GREEN, GREY = "#378ADD", "#D85A30", "#639922", "#6b6b66"
fig, axs = plt.subplots(4, 1, figsize=(10, 9.5), sharex=True)

axs[0].plot(t, clk, color=GREY, label="CLK")
axs[0].set_ylabel("CLK (V)")
axs[1].plot(t, inp, color=BLUE, label="INP")
axs[1].plot(t, inn, color=CORAL, label="INN")
axs[1].set_ylabel("inputs (V)")
axs[1].set_ylim(0.8, 1.0)
axs[2].plot(t, fn, color=BLUE, label="FN")
axs[2].plot(t, fp, color=CORAL, label="FP", linestyle="--")
axs[2].plot(t, tail, color=GREEN, label="TAIL", alpha=0.8)
axs[2].set_ylabel("internal nodes (V)")
axs[3].plot(t, outp, color=BLUE, label="OUTP", linewidth=1.8)
axs[3].plot(t, outn, color=CORAL, label="OUTN", linewidth=1.8)
axs[3].set_ylabel("outputs (V)")
axs[3].set_xlabel("time (ns)")
axs[3].set_ylim(-0.1, 2.35)

# shade the three evaluate windows (CLK high) and label the decisions
windows = [(5, 15, "INP-INN = +100 mV\nOUTP wins"),
           (25, 35, "INP-INN = -100 mV\nOUTN wins"),
           (45, 55, "INP-INN = +20 mV\nOUTP wins (slower)")]
for ax in axs:
    ax.grid(True, alpha=0.3)
    ax.legend(loc="center right" if ax is axs[2] else "upper right", fontsize=8, ncol=3)
    for a, b, _ in windows:
        ax.axvspan(a, b, color=GREY, alpha=0.08, linewidth=0)
for a, b, label in windows:
    axs[3].text((a + b) / 2, 2.2, label, ha="center", va="top", fontsize=8.5)

fig.suptitle("StrongARM latch comparator - transient simulation "
             "(VDD = 1.8 V, generic level-1 models)", fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.97))
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=140)
print("wrote", out.relative_to(ROOT) if out.is_relative_to(ROOT) else out)
