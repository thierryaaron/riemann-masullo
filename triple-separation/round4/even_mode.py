"""[N] Even-sector growth test.  Family: triple + L levels +-d_j{1, mu, 4}, d_j = top*R0^(j-L)/4 (top-down,
outer edge at `top`).  mode 'inf': mu = mu_inf (homogeneous perfect dipole screen) at every level (no tuning);
mode 'r2': round-2 tuned system.  Prints Phi of the triple's middle zero and max Phi, for L = L1..L2, and the
per-level value V(c_a) = sum_{i in a} c_i of the middle zero's lift.
usage: python3 even_mode.py R0 L1 L2 mode"""
import sys, math, time
from flint import arb, arb_mat, ctx
import s3lib as S
R0 = float(sys.argv[1]); L1, L2 = int(sys.argv[2]), int(sys.argv[3]); mode = sys.argv[4]
MU = '2.989358760739257653'; top = '0.05'
for L in range(L1, L2 + 1):
    t0 = time.time()
    hf = float(top) / (4 * R0 ** L); ctx.prec = int(3.33 * (6.6 * (-math.log10(hf)) + 80))
    h = arb(top) / (4 * arb(R0) ** L)
    if mode == 'inf':
        mus = [arb(MU)] * L
    else:
        x = [arb(MU).log()] * (L - 1) + [arb('2.9912').log()]
        for it in range(30):
            F = S.round2_equations(h, R0, [v.exp() for v in x])
            if max(abs(f.mid()) for f in F) < arb(10) ** (-(ctx.prec // 5)): break
            J = arb_mat(L, L); eps = arb(10) ** (-(ctx.prec // 8))
            for j in range(L):
                xp = list(x); xp[j] += eps
                Fp = S.round2_equations(h, R0, [v.exp() for v in xp])
                for k in range(L): J[k, j] = ((Fp[k] - F[k]) / eps).mid()
            dx = J.solve(arb_mat([[f.mid()] for f in F]))
            x = [(x[j] - dx[j, 0]).mid() for j in range(L)]
        mus = [v.exp() for v in x]
    t, lev = S.config(h, R0, mus); n = len(t)
    ph, Gi = S.phi_all(t)
    mx = max(ph, key=lambda a: a.mid()); imx = ph.index(mx)
    V = [sum((Gi[i, 1] for i in range(n) if lev[i] == a), arb(0)) for a in range(L + 1)]
    print(f"R0={R0:g} L={L} mode={mode}: Phi(middle)={ph[1].str(8)}  max Phi={mx.str(8)} at level {lev[imx]}  [{time.time()-t0:.0f}s]")
    print("    V(c_a) of middle lift:", " ".join(f"{float(v.mid()):+.3e}" for v in V), flush=True)
