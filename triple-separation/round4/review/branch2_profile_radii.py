"""[N] Even/odd H-profiles (middle zero, triple end) for the small-mu branch of q(mu,nu)=1 (round-3 continuation).
usage: python3 branch2_profile.py nu1,nu2,... R0a,R0b L"""
import sys, math
import mpmath as mp
from flint import arb, ctx
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as S
from branch2 import qd
nus = [float(x) for x in sys.argv[1].split(',')]; R0s = [float(x) for x in sys.argv[2].split(',')]; L = int(sys.argv[3])
for nu in nus:
    mu = mp.findroot(lambda m: qd(m, nu) - 1, 1.45)
    for R0 in R0s:
        hf = 0.05 / (nu * R0 ** L); import os; ctx.prec = int(float(os.environ.get("PRECF", "1")) * 3.33 * (6.6 * (-math.log10(hf)) + 80))
        h = arb('0.05') / (arb(str(nu)) * arb(R0) ** L)
        t, lev = S.config(h, R0, [arb(mp.nstr(mu, 30))] * L, nu=arb(str(nu)))
        n = len(t); Gi = S.gram(t).solve(S._eye(n))
        HE = [float(sum((abs(Gi[i, 1]) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)).mid()) for a in range(L + 1)]
        HO = [sum((abs((Gi[i, 2] - Gi[i, 0]) / 2) * t[i] ** 2 for i in range(n) if lev[i] == a), arb(0)) for a in range(L + 1)]
        print(f"nu={nu} mu={mp.nstr(mu,10)} R0={R0:.0e}  H_even(middle): " + " ".join(f"{v:.2e}" for v in HE)
              + "   H_odd(end): " + "  ".join(v.str(3) for v in HO), flush=True)
