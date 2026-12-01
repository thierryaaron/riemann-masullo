"""[N] FD in numbers (ball arithmetic, exact Bessel kernel).  For the family Z(R0, L, top) (fdlib), prints
max Phi with its level, max Phi * ell / R0, Phi of the triple's middle zero, and the largest Phi on the top
level times D (D = top = nu d_L).  Theorem 1 proves max Phi <= C_L P(ell, log 1/D) R0/D.
[corrected after review: this said that Theorem 1 predicts the bound with (R0 + 1/D). That shape is what the
numerics show [N], and Theorem 1 proves R0/D (review_round5 E1). Docstring only.]
Phi^2 = sigma c^T[(2sigma-1)K_{5/2} - 2(sigma-1)K_{7/2}]c (the referee's positive form).
usage: python3 fd_numerics.py screen R0list Llist toplist"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math, time
from flint import arb, arb_mat, ctx
import fdlib as F

screen = sys.argv[1]; R0s = sys.argv[2].split(','); Ls = [int(x) for x in sys.argv[3].split(',')]; tops = sys.argv[4].split(',')
for top in tops:
    for R0 in R0s:
        for L in Ls:
            t0 = time.time()
            F.set_prec(float(R0), L, top=top, pf=1.3)
            t, lev, ds, mu, nu = F.config(screen, R0, L, top=top)
            n = len(t)
            G = F.gram(t); K5 = F.gram(t, 1); K7 = F.gram(t, 2)
            Gi = G.solve(F.eye(n))
            M = 2 * K5 - K7
            ph = []
            for z in range(n):
                c = arb_mat([[Gi[i, z]] for i in range(n)])
                v = (arb(3) / 2) * (c.transpose() * M * c)[0, 0]
                ph.append(v.sqrt() if v > 0 else v)
            imx = max(range(n), key=lambda i: ph[i].mid())
            ell = math.log(float(R0))
            toplev = max((ph[i] for i in range(n) if lev[i] == L), key=lambda x: x.mid())
            print(f"{screen} top={top} R0={R0} L={L}: max Phi={ph[imx].str(8)} (level {lev[imx]})  max Phi*ell/R0={float(ph[imx].mid())*ell/float(R0):.6f}"
                  f"  Phi(middle)={ph[1].str(8)}  max_top Phi*D={float(toplev.mid())*float(top):.6f}  [{time.time()-t0:.0f}s]", flush=True)
