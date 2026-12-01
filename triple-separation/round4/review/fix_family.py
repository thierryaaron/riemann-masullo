"""[N] Two-parameter s=3 screens: (mu(nu), nu) on the homogeneous dipole-screen branch q(mu,nu)=1, fixed at
every level (no tuning).  Prints, for L = L1..L2 (top-down, outer edge 0.05): max Phi, Phi of the triple middle
zero, max Phi per level.  usage: python3 fix_family.py nu R0 L1 L2 [mu_guess]"""
import sys, math, time
import mpmath as mp
from flint import arb, ctx
import s3lib as S
mp.mp.dps = 40
def Go(X, Y):
    if X == Y: return -(2*X)**2*mp.log(2*X)
    return (X-Y)**2*mp.log(abs(X-Y)) - (X+Y)**2*mp.log(X+Y)
def qd(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    G = mp.matrix([[Go(a, b) for b in X] for a in X])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    return (mp.matrix(X).T * mp.lu_solve(G, b0))[0]
nu = mp.mpf(sys.argv[1]); R0 = float(sys.argv[2]); L1, L2 = int(sys.argv[3]), int(sys.argv[4])
mu = mp.findroot(lambda m: qd(m, nu) - 1, float(sys.argv[5]) if len(sys.argv) > 5 else 0.69 * nu)
print(f"nu={nu} mu(nu)={mp.nstr(mu, 20)}  q-1={mp.nstr(qd(mu,nu)-1,3)}")
for L in range(L1, L2 + 1):
    t0 = time.time()
    hf = 0.05 / (float(nu) * R0 ** L); import os; ctx.prec = int(float(os.environ.get("PRECF", "1")) * 3.33 * (6.6 * (-math.log10(hf)) + 80))
    h = arb('0.05') / (arb(mp.nstr(nu, 30)) * arb(R0) ** L)
    t, lev = S.config(h, R0, [arb(mp.nstr(mu, 30))] * L, nu=arb(mp.nstr(nu, 30)))
    ph, _ = S.phi_all(t)
    lm = [max((ph[i] for i in range(len(t)) if lev[i] == a), key=lambda x: x.mid()) for a in range(L + 1)]
    mx = max(ph, key=lambda x: x.mid())
    print(f"R0={R0:.0e} L={L}: max Phi={mx.str(9)}  Phi(middle)={ph[1].str(8)}  per level: "
          + " ".join(f"{float(v.mid()):.4g}" for v in lm) + f"  [{time.time()-t0:.0f}s]", flush=True)
