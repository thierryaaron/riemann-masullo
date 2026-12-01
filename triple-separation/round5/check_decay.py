"""[N] Block decay of the inverse of the Jacobi-scaled, screen-dressed hierarchical Gram (report Sec. 6).
Blocks: 0 = {Q0, M0};  n = 1..L: {V_{n-1}, Q_n, we_n, M_n, wo_n};  top value V_L is put in block L.
Prints lam_min of A, and for each pair of blocks (a, b) the quantity  max |(A^{-1})_{ij}| * R0^{|a-b|}
(i in block a, j in block b), which Lemma D bounds by C_L P(ell)^{|a-b|}.
usage: python3 check_decay.py screen L R0list [top=0.05]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import numpy as np
from flint import arb, arb_mat, ctx
import fdlib as F, hier as H

screen = sys.argv[1]; L = int(sys.argv[2]); R0s = sys.argv[3].split(','); top = sys.argv[4] if len(sys.argv) > 4 else '0.05'
lab = H.labels(L)
blocks = [['Q0', 'M0']] + [[f'V{n-1}', f'Q{n}', f'we{n}', f'M{n}', f'wo{n}a', f'wo{n}b'] for n in range(1, L + 1)]
blocks[-1].append(f'V{L}')
order = sum(blocks, []); perm = [lab.index(x) for x in order]
bid = sum([[k] * len(b) for k, b in enumerate(blocks)], [])
for R0 in R0s:
    F.set_prec(float(R0), L, top=top, pf=2.0)
    t, lev, ds, mu, nu = F.config(screen, R0, L, top=top)
    n = len(t)
    G = F.gram(t)
    B = H.build_B_dressed(L, ds, mu, nu)
    Gt = B.transpose() * G * B
    S = [1 / Gt[i, i].sqrt() for i in range(n)]
    As = arb_mat(n, n)
    for i in range(n):
        for j in range(n):
            As[i, j] = S[perm[i]] * Gt[perm[i], perm[j]] * S[perm[j]]
    Ai = As.inv()
    A = np.array([[float(As[i, j].mid()) for j in range(n)] for i in range(n)])
    ev = np.linalg.eigvalsh(A)
    print(f"{screen} L={L} R0={R0} top={top}: lam_min(A)={ev[0]:.4f} lam_max(A)={ev[-1]:.4f}  ell={math.log(float(R0)):.2f}")
    nb = len(blocks)
    lr = math.log10(float(R0))
    for a in range(nb):
        row = []
        for b in range(nb):
            m = max(abs(float(Ai[i, j].mid())) for i in range(n) if bid[i] == a for j in range(n) if bid[j] == b)
            row.append(f"{math.log10(m) + abs(a - b) * lr:7.2f}" if m > 0 else "   -inf")
        print(f"   block {a}: log10(max|Ainv| R0^|a-b|) =" + "".join(row))
