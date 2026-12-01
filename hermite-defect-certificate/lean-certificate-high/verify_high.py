"""Verifier for cert_m3.json and cert_m4.json: re-checks every claim from the stored data alone, in
exact rational arithmetic.  It does not import the published certificate code or opt_high.py and uses
no floating point in any check.  Exit status 0 iff every check passes.

It shares lfcore.py (verbatim copy of ../stage0/lfcore.py), lfcore_high.py and certcore.py with the
generator; the independent checks of those are crosscheck_fourier_high.py (Fourier quadrature) and
the arb values stored by the generator.

Usage: python3 verify_high.py cert_m3.json [cert_m4.json ...]
"""
import sys, os, json, math, random
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore_high as H
import lfcore as L
import certcore as CC
from lfcore import I

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg, flush=True)
    return cond


def pw(js):
    return {int(i): [Fr(a) for a in p] for i, p in js.items()}


def verify_constants(cj, n):
    # the Bohr-Mollerup checks below use 256^x (as 2^(8x)) and 257^x (the chain of 257): n must be 256
    check(n == 256, "Bohr-Mollerup index n = 256 (the sandwich uses n^x = 256^x and (n+1)^x = 257^x)")
    K = H.constants_from_json(cj)
    J = K['J']
    check(K['pi'].lo == Fr('3.141592') and K['pi'].hi == Fr('3.141593'), "pi bounds are Mathlib's d6")
    for d in (2, 3, 257):
        ch = K['root_%d' % d]
        check(ch[0].lo == d == ch[0].hi, "root_%d[0]" % d)
        for i in range(1, len(ch)):
            check(ch[i].lo >= 0 and ch[i].lo ** 2 <= ch[i - 1].lo and ch[i].hi ** 2 >= ch[i - 1].hi, "root_%d[%d]" % (d, i))
    s2a = K['s2a']
    check(s2a[0].lo == 0 == s2a[0].hi, "sqrtTwoAddSeries 0 0 = 0")
    for i in range(1, len(s2a)):
        check(s2a[i].lo >= 0 and s2a[i].lo ** 2 <= 2 + s2a[i - 1].lo and s2a[i].hi ** 2 >= 2 + s2a[i - 1].hi, "sqrtTwoAddSeries %d" % i)
    for i, v in K['cos_pi_2pow'].items():
        check(v.lo == s2a[i - 1].lo / 2 and v.hi == s2a[i - 1].hi / 2, "cos(pi/2^%d) = sqrtTwoAddSeries 0 %d / 2" % (i, i - 1))
    for i, v in K['sin_pi_2pow'].items():
        a = s2a[i - 2]
        check(v.lo >= 0 and (2 * v.lo) ** 2 <= 2 - a.hi and (2 * v.hi) ** 2 >= 2 - a.lo, "sin(pi/2^%d)" % i)
    sp = K['sqrt_pi']
    check(sp.lo >= 0 and sp.lo ** 2 <= K['pi'].lo and sp.hi ** 2 >= K['pi'].hi, "sqrt pi")
    G = K['Gamma']
    check(G[Fr(1)].lo == 1 == G[Fr(1)].hi, "Gamma(1) = 1")
    check(G[Fr(1, 2)].lo == sp.lo and G[Fr(1, 2)].hi == sp.hi, "Gamma(1/2) = sqrt pi")
    fact = Fr(math.factorial(n))
    prims = sorted(x for x in G if x < Fr(1, 2))
    for x in prims:
        i = int(math.log2(x.denominator))
        check(x == Fr(1, 2 ** i) and i >= 2, "primary Gamma point %s" % x)
        P = Fr(1)
        for k in range(n + 1):
            P *= x + k
        e = 8 * x
        if e.denominator == 1:
            nx_lo = Fr(2) ** int(e)
        else:
            j = int(math.log2(e.denominator))
            check(e == Fr(1, 2 ** j), "8x = 2^-j")
            nx_lo = K['root_2'][j].lo                # <= 2^(2^-j) = 256^x by the verified chain
        up = K['root_257'][i].hi                     # >= 257^(2^-i) = 257^x
        check(G[x].lo > 0 and G[x].lo <= nx_lo * fact / P, "Gamma(%s) lower (Bohr-Mollerup at n = %d)" % (x, n))
        check(G[x].hi >= up * fact / P, "Gamma(%s) upper (Bohr-Mollerup at n = %d)" % (x, n))
        refl = K['pi'] / (K['sin_pi_2pow'][i] * G[x])
        check(1 - x in G and G[1 - x].lo <= refl.lo and G[1 - x].hi >= refl.hi, "Gamma(%s) (reflection)" % (1 - x))
    check(set(G) == set(prims) | {1 - x for x in prims} | {Fr(1, 2), Fr(1)}, "Gamma table has only the listed points")
    return K


def S(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def dn(x, nd=6):
    """Decimal string of a number <= x (rounded down, exact)."""
    q = L.dec_floor(x, nd)
    return "%s%d.%0*d" % ("-" if q < 0 else "", abs(q.numerator * 10 ** nd // q.denominator) // 10 ** nd, nd,
                          abs(q.numerator * 10 ** nd // q.denominator) % 10 ** nd)


def up(x, nd=6):
    """Decimal string of a number >= x (rounded up, exact)."""
    q = L.dec_ceil(x, nd)
    return "%s%d.%0*d" % ("-" if q < 0 else "", abs(q.numerator * 10 ** nd // q.denominator) // 10 ** nd, nd,
                          abs(q.numerator * 10 ** nd // q.denominator) % 10 ** nd)


def covered_segments(rows, m):
    segs = []
    for r in rows:
        lo, hi = r['sa'], r['sb']
        if r['cls'] < m:                          # profiles C^(m-1): only s < 2m (sobM s <= m - 1)
            segs.append((lo, min(hi, Fr(2 * m)), min(hi, Fr(2 * m)) == Fr(2 * m)))   # (lo, hi, hi_open)
        else:
            segs.append((lo, hi, False))
    return segs


def covers_all(segs, a, b):
    """Is every s in (a, b] in some segment [lo, hi] (or [lo, hi) when hi_open)?"""
    pts = sorted({a, b} | {x for s in segs for x in s[:2] if a <= x <= b})
    test = [p for p in pts if p > a] + [(p + q) / 2 for p, q in zip(pts, pts[1:])]
    inside = lambda x, s: s[0] <= x and (x < s[1] or (x == s[1] and not s[2]))
    bad = [x for x in test if a < x <= b and not any(inside(x, s) for s in segs)]
    return bad


def verify_interval(r, K, m, rng):
    da, db = Fr(r['delta'][0]), Fr(r['delta'][1])
    tag = "m=%d [%s, %s]" % (m, r['delta'][0], r['delta'][1])
    check(da < db, tag + " delta_a < delta_b")
    check(-1 <= da and db <= 1 and m + da - 1 >= 1, tag + " delta in [-1, 1] and sigma - 1 >= 1 (finite-gap bound)")
    sa, sb = 2 * m + 2 * da, 2 * m + 2 * db
    Kd = r['K']
    dat, dat0, datk = CC.data_vectors(m)
    ks = sorted(datk)
    Psi, chi, f, f00 = pw(r['Psi']), pw(r['chi']), pw(r['f']), pw(r['f00'])
    fk = {k: pw(r['fk'][str(k)]) for k in ks}
    t = Fr(r['t'])
    check(t > 0, tag + " t > 0")
    # Psi = k_m + q on (0, 2), q a polynomial of degree < m; the stored shift p = q + Proj k_m
    try:
        q = CC.shift_poly(Psi, m)
        P = CC.proj_km(m)
        pst = [Fr(a) for a in r['p']]
        check(L.ptrim(L.padd(q, P)) == L.ptrim(pst), tag + " stored shift p = Psi - psi_m")
    except ValueError as ex:
        check(False, tag + " Psi: " + str(ex))
    # the constraints that Psi satisfies, computed from Psi: 'cont' (Psi(0+) = Psi(2-) = 0), 'mean0' (int Psi = 0)
    v0, v2 = L.value(Psi, 0, side='+'), L.value(Psi, 2, side='-')
    mean = sum(L.pint(Psi[i], *L.PIECES[i]) for i in Psi)
    holds = [nm for nm, ok in (('cont', v0 == 0 and v2 == 0), ('mean0', mean == 0)) if ok]
    check(set(r['constraints']) <= set(holds), tag + " the stored (imposed) constraints of Psi hold (computed: %s)" % (holds or 'none'))
    check(da > Fr(-1, 2) or 'cont' in holds, tag + " Psi continuous, as the order -delta_a >= 1/2 needs")
    check(db < Fr(1, 2) or 'mean0' in holds, tag + " Psi of mean zero, as the order -delta_b <= -1/2 needs")
    # chi in N_c: orthogonal to 1, t, ..., t^(m-1) on [-2, 0] and on [0, 2]
    check(all(v == 0 for v in CC.half_moments(chi, m)), tag + " chi orthogonal to polynomials of degree < m on each half")
    for nm, u in [('chi', chi), ('f', f), ('f00', f00)] + [('f%d' % k, fk[k]) for k in ks]:
        check(L.degree(u) <= Kd, tag + " degree of " + nm)
    # m-fold primitives: compact support in [-2, 2] and the data at 0
    prim = {}
    for nm, u, want in [('chi', chi, [0] * m), ('f', f, dat), ('f00', f00, dat0)] + [('f%d' % k, fk[k], datk[k]) for k in ks]:
        okp, A2, L2, Am, prims = CC.primitive_norms(u, m)
        check(okp, tag + " m-fold primitive of %s has support in [-2, 2]" % nm)
        data = [L.value(prims[m - 1 - j], 0) for j in range(m)]
        check(data == [Fr(x) for x in want], tag + " jets at 0 of the primitive of " + nm)
        A1 = L.l2(prims[0], prims[0])
        st = r['prim'][nm]
        check(Fr(st['A1']) == A1 and Fr(st['A2']) == A2 and Fr(st['L2']) == L2 and Fr(st['Am']) == Am, tag + " stored norms of primitives of " + nm)
        prim[nm] = (A1, A2, L2, Am)
    # regularity from the data: continuous chi and competitors -> profiles C^m, else C^(m-1)
    cont = all(row[0] == 0 for u in [chi, f, f00] + [fk[k] for k in ks] for row in L.jumps(u, Kd))
    cls = m if cont else m - 1
    check(r['profiles'] == "C%d" % cls, tag + " stored regularity class agrees with the data")
    check((r['kind'] == 'CONT') == cont, tag + " basis label agrees with the data")
    # forms
    funs = {'P': (Psi, m - 1, -1), 'R': (chi, Kd, 1), 'N': (f, Kd, 1), 'N0': (f00, Kd, 1)}
    for k in ks:
        funs['N%d' % k] = (fk[k], Kd, 1)
    recs = {fm['name']: fm for fm in r['forms']}
    claims, trip = {}, {}
    for x in (da, db):
        xs = r['delta'][0] if x == da else r['delta'][1]
        for nm, (u, Kk, sg) in funs.items():
            s = sg * x
            name = '%s(%s)' % (nm, xs)
            if not check(name in recs, tag + " form record " + name):
                continue
            fm = recs[name]
            try:
                b, qq, R = L.bracket(u, s, Kk)          # includes the checks (H), (L) and deg <= K
            except Exception as ex:
                check(False, tag + " %s: %s" % (name, ex))
                continue
            check({str(int(d)): v for d, v in R.items()} == {kk: Fr(v) for kk, v in fm['R'].items()}, tag + " bracket " + name)
            b0, nsh, poly = H.gamma_split(b)
            sign, ckind, ci = H.cos_split(b, K['J'])
            check(Fr(fm['order']) == s and fm['K'] == Kk and Fr(fm['b']) == b and Fr(fm['q']) == qq and Fr(fm['b0']) == b0
                  and fm['gamma_shift'] == nsh and Fr(fm['gamma_poly']) == poly and fm['cos'] == [sign, ckind, ci],
                  tag + " stored metadata of " + name)
            A, e, xp = CC.split_form(b, qq, R, K)[:3]
            check(fm['gamma_exp'] == e and (fm['gamma_primary'] is None) == (xp is None) and
                  (xp is None or Fr(fm['gamma_primary']) == xp), tag + " Gamma factor of " + name)
            val = CC.form_value(A, e, xp, K)
            cl = Fr(fm['claim_upper'])
            check(val.lo > 0 and val.hi <= cl, tag + " claim " + name)
            lo_s, hi_s = (float(v) for v in fm['enclosure'])
            check(abs(lo_s - float(val.lo)) <= 1e-12 * abs(float(val.lo)) and abs(hi_s - float(val.hi)) <= 1e-12 * abs(float(val.hi)),
                  tag + " stored enclosure of " + name)
            if s == 0:
                check(val.lo == val.hi == L.l2(u, u), tag + " %s at order 0 equals the L2 norm" % name)
            claims[(nm, x)] = cl
            trip[(nm, x)] = (A, e, xp)
    Bc = L.l2(Psi, chi)
    check(Bc == Fr(r['B']), tag + " B = <Psi, chi>")
    D2 = {}
    for x in (da, db):
        xs = r['delta'][0] if x == da else r['delta'][1]
        D2[x] = Fr(r['D2'][xs])
        check(CC.d2_upper(trip[('P', x)], trip[('R', x)], Bc, K) <= D2[x], tag + " D2(%s) (correlated Gamma)" % xs)
    Cbar = max(t * D2[x] + claims[('N', x)] / t for x in (da, db))
    check(Cbar == Fr(r['Cbar']), tag + " Cbar = max_x (t D2 + N / t)")
    cdef, c0 = CC.const_of(Psi, dat, m), CC.const_of(Psi, dat0, m)
    ck = {k: CC.const_of(Psi, datk[k], m) for k in ks}
    check(cdef == Fr(r['const_def']) and c0 == Fr(r['const_0']) and all(ck[k] == Fr(r['const_k'][str(k)]) for k in ks), tag + " constants of the identity")
    check(CC.midpoint_identity_check(Psi, m, rng, trials=4), tag + " midpoint identity (exact, random polynomials)")
    LB0 = Fr(r['LB0'])
    check(LB0 > 0 and cdef - Cbar / 2 >= LB0, tag + " LB0: g(1) >= const - (t D2 + N / t) / 2 at eta -> 0")
    Dbar = max(D2.values())
    N0bar = max(claims[('N0', x)] for x in (da, db))
    Nkbar = {k: max(claims[('N%d' % k, x)] for x in (da, db)) for k in ks}
    absb = lambda c, X, G: G >= abs(c) and X <= (G - abs(c)) ** 2
    check(absb(c0, Dbar * N0bar, Fr(r['F0_0'])), tag + " |g0(1)| at eta -> 0")
    for k in ks:
        check(absb(ck[k], Dbar * Nkbar[k], Fr(r['Gk_0'][str(k)])), tag + " |g_%d(1)| at eta -> 0" % k)
    # finite gaps: E(u) <= Ec eta^2 (|U_2|^2 + Q(u, delta) + |U_m|^2) for 0 < eta <= 1
    Ec, eta0 = Fr(r['Ec']), Fr(r['eta0'])
    dtop = min(db, Fr(1, 2))
    two = H.pow_interval(2, Fr(math.ceil(dtop * 2 ** K['J']), 2 ** K['J']), K).hi if dtop > 0 else Fr(1)   # 2^dtop <= 2^(dtop rounded up)
    check(Ec >= (m + dtop) * Fr(2) ** (m - 2) * two, tag + " Ec >= sigma_max 2^(sigma_max - 2)")
    check(0 < eta0 <= 1, tag + " 0 < eta0 <= 1")
    Qbar = {'chi': max(claims[('R', x)] for x in (da, db)), 'f': max(claims[('N', x)] for x in (da, db)), 'f00': N0bar}
    Qbar.update({'f%d' % k: Nkbar[k] for k in ks})
    W = {}
    for nm in prim:
        A1, A2, L2, Am = prim[nm]
        mode = r['prim'][nm]['gap_mode']
        W[nm] = A2 + Qbar[nm] + Am if mode == 'Q' else A2 + A1 + max(db, Fr(0)) * L2 + Am
        check(mode in ('Q', 'H') and W[nm] == Fr(r['prim'][nm]['W']), tag + " finite-gap weight of " + nm)
    e2 = Ec * eta0 * eta0
    LBe, F0e, c = Fr(r['LBeta']), Fr(r['F0eta']), Fr(r['c'])
    check(LBe > 0 and cdef - (Cbar + e2 * (t * W['chi'] + W['f'] / t)) / 2 >= LBe, tag + " LB at eta <= eta0")
    check(absb(c0, (Dbar + e2 * W['chi']) * (N0bar + e2 * W['f00']), F0e), tag + " |g0(1)| at eta <= eta0")
    Ge = {}
    for k in ks:
        Ge[k] = Fr(r['Gketa'][str(k)])
        check(absb(ck[k], (Dbar + e2 * W['chi']) * (Nkbar[k] + e2 * W['f%d' % k]), Ge[k]), tag + " |g_%d(1)| at eta <= eta0" % k)
        check(Fr(r['C_hj'][str(k)]) * 2 ** k >= Ge[k], tag + " Lean constant C for k = %d" % k)
    check(0 < c and c <= LBe / 2 and c * F0e <= 1, tag + " Lean constant c (c <= LB/2, 1/c >= |F0(m)|)")
    return dict(tag=tag, sa=sa, sb=sb, cls=cls, K=Kd, kind=r['kind'], cons=holds, LB0=LB0, F0=Fr(r['F0_0']),
                eta0=eta0, LBe=LBe, F0e=F0e, c=c, Gke=Ge, Chj={k: Fr(r['C_hj'][str(k)]) for k in ks}, delta=(da, db))


def main():
    paths = sys.argv[1:] or [os.path.join(HERE, 'cert_m3.json'), os.path.join(HERE, 'cert_m4.json')]
    for path in paths:
        cert = json.load(open(path))
        m = cert['m']
        print("=== %s (cap size m = %d, %d < s <= %d)" % (os.path.basename(path), m, 2 * m - 1, 2 * m + 1), flush=True)
        K = verify_constants(cert['constants'], cert['bohr_mollerup_n'])
        rng = random.Random(1000 + m)
        rows = []
        for r in cert['intervals']:
            if not check(not r.get('failed'), "m=%d [%s, %s] is a failed interval" % (m, r['delta'][0], r['delta'][1])):
                continue
            rows.append(verify_interval(r, K, m, rng))
        rows.sort(key=lambda x: x['sa'])
        bad = covers_all(covered_segments(rows, m), Fr(2 * m - 1), Fr(2 * m + 1))
        check(not bad, "m=%d: every s in (%d, %d] is covered with profiles of the class sobM s needs (uncovered: %s)" % (m, 2 * m - 1, 2 * m + 1, [str(x) for x in bad]))
        ks = sorted(rows[0]['Gke']) if rows else []
        sub = {2: '\u2082', 3: '\u2083'}
        print("Table (README section 4 format; lower bounds, eta0 and c rounded down, upper bounds and C rounded up, 6 decimals;")
        print("the Psi column is computed from Psi; 'covers' is computed from delta and the regularity class):")
        print()
        print("| s-interval | covers | K | profiles | \u03a8 | g(1) \u2265 (\u03b7 \u2192 0) | \\|g\u2080(1)\\| \u2264 (\u03b7 \u2192 0) | \u03b7\u2080 | "
              "g(1) \u2265 (\u03b7 \u2264 \u03b7\u2080) | \\|g\u2080(1)\\| \u2264 (\u03b7 \u2264 \u03b7\u2080) | c | " +
              " | ".join("\\|g%s(1)\\| \u2264 (\u03b7 \u2264 \u03b7\u2080) | C%s" % (sub[k], sub[k]) for k in ks) + " |")
        print("|" + "---|" * (11 + 2 * len(ks)))
        sup = {2: '\u00b2', 3: '\u00b3', 4: '\u2074'}
        for x in rows:
            lo, hi = max(x['sa'], Fr(2 * m - 1)), min(x['sb'], Fr(2 * m + 1))
            hi_open = x['cls'] < m and hi >= 2 * m
            if hi_open:
                hi = Fr(2 * m)
            cov = "all" if (lo == x['sa'] and hi == x['sb'] and not hi_open) else "%s%s, %s%s" % (
                "(" if lo == 2 * m - 1 else "[", S(lo), S(hi), ")" if hi_open else "]")
            print("| [%s, %s] | %s | %d | C%s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                S(x['sa']), S(x['sb']), cov, x['K'], sup[x['cls']], ', '.join(x['cons']) or 'free',
                dn(x['LB0']), up(x['F0']), S(x['eta0']), dn(x['LBe']), up(x['F0e']), dn(x['c']),
                " | ".join("%s | %s" % (up(x['Gke'][k]), up(x['Chj'][k])) for k in ks)))
        print()
        if rows:
            print("m = %d uniform over (%d, %d]: c = %s (%s), eta0 = %s; higher jets: C = %s, eta0 = %s" % (
                m, 2 * m - 1, 2 * m + 1, S(min(x['c'] for x in rows)), dn(min(x['c'] for x in rows)), S(min(x['eta0'] for x in rows)),
                {k: up(max(x['Chj'][k] for x in rows)) for k in ks}, S(min(x['eta0'] for x in rows))))
    print("ALL CHECKS PASSED" if not FAILS else "%d CHECKS FAILED" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
