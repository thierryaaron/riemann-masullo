"""[N] Exploration: the Jacobi-scaled hierarchical Gram A = S B^T G B S at two values of R0; prints, for each
entry, log10|A_ij| at R0a and the apparent R0-exponent  log(|A_ij(R0b)|/|A_ij(R0a)|)/log(R0b/R0a).
usage: python3 explore_A.py screen L R0a R0b [top] [kernel] [dressed]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, math
import numpy as np
from flint import arb, arb_mat, ctx
import fdlib as F, hier as H

screen = sys.argv[1]; L = int(sys.argv[2]); R0a, R0b = sys.argv[3], sys.argv[4]
top = sys.argv[5] if len(sys.argv) > 5 else '0.05'; ker = sys.argv[6] if len(sys.argv) > 6 else 'bessel'; dressed = (len(sys.argv) > 7 and sys.argv[7] == 'dressed')
lab = H.labels(L)
order = (['Q0'] + sum([[f'V{n-1}', f'M{n-1}', f'Q{n}', f'we{n}', f'wo{n}a', f'wo{n}b'] for n in range(1, L + 1)], []) + [f'V{L}', f'M{L}']) if not dressed else (['Q0', 'M0'] + sum([[f'V{n-1}', f'Q{n}', f'we{n}', f'M{n}', f'wo{n}a', f'wo{n}b'] for n in range(1, L + 1)], []) + [f'V{L}'])
perm = [lab.index(x) for x in order]


def scaled(R0):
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
    B = H.build_B_dressed(L, ds, mu, nu) if dressed else H.build_B(L, ds, mu, nu)
    Gt = B.transpose() * G * B
    S = [1 / Gt[i, i].sqrt() for i in range(n)]
    A = np.array([[float((S[i] * Gt[i, j] * S[j]).mid()) for j in perm] for i in perm])
    return A


Aa = scaled(R0a); Ab = scaled(R0b)
la, lb = math.log10(float(R0a)), math.log10(float(R0b))
n = len(order)
print(f"{screen} L={L} top={top} {ker}: entries log10|A| at R0={R0a} / exponent; order {order}")
print("       " + " ".join(f"{o:>9s}" for o in order))
for i in range(n):
    row = []
    for j in range(n):
        a, b = abs(Aa[i, j]), abs(Ab[i, j])
        if a < 1e-300 or b < 1e-300:
            row.append(f"{'0':>9s}")
        else:
            row.append(f"{math.log10(a):5.1f}/{(math.log10(b) - math.log10(a)) / (lb - la):+4.1f}"[:9].rjust(9))
    print(f"{order[i]:>6s} " + " ".join(row))
ev = np.linalg.eigvalsh(Aa)
print("spectrum at R0a:", " ".join(f"{v:.4f}" for v in ev))
