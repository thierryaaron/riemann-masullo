"""s = 3, two tuned parameters per level (mu_k, nu_k) for k >= 2 (level 1: mu_1 only, nu_1 = 4).
Conditions at level k: the odd lift of the triple (+1 at h/2, -1 at -h/2) AND, for k >= 2, the odd lift
of the previous level's anchors (+1 at d_{k-1}, -1 at -d_{k-1}) have zero first moment over
C_k = triple + levels 1..k (each normalised by its moment over its own source nodes).
Geometric levels d_k = d_1 R0^(k-1), d_1 = R0 h.  See s3_screens.py.
usage: python3 s3_screens2.py R0 L1,L2,..."""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse, K as Kc

s = 3.0; sig = mp.mpf(s) / 2
R0 = mp.mpf(sys.argv[1]); Ls = [int(x) for x in sys.argv[2].split(",")]

def config(h, L, mus, nus):
    t = [-h / 2, mp.mpf(0), h / 2]; d = R0 * h; idx = [3]; anchors = []
    for k in range(L):
        anchors.append(len(t))
        for f in (1, mus[k], nus[k]):
            t += [f * d, -f * d]
        idx.append(len(t)); d *= R0
    return t, idx, anchors

def equations(h, L, x):
    x = [mp.exp(mp.re(v)) for v in x]          # log-parametrisation keeps mu, nu > 0
    mus = list(x[:L]); nus = [mp.mpf(4)] + list(x[L:])
    t, idx, anchors = config(h, L, mus, nus); n = len(t)
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            G[i, j] = G[j, i] = Kc(t[i] - t[j], sig)
    e = mp.matrix(n, 1); e[2] = 1; e[0] = -1
    c = mp.lu_solve(G, e)
    m0 = mp.fsum(c[j] * t[j] for j in range(3))
    out = [mp.fsum(c[j] * t[j] for j in range(idx[k + 1])) / m0 for k in range(L)]
    for k in range(1, L):
        a = anchors[k - 1]
        e = mp.matrix(n, 1); e[a] = 1; e[a + 1] = -1
        c = mp.lu_solve(G, e)
        ms = mp.fsum(c[j] * t[j] for j in (a, a + 1))
        out.append(mp.fsum(c[j] * t[j] for j in range(idx[k + 1])) / ms)
    return out

for L in Ls:
    top = mp.mpf('0.05'); h = top / (4 * R0 ** L)
    mp.mp.dps = int(6.6 * float(-mp.log10(h)) + 60)
    t0 = time.time()
    x0 = [mp.log(3)] * L + [mp.log(4)] * (L - 1)
    try:
        sol = mp.findroot(lambda *x: equations(h, L, x), x0, tol=mp.mpf(10) ** (-mp.mp.dps // 3), maxsteps=60)
    except Exception as ex:
        print(f"L={L}: findroot failed: {str(ex)[:120]}", flush=True); continue
    x = [sol[i] for i in range(2 * L - 1)] if isinstance(sol, mp.matrix) else [sol]
    x = [mp.exp(mp.re(v)) for v in x]
    res = max(abs(v) for v in equations(h, L, [mp.log(v) for v in x]))
    mus = x[:L]; nus = [mp.mpf(4)] + x[L:]
    t, idx, _ = config(h, L, mus, nus)
    a = analyse(t, s); ph = [float(v) for v in a["Phi"]]
    zmax = int(np.argmax(ph))
    lev = [max(ph[idx[k]:idx[k + 1]]) for k in range(L)]
    print(f"s=3 R0={float(R0):.0e} L={L} h={float(h):.1e}: {len(t)} zeros; mu={[mp.nstr(m, 7) for m in mus]} nu={[mp.nstr(m, 7) for m in nus]}\n"
          f"   max Phi = {max(ph):.4g} at |t|={abs(float(t[zmax])):.1e}; Phi(triple) = {ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}; "
          f"max Phi per level = {[f'{v:.3g}' for v in lev]}; residual {mp.nstr(res, 3)}  [{time.time()-t0:.0f}s, dps {mp.mp.dps}]", flush=True)
