"""[N] Solve the round-2 s=3 tuning system (own implementation, arb) and report Phi per level.
usage: python3 solve_r2.py R0 L1 L2 [hmode=fixed|top] [top=0.05]
hmode=fixed: innermost h fixed by L2 (as bluesky bs16_phi.py), else h = top/(nu R0^L) per L."""
import sys, time, math
from flint import arb, arb_mat, ctx
import s3lib as S
R0 = float(sys.argv[1]); L1, L2 = int(sys.argv[2]), int(sys.argv[3])
hmode = sys.argv[4] if len(sys.argv) > 4 else 'fixed'
top = sys.argv[5] if len(sys.argv) > 5 else '0.05'
MU_INF = '2.989358760739257653'
def prec_for(h):
    return int(3.33 * (6.6 * (-math.log10(h)) + 80))
def solve(h, L, guess):
    x = [arb(g).log() for g in guess]
    for it in range(40):
        mus = [v.exp() for v in x]
        F = S.round2_equations(h, R0, mus)
        res = max(abs(f.mid()) for f in F)
        if res < arb(10) ** (-(ctx.prec // 5)):
            break
        J = arb_mat(L, L); eps = arb(10) ** (-(ctx.prec // 8))
        for j in range(L):
            xp = list(x); xp[j] = xp[j] + eps
            Fp = S.round2_equations(h, R0, [v.exp() for v in xp])
            for k in range(L):
                J[k, j] = ((Fp[k] - F[k]) / eps).mid()
        dx = J.solve(arb_mat([[f.mid()] for f in F]))
        x = [(x[j] - dx[j, 0]).mid() for j in range(L)]
    return [v.exp() for v in x], res, it
prev = None; guess = None
for L in range(L1, L2 + 1):
    t0 = time.time()
    hf = float(top) / (4 * R0 ** (L2 if hmode == 'fixed' else L))
    ctx.prec = prec_for(hf)
    h = arb(top) / (4 * arb(R0) ** (L2 if hmode == 'fixed' else L))
    g = [MU_INF] * (L - 1) + ['2.9912'] if guess is None else [g_.str(30, radius=False) for g_ in guess] + ['2.9912']
    g = g[-L:] if len(g) >= L else [MU_INF] * (L - len(g)) + g
    if guess is not None:
        g = [g_.str(30, radius=False) for g_ in guess[:-1]] + [MU_INF, '2.9912']
        g = g[:L]
    mus, res, it = solve(h, L, g)
    guess = mus
    t, lev = S.config(h, R0, mus)
    ph, _ = S.phi_all(t)
    levmax = [max((ph[i] for i in range(len(t)) if lev[i] == k), key=lambda a: a.mid()) for k in range(L + 1)]
    print(f"R0={R0:g} L={L} h={hf:.3e} prec={ctx.prec} newton_it={it} res={res.str(3, radius=False)}  [{time.time()-t0:.0f}s]")
    print("  mu =", [m.str(12, radius=False) for m in mus])
    print("  max Phi per level [triple,1..L] =", [v.str(10) for v in levmax], flush=True)
    if prev is not None and hmode == 'fixed':
        print("  rel change vs L-1:", [f"{float(abs((levmax[k]-prev[k])/prev[k]).mid()):.3e}" for k in range(len(prev))], flush=True)
    prev = levmax
