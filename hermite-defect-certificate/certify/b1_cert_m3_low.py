"""m = 3 (s in (5, 7]) near s = 5+: degree K = 20 Legendre pieces plus degree <= 10 Legendre pieces
localised on [-1/4, 0] and [0, 1/4] (all in N_c), on delta intervals from -0.501 to -0.44.
The first interval uses the jump-free shift (lambda = 1), so that the endpoint -0.501 < -1/2 is finite.
The rest of (5, 7] is b1_cert_m3.out (K = 12)."""
import sys
from fractions import Fraction as Fr
import b1_cert_m as M
cap = M.Cap(3, 20, eps=Fr(1, 4), Kloc=10)
ivals = [(Fr(-501, 1000), Fr(-495, 1000), Fr(1)), (Fr(-495, 1000), Fr(-49, 100), None)]
x = Fr(-49, 100)
while x < Fr(-44, 100):
    ivals.append((x, x + Fr(1, 100), None)); x += Fr(1, 100)
for da, db, lf in ivals:
    r = cap.certify(da, db, cap.FULL, cap.F0, cap.F00, lf)
    lb = r['LB'].lower()
    if lb > 0:
        r = cap.certify(da, db, cap.FULL, cap.F0, cap.F00, lf, eta_target=float(lb) / 2)
    print(M.fmt_row(r, da, db, 3), flush=True)
