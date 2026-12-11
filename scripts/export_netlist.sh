#!/usr/bin/env bash
# Extract the comparator sub-circuit netlist from the xschem schematics.
# Requires xschem (no display needed). Writes netlist/strongarm_latch.spice.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# Netlisting the testbench makes xschem emit the comparator as a real .subckt.
(cd "$ROOT/xschem" && xschem -x -s -n -q -o "$TMP" -N tb.spice strongarm_tb.sch)

{
  echo "* StrongARM latch comparator - sub-circuit extracted by xschem"
  echo "* source: xschem/strongarm_latch.sch  (regenerate with scripts/export_netlist.sh)"
  echo "* pins: CLK INP INN OUTN OUTP ; VDD and VSS are global nets"
  echo "* needs nmos/pmos .model cards from the including testbench"
  sed -n '/^\.subckt strongarm_latch/,/^\.ends/p' "$TMP/tb.spice"
  echo
  echo ".GLOBAL VDD"
  echo ".GLOBAL VSS"
} > "$ROOT/netlist/strongarm_latch.spice"
echo "wrote netlist/strongarm_latch.spice"
