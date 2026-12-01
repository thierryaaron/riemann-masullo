"""[N] Even-sector transfer factor c(R0; mu, nu) for the fixed-screen family (every level +-d{1,mu,nu},
mu = mu(nu) solving the homogeneous dipole-screen equation q(mu,nu)=1).  c = ratio of scaled level values
d_a^2 V(c_a) of the middle-zero lift between consecutive interior levels (a=3 over a=2), L=5, top=0.05.
usage: python3 even_scan.py nu1,nu2,... R0a,R0b,..."""
import sys, math
import mpmath as mp
from flint import arb, ctx
import s3lib as S
mp.mp.dps = 40
def Go(X, Y):
    if X == Y: return -(2*X)**2*mp.log(2*X)
    return (X-Y)**2*mp.log(abs(X-Y)) - (X+Y)**2*mp.log(X+Y)
def qd(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    G = mp.matrix([[Go(a, b) for b in X] for a in X])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    return (mp.matrix(X).T * mp.lu_solve(G, b0))[0]
def mu_of(nu, guess):
    return mp.findroot(lambda m: qd(m, nu) - 1, guess)
def c_even(R0, mu, nu, L=5, top='0.05'):
    hf = float(top) / (nu * R0 ** L); ctx.prec = int(3.33 * (6.6 * (-math.log10(hf)) + 80))
    h = arb(top) / (arb(str(nu)) * arb(R0) ** L)
    t, lev = S.config(h, R0, [arb(str(mu))] * L, nu=arb(str(nu)))
    n = len(t); G = S.gram(t)
    e = S._eye(n); col = G.solve(e)
    V = [sum((col[i, 1] for i in range(n) if lev[i] == a), arb(0)) for a in range(L + 1)]
    d = [h * arb(R0) ** a for a in range(L + 1)]
    sc = [float((V[a] * d[a] ** 2).mid()) for a in range(L + 1)]
    return sc[3] / sc[2], sc[4] / sc[3]
if __name__ == '__main__':
  nus = [float(x) for x in sys.argv[1].split(',')]; R0s = [float(x) for x in sys.argv[2].split(',')]
  guess = 2.99
  for nu in nus:
    mu = mu_of(nu, guess); guess = mu
    out = [c_even(R0, mu, nu) for R0 in R0s]
    print(f"nu={nu:8.4f} mu={mp.nstr(mu,10)}: " + "  ".join(f"R0={R0:.0e}: c={o[0]:+.4f} ({o[1]:+.4f})" for R0, o in zip(R0s, out)), flush=True)
