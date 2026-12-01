"""Independent numerical check of every form of cert_m3.json, cert_m4.json and cert_hj_exact.json:
each scale-free norm Q(u, s) = (2 pi)^-1 int |tau|^{2s} |uhat|^2 is recomputed by direct Fourier-side
integration with the referee's evaluator (../independent_check/indep_fourier.py,
90 digits; it uses neither Gamma(b) cos(pi b / 2) nor |x|^{b-1}) and compared with
- the rational enclosure recomputed from the json (inside, up to relative 1e-25 for a point enclosure);
- the stored claimed upper bound;
- for D2(x) = Q(Psi, -x) - 2B + Q(chi, x): the stored correlated claim.

Usage: python3 crosscheck_fourier_high.py cert_m4.json [more.json ...]
"""
import sys, os, json, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'independent_check'))
import lfcore_high as H
import lfcore as L
import certcore as CC
import indep_fourier as IF
import mpmath as mp

PIECES = [(int(a), int(b)) for a, b in L.PIECES]
TOL = Fr(1, 10 ** 25)


def funs_of(r):
    pw = lambda js: {int(i): [Fr(a) for a in p] for i, p in js.items()}
    F = {'P': pw(r['Psi']), 'R': pw(r['chi'])}
    if 'f' in r:
        F['N'] = pw(r['f'])
        F['N0'] = pw(r['f00'])
    for k, v in r['fk'].items():
        F['N' + k] = pw(v)
    return F


def main():
    t0 = time.time()
    n = bad = 0
    worst = 0.0
    for path in sys.argv[1:]:
        cert = json.load(open(path))
        K = H.constants_from_json(cert['constants']) if 'constants' in cert else H.build_constants(2, 2, 30)[0]
        for r in cert['intervals']:
            F = funs_of(r)
            quad = {}
            for fm in r['forms']:
                nm = fm['name'].split('(')[0]
                u = F[nm]
                s = Fr(fm['order'])
                b, q, R = L.bracket(u, s, fm['K'])
                A, e, xp = CC.split_form(b, q, R, K)[:3]
                val = CC.form_value(A, e, xp, K)
                FT = IF.FT(u, PIECES)
                v = IF.Q(FT, FT, mp.mpf(s.numerator) / s.denominator)
                IF._cache.clear()
                vf = Fr(mp.nstr(v, 60))
                quad[fm['name']] = vf
                tol = abs(val.hi) * TOL if val.lo == val.hi else 0
                inside = val.lo - tol <= vf <= val.hi + tol
                below = vf <= Fr(fm['claim_upper']) + tol
                rel = abs(float(vf / ((val.lo + val.hi) / 2) - 1))
                worst = max(worst, rel)
                n += 1
                bad += (not inside) or (not below)
                print("m=%d %-20s %-12s quad %.17e  enclosure [%.17e, %.17e]  inside %s  below claim %s  rel.dev. %.1e  %.0fs"
                      % (r['m'], str(r['delta']), fm['name'], float(v), float(val.lo), float(val.hi), inside, below, rel, time.time() - t0), flush=True)
            Bc = Fr(r['B'])
            for xs, claim in r['D2'].items():
                d2 = quad['P(%s)' % xs] - 2 * Bc + quad['R(%s)' % xs]
                ok = d2 <= Fr(claim) + abs(Fr(claim)) * TOL
                n += 1
                bad += not ok
                print("m=%d %-20s D2(%s)     quad %.17e  claim %.17e  below claim %s" % (r['m'], str(r['delta']), xs, float(d2), float(Fr(claim)), ok), flush=True)
    print("forms and D2 values checked: %d, outside the enclosure or above the claim: %d, max relative deviation from the enclosure centre: %.2e"
          % (n, bad, worst))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
