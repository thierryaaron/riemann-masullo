"""Verifier for cert_exact_K<K>.json (integer orders and Hoelder interpolation near s = 4), from the
stored data alone, in exact rational arithmetic.  Exit status 0 iff every check passes.

Usage: python3 verify_exact.py cert_exact_K8.json
"""
import sys, os, json, math, random
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore as L
from verify_cert import check, FAILS, pw, half_moments, lb_ok, PSI


def deriv(u):
    return {i: L.ptrim(L.pderiv(p)) for i, p in u.items()}


def main():
    cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'cert_exact_K8.json')))
    Kdeg, DEN = cert['K'], cert['endpoint_denominator']
    K, _ = L.build_constants()
    for k in range(16):
        t = K['pow2'][k]
        check(t.lo > 0 and t.lo ** 16 <= Fr(2) ** k <= t.hi ** 16, "2^(%d/16)" % k)
    rows = []
    for r in cert['intervals']:
        da, db = Fr(r['delta'][0]), Fr(r['delta'][1])
        tag = "[%s, %s]" % tuple(r['delta'])
        check(0 <= da < db <= 1, tag + " 0 <= da < db <= 1 (Hoelder range)")
        Psi, chi, f, f00 = pw(r['Psi']), pw(r['chi']), pw(r['f']), pw(r['f00'])
        check(all(L.ptrim(Psi.get(i, [Fr(0)])) == L.ptrim(PSI.get(i, [Fr(0)])) for i in range(3)), tag + " Psi = |t-1| - 1/2 on (0,2)")
        check(L.moment(Psi, 0) == 0, tag + " Psi has mean zero")
        check(half_moments(chi) == [0, 0, 0, 0], tag + " chi in N_c")
        for nm, u in (('chi', chi), ('f', f), ('f00', f00)):
            check(L.degree(u) <= Kdeg, tag + " degree " + nm)
            check(all(row[0] == 0 for row in L.jumps(u, Kdeg)), tag + " %s continuous" % nm)
        prim = {}
        for nm, u, data in (('chi', chi, (0, 0)), ('f', f, (1, -1)), ('f00', f00, (1, 0))):
            U1, e1 = L.primitive(u); U2, e2 = L.primitive(U1)
            check(e1 == 0 and e2 == 0, tag + " compact two-fold primitive of " + nm)
            check((L.value(U2, 0), L.value(U1, 0)) == (Fr(data[0]), Fr(data[1])), tag + " data of " + nm)
            prim[nm] = 2 * L.l2(U2, U2) + L.l2(u, u)
            check(Fr(r['A_' + nm]) == L.l2(U2, U2) and Fr(r['L2_' + nm]) == L.l2(u, u), tag + " A, L2 of " + nm)
        P1, e = L.primitive(Psi)
        pairs = dict(P=(L.l2(Psi, Psi), L.l2(P1, P1)), R=(L.l2(chi, chi), L.l2(deriv(chi), deriv(chi))),
                     N=(L.l2(f, f), L.l2(deriv(f), deriv(f))), N0=(L.l2(f00, f00), L.l2(deriv(f00), deriv(f00))))
        check({k: [Fr(a), Fr(b)] for k, (a, b) in r['l2_pairs'].items()} == {k: [a, b] for k, (a, b) in pairs.items()}, tag + " L2 pairs")
        ends = {}
        for x in (da, db):
            e = {k: Fr(v) for k, v in r['endpoint_upper'][str(x) if x.denominator != 1 else str(x.numerator)].items()}
            for k, (a, b) in pairs.items():
                if x == 0:
                    check(e[k] >= a, tag + " %s at 0" % k)
                else:
                    j = x * DEN
                    check(j.denominator == 1, tag + " endpoint on the grid")
                    j = int(j)
                    check(e[k] > 0 and e[k] ** DEN >= a ** (DEN - j) * b ** j, tag + " Hoelder bound %s at %s" % (k, x))
            ends[x] = e
        Bc = L.l2(Psi, chi)
        check(Bc == Fr(r['B']), tag + " B")
        D2u = max(v['P'] - 2 * Bc + v['R'] for v in ends.values())
        N2u = max(v['N'] for v in ends.values())
        N02u = max(v['N0'] for v in ends.values())
        check(D2u <= Fr(r['D2u']) and N2u <= Fr(r['N2u']) and N02u <= Fr(r['N02u']), tag + " D2u, N2u, N02u")
        D2u, N2u, N02u = Fr(r['D2u']), Fr(r['N2u']), Fr(r['N02u'])
        LB0, F0 = Fr(r['LB0']), Fr(r['F0dev0'])
        check(LB0 > 0 and lb_ok(D2u, N2u, Fr(0), LB0), tag + " LB0")
        check(D2u * N02u <= 4 * F0 * F0, tag + " F0dev0")
        Ec, eta0, LBe, F0e, c = (Fr(r[k]) for k in ('Ec', 'eta0', 'LBeta', 'F0eta', 'c'))
        check(Ec >= (2 + db) * K['pow2'][math.ceil(16 * db)].hi, tag + " Ec")
        check(0 < eta0 <= 1, tag + " eta0 in (0, 1]")
        e2 = Ec * eta0 * eta0
        check(LBe > 0 and lb_ok(D2u + e2 * prim['chi'], N2u + e2 * prim['f'], Fr(0), LBe), tag + " LB at eta0")
        check((D2u + e2 * prim['chi']) * (N02u + e2 * prim['f00']) <= 4 * F0e * F0e, tag + " F0 at eta0")
        check(0 < c and c <= LBe / 2 and c * (Fr(1, 2) + F0e) <= 1, tag + " Lean constant c")
        rng = random.Random(2)
        H, H0 = [Fr(1), Fr(-1), Fr(1, 4)], [Fr(1), Fr(0), Fr(-3, 4), Fr(1, 4)]
        bump = L.pmul(L.pmul([Fr(0), Fr(0), Fr(1)], [Fr(-2), Fr(1)]), [Fr(-2), Fr(1)])
        okm = True
        for _ in range(10):
            rr = [Fr(rng.randint(-30, 30), rng.randint(1, 9)) for _ in range(rng.randint(1, 5))]
            for base, C0 in ((H, Fr(1, 4)), (H0, Fr(1, 2))):
                g = L.padd(base, L.pmul(bump, rr))
                rhs = C0 + Fr(1, 2) * sum(L.pint(L.pmul(Psi.get(i, [Fr(0)]), L.pderiv(g, 2)), a, b)
                                          for i, (a, b) in enumerate(L.PIECES) if a >= 0)
                okm = okm and L.peval(g, 1) == rhs
        check(okm, tag + " midpoint identity")
        check([Fr(r['s'][0]), Fr(r['s'][1])] == [4 + 2 * da, 4 + 2 * db], tag + " s field = 4 + 2 delta")
        rows.append(((4 + 2 * da, 4 + 2 * db), LB0, F0, eta0, LBe, F0e, c))
    rows.sort(key=lambda x: x[0][0])
    check(all(a[0][1] == b[0][0] for a, b in zip(rows, rows[1:])), "consecutive intervals")
    print("covered (computed from delta): s in [%s, %s]" % (rows[0][0][0], rows[-1][0][1]))
    for s, LB0, F0, eta0, LBe, F0e, c in rows:
        print("| [%s, %s] | C2 | 0 | %s | %s | %s | %s | %s | %s |" % (s[0], s[1], float(LB0), float(F0), eta0, float(LBe), float(F0e), float(c)))
    print("ALL CHECKS PASSED" if not FAILS else "%d CHECKS FAILED" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
