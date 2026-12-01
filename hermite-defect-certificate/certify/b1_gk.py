"""Uniform bounds |g_k(1)| <= C for the lifts of the order-k jets, 2 <= k < c_s (needed by B2 for
5 < s <= 9), on the same interval coverage as the B1 certificate.

g_k = minimal interpolant (rescaled cap pair, nodes outside (-2,2)) with jet data e_k at 0 (k-th
t-derivative 1, other jets 0) and zero c_s-jets at 2 and at every other node.  Identity:
  g_k(1) = C_k - L(p; e_k) + < psi_m + p, g_k^{(m)} >,   C_k = midpoint value of the order-2m Hermite
interpolant of the same data (1/16 for m=3,k=2; 3/32 and 1/96 for m=4, k=2,3).
Bound: |g_k(1)| <= |C_k - L(p; e_k)| + sqrt(max D^2) sqrt(max N_k^2), and at finite eta
|g_k(1)| <= |C_k - L(p; e_k)| + sqrt(max D^2 + E(chi)) sqrt(max N_k^2 + E(f_k)), certified at the
eta0 of the B1 certificate on the same interval (the bound increases with eta).
All numbers rounded toward safety (|g_k| bounds up, eta0 down).  Usage: python3 b1_gk.py m3low|m3|m4"""
import sys
from fractions import Fraction as Fr
import b1_cert_m as M
import b1_exact as E

mode = sys.argv[1]


def row(cap, r, da, db, tag=""):
    m = cap.m
    sa, sb = 2 * m + 2 * da, 2 * m + 2 * db
    lb = r['LB'].lower()
    out = f"{tag}[{float(da):+.3f},{float(db):+.3f}] s in [{float(sa):.3f},{float(sb):.3f}] LB >= {E.floor_dec(lb, 5)} "
    if r['eta0'] is not None:
        out += f"eta0={E.floor_dec(r['eta0'], 4)} (exact {r['eta0']}) "
    else:
        out += "eta0 n/a "
    for k in cap.ks:
        out += f"| |g_{k}(1)| <= {E.ceil_dec(r['Gk'][k], 4)}"
        if r['Gketa'][k] is not None:
            out += f" (eta<=eta0: {E.ceil_dec(r['Gketa'][k], 4)}) "
    out += f"| |F0(1)| <= {E.ceil_dec(r['F0abs'], 4)}"
    return out


def go(cap, ivals, tag=""):
    for da, db, basis, fb, f0b, lf in ivals:
        r = cap.certify(da, db, basis, fb, f0b, lf)
        lb = r['LB'].lower()
        if lb > 0:
            r = cap.certify(da, db, basis, fb, f0b, lf, eta_target=float(lb) / 2)
        print(row(cap, r, da, db, tag), flush=True)


print("All bounds rounded toward safety: |g_k| and |F0| up, LB and eta0 down.", flush=True)
if mode == "m3low":
    cap = M.Cap(3, 20, eps=Fr(1, 4), Kloc=10, ks=[2])
    iv = [(Fr(-501, 1000), Fr(-495, 1000), Fr(1)), (Fr(-495, 1000), Fr(-49, 100), None)]
    x = Fr(-49, 100)
    while x < Fr(-44, 100):
        iv.append((x, x + Fr(1, 100), None)); x += Fr(1, 100)
    go(cap, [(a, b, cap.FULL, cap.F0, cap.F00, lf) for a, b, lf in iv])
elif mode in ("m3", "m4"):
    m = 3 if mode == "m3" else 4
    cap = M.Cap(m, 12, ks=[2] if m == 3 else [2, 3])
    iv = [] if m == 3 else [(Fr(-52, 100), Fr(-49, 100), cap.FULL, cap.F0, cap.F00, Fr(1))]
    x = Fr(-44, 100) if m == 3 else Fr(-49, 100)
    while x < Fr(49, 100):
        iv.append((x, x + Fr(1, 100), cap.FULL, cap.F0, cap.F00, None)); x += Fr(1, 100)
    iv.append((Fr(49, 100), Fr(52, 100), cap.JFREE, cap.F0C, cap.F00C, Fr(0)))
    go(cap, iv)
    # upper odd end with the zero-mean shift (m = 4 needs K = 16 there)
    capz = M.Cap(m, 12 if m == 3 else 16, ks=[2] if m == 3 else [2, 3])
    capz.shift = capz.pzm
    go(capz, [(Fr(49, 100), Fr(52, 100), capz.JFREE, capz.F0C, capz.F00C, None)], tag="zero-mean shift, K=%d: " % capz.K)
