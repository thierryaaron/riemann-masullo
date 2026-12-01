"""[N] For the fixed-screen family with (mu(nu), nu) on the dipole-screen branch: per-level coefficient sums
H_a = sum_{i in a}|c_i| t_i^2 of (i) the middle zero's lift (even) and (ii) the odd lift of the triple end,
L levels, top=0.05.  usage: python3 even_scan2.py nu1,... R0a,... L"""
import sys, math
import mpmath as mp
from flint import arb, ctx
import s3lib as S
from even_scan import mu_of
nus = [float(x) for x in sys.argv[1].split(',')]; R0s = [float(x) for x in sys.argv[2].split(',')]; L = int(sys.argv[3])
guess = 2.99
for nu in nus:
    mu = mu_of(nu, 0.69 * nu if guess == 2.99 else guess); guess = mu
    for R0 in R0s:
        hf = 0.05 / (nu * R0 ** L); ctx.prec = int(3.33 * (6.6 * (-math.log10(hf)) + 80))
        h = arb('0.05') / (arb(str(nu)) * arb(R0) ** L)
        t, lev = S.config(h, R0, [arb(mp.nstr(mu, 30))] * L, nu=arb(str(nu)))
        n = len(t); G = S.gram(t); Gi = G.solve(S._eye(n))
        HE = [float(sum((abs(Gi[i, 1]) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)).mid()) for a in range(L + 1)]
        HO = [float(sum((abs((Gi[i, 2] - Gi[i, 0]) / 2) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)).mid()) for a in range(L + 1)]
        print(f"nu={nu:.4f} mu={mp.nstr(mu,8)} R0={R0:.0e}  H_even(middle): " + " ".join(f"{v:.2e}" for v in HE)
              + "   H_odd(end): " + " ".join(f"{v:.1e}" for v in HO), flush=True)
