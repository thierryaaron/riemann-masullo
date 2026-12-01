"""Last interval delta in [0.49, 0.52] (s up to 2m + 1, the odd endpoint) with the zero-mean shift
direction and a free lambda (Psi must have zero mean for the endpoint 0.52 > 1/2)."""
import sys
from fractions import Fraction as Fr
import b1_cert_m as M
m, K = int(sys.argv[1]), int(sys.argv[2])
cap = M.Cap(m, K)
cap.shift = cap.pzm
for da, db in [(Fr(49, 100), Fr(52, 100))]:
    r = cap.certify(da, db, cap.JFREE, cap.F0C, cap.F00C, None)
    lb = r['LB'].lower()
    if lb > 0:
        r = cap.certify(da, db, cap.JFREE, cap.F0C, cap.F00C, None, eta_target=float(lb) / 2)
    print(f'm={m} K={K} (zero-mean shift) ' + M.fmt_row(r, da, db, m), flush=True)
