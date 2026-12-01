"""[N] Exploration: how the hierarchical coordinates of the lifts scale with R0.
For zeros zeta (triple end, triple middle, and the +d, +mu d zeros of each level), c = G^{-1} e_zeta, and per level n:
  own moments V^(n), M^(n), Q^(n); cumulative moments V_n, M_n, Q_n (levels <= n);
  printed scaled: d_n V_n, M_n, Q_n/d_n, and d_n^2 max|c| on level n.
usage: python3 explore_scaling.py screen R0 L [zeta indices comma-separated]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, time
from flint import arb, arb_mat, ctx
import fdlib as F

screen = sys.argv[1]; R0 = sys.argv[2]; L = int(sys.argv[3])
F.set_prec(float(R0), L)
t, lev, ds, mu, nu = F.config(screen, R0, L)
n = len(t)
G = F.gram(t)
K5 = F.gram(t, 1); K7 = F.gram(t, 2)
zs = [int(z) for z in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0, 1] + [3 + 6 * (j - 1) for j in range(1, L + 1)]
rhs = arb_mat(n, len(zs))
for k, z in enumerate(zs):
    rhs[z, k] = 1
C = G.solve(rhs)
print(f"screen={screen} R0={R0} L={L} prec={ctx.prec}")
for k, z in enumerate(zs):
    c = [C[i, k] for i in range(n)]
    ph = F.phi2_from_c(c, K5, K7).sqrt()
    N = F.n_from_c(c, K5).sqrt()
    print(f" zeta={z} (level {lev[z]}): Phi={ph.str(8)}  N={N.str(8)}  M0={sum(c).str(5)}  M1={sum((c[i]*t[i] for i in range(n)), arb(0)).str(5)}")
    cV = cM = cQ = arb(0)
    for a in range(L + 1):
        idx = [i for i in range(n) if lev[i] == a]
        V = sum((c[i] for i in idx), arb(0)); M = sum((c[i] * t[i] for i in idx), arb(0)); Q = sum((c[i] * t[i] ** 2 for i in idx), arb(0))
        cV += V; cM += M; cQ += Q
        d = ds[a]
        mx = max((abs(c[i]) for i in idx), key=lambda x: x.mid())
        print(f"   n={a}: d V_n={float((d*cV).mid()):+.4e}  M_n={float(cM.mid()):+.4e}  Q_n/d={float((cQ/d).mid()):+.4e}"
              f" | own: dV={float((d*V).mid()):+.4e} M={float(M.mid()):+.4e} Q/d={float((Q/d).mid()):+.4e}  d^2 max|c|={float((d*d*mx).mid()):.4e}")
