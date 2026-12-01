#!/bin/bash
# Referee's independent family runs (each python call kept < 20 min by timeout).
cd "$(dirname "$0")"
nice -n 10 timeout 1190 python3 indep_family.py 2.6 0.85 1e-11 1,4,8,12,16 > indep_s26_main.out 2>&1
nice -n 10 timeout 1190 python3 indep_family.py 2.6 0.85 1e-11 20 >> indep_s26_main.out 2>&1
