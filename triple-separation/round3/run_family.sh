#!/bin/bash
cd "$(dirname "$0")"
nice -n 10 python3 family_check.py 2.5 0.75 1e-3 1,2,3,4,5,6,7,8 > family_s25.out 2>&1
for D in 1e-2 1e-3 1e-4 1e-5 1e-6 1e-8; do nice -n 10 python3 family_check.py 2.5 0.75 $D 4; done > family_s25_Dscan.out 2>&1
nice -n 10 python3 family_check.py 2.25 0.5 1e-4 1,2,3,4,5,6 > family_s225.out 2>&1
nice -n 10 python3 family_check.py 2.75 0.9 1e-17 1,2,4,6,8,10,12 > family_s275.out 2>&1
