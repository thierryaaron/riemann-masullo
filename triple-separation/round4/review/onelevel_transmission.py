"""Referee [N]: dipole transmission of ONE level around the triple, for an untuned screen (q != 1).
Compares M1'/M1 (end-zero lift, with and without the level) with (a) round 4 Sec. 3.3 consequence 3,
(1-q)/(1 + c_d p), and (b) the same times the inner factor 1/(1 - m11 X11) of (3.2), estimated as
(log(1/h) - kappa)/(log(1/h) - log(1/d)) = c_h / (c_h - c_d)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, arb_mat, ctx
import mpmath as mp
from indep_phi import kern_m
from inversion_check import q_e
mp.mp.dps = 50
nu = mp.mpf(4); mu = mp.mpf('2.98935876073925765298593490351269164403219383778511494385084') + mp.mpf('1e-4')
q = q_e(mu, nu)[0]
def p_of(mu, nu):
    X = [mp.mpf(1), mu, nu]
    f = lambda u: u*u*mp.log(abs(u))
    Go = mp.matrix([[(-f(2*a) if i == j else f(a-b) - f(a+b)) for j, b in enumerate(X)] for i, a in enumerate(X)])
    return (mp.matrix(X).T * mp.lu_solve(Go, mp.matrix(X)))[0]
p = p_of(mu, nu); kap = mp.euler - mp.mpf(1)/2 - mp.log(2)
print(f"mu = mu_inf + 1e-4: 1 - q = {mp.nstr(1-q, 6)}, p = {mp.nstr(p, 6)}")
for R0, hexp in [(1e6, 20), (1e6, 60), (1e6, 120), (1e12, 30), (1e12, 120)]:
    ctx.prec = int(3.33 * (6.6 * hexp + 80))
    h = arb(10) ** (-hexp); d = arb(R0) * h
    def lift_M1(pts):
        n = len(pts); G = arb_mat(n, n)
        for i in range(n):
            for j in range(i, n):
                v = kern_m(abs(pts[i] - pts[j]) if i != j else arb(0), 3); G[i, j] = v; G[j, i] = v
        rhs = arb_mat(n, 1); rhs[2, 0] = 1
        c = G.solve(rhs)
        return sum((c[i, 0] * pts[i] for i in range(n)), arb(0))
    tri = [-h / 2, arb(0), h / 2]
    lev = [s * f * d for f in (arb(1), arb(mp.nstr(mu, 45)), arb(4)) for s in (1, -1)]
    ratio = lift_M1(tri + lev) / lift_M1(tri)
    cd = 4 * (mp.log(1 / mp.mpf(d.mid().str(30, radius=False))) - kap)
    ch = 4 * (mp.log(mp.mpf(10) ** hexp) - kap)
    a = (1 - q) / (1 + cd * p)
    b = a * ch / (ch - cd)
    print(f"R0={R0:.0e} h=1e-{hexp}: M1'/M1 = {float(ratio.mid()):+.5e}   (a) round-4 formula {float(a):+.5e}   (b) with inner factor {float(b):+.5e}   (1-q)/(4|p| ln R0) = {float((1-q)/(4*abs(p)*mp.log(R0))):+.5e}", flush=True)
