"""[N] Lift profiles across levels (s=3 round-2 family, top-down, top=0.05): for chosen zeros zeta,
the per-level coefficient sums H_a = sum_{i in level a} |c_i| t_i^2 of the even part E and odd part O,
and the per-level dipole/value moments.  usage: python3 profile.py R0 L"""
import sys, math, time
from flint import arb, arb_mat, ctx
import s3lib as S
R0 = float(sys.argv[1]); L = int(sys.argv[2]); top = '0.05'
MU = '2.989358760739257653'
hf = float(top) / (4 * R0 ** L); ctx.prec = int(3.33 * (6.6 * (-math.log10(hf)) + 80))
h = arb(top) / (4 * arb(R0) ** L)
# solve round-2 system
x = [arb(MU).log()] * (L - 1) + [arb('2.9912').log()]
for it in range(30):
    F = S.round2_equations(h, R0, [v.exp() for v in x])
    res = max(abs(f.mid()) for f in F)
    if res < arb(10) ** (-(ctx.prec // 5)): break
    J = arb_mat(L, L); eps = arb(10) ** (-(ctx.prec // 8))
    for j in range(L):
        xp = list(x); xp[j] += eps
        Fp = S.round2_equations(h, R0, [v.exp() for v in xp])
        for k in range(L): J[k, j] = ((Fp[k] - F[k]) / eps).mid()
    dx = J.solve(arb_mat([[f.mid()] for f in F]))
    x = [(x[j] - dx[j, 0]).mid() for j in range(L)]
mus = [v.exp() for v in x]
t, lev = S.config(h, R0, mus); n = len(t)
G = S.gram(t); Gi = G.solve(S._eye(n))
print(f"R0={R0:g} L={L} res={res.str(3,radius=False)} mu={[m.str(10,radius=False) for m in mus]}")
def partner(i):
    if i < 3: return 2 - i
    return i + 1 if (i - 3) % 2 == 0 else i - 1
def prof(z):
    p = partner(z)
    rowsE, rowsO = [], []
    for a in range(L + 1):
        HE = sum((abs((Gi[i, z] + Gi[i, p]) / 2) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0))
        HO = sum((abs((Gi[i, z] - Gi[i, p]) / 2) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0))
        rowsE.append(HE); rowsO.append(HO)
    return rowsE, rowsO
for z in [2, 3 + 6 * (L // 2 - 1), 3 + 6 * (L // 2 - 1) + 2, 3 + 6 * (L // 2 - 1) + 4]:
    E, O = prof(z)
    print(f"zeta={t[z].str(5,radius=False)} (level {lev[z]}):")
    print("   H_a even:", " ".join(f"{float(v.mid()):.2e}" for v in E))
    print("   H_a odd :", " ".join(f"{float(v.mid()):.2e}" for v in O))
