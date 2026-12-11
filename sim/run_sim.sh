#!/usr/bin/env bash
# Run the ngspice testbench in batch mode.
# Outputs (strongarm_tran.dat, *.ps, strongarm_tb.log) are written next to this script and are git-ignored.
set -euo pipefail
cd "$(dirname "$0")"
ngspice -b -o strongarm_tb.log strongarm_tb.spice > /dev/null
grep -E "^(t_dec|outp_ph|outn_ph)" strongarm_tb.log | awk '!seen[$1]++'
