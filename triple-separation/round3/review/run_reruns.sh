#!/bin/bash
# Re-runs of round-3 [N] scripts (unmodified, run from round3/ so their relative paths resolve).
cd "$(dirname "$0")/.."
nice -n 10 timeout 1200 python3 family_check.py 2.5 0.75 1e-3 1,2,3,4,5,6,7,8 > review/rerun_family_s25.out 2>&1
nice -n 10 timeout 1200 python3 family_check.py 2.75 0.9 1e-17 1,2,4,6,8,10,12 > review/rerun_family_s275.out 2>&1
nice -n 10 timeout 1200 python3 check_identities.py 2.5 > review/rerun_check_identities.out 2>&1
nice -n 10 timeout 1200 python3 check_identities.py 2.75 >> review/rerun_check_identities.out 2>&1
nice -n 10 timeout 1200 python3 check_screen_hat.py > review/rerun_check_screen_hat.out 2>&1
echo DONE >> review/rerun_check_screen_hat.out
