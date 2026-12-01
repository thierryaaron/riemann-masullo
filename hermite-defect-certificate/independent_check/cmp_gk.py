"""Independent check of the higher-jet forms (Theorem 2), written by the independent reviewer.

Same as cmp_cert.py, but the certified intervals are re-run with the higher-jet data (ks), so the
walls-competitor norms N_k and the finite-gap terms E(f_k) of g_2 and g_3 are recorded too. Every
quadratic form that the certificate evaluates in the interval is compared with the independent
Fourier quadrature of indep_fourier.py, and the moments and jumps of each object are printed.

usage: python3 cmp_gk.py case      case in {m4lo, m4last16, m3low}   (m3last also accepted)
"""
import os
import sys
from fractions import Fraction as Fr
import mpmath as mp
# the certification code lives in ../certify (path relative to this file)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, 'certify'))
import b1_exact as E

case = sys.argv[1]
log = []
_orig = E.bilinear


def rec(f, g, s, K, M=None):
    r = _orig(f, g, s, K, M)
    log.append((f, g, Fr(s) if not hasattr(s, 'mid') else s, K, r))
    return r


E.bilinear = rec

if case.startswith('m2'):
    import b1_cert as C
    if case == 'm2lo':
        da, db, basis, fb, f0b, mf = Fr(-52, 100), Fr(-49, 100), C.FULL, E.F0, E.F00, Fr(-1, 2)
    elif case == 'm2mid':
        da, db, basis, fb, f0b, mf = Fr(10, 100), Fr(11, 100), C.FULL, E.F0, E.F00, None
    else:
        da, db, basis, fb, f0b, mf = Fr(49, 100), Fr(52, 100), C.JFREE, C.F0C, C.F00C, Fr(0)
    m = 2
    r = C.certify(da, db, basis, fb, f0b, mf)
    print(case, "LB lower", float(r['LB'].lower()))
else:
    import b1_cert_m as M
    if case == 'm4last16':
        cap = M.Cap(4, 16, ks=[2, 3]); cap.shift = cap.pzm
        da, db, basis, fb, f0b, lf = Fr(49, 100), Fr(52, 100), cap.JFREE, cap.F0C, cap.F00C, None
    elif case == 'm3last':
        cap = M.Cap(3, 12); cap.shift = cap.pzm
        da, db, basis, fb, f0b, lf = Fr(49, 100), Fr(52, 100), cap.JFREE, cap.F0C, cap.F00C, None
    elif case == 'm4lo':
        cap = M.Cap(4, 12, ks=[2, 3])
        da, db, basis, fb, f0b, lf = Fr(-52, 100), Fr(-49, 100), cap.FULL, cap.F0, cap.F00, Fr(1)
    elif case == 'm3low':
        cap = M.Cap(3, 20, eps=Fr(1, 4), Kloc=10, ks=[2])
        da, db, basis, fb, f0b, lf = Fr(-501, 1000), Fr(-495, 1000), cap.FULL, cap.F0, cap.F00, Fr(1)
    m = cap.m
    r = cap.certify(da, db, basis, fb, f0b, lf, eta_target=0.0005)
    print('Gk', {k: (str(v), str(r['Gketa'][k])) for k, v in r['Gk'].items()})
    print(case, "LB lower", float(r['LB'].lower()), "lam", r['lam'], "mu", r['mu'])

dm = (da + db) / 2
cert = [(f, g, s, K, v) for (f, g, s, K, v) in log if s not in (dm, -dm)]
print("certified quadratic-form calls:", len(cert), " s values:", sorted(set(float(s) for _, _, s, _, _ in cert)))

import indep_fourier as I


def moments(f, n):
    out = []
    for k in range(n):
        t = Fr(0)
        for i, p in f.items():
            a, b = Fr(E.PIECES[i][0]), Fr(E.PIECES[i][1])
            for j, c in enumerate(p):
                t += c * (b ** (j + k + 1) - a ** (j + k + 1)) / (j + k + 1)
        out.append(t)
    return out


objs = {}
for f, g, s, K, v in cert:
    assert f is g
    objs.setdefault(id(f), f)
print("distinct objects:", len(objs))
for key, f in objs.items():
    J = E.jumps(f, E.degree(f))
    print("  object deg %d  moments(0..%d) = %s  jumps of f itself at BP %s = %s" % (
        E.degree(f), m, [str(x) for x in moments(f, m + 1)], [str(x) for x in E.BP], [str(row[0]) for row in J]))
FTs = {key: I.FT(f, E.PIECES) for key, f in objs.items()}
worst = 0
for f, g, s, K, v in cert:
    assert E.degree(f) <= K, "degree exceeds K"
    q = I.Q(FTs[id(f)], FTs[id(f)], mp.mpf(s.numerator) / s.denominator)
    lo, hi = mp.mpf(v.lower().str(60, radius=False)), mp.mpf(v.upper().str(60, radius=False))
    inside = lo - mp.mpf('1e-25') * abs(q) <= q <= hi + mp.mpf('1e-25') * abs(q)
    rel = abs(q - (lo + hi) / 2) / abs(q)
    worst = max(worst, rel)
    print("  s=%+.3f K=%2d  closed %s (rad %.1e)  quad %s  rel.diff %.1e  %s" % (
        float(s), K, mp.nstr((lo + hi) / 2, 18), float(hi - lo), mp.nstr(q, 18), float(rel), "OK" if rel < 1e-15 else "MISMATCH"),
        flush=True)
print(case, "worst relative difference", float(worst))
