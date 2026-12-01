#!/bin/bash
# Referee's further independent runs: D-scan (top-scale law) and a below-threshold control (rho < rho* = 0.75).
cd "$(dirname "$0")"
for D in 1e-11 1e-14 1e-17 1e-20 1e-26; do nice -n 10 timeout 1190 python3 indep_family.py 2.6 0.85 $D 6; done > indep_s26_Dscan.out 2>&1
nice -n 10 timeout 1190 python3 indep_family.py 2.6 0.7 1e-5 2,4,6,8,10 > indep_s26_control_rho07.out 2>&1
