"""[N] Check of the leading-order even response (report Prop. 5) on exact lifts.
For the middle zero of the triple (purely even lift) in Z(R0, L): g_n := d_n^2 alpha_n (alpha_n = coefficients on
the pairs +-d_n X), q_n := cumulative quadrupole, s_n := psi^T g_n, v_{n-1} := d_n^2 V_{n-1}.  Compares g_n with
the leading-order law of Prop. 5: Gamma_2e g_n - q_{n-1} u is parallel to 1, its coefficient kappa_{n-1} obeys
kappa_n = kappa_{n-1} + ell q_n - 2 s_n; prints the residuals, q_n/q_{n-1} and the H ratio |g_n|_w/|g_{n-1}|_w.
[corrected after review: this docstring said "Prop. 3.3" and "Prop. 4". The note numbers it Proposition 5
(review_round5 E8). Docstring only.]
usage: python3 check_even_response.py screen R0 L"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, math
import mpmath as mp
from flint import arb, arb_mat, ctx
import fdlib as F
from leading_model import data

screen, R0, L = sys.argv[1], sys.argv[2], int(sys.argv[3])
F.set_prec(float(R0), L)
t, lev, ds, mu, nu = F.config(screen, R0, L)
n = len(t)
G = F.gram(t)
rhs = arb_mat(n, 1); rhs[1, 0] = 1
c = G.solve(rhs)
c = [c[i, 0] for i in range(n)]
mp.mp.dps = 40
dd = data(*F.SCREENS[screen])
Ge = dd['Ge']; X = dd['X']
one = mp.matrix([1, 1, 1]); u = mp.matrix([mp.mpf(3) / 2 + mp.log(x) for x in X]); psi = mp.matrix([x * x * mp.log(x) for x in X])
ell = mp.log(mp.mpf(R0))
f = lambda a: mp.mpf(a.mid().str(40, radius=False)) if a.mid() != 0 else mp.mpf(0)
Q = arb(0)
qs = []; gs = []
for a in range(L + 1):
    idx = [i for i in range(n) if lev[i] == a]
    Q += sum((c[i] * t[i] ** 2 for i in idx), arb(0)); qs.append(f(Q))
    gs.append(mp.matrix([f(ds[a] ** 2 * c[idx[2 * k]]) for k in range(3)]) if a >= 1 else None)
kap = {}
for a in range(1, L + 1):
    r = Ge * gs[a] - qs[a - 1] * u
    kap[a - 1] = mp.fsum(r) / 3
    perp = max(abs(r[i] - kap[a - 1]) for i in range(3)) / max(abs(r[i]) for i in range(3))
    H = mp.fsum(abs(gs[a][i]) * X[i] ** 2 for i in range(3)); Hp = mp.fsum(abs(gs[a-1][i]) * X[i] ** 2 for i in range(3)) if a >= 2 else None
    line = f"level {a}: kappa_{a-1} = {mp.nstr(kap[a-1], 8)}  (rel. part of Gamma g - q u off the direction 1: {mp.nstr(perp, 2)})  q_{a}/q_{a-1} = {mp.nstr(qs[a]/qs[a-1], 8)}"
    if a >= 2:
        s_prev = (psi.T * gs[a - 1])[0]
        pred = kap[a - 2] + ell * qs[a - 1] - 2 * s_prev
        line += f"  kappa recursion: rel. error {mp.nstr(abs(pred - kap[a-1]) / abs(kap[a-1]), 2)}  H ratio {mp.nstr(H/Hp, 6)}"
    print(line)
