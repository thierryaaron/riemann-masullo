"""Referee [N], ball arithmetic: deep runs for the middle zero and the end zero of the triple only.
Same kernel and Phi formula as indep_phi.py (arb bessel_k; Phi^2 = sigma c^T[(2sigma-1)K_{5/2} - 2(sigma-1)K_{7/2}]c).
Also prints the per-level coefficient sums H_a = sum_{i in level a} |c_i| t_i^2 of the middle zero's lift
and their ratios (the even transfer c(R0) of round 4 Sec. 2.1).
usage: python3 indep_mid.py nu mu R0 L [precfactor=1] [top=0.05]"""
import sys, math, time
from flint import arb, arb_mat, ctx
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indep_phi import kern_m

nu_s, mu_s, R0_s, L = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
pf = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
top_s = sys.argv[6] if len(sys.argv) > 6 else '0.05'
t0 = time.time()
hf = float(top_s) / (float(nu_s) * float(R0_s) ** L)
ctx.prec = int(pf * 3.33 * (6.6 * (-math.log10(hf)) + 80))
nu = arb(nu_s); mu = arb(mu_s); R0 = arb(R0_s); top = arb(top_s)
h = top / (nu * R0 ** L)
t = [-h / 2, arb(0), h / 2]; lev = [0, 0, 0]
d = h
for j in range(1, L + 1):
    d = d * R0
    for fct in (arb(1), mu, nu):
        t += [fct * d, -fct * d]; lev += [j, j]
n = len(t)
K = {3: arb_mat(n, n), 5: arb_mat(n, n), 7: arb_mat(n, n)}
for i in range(n):
    for j in range(i, n):
        x = abs(t[i] - t[j]) if i != j else arb(0)
        for m2 in (3, 5, 7):
            v = kern_m(x, m2)
            K[m2][i, j] = v; K[m2][j, i] = v
t1 = time.time()
rhs = arb_mat(n, 2); rhs[1, 0] = 1; rhs[2, 1] = 1
C = K[3].solve(rhs)
sig = arb(3) / 2
M = (2 * sig - 1) * K[5] - 2 * (sig - 1) * K[7]
out = []
for col in range(2):
    c = arb_mat([[C[i, col]] for i in range(n)])
    p2 = sig * (c.transpose() * M * c)[0, 0]
    out.append(p2.sqrt() if p2 > 0 else p2)
H = [sum((abs(C[i, 0]) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)) for a in range(L + 1)]
print(f"nu={nu_s[:12]} mu={mu_s[:12]} R0={R0_s} L={L} n={n} prec={ctx.prec}: Phi(middle)={out[0].str(16)}  Phi(end)={out[1].str(16)}  "
      f"[kernels {t1-t0:.0f}s, total {time.time()-t0:.0f}s]")
print("  H_a(middle) =", " ".join(f"{float(v.mid()):.4e}" for v in H))
print("  ratios H_(a+1)/H_a =", " ".join(f"{float((H[a+1]/H[a]).mid()):.4f}" for a in range(1, L)))
print("  max relative radius of H_a:", f"{max(float((v.rad()/abs(v.mid())) if v.mid() != 0 else 1e99) for v in H[1:]):.2e}", flush=True)
