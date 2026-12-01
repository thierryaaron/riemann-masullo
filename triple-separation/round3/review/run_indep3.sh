#!/bin/bash
# Referee: near the ends of the certified grid (outside any explicit D_0; robustness only).
cd "$(dirname "$0")"
nice -n 10 timeout 1190 python3 indep_family.py 2.95 0.99 1e-175 1,4,8,12 > indep_s295.out 2>&1
