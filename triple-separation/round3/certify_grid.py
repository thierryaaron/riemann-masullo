"""COMPUTER-ASSISTED (ball arithmetic): checks (C1)-(C3) of certify_screen.py at s = 2.05, 2.10, ..., 2.95
(exact rationals s = 41/20 + k/20).  Centres: mpmath Newton roots (60 digits, not part of the proof);
box half-width 1e-30; Krawczyk + leading minors + 1 < mu < nu, all in arb at 600 bits."""
import time
from fractions import Fraction
import mpmath as mp
from flint import arb, arb_mat, ctx
import certify_screen as cs
ctx.prec = 600
mp.mp.dps = 70
def Fm(b, m, n):
    P = [mp.mpf(1), -1, m, -m, n, -n]
    G = mp.matrix([[2*abs(x)**b if i == j else abs(x)**b + abs(y)**b - abs(x-y)**b for j, y in enumerate(P)] for i, x in enumerate(P)])
    r0 = mp.matrix([abs(x)**b for x in P]); one = mp.matrix([1]*6); xx = mp.matrix(P)
    q1 = mp.matrix([b*abs(x)**(b-1)*mp.sign(x) for x in P])
    return [1 - (r0.T*mp.lu_solve(G, one))[0], 1 - (xx.T*mp.lu_solve(G, q1))[0]]
hp = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
allok = True; m, n = hp["2.25"]
order = [Fraction(45, 20) + Fraction(k, 20) for k in range(0, 15)] + [Fraction(45, 20) - Fraction(k, 20) for k in range(1, 5)]
res = {}
for sfr in order:
    if sfr == Fraction(45, 20) - Fraction(1, 20): m, n = hp["2.25"]
    b_mp = mp.mpf(sfr.numerator)/sfr.denominator - 1
    sol = mp.findroot(lambda a, c: Fm(b_mp, a, c), (m, n), tol=mp.mpf(10)**-60); m, n = sol[0], sol[1]
    b = arb(sfr.numerator) / sfr.denominator - 1
    c = (arb(mp.nstr(m, 65)), arb(mp.nstr(n, 65))); w = arb(10) ** -30
    Fc, Jc, _ = cs.FJ(b, c[0], c[1])
    a11, a12, a21, a22 = [Fraction(Jc[i][j].mid().str(60, radius=False)) for i, j in ((0, 0), (0, 1), (1, 0), (1, 1))]
    det = a11 * a22 - a12 * a21
    Pre = [[arb(str(a22 / det)), arb(str(-a12 / det))], [arb(str(-a21 / det)), arb(str(a11 / det))]]
    _, JB, GB = cs.FJ(b, arb(c[0], w), arb(c[1], w))
    dl = arb(0, w); inside = True; K = []
    for i in range(2):
        PF = Pre[i][0] * Fc[0] + Pre[i][1] * Fc[1]
        M0 = (1 if i == 0 else 0) - (Pre[i][0] * JB[0][0] + Pre[i][1] * JB[1][0])
        M1 = (1 if i == 1 else 0) - (Pre[i][0] * JB[0][1] + Pre[i][1] * JB[1][1])
        Ki = -PF + M0 * dl + M1 * dl; K.append(Ki)
        inside = inside and bool(abs(Ki).upper() < w * arb("0.999"))
    minors = [arb_mat([[GB[i, j] for j in range(k)] for i in range(k)]).det() for k in range(1, 7)]
    pd = all(bool(x > 0) for x in minors)
    sep = bool(c[0] - w > 1) and bool(c[0] + w < c[1] - w)
    ok = inside and pd and sep; allok = allok and ok
    res[sfr] = (ok, m, n, max(float(abs(k).upper()) for k in K), min(float(x.lower()) for x in minors))
for sfr in sorted(res):
    ok, m, n, kk, mn = res[sfr]
    print(f"s={float(sfr):.2f} ({sfr}): {'PASS' if ok else 'FAIL'}  mu*={mp.nstr(m,12)} nu*={mp.nstr(n,12)}  |K-c|<={kk:.1e} (box 1e-30)  min leading minor>={mn:.4g}")
print("ALL GRID CHECKS PASS" if allok else "SOME GRID CHECK FAILED")
