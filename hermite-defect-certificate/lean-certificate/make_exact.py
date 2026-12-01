"""Stage 0, exact-arithmetic part: B1 on s in [4, about 4.2] with integer orders only.

Hoelder's inequality in tau gives, for 0 <= delta <= 1,
   Q(u, delta)   <= |u|^{2(1-delta)} |u'|^{2 delta}            (u continuous: u' is a function)
   Q(Psi, -delta) <= |Psi|^{2(1-delta)} |Psi_1|^{2 delta}     (Psi of mean zero, Psi_1 its primitive)
with L2 norms on the right, which are exact rationals.  As functions of delta the right sides are
exponentials, so on an interval [da, db] with fixed coefficients D2 (sum of two of them minus a
constant) is convex and N2 is log-linear: both are at most their values at da or db.  At an endpoint
j/64 the value a^{1-delta} b^delta is bounded above by the smallest 12-digit decimal r with
r^64 >= a^{64-j} b^j (a check of integer powers).  Psi = |t-1| - 1/2 on (0,2) (mu = 0) and the
continuous bases of make_cert.py (C2).  The rest is as in make_cert.py.  No Gamma, pi or
trigonometric constant enters; the only root bounds are those r and, for the finite-gap constant,
2^(k/16).

Usage: python3 make_exact.py [K]       (default K = 8); writes cert_exact_K<K>.json
"""
import sys, os, json, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'certify'))
import lfcore as L
import b1_exact as E
import b1_cert as C
from make_cert import plain, pw_json, S, lb_from, f0_from, COEF_DEN, ETA_DEN

KDEG = int(sys.argv[1]) if len(sys.argv) > 1 else 8
DEN = 64            # endpoints are multiples of 1/64 in delta
HDIG = 12           # decimal places of the Hoelder bounds
LB_MIN = Fr(1, 100)  # accept an interval only with LB0 >= 0.01


def deriv(u):
    return {i: L.ptrim(L.pderiv(p)) for i, p in u.items()}


def holder_upper(a, b, delta):
    """Smallest decimal r (HDIG places) with r >= a^(1-delta) b^delta, delta = j/DEN."""
    if delta == 0:
        return a
    j = int(delta * DEN)
    assert Fr(j, DEN) == delta
    return L.root_ceil(a ** (DEN - j) * b ** j, DEN, HDIG)


def exact_pairs(Psi, chi, f, f00):
    P1, e = L.primitive(Psi)
    assert e == 0
    return dict(P=(L.l2(Psi, Psi), L.l2(P1, P1)), R=(L.l2(chi, chi), L.l2(deriv(chi), deriv(chi))),
                N=(L.l2(f, f), L.l2(deriv(f), deriv(f))), N0=(L.l2(f00, f00), L.l2(deriv(f00), deriv(f00))))


def optimise(da, db, basis):
    """Float BFGS for the Hoelder bound, worst of the two endpoints."""
    G0 = np.array([[float(L.l2(u, v)) for v in basis] for u in basis])
    G1 = np.array([[float(L.l2(deriv(u), deriv(v))) for v in basis] for u in basis])
    Psi = plain(E.PSI)
    P1, _ = L.primitive(Psi)
    A0, A1 = float(L.l2(Psi, Psi)), float(L.l2(P1, P1))
    X = np.array([float(L.l2(Psi, u)) for u in basis])
    ds = [float(da), float(db)]
    def Dfun(c):
        C0, C1 = c @ G0 @ c, c @ G1 @ c
        return max(A0 ** (1 - d) * A1 ** d - 2 * X @ c + max(C0, 1e-300) ** (1 - d) * max(C1, 1e-300) ** d for d in ds)
    c = minimize(Dfun, np.linalg.solve(G0 + 1e-12 * np.eye(len(basis)), X), method='Nelder-Mead' if False else 'BFGS',
                 options={'maxiter': 4000, 'gtol': 1e-12}).x
    out = [c]
    for base in (plain(C.F0C), plain(C.F00C)):
        n0, n1 = float(L.l2(base, base)), float(L.l2(deriv(base), deriv(base)))
        g0 = np.array([float(L.l2(base, u)) for u in basis])
        g1 = np.array([float(L.l2(deriv(base), deriv(u))) for u in basis])
        def Nfun(x):
            a = n0 + 2 * g0 @ x + x @ G0 @ x
            b = n1 + 2 * g1 @ x + x @ G1 @ x
            return max(max(a, 1e-300) ** (1 - d) * max(b, 1e-300) ** d for d in ds)
        x0 = -np.linalg.solve(G0 + 1e-12 * np.eye(len(basis)), g0)
        out.append(minimize(Nfun, x0, method='BFGS', options={'maxiter': 4000, 'gtol': 1e-12}).x)
    return out


def certify(da, db):
    C.set_degree(KDEG)
    basis = [plain(u) for u in C.JFREE]
    c, d, e = optimise(da, db, basis)
    rnd = lambda v: [Fr(round(float(x) * COEF_DEN), COEF_DEN) for x in v]
    c, d, e = rnd(c), rnd(d), rnd(e)
    Psi = plain(E.PSI)
    chi = L.pw_comb([(ci, u) for ci, u in zip(c, basis)])
    f = L.pw_comb([(1, plain(C.F0C))] + [(di, u) for di, u in zip(d, basis)])
    f00 = L.pw_comb([(1, plain(C.F00C))] + [(ei, u) for ei, u in zip(e, basis)])
    pairs = exact_pairs(Psi, chi, f, f00)
    Bc = L.l2(Psi, chi)
    ends = {}
    for x in (da, db):
        ends[x] = {k: holder_upper(a, b, x) for k, (a, b) in pairs.items()}
    D2u = max(v['P'] - 2 * Bc + v['R'] for v in ends.values())
    N2u = max(v['N'] for v in ends.values())
    N02u = max(v['N0'] for v in ends.values())
    LB0 = lb_from(D2u, N2u, Fr(0))
    F0 = f0_from(D2u, N02u)
    return dict(da=da, db=db, coef=(c, d, e), Psi=Psi, chi=chi, f=f, f00=f00, pairs=pairs, ends=ends, B=Bc,
                D2u=D2u, N2u=N2u, N02u=N02u, LB0=LB0, F0=F0)


def finite_gap(r, K):
    prim = {}
    for nm in ('chi', 'f', 'f00'):
        U1, e1 = L.primitive(r[nm]); U2, e2 = L.primitive(U1)
        assert e1 == 0 and e2 == 0
        prim[nm] = (L.l2(U2, U2), L.l2(r[nm], r[nm]), (L.value(U2, 0), L.value(U1, 0)))
    assert prim['chi'][2] == (0, 0) and prim['f'][2] == (1, -1) and prim['f00'][2] == (1, 0)
    db = r['db']
    Ec = L.dec_ceil((2 + db) * K['pow2'][math.ceil(16 * db)].hi, 6)
    W = {nm: 2 * prim[nm][0] + prim[nm][1] for nm in prim}
    Leta = L.dec_floor(r['LB0'] / 2, 4)
    ok = lambda eta: (r['D2u'] + Ec * eta * eta * W['chi']) * (r['N2u'] + Ec * eta * eta * W['f']) <= (Fr(1, 2) - 2 * Leta) ** 2
    lo, hi = 0, ETA_DEN
    if ok(Fr(1)):
        lo = ETA_DEN
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if ok(Fr(mid, ETA_DEN)) else (lo, mid)
    eta0 = Fr(lo, ETA_DEN)
    assert eta0 > 0
    e2 = Ec * eta0 * eta0
    F0eta = f0_from(r['D2u'] + e2 * W['chi'], r['N02u'] + e2 * W['f00'])
    c = min(L.dec_floor(Leta / 2, 4), L.dec_floor(1 / (Fr(1, 2) + F0eta), 4))
    return dict(prim=prim, Ec=Ec, eta0=eta0, Leta=Leta, F0eta=F0eta, c=c)


def main():
    K, _ = L.build_constants()
    da = Fr(0)
    rows = []
    while da < Fr(1, 4):
        best = None
        for k in range(1, 17):
            db = da + Fr(k, DEN)
            r = certify(da, db)
            print("  try [%s, %s] (s in [%s, %s]): LB0 >= %s" % (da, db, 4 + 2 * da, 4 + 2 * db, float(r['LB0'])), flush=True)
            if r['LB0'] >= LB_MIN:
                best = r
            elif best is not None or k > 4:
                break
        if best is None:
            break
        fg = finite_gap(best, K)
        rows.append((best, fg))
        print("[%s, %s] s in [%s, %s]: LB0 >= %s |F0-1/2| <= %s eta0 = %s LB(eta<=eta0) >= %s |F0-1/2| <= %s c = %s" %
              (best['da'], best['db'], 4 + 2 * best['da'], 4 + 2 * best['db'], float(best['LB0']), float(best['F0']),
               fg['eta0'], float(fg['Leta']), float(fg['F0eta']), float(fg['c'])), flush=True)
        da = best['db']
    out = dict(K=KDEG, method="Hoelder interpolation between orders 0 and 1 (and 0 and -1 for Psi); exact L2 norms",
               holder_digits=HDIG, endpoint_denominator=DEN, intervals=[])
    for r, fg in rows:
        out['intervals'].append(dict(
            delta=[S(r['da']), S(r['db'])], s=[S(4 + 2 * r['da']), S(4 + 2 * r['db'])], mu="0", basis="C2", K=KDEG,
            Psi=pw_json(r['Psi']), chi=pw_json(r['chi']), f=pw_json(r['f']), f00=pw_json(r['f00']),
            coef_chi=[S(x) for x in r['coef'][0]], coef_f=[S(x) for x in r['coef'][1]], coef_f00=[S(x) for x in r['coef'][2]],
            l2_pairs={k: [S(a), S(b)] for k, (a, b) in r['pairs'].items()},
            endpoint_upper={S(x): {k: S(v) for k, v in e.items()} for x, e in r['ends'].items()},
            B=S(r['B']), D2u=S(r['D2u']), N2u=S(r['N2u']), N02u=S(r['N02u']), LB0=S(r['LB0']), F0dev0=S(r['F0']),
            A_chi=S(fg['prim']['chi'][0]), L2_chi=S(fg['prim']['chi'][1]), A_f=S(fg['prim']['f'][0]),
            L2_f=S(fg['prim']['f'][1]), A_f00=S(fg['prim']['f00'][0]), L2_f00=S(fg['prim']['f00'][1]),
            Ec=S(fg['Ec']), eta0=S(fg['eta0']), LBeta=S(fg['Leta']), F0eta=S(fg['F0eta']), c=S(fg['c'])))
    with open(os.path.join(HERE, 'cert_exact_K%d.json' % KDEG), 'w') as fh:
        json.dump(out, fh, indent=1)
    print("covered s in [4, %s] with %d intervals" % (4 + 2 * rows[-1][0]['db'], len(rows)) if rows else "nothing covered")


if __name__ == '__main__':
    main()
