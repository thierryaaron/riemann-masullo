"""Verifier for cert_hj_exact.json (LineCapHigherJetBound on 5 < s <= 9 with no special constants).
Exact rational arithmetic only; no floating point in any check.  Exit status 0 iff every check passes.

For each cap size m: one interval delta in [-1, 1] (s in [2m - 2, 2m + 2]).  Every form is checked two
ways: by Lemma C.1 at the integer orders +-1 (Gamma(b) a factorial, cos(pi b/2) = +-1) and directly
as |u'|^2 (order 1, u continuous) or |U_1|^2 (order -1, U_1 the primitive, compactly supported).

Usage: python3 verify_hj_exact.py [cert_hj_exact.json]
"""
import sys, os, json, math, random
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore_high as H
import lfcore as L
import certcore as CC

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg, flush=True)
    return cond


def pw(js):
    return {int(i): [Fr(a) for a in p] for i, p in js.items()}


def deriv_pw(u):
    return {i: L.pderiv(p) for i, p in u.items()}


def up(x, nd=6):
    """Decimal string of a number >= x (rounded up, exact)."""
    q = L.dec_ceil(x, nd)
    n = q.numerator * 10 ** nd // q.denominator
    return "%d.%0*d" % (n // 10 ** nd, nd, n % 10 ** nd)


def direct(u, s):
    if s == 1:
        return L.l2(deriv_pw(u), deriv_pw(u))
    U, e = L.primitive(u)
    assert e == 0
    return L.l2(U, U)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_hj_exact.json')
    cert = json.load(open(path))
    Kc = H.build_constants(2, 2, 30)[0]          # only Gamma(1) = 1 and cos(k pi) = +-1 are used
    ms = sorted(r['m'] for r in cert['intervals'])
    check(ms == [3, 4], "exactly one interval for each cap size m = 3 (5 < s <= 7) and m = 4 (7 < s <= 9); found m = %s" % ms)
    print("Upper bounds rounded up to 6 decimals. The finite-gap constants are derived for delta <= 1/2, so the rows cover s in (2m - 1, 2m + 1];")
    print("the eta -> 0 bound holds on all of delta in [-1, 1] by convexity.")
    print("| m | s covered | delta-interval | K | profiles | abs g_k(1) <= (eta -> 0) | eta0 | abs g_k(1) <= (eta <= eta0) | Lean C |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in cert['intervals']:
        m = r['m']
        tag = "m=%d" % m
        da, db = Fr(r['delta'][0]), Fr(r['delta'][1])
        check(da == -1 and db == 1, tag + " the interval is [-1, 1] (contains (-1/2, 1/2], i.e. s in (2m - 1, 2m + 1])")
        Kd = r['K']
        dat, dat0, datk = CC.data_vectors(m)
        ks = sorted(datk)
        Psi, chi = pw(r['Psi']), pw(r['chi'])
        fk = {k: pw(r['fk'][str(k)]) for k in ks}
        try:
            q = CC.shift_poly(Psi, m)
            check(L.ptrim(L.padd(q, CC.proj_km(m))) == L.ptrim([Fr(a) for a in r['p']]), tag + " stored shift p")
        except ValueError as ex:
            check(False, tag + " Psi: " + str(ex))
        v0, v2 = L.value(Psi, 0, side='+'), L.value(Psi, 2, side='-')
        check(v0 == 0 and v2 == 0, tag + " Psi continuous (Psi(0+) = Psi(2-) = 0), as the order 1 needs")
        check(sum(L.pint(Psi[i], *L.PIECES[i]) for i in Psi) == 0, tag + " Psi of mean zero, as the order -1 needs")
        check(all(v == 0 for v in CC.half_moments(chi, m)), tag + " chi orthogonal to polynomials of degree < m on each half")
        prim = {}
        for nm, u, want in [('chi', chi, [0] * m)] + [('f%d' % k, fk[k], datk[k]) for k in ks]:
            check(L.degree(u) <= Kd, tag + " degree of " + nm)
            okp, A2, L2, Am, prims = CC.primitive_norms(u, m)
            check(okp, tag + " primitives of %s have support in [-2, 2]" % nm)
            check([L.value(prims[m - 1 - j], 0) for j in range(m)] == [Fr(x) for x in want], tag + " jets at 0 of the primitive of " + nm)
            A1 = L.l2(prims[0], prims[0])
            st = r['prim'][nm]
            check(Fr(st['A1']) == A1 and Fr(st['A2']) == A2 and Fr(st['L2']) == L2 and Fr(st['Am']) == Am, tag + " stored norms of " + nm)
            prim[nm] = (A1, A2, L2, Am)
        cont = all(row[0] == 0 for u in [chi] + [fk[k] for k in ks] for row in L.jumps(u, Kd))
        check(cont and r['profiles'] == "C%d" % m, tag + " chi and the competitors are continuous: profiles C^m")
        funs = {'P': (Psi, m - 1, -1), 'R': (chi, Kd, 1)}
        for k in ks:
            funs['N%d' % k] = (fk[k], Kd, 1)
        recs = {fm['name']: fm for fm in r['forms']}
        val = {}
        for x in (da, db):
            xs = r['delta'][0] if x == da else r['delta'][1]
            for nm, (u, Kk, sg) in funs.items():
                s = sg * x
                name = '%s(%s)' % (nm, xs)
                fm = recs[name]
                b, qq, R = L.bracket(u, s, Kk)
                check({str(int(d)): v for d, v in R.items()} == {kk: Fr(v) for kk, v in fm['R'].items()}, tag + " bracket " + name)
                A, e, xp = CC.split_form(b, qq, R, Kc)[:3]
                v = CC.form_value(A, e, xp, Kc)
                check(e == 0 and v.lo == v.hi, tag + " %s is a rational" % name)
                check(v.lo == direct(u, s), tag + " %s equals the direct L2 value (|u'|^2 or |U_1|^2)" % name)
                check(v.hi == Fr(fm['claim_upper']), tag + " stored value of " + name)
                val[(nm, x)] = v.hi
        Bc = L.l2(Psi, chi)
        check(Bc == Fr(r['B']), tag + " B")
        D2 = {x: val[('P', x)] - 2 * Bc + val[('R', x)] for x in (da, db)}
        check(all(D2[x] == Fr(r['D2'][r['delta'][0] if x == da else r['delta'][1]]) for x in (da, db)), tag + " D2")
        check(all(D2[x] >= 0 for x in D2), tag + " D2 >= 0")
        Dbar = max(D2.values())
        ck = {k: CC.const_of(Psi, datk[k], m) for k in ks}
        check(all(ck[k] == Fr(r['const_k'][str(k)]) for k in ks), tag + " constants C_k - L(p, e_k)")
        check(CC.midpoint_identity_check(Psi, m, random.Random(5 + m), trials=4), tag + " midpoint identity")
        Nkbar = {k: max(val[('N%d' % k, x)] for x in (da, db)) for k in ks}
        absb = lambda c, X, G: G >= abs(c) and X <= (G - abs(c)) ** 2
        for k in ks:
            check(absb(ck[k], Dbar * Nkbar[k], Fr(r['Gk_0'][str(k)])), tag + " |g_%d(1)| at eta -> 0" % k)
        Ec = Fr(r['Ec'])
        base = (m + Fr(1, 2)) * Fr(2) ** (m - 2)            # sigma 2^(sigma - 2) <= base sqrt 2 for sigma <= m + 1/2
        check(Ec >= 0 and Ec * Ec >= 2 * base * base, tag + " Ec >= (m + 1/2) 2^(m - 3/2)")
        Qbar = {'chi': max(val[('R', x)] for x in (da, db))}
        Qbar.update({'f%d' % k: Nkbar[k] for k in ks})
        W = {}
        for nm, (A1, A2, L2, Am) in prim.items():
            mode = r['prim'][nm]['gap_mode']
            W[nm] = A2 + Qbar[nm] + Am if mode == 'Q' else A2 + A1 + Fr(1, 2) * L2 + Am
            check(W[nm] == Fr(r['prim'][nm]['W']), tag + " finite-gap weight of " + nm)
        for es, row in r['eta_table'].items():
            eta0 = Fr(es)
            check(0 < eta0 <= 1, tag + " 0 < eta0 <= 1")
            e2 = Ec * eta0 * eta0
            Cmax = Fr(0)
            for k in ks:
                G = Fr(row['Gketa'][str(k)])
                check(absb(ck[k], (Dbar + e2 * W['chi']) * (Nkbar[k] + e2 * W['f%d' % k]), G), tag + " |g_%d(1)| at eta <= %s" % (k, es))
                Ck = Fr(row['C_hj'][str(k)])
                check(Ck * 2 ** k >= G, tag + " Lean C_%d at eta0 = %s" % (k, es))
                Cmax = max(Cmax, Ck)
            check(Fr(row['C']) == Cmax, tag + " Lean C = max_k C_k at eta0 = %s" % es)
            print("| %d | (%d, %d] | [-1, 1] | %d | C%d | %s | %s | %s | %s |" % (
                m, 2 * m - 1, 2 * m + 1, Kd, m, ", ".join("k=%d: %s" % (k, up(Fr(r['Gk_0'][str(k)]))) for k in ks), es,
                ", ".join("k=%d: %s" % (k, up(Fr(row['Gketa'][str(k)]))) for k in ks), up(Fr(row['C']))))
    print("ALL CHECKS PASSED" if not FAILS else "%d CHECKS FAILED" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
