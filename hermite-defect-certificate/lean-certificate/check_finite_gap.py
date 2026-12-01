"""Numerical sanity check of the finite-gap bound used by the certificate,
   E(u) = (2 pi)^-1 int |uhat|^2 [(eta^2 + tau^2)^sigma - |tau|^{2 sigma}] tau^-4 dtau
        <= Ec eta^2 (2 |U2|^2 + |u|^2)     (U2 the two-fold primitive of u, eta <= 1),
by direct quadrature (mpmath) for chi, f and f00 of chosen intervals, at the upper endpoint
sigma = 2 + delta_b and eta = eta0 and eta = 1.  Not part of the certificate."""
import sys, os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'independent_check'))
import lfcore as L
import indep_fourier as IF
import mpmath as mp
mp.mp.dps = 30
cert = json.load(open(os.path.join(HERE, 'cert_K8.json')))
pieces = [(int(a), int(b)) for a, b in L.PIECES]
for r in [cert['intervals'][0], cert['intervals'][5], cert['intervals'][-1]]:
    db = Fr(r['delta'][1]); sig = mp.mpf(2) + mp.mpf(db.numerator) / db.denominator
    for nm in ('chi', 'f', 'f00'):
        u = {int(i): [Fr(a) for a in p] for i, p in r[nm].items()}
        F = IF.FT(u, pieces)
        hat2 = lambda t: abs(F.hat_taylor(t) if t < IF.T0 else F.hat_exact(t)) ** 2
        W = 2 * Fr(r['A_' + nm]) + Fr(r['L2_' + nm])
        for eta in (mp.mpf(Fr(r['eta0']).numerator) / Fr(r['eta0']).denominator, mp.mpf(1)):
            g = lambda t: hat2(t) * ((eta ** 2 + t ** 2) ** sig - t ** (2 * sig)) / t ** 4
            val = mp.quad(g, [0, mp.mpf(1) / 4, IF.T0, 2, 8, 32, 128, mp.inf]) / mp.pi
            bound = mp.mpf(Fr(r['Ec']).numerator) / Fr(r['Ec']).denominator * eta ** 2 * (mp.mpf(W.numerator) / W.denominator)
            print("%-14s %-4s eta=%-8s E (quadrature) = %.6e   bound = %.6e   ok: %s" % (r['delta'], nm, mp.nstr(eta, 6), float(val), float(bound), val <= bound), flush=True)
