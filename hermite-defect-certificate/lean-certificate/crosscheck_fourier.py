"""Independent numerical check of every form of cert_K<K>.json: each scale-free norm
Q(u, s) = (2 pi)^-1 int |tau|^{2s} |uhat|^2 is recomputed by direct Fourier-side integration with the
referee's evaluator (../independent_check/indep_fourier.py, which uses neither
Gamma(b) cos(pi b / 2) nor |x|^{b-1}), and compared with the exact rational enclosure and the
claimed upper bound.

Usage: python3 crosscheck_fourier.py cert_K8.json
"""
import sys, os, json
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'independent_check'))
import lfcore as L
import indep_fourier as IF
import mpmath as mp

cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_K8.json')))
K, _ = L.build_constants()
pieces = [(int(a), int(b)) for a, b in L.PIECES]
worst = 0
bad = 0
for r in cert['intervals']:
    funs = {k: {int(i): [Fr(a) for a in p] for i, p in r[k].items()} for k in ('Psi', 'chi', 'f', 'f00')}
    which = {'P': 'Psi', 'R': 'chi', 'N': 'f', 'N0': 'f00'}
    for fm in r['forms']:
        nm = fm['name'].split('(')[0]
        u = funs[which[nm]]
        s = Fr(fm['order'])
        b, q, R = L.bracket(u, s, fm['K'])
        val, _ = L.form_interval(b, q, R, K)
        F = IF.FT(u, pieces)
        v = IF.Q(F, F, mp.mpf(s.numerator) / s.denominator)
        IF._cache.clear()
        vf = Fr(mp.nstr(v, 40))
        # a point enclosure (delta = 0, exact rational) is compared up to the quadrature accuracy
        tol = abs(val.hi) * Fr(1, 10 ** 25) if val.lo == val.hi else 0
        inside = val.lo - tol <= vf <= val.hi + tol
        below = vf <= Fr(fm['claim_upper']) + tol
        pos = float((vf - val.lo) / (val.hi - val.lo)) if val.hi > val.lo else float('nan')
        rel = abs(float(vf / ((val.lo + val.hi) / 2) - 1))
        worst = max(worst, rel)
        bad += (not inside) or (not below)
        print("%-14s %-10s quad %.15e  enclosure [%.15e, %.15e]  inside %s  below claim %s  rel.dev. from centre %.1e"
              % (r['delta'], fm['name'], float(v), float(val.lo), float(val.hi), inside, below, rel), flush=True)
print("forms checked:", sum(len(r['forms']) for r in cert['intervals']), " outside or above claim:", bad,
      " max relative deviation from the enclosure centre: %.2e" % worst)
