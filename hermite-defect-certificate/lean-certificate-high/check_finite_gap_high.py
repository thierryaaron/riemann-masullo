"""Numerical sanity check (not part of the certificate) of the finite-gap bound used for m = 3, 4:
   E(u) = (2 pi)^-1 int |uhat|^2 [(eta^2 + tau^2)^sigma - |tau|^(2 sigma)] tau^(-2m) dtau
        <= Ec eta^2 W_u     (0 < eta <= 1),
with W_u the stored weight (mode 'Q': |U_2|^2 + Qbar + |U_m|^2, mode 'H': |U_2|^2 + |U_1|^2 + db+ |u|^2 + |U_m|^2),
by direct quadrature (mpmath at 20 digits, the referee's Fourier transform evaluated at 90 digits), at sigma = m + min(delta_b, 1/2) and at
sigma = m + delta_a (the two ends), for eta = eta0 and eta = 1, on three intervals per certificate.

Usage: python3 check_finite_gap_high.py cert_m3.json cert_m4.json
"""
import sys, os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'independent_check'))
import lfcore as L
import indep_fourier as IF
import mpmath as mp
mp.mp.dps = 20       # quadrature precision; the transform itself is evaluated at 90 digits (below)
pieces = [(int(a), int(b)) for a, b in L.PIECES]
mpf = lambda x: mp.mpf(Fr(x).numerator) / Fr(x).denominator
bad = 0
for path in sys.argv[1:]:
    cert = json.load(open(path))
    m = cert['m']
    rows = cert['intervals']
    for r in [rows[0], rows[len(rows) // 2], rows[-1]]:
        da, db = Fr(r['delta'][0]), Fr(r['delta'][1])
        funs = {'chi': r['chi'], 'f': r['f'], 'f00': r['f00']}
        funs.update({'f%s' % k: v for k, v in r['fk'].items()})
        for nm, js in funs.items():
            u = {int(i): [Fr(a) for a in p] for i, p in js.items()}
            with mp.workdps(90):                     # the degree-32 transforms cancel by 40+ digits
                F = IF.FT(u, pieces)

            def hat2(t, F=F):
                with mp.workdps(90):
                    v = abs(F.hat_taylor(t) if t < IF.T0 else F.hat_exact(t)) ** 2
                return +v
            W = Fr(r['prim'][nm]['W'])
            for dl in (max(da, Fr(-1, 2)), min(db, Fr(1, 2))):
                sig = m + mpf(dl)
                for eta in (mpf(r['eta0']), mp.mpf(1)):
                    g = lambda t: hat2(t) * ((eta ** 2 + t ** 2) ** sig - t ** (2 * sig)) / t ** (2 * m)
                    val = mp.quad(g, [0, mp.mpf(1) / 4, IF.T0, 2, 8, 32, 128, 512, mp.inf]) / mp.pi
                    bound = mpf(r['Ec']) * eta ** 2 * mpf(W)
                    ok = val <= bound
                    bad += not ok
                    print("m=%d %-20s %-4s delta=%-8s eta=%-10s E (quadrature) = %.6e   bound = %.6e  (%s)  ok: %s" % (
                        m, str(r['delta']), nm, dl, mp.nstr(eta, 6), float(val), float(bound), r['prim'][nm]['gap_mode'], ok), flush=True)
print("cases failing:", bad)
sys.exit(1 if bad else 0)
