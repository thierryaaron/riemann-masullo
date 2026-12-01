"""Stage 0: build the Lean-form certificate of B1 for 3 < s <= 5 and write cert.json.

The coefficients are chosen by the floating-point optimiser of the published certificate
(b1_cert.optimise, in ../certify) and then rounded to dyadic rationals.  Every
number written to cert.json is then exact: closed-form brackets and L2 quantities in rational
arithmetic, and the constants as rational intervals from lfcore.build_constants.  verify_cert.py
re-checks all of it from cert.json alone.

Usage: python3 make_cert.py [K]        (default K = 8)
"""
import sys, os, json, math, random, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'certify'))
import lfcore as L
import b1_exact as E           # bases and the arb closed form (cross-check only)
import b1_cert as C            # floating-point optimiser

KDEG = int(sys.argv[1]) if len(sys.argv) > 1 else 8
COEF_DEN = 2 ** 20             # coefficients rounded to multiples of 2^-20
MU_DEN = 2 ** 16
CLAIM_DIG = 10                 # decimal places of the claimed upper bounds on the forms
ETA_DEN = 1024                 # eta0 is a multiple of 1/1024

Fq = lambda x: Fr(x)
S = lambda x: "%d/%d" % (Fr(x).numerator, Fr(x).denominator) if Fr(x).denominator != 1 else str(Fr(x).numerator)

# (delta_a, delta_b, basis, mu fixed or None, candidate optimisation points or None for default)
INTERVALS = [
    (Fr(-9, 16), Fr(-7, 16), 'FULL', Fr(-1, 2), [Fr(-15, 32), Fr(-45, 100), Fr(-48, 100)]),
    (Fr(-7, 16), Fr(-3, 8), 'FULL', None, None),
    (Fr(-3, 8), Fr(-1, 4), 'FULL', None, None),
    (Fr(-1, 4), Fr(-1, 8), 'FULL', None, None),
    (Fr(-1, 8), Fr(0), 'C2', None, None),
    (Fr(0), Fr(1, 8), 'C2', None, None),
    (Fr(1, 8), Fr(1, 4), 'C2', None, None),
    (Fr(1, 4), Fr(3, 8), 'C2', None, None),
    (Fr(3, 8), Fr(7, 16), 'C2', None, None),
    (Fr(7, 16), Fr(15, 32), 'C2', None, None),
    (Fr(15, 32), Fr(17, 32), 'C2', Fr(0), [Fr(49, 100), Fr(48, 100), Fr(495, 1000), Fr(31, 64)]),
]


def plain(f):
    return {i: [Fr(a) for a in p] for i, p in f.items()}


def pw_json(f):
    return {str(i): [S(a) for a in L.ptrim(p)] for i, p in sorted(f.items())}


def build(da, db, kind, mufix, dopt):
    basis = C.JFREE if kind == 'C2' else C.FULL
    fb, f0b = (C.F0C, C.F00C) if kind == 'C2' else (E.F0, E.F00)
    m, c, d, e = C.optimise(dopt, basis, fb, f0b, mufix)
    mu = mufix if mufix is not None else Fr(round(float(m) * MU_DEN), MU_DEN)
    rnd = lambda v: [Fr(round(float(x) * COEF_DEN), COEF_DEN) for x in v]
    c, d, e = rnd(c), rnd(d), rnd(e)
    Psi = L.pw_comb([(1, plain(E.PSI)), (mu, plain(E.ONE_R))])
    chi = L.pw_comb([(ci, plain(u)) for ci, u in zip(c, basis)])
    f = L.pw_comb([(1, plain(fb))] + [(di, plain(u)) for di, u in zip(d, basis)])
    f00 = L.pw_comb([(1, plain(f0b))] + [(ei, plain(u)) for ei, u in zip(e, basis)])
    return dict(mu=mu, Psi=Psi, chi=chi, f=f, f00=f00, coef=(c, d, e), basis=basis)


def form_record(name, fun, s, Kk, Kc):
    b, q, R = L.bracket(fun, s, Kk)
    val, Sb = L.form_interval(b, q, R, Kc)
    b0, n, poly = L.gamma_split(b)
    sign, j = L.cos_split(b)
    a = E.bilinear(fun, fun, s, Kk)
    arb_in = val.lo - Fr(1, 10 ** 30) <= Fr(a.mid().str(40, radius=False)) <= val.hi + Fr(1, 10 ** 30)
    claim = L.dec_ceil(val.hi, CLAIM_DIG)
    return dict(name=name, order=S(s), K=Kk, b=S(b), q=S(q), b0=S(b0), gamma_shift=n, gamma_poly=S(poly),
                cos_sign=sign, cos_j=j, gamma_const=L.GAMMA_B0[b0], trig_const=L.COS_J[j],
                R={str(int(dd)): S(r) for dd, r in R.items()},
                enclosure=["%.15e" % float(val.lo), "%.15e" % float(val.hi)], rel_width="%.2e" % val.width_rel(),
                claim_upper=S(claim), arb_value="%.15e" % float(a.mid()), arb_inside=bool(arb_in)), claim


def lb_from(D2u, N2u, mu, nd=4):
    """Largest decimal L (nd places) with 1/2 - mu - 2L >= 0 and D2u N2u <= (1/2 - mu - 2L)^2."""
    X = D2u * N2u
    r = L.isqrt_ceil(X, 24)
    Lc = L.dec_floor((Fr(1, 2) - mu - r) / 2, nd)
    while not (Fr(1, 2) - mu - 2 * Lc >= 0 and X <= (Fr(1, 2) - mu - 2 * Lc) ** 2):
        Lc -= Fr(1, 10 ** nd)
    return Lc


def f0_from(D2u, N02u, nd=4):
    """Smallest decimal F with D2u N02u <= 4 F^2."""
    X = D2u * N02u
    F = L.dec_ceil(L.isqrt_ceil(X, 24) / 2, nd)
    while not (X <= 4 * F * F):
        F += Fr(1, 10 ** nd)
    return F


def evaluate(da, db, B, Kc):
    """Exact forms at the endpoints and the bounds at eta -> 0."""
    forms, claims = [], {}
    for x in (da, db):
        for nm, fun, s, Kk in (('P', B['Psi'], -x, 1), ('R', B['chi'], x, KDEG), ('N', B['f'], x, KDEG),
                                ('N0', B['f00'], x, KDEG)):
            rec, cl = form_record('%s(%s)' % (nm, S(x)), fun, s, Kk, Kc)
            forms.append(rec)
            claims[(nm, x)] = cl
    Bc = L.l2(B['Psi'], B['chi'])
    D2 = {x: claims[('P', x)] - 2 * Bc + claims[('R', x)] for x in (da, db)}
    D2u = max(D2.values())
    N2u = max(claims[('N', x)] for x in (da, db))
    N02u = max(claims[('N0', x)] for x in (da, db))
    LB0 = lb_from(D2u, N2u, B['mu'])
    F0 = f0_from(D2u, N02u)
    return dict(forms=forms, B=Bc, D2u=D2u, N2u=N2u, N02u=N02u, LB0=LB0, F0dev0=F0)


def midpoint_identity_check(Psi, mu, trials=20):
    """g(1) = 1/4 - mu/2 + (1/2) int_0^2 Psi g'' for data (1, -1) at 0 and 0 at 2;
    g(1) = 1/2 + (1/2) int_0^2 Psi g'' for data (1, 0) at 0 and 0 at 2.  Random polynomial g."""
    rng = random.Random(7406)
    H = [Fr(1), Fr(-1), Fr(1, 4)]                  # (1 - t/2)^2
    H0 = [Fr(1), Fr(0), Fr(-3, 4), Fr(1, 4)]       # 1 - 3t^2/4 + t^3/4
    bump = L.pmul(L.pmul([Fr(0), Fr(0), Fr(1)], [Fr(-2), Fr(1)]), [Fr(-2), Fr(1)])   # t^2 (t-2)^2
    for _ in range(trials):
        r = [Fr(rng.randint(-50, 50), rng.randint(1, 20)) for _ in range(rng.randint(1, 6))]
        for base, C0, Lp in ((H, Fr(1, 4), mu / 2), (H0, Fr(1, 2), Fr(0))):
            g = L.padd(base, L.pmul(bump, r))
            g2 = L.pderiv(g, 2)
            rhs = C0 - Lp + Fr(1, 2) * sum(L.pint(L.pmul(Psi.get(i, [Fr(0)]), g2), a, bb)
                                           for i, (a, bb) in enumerate(L.PIECES) if a >= 0)
            if L.peval(g, 1) != rhs:
                return False
    return True


def finite_gap(da, db, B, ev, Kc):
    """E(u) <= Ec eta^2 (2 |U2|^2 + |u|^2) for eta <= 1, U2 the two-fold primitive of u."""
    out = {}
    checks = {}
    for nm in ('chi', 'f', 'f00'):
        u = B[nm]
        U1, u1end = L.primitive(u)
        U2, u2end = L.primitive(U1)
        assert u1end == 0 and u2end == 0, "two-fold primitive not compactly supported: " + nm
        out[nm] = dict(A=L.l2(U2, U2), L2=L.l2(u, u), U2=U2)
        v0, v1 = L.value(U2, 0), L.value(U1, 0)
        checks[nm] = (S(v0), S(v1))
    assert checks['chi'] == ('0', '0'), checks
    assert checks['f'] == ('1', '-1'), checks
    assert checks['f00'] == ('1', '0'), checks
    sig = 2 + db
    two_db = Kc['pow2'][math.ceil(16 * db)].hi if db > 0 else Fr(1)
    Ec = L.dec_ceil(sig * two_db, 6)
    mu = B['mu']
    Leta = L.dec_floor(ev['LB0'] / 2, 4)
    Wc = 2 * out['chi']['A'] + out['chi']['L2']
    Wf = 2 * out['f']['A'] + out['f']['L2']
    W0 = 2 * out['f00']['A'] + out['f00']['L2']
    def ok(eta):
        e2 = Ec * eta * eta
        return (ev['D2u'] + e2 * Wc) * (ev['N2u'] + e2 * Wf) <= (Fr(1, 2) - mu - 2 * Leta) ** 2
    lo, hi = 0, ETA_DEN            # ok(lo / den) true or lo = 0
    if ok(Fr(1)):
        lo = ETA_DEN
    else:
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if ok(Fr(mid, ETA_DEN)):
                lo = mid
            else:
                hi = mid
    eta0 = Fr(lo, ETA_DEN)
    assert eta0 > 0 and ok(eta0)
    e2 = Ec * eta0 * eta0
    F0eta = f0_from(ev['D2u'] + e2 * Wc, ev['N02u'] + e2 * W0)
    c = min(L.dec_floor(Leta / 2, 4), L.dec_floor(1 / (Fr(1, 2) + F0eta), 4))
    return dict(Ec=Ec, eta0=eta0, LBeta=Leta, F0eta=F0eta, c=c, W=dict(chi=Wc, f=Wf, f00=W0), prim=out)


def main():
    t0 = time.time()
    C.set_degree(KDEG)
    Kc, rec = L.build_constants()
    results = []
    for da, db, kind, mufix, cands in INTERVALS:
        cands = cands or [(da + db) / 2, da + (db - da) / 4, da + 3 * (db - da) / 4]
        best = None
        for dopt in cands:
            B = build(da, db, kind, mufix, dopt)
            ev = evaluate(da, db, B, Kc)
            print("  [%s, %s] opt at %s: LB0 >= %s" % (S(da), S(db), S(dopt), ev['LB0']), flush=True)
            if best is None or ev['LB0'] > best[2]['LB0']:
                best = (dopt, B, ev)
        dopt, B, ev = best
        assert midpoint_identity_check(B['Psi'], B['mu'])
        fg = finite_gap(da, db, B, ev, Kc)
        for nm in ('chi', 'f', 'f00'):
            L.check_space(B[nm], Fr(0), KDEG)
        cont = all(row[0] == 0 for nm in ('chi', 'f', 'f00') for row in L.jumps(B[nm], KDEG))
        assert (kind != 'C2') or cont, "C2 interval with a jump"
        r = dict(delta=[S(da), S(db)], s=[S(4 + 2 * da), S(4 + 2 * db)], basis=kind, K=KDEG, opt_point=S(dopt),
                 mu=S(B['mu']), Psi=pw_json(B['Psi']), chi=pw_json(B['chi']), f=pw_json(B['f']), f00=pw_json(B['f00']),
                 coef_chi=[S(x) for x in B['coef'][0]], coef_f=[S(x) for x in B['coef'][1]], coef_f00=[S(x) for x in B['coef'][2]],
                 forms=ev['forms'], B=S(ev['B']), D2u=S(ev['D2u']), N2u=S(ev['N2u']), N02u=S(ev['N02u']),
                 LB0=S(ev['LB0']), F0dev0=S(ev['F0dev0']),
                 A_chi=S(fg['prim']['chi']['A']), L2_chi=S(fg['prim']['chi']['L2']),
                 A_f=S(fg['prim']['f']['A']), L2_f=S(fg['prim']['f']['L2']),
                 A_f00=S(fg['prim']['f00']['A']), L2_f00=S(fg['prim']['f00']['L2']),
                 x_chi=pw_json(fg['prim']['chi']['U2']), V_f=pw_json(fg['prim']['f']['U2']), V_f00=pw_json(fg['prim']['f00']['U2']),
                 Ec=S(fg['Ec']), eta0=S(fg['eta0']), LBeta=S(fg['LBeta']), F0eta=S(fg['F0eta']), c=S(fg['c']),
                 continuous_C2=cont)
        results.append(r)
        print("[%s, %s] %s mu=%s LB0 >= %s |F0-1/2| <= %s  eta0 = %s  LB(eta<=eta0) >= %s  |F0-1/2| <= %s  c = %s" %
              (S(da), S(db), kind, S(B['mu']), float(ev['LB0']), float(ev['F0dev0']), S(fg['eta0']),
               float(fg['LBeta']), float(fg['F0eta']), float(fg['c'])), flush=True)
    consts = {k: ([S(v.lo), S(v.hi)] if isinstance(v, L.I) else [[S(x.lo), S(x.hi)] for x in v]) for k, v in Kc.items()}
    out = dict(version=1, K=KDEG, coef_den=COEF_DEN, claim_digits=CLAIM_DIG, bohr_mollerup_n=L.BM_N,
               constants=consts, constant_sources=rec, intervals=results)
    with open(os.path.join(HERE, 'cert_K%d.json' % KDEG), 'w') as fh:
        json.dump(out, fh, indent=1)
    print("written cert_K%d.json in %.0f s" % (KDEG, time.time() - t0))


if __name__ == '__main__':
    main()
