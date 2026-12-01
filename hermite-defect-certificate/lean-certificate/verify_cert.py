"""Stage 0 verifier: re-check every claim of cert_K<K>.json from the stored data alone, in exact
rational arithmetic.  It does not import the published certificate code and uses no floating point
in any check.  Exit status 0 iff every check passes.

Usage: python3 verify_cert.py cert_K8.json
"""
import sys, os, json, math
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore as L

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg)


def fr(x):
    return Fr(x)


def pw(js):
    return {int(i): [Fr(a) for a in p] for i, p in js.items()}


def interval(js):
    return L.I(Fr(js[0]), Fr(js[1]))


def verify_constants(cj, n):
    K = {k: (interval(v) if not isinstance(v[0], list) else [interval(x) for x in v]) for k, v in cj.items()}
    check(K['pi'].lo == Fr('3.141592') and K['pi'].hi == Fr('3.141593'), "pi bounds are Mathlib's d6")
    s2 = K['sqrt2']
    check(s2.lo >= 0 and s2.lo ** 2 <= 2 <= s2.hi ** 2, "sqrt2")
    for nm, inner in (('a1', s2), ('a2', K['a1'])):
        a = K[nm]
        check(a.lo >= 0 and a.lo ** 2 <= 2 + inner.lo and a.hi ** 2 >= 2 + inner.hi, nm)
    check(K['cos_pi_8'].lo == K['a1'].lo / 2 and K['cos_pi_8'].hi == K['a1'].hi / 2, "cos(pi/8) = a1/2")
    check(K['cos_pi_4'].lo == s2.lo / 2 and K['cos_pi_4'].hi == s2.hi / 2, "cos(pi/4) = sqrt2/2")
    for nm, inner in (('sin_pi_8', s2), ('sin_pi_16', K['a1']), ('sin_pi_32', K['a2'])):
        t = K[nm]
        check(t.lo >= 0 and (2 * t.lo) ** 2 <= 2 - inner.hi and (2 * t.hi) ** 2 >= 2 - inner.lo, nm)
    sp = K['sqrt_pi']
    check(sp.lo >= 0 and sp.lo ** 2 <= K['pi'].lo and sp.hi ** 2 >= K['pi'].hi, "sqrt pi")
    fact = Fr(math.factorial(n))
    for x, nm in ((Fr(1, 16), 'G_1_16'), (Fr(1, 8), 'G_1_8'), (Fr(1, 4), 'G_1_4')):
        P = Fr(1)
        for m in range(n + 1):
            P *= x + m
        inv = int(1 / x)
        g = K[nm]
        # lower: g.lo <= n^x n!/P, i.e. (g.lo P / n!)^inv <= n
        check(g.lo > 0 and (g.lo * P / fact) ** inv <= n, nm + " lower (Bohr-Mollerup)")
        # upper: g.hi >= (n+1)^x n!/P, i.e. (g.hi P / n!)^inv >= n + 1
        check((g.hi * P / fact) ** inv >= n + 1, nm + " upper (Bohr-Mollerup)")
    for nm, val in (('G_3_4', K['pi'] * s2 / K['G_1_4']), ('G_7_8', K['pi'] / (K['sin_pi_8'] * K['G_1_8'])),
                    ('G_15_16', K['pi'] / (K['sin_pi_16'] * K['G_1_16']))):
        check(K[nm].lo <= val.lo and K[nm].hi >= val.hi, nm + " (reflection)")
    check(K['G_1_2'].lo == sp.lo and K['G_1_2'].hi == sp.hi, "Gamma(1/2) = sqrt pi")
    check(K['G_1'].lo == 1 == K['G_1'].hi, "Gamma(1) = 1")
    for k in range(16):
        for base, tab in ((2, 'pow2'), (3, 'pow3')):
            t = K[tab][k]
            check(t.lo > 0 and t.lo ** 16 <= Fr(base) ** k <= t.hi ** 16, "%s^(%d/16)" % (base, k))
    return K


PSI = {1: [Fr(1, 2), Fr(-1)], 2: [Fr(-3, 2), Fr(1)]}


def half_moments(u):
    """moments of order 0 and 1 of u over [-2,0] and over [0,2] separately."""
    left = {0: u[0]} if 0 in u else {}
    right = {i: u[i] for i in (1, 2) if i in u}
    return [L.moment(left, 0), L.moment(left, 1), L.moment(right, 0), L.moment(right, 1)]


def lb_ok(D2u, N2u, mu, Lb):
    return Fr(1, 2) - mu - 2 * Lb >= 0 and D2u * N2u <= (Fr(1, 2) - mu - 2 * Lb) ** 2


def verify_interval(r, K, Kdeg):
    da, db = fr(r['delta'][0]), fr(r['delta'][1])
    tag = "[%s, %s]" % (r['delta'][0], r['delta'][1])
    mu = fr(r['mu'])
    Psi, chi, f, f00 = pw(r['Psi']), pw(r['chi']), pw(r['f']), pw(r['f00'])
    # the shape of Psi
    want = L.pw_comb([(1, PSI), (mu, {1: [Fr(1)], 2: [Fr(1)]})])
    check(all(L.ptrim(Psi.get(i, [Fr(0)])) == L.ptrim(want.get(i, [Fr(0)])) for i in range(3)), tag + " Psi = |t-1| - 1/2 + mu on (0,2)")
    # chi in N_c: orthogonal to 1, t on each half
    check(half_moments(chi) == [0, 0, 0, 0], tag + " chi orthogonal to polynomials of degree < 2 on each half")
    for nm, u in (('chi', chi), ('f', f), ('f00', f00)):
        check(L.degree(u) <= Kdeg, tag + " degree " + nm)
    # two-fold primitives: compact support in [-2, 2] and the data at 0
    prim = {}
    for nm, u, data in (('chi', chi, (0, 0)), ('f', f, (1, -1)), ('f00', f00, (1, 0))):
        U1, e1 = L.primitive(u)
        U2, e2 = L.primitive(U1)
        check(e1 == 0 and e2 == 0, tag + " two-fold primitive of %s vanishes at 2" % nm)
        check((L.value(U2, 0), L.value(U1, 0)) == (Fr(data[0]), Fr(data[1])), tag + " data of the primitive of " + nm)
        prim[nm] = (L.l2(U2, U2), L.l2(u, u))
        key = {'chi': 'x_chi', 'f': 'V_f', 'f00': 'V_f00'}[nm]
        check(all(L.ptrim(pw(r[key]).get(i, [Fr(0)])) == L.ptrim(U2.get(i, [Fr(0)])) for i in range(3)),
              tag + " stored primitive " + key)
        check(fr(r['A_' + nm]) == prim[nm][0] and fr(r['L2_' + nm]) == prim[nm][1], tag + " A and L2 of " + nm)
    # profile regularity, from the data (not from the label): chi, f, f00 continuous (no jumps at
    # -2, 0, 1, 2) means the profiles X, V, V0 are C^2; otherwise they are C^1.  Lean needs C^2 as
    # soon as the interval reaches s >= 4 (sobM s = 2), i.e. delta_b >= 0.
    check(da < db, tag + " delta_a < delta_b")
    check(r['basis'] in ('FULL', 'C2'), tag + " known basis label")
    cont = all(row[0] == 0 for u in (chi, f, f00) for row in L.jumps(u, Kdeg))
    cls = 'C2' if cont else 'C1'
    if db >= 0:
        check(cont, tag + " chi, f, f00 continuous (C2 profiles needed for s >= 4)")
    if r['basis'] == 'C2':
        check(cont, tag + " label C2 but a jump of order 0")
    check(r.get('continuous_C2', cont) == cont, tag + " continuous_C2 flag")
    # stored primitives (for Lean, which recomputes them anyway) agree with the recomputation
    # forms
    claims = {}
    for x in (da, db):
        for nm, u, s, Kk in (('P', Psi, -x, 1), ('R', chi, x, Kdeg), ('N', f, x, Kdeg), ('N0', f00, x, Kdeg)):
            b, q, R = L.bracket(u, s, Kk)
            val, _ = L.form_interval(b, q, R, K)
            rec = [fm for fm in r['forms'] if fm['name'] == '%s(%s)' % (nm, r['delta'][0] if x == da else r['delta'][1])][0]
            cl = fr(rec['claim_upper'])
            check({str(int(d)): v for d, v in R.items()} == {k: fr(v) for k, v in rec['R'].items()}, tag + " bracket " + rec['name'])
            check(val.hi <= cl, tag + " claim " + rec['name'])
            check(val.lo > 0, tag + " positive " + rec['name'])
            # per-form metadata stored for Lean (Lean recomputes it; checked here anyway)
            b0, ng, poly = L.gamma_split(b)
            sg, j = L.cos_split(b)
            meta = dict(order=s, K=Kk, b=b, q=q, b0=b0, gamma_shift=ng, gamma_poly=poly, cos_sign=sg, cos_j=j,
                        gamma_const=L.GAMMA_B0[b0], trig_const=L.COS_J[j])
            stored = dict(order=fr(rec['order']), K=rec['K'], b=fr(rec['b']), q=fr(rec['q']), b0=fr(rec['b0']),
                          gamma_shift=rec['gamma_shift'], gamma_poly=fr(rec['gamma_poly']), cos_sign=rec['cos_sign'],
                          cos_j=rec['cos_j'], gamma_const=rec['gamma_const'], trig_const=rec['trig_const'])
            check(meta == stored, tag + " metadata " + rec['name'])
            # at delta = 0 the enclosure is one rational, which must be the exact L2 norm
            if x == 0:
                check(val.lo == val.hi == L.l2(u, u), tag + " point enclosure = L2 norm " + rec['name'])
            claims[(nm, x)] = cl
    Bc = L.l2(Psi, chi)
    check(Bc == fr(r['B']), tag + " B")
    D2u = max(claims[('P', x)] - 2 * Bc + claims[('R', x)] for x in (da, db))
    N2u = max(claims[('N', x)] for x in (da, db))
    N02u = max(claims[('N0', x)] for x in (da, db))
    check(D2u == fr(r['D2u']) and N2u == fr(r['N2u']) and N02u == fr(r['N02u']), tag + " D2u, N2u, N02u")
    LB0, F0 = fr(r['LB0']), fr(r['F0dev0'])
    check(LB0 > 0 and lb_ok(D2u, N2u, mu, LB0), tag + " LB0")
    check(D2u * N02u <= 4 * F0 * F0, tag + " F0dev0")
    # finite gaps
    Ec, eta0, LBe, F0e, c = fr(r['Ec']), fr(r['eta0']), fr(r['LBeta']), fr(r['F0eta']), fr(r['c'])
    two_db = K['pow2'][math.ceil(16 * db)].hi if db > 0 else Fr(1)       # 2^db <= 2^(ceil(16 db)/16)
    check(Ec >= (2 + db) * two_db, tag + " Ec >= sigma_max 2^max(delta,0)")
    check(-1 <= da and db <= 1 and 0 < eta0 <= 1, tag + " ranges for the finite-gap bound")
    W = {nm: 2 * prim[nm][0] + prim[nm][1] for nm in prim}
    e2 = Ec * eta0 * eta0
    check(LBe > 0 and lb_ok(D2u + e2 * W['chi'], N2u + e2 * W['f'], mu, LBe), tag + " LB at eta0")
    check((D2u + e2 * W['chi']) * (N02u + e2 * W['f00']) <= 4 * F0e * F0e, tag + " F0 at eta0")
    check(0 < c and c <= LBe / 2 and c * (Fr(1, 2) + F0e) <= 1, tag + " Lean constant c")
    # midpoint identity (exact, random test polynomials)
    import random
    rng = random.Random(1)
    H, H0 = [Fr(1), Fr(-1), Fr(1, 4)], [Fr(1), Fr(0), Fr(-3, 4), Fr(1, 4)]
    bump = L.pmul(L.pmul([Fr(0), Fr(0), Fr(1)], [Fr(-2), Fr(1)]), [Fr(-2), Fr(1)])
    okm = True
    for _ in range(10):
        rr = [Fr(rng.randint(-30, 30), rng.randint(1, 9)) for _ in range(rng.randint(1, 5))]
        for base, C0, Lp in ((H, Fr(1, 4), mu / 2), (H0, Fr(1, 2), Fr(0))):
            g = L.padd(base, L.pmul(bump, rr))
            g2 = L.pderiv(g, 2)
            rhs = C0 - Lp + Fr(1, 2) * sum(L.pint(L.pmul(Psi.get(i, [Fr(0)]), g2), a, b)
                                           for i, (a, b) in enumerate(L.PIECES) if a >= 0)
            okm = okm and (L.peval(g, 1) == rhs)
    check(okm, tag + " midpoint identity")
    return dict(tag=tag, s=(4 + 2 * da, 4 + 2 * db), mu=mu, LB0=LB0, F0=F0, eta0=eta0, LBe=LBe, F0e=F0e, c=c,
                D2u=D2u, N2u=N2u, cls=cls)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_K8.json')
    cert = json.load(open(path))
    K = verify_constants(cert['constants'], cert['bohr_mollerup_n'])
    rows = [verify_interval(r, K, cert['K']) for r in cert['intervals']]
    # coverage of (3, 5]
    rows.sort(key=lambda x: x['s'][0])
    check(rows[0]['s'][0] <= 3 and rows[-1]['s'][1] >= 5, "coverage of the ends")
    check(all(a['s'][1] == b['s'][0] for a, b in zip(rows, rows[1:])), "consecutive intervals")
    print("| s-interval | profiles (verified) | mu | g(1) >= (eta -> 0) | abs(F0 - 1/2) <= | eta0 | g(1) >= (eta <= eta0) | abs(F0 - 1/2) <= | c |")
    print("|---|---|---|---|---|---|---|---|---|")
    for x in rows:
        print("| [%s, %s] | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            x['s'][0], x['s'][1], x['cls'], x['mu'], float(x['LB0']), float(x['F0']),
            x['eta0'], float(x['LBe']), float(x['F0e']), float(x['c'])))
    print("minimum c:", float(min(x['c'] for x in rows)), " minimum eta0:", min(x['eta0'] for x in rows))
    print("ALL CHECKS PASSED" if not FAILS else "%d CHECKS FAILED" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
