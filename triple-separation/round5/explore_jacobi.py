"""[N] Exploration: the Gram matrix in hierarchical coordinates, Gt = B^T G B (hier.py), its diagonal
(log10, to read off the R0-exponents) and the least eigenvalue of its Jacobi scaling S Gt S, S = diag(Gt)^{-1/2}.
usage: python3 explore_jacobi.py screen L R0list [kernel=bessel|hom] [top=0.05]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, math
import numpy as np
from flint import arb, arb_mat, ctx
import fdlib as F, hier as H

screen = sys.argv[1]; L = int(sys.argv[2]); R0s = sys.argv[3].split(','); ker = sys.argv[4] if len(sys.argv) > 4 else 'bessel'; top = sys.argv[5] if len(sys.argv) > 5 else '0.05'
KAPPA = None
lab = H.labels(L)
for R0 in R0s:
    F.set_prec(float(R0), L, top=top, pf=1.5)
    kap = arb.const_euler() - arb(1) / 2 - arb(2).log()
    t, lev, ds, mu, nu = F.config(screen, R0, L, top=top)
    n = len(t)
    if ker == 'bessel':
        G = F.gram(t)
    else:
        G = arb_mat(n, n)
        for i in range(n):
            for j in range(n):
                x = abs(t[i] - t[j])
                G[i, j] = arb(2) if i == j else 2 + x * x * (x.log() + kap)
    B = H.build_B(L, ds, mu, nu)
    Gt = B.transpose() * G * B
    dg = [Gt[i, i] for i in range(n)]
    S = [1 / v.sqrt() for v in dg]
    Gs = np.array([[float((S[i] * Gt[i, j] * S[j]).mid()) for j in range(n)] for i in range(n)])
    ev = np.linalg.eigvalsh(Gs)
    print(f"R0={R0} L={L} {screen} {ker} top={top}: lam_min(Jacobi)={ev[0]:.4e}  lam_max={ev[-1]:.3f}  ell={math.log(float(R0)):.2f}")
    print("   spectrum:", " ".join(f"{v:.4f}" for v in ev))
    print("   log10 diag:", " ".join(f"{l}:{float(v.mid().log()/arb(10).log()):.1f}" for l, v in zip(lab, dg)))
    w, U = np.linalg.eigh(Gs)
    u = U[:, 0]
    big = np.argsort(-abs(u))[:5]
    print("   lowest mode:", " ".join(f"{lab[k]}:{u[k]:+.3f}" for k in big))
