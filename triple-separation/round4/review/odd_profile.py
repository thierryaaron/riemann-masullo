"""Referee [N]: odd-part H profile of the triple end zero, with ball radii (checks branch2_profile*.out and
even_scan2.out, whose H_odd at even level distances may be midpoints of wide balls).
usage: python3 odd_profile.py nu mu R0 L precfactor"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, arb_mat, ctx
from indep_phi import kern_m
nu_s, mu_s, R0_s, L, pf = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
hf = 0.05 / (float(nu_s) * float(R0_s) ** L)
ctx.prec = int(pf * 3.33 * (6.6 * (-math.log10(hf)) + 80))
nu = arb(nu_s); mu = arb(mu_s); R0 = arb(R0_s)
h = arb('0.05') / (nu * R0 ** L)
t = [-h / 2, arb(0), h / 2]; lev = [0, 0, 0]; d = h
for j in range(1, L + 1):
    d = d * R0
    for fct in (arb(1), mu, nu):
        t += [fct * d, -fct * d]; lev += [j, j]
n = len(t)
G = arb_mat(n, n)
for i in range(n):
    for j in range(i, n):
        v = kern_m(abs(t[i] - t[j]) if i != j else arb(0), 3); G[i, j] = v; G[j, i] = v
rhs = arb_mat(n, 1); rhs[2, 0] = 1; rhs[0, 0] = -1      # odd part of the end lift, times 2
C = G.solve(rhs)
H = [sum((abs(C[i, 0] / 2) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)) for a in range(L + 1)]
print(f"nu={nu_s[:10]} mu={mu_s[:10]} R0={R0_s} L={L} prec={ctx.prec}: H_odd(end) per level = " +
      "  ".join(f"{v.str(3)}" for v in H))
