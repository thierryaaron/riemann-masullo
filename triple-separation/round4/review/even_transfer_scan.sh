#!/bin/bash
# Referee [N]: even transfer (middle-zero H ratios) at nu*, and at nu* +- 0.1 on the small-mu branch q = 1,
# for R0 = 1e4, 1e12, 1e20, 1e30 (L = 10, H-profile precision).
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
read MS NS < centres_s3_star.txt
for NU in $NS 6.8110974178102487162397904286045 6.6110974178102487162397904286045; do
  MU=$(python3 -I -c "
import sys, os; sys.path.insert(0, os.getcwd())
import mpmath as mp
from inversion_check import q_e
mp.mp.dps = 60
nu = mp.mpf('$NU')
print(mp.nstr(mp.findroot(lambda m: q_e(m, nu)[0] - 1, mp.mpf('1.4477')), 55))")
  for R in 1e4 1e12 1e20 1e30; do
    echo "nu=$NU mu=$MU R0=$R"
    nice -n 10 timeout 900 python3 -I indep_mid.py $NU $MU $R 10 0.6 | sed -n 3p
  done
done
