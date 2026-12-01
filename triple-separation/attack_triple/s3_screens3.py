"""s = 3, one tuned parameter per level, each level screening the source just inside it:
level 1 cancels the first moment over C_1 of the odd lift of the triple (+1 at h/2, -1 at -h/2);
level k >= 2 cancels the first moment over C_k of the odd lift of the previous level's anchors
(+1 at d_{k-1}, -1 at -d_{k-1}).  Screens +-d_k{1, mu_k, nu}, nu = 4, d_k = d_1 R0^(k-1), d_1 = R0 h.
(Tuning every level to the triple's source, as in s3_screens.py, hides the triple but lets the
intermediate levels' own sources leak at large R0: there the outer levels converge to other roots,
mu = 3.09 or 5.57; see s3_screens_R1e5.out.  Here the inner mu_k all converge to the same value.)
usage: python3 s3_screens3.py R0 L1,L2,..."""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse, K as Kc

s = 3.0; sig = mp.mpf(s) / 2; nu = mp.mpf(4)
R0 = mp.mpf(sys.argv[1]); Ls = [int(x) for x in sys.argv[2].split(",")]

def config(h, L, mus):
    t = [-h / 2, mp.mpf(0), h / 2]; d = R0 * h; idx = [3]; anchors = []
    for k in range(L):
        anchors.append(len(t))
        for f in (1, mus[k], nu):
            t += [f * d, -f * d]
        idx.append(len(t)); d *= R0
    return t, idx, anchors

def equations(h, L, x):
    mus = [mp.exp(mp.re(v)) for v in x]
    t, idx, anchors = config(h, L, mus); n = len(t)
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            G[i, j] = G[j, i] = Kc(t[i] - t[j], sig)
    out = []
    for k in range(L):
        src = (0, 2) if k == 0 else (anchors[k - 1], anchors[k - 1] + 1)
        e = mp.matrix(n, 1); e[src[1]] = 1 if k == 0 else -1; e[src[0]] = -1 if k == 0 else 1
        c = mp.lu_solve(G, e)
        own = range(3) if k == 0 else range(idx[k - 1], idx[k])
        ms = mp.fsum(c[j] * t[j] for j in own)
        out.append(mp.fsum(c[j] * t[j] for j in range(idx[k + 1])) / ms)
    return out

for L in Ls:
    top = mp.mpf('0.05'); h = top / (nu * R0 ** L)
    mp.mp.dps = int(6.6 * float(-mp.log10(h)) + 60)
    t0 = time.time()
    try:
        sol = mp.findroot(lambda *x: equations(h, L, x), [mp.log(3)] * L, tol=mp.mpf(10) ** (-mp.mp.dps // 3), maxsteps=60)
    except Exception as ex:
        print(f"L={L}: findroot failed: {str(ex)[:120]}", flush=True); continue
    x = [sol[i] for i in range(L)] if isinstance(sol, mp.matrix) else [sol]
    mus = [mp.exp(mp.re(v)) for v in x]
    res = max(abs(v) for v in equations(h, L, [mp.log(m) for m in mus]))
    t, idx, _ = config(h, L, mus)
    a = analyse(t, s); ph = [float(v) for v in a["Phi"]]
    zmax = int(np.argmax(ph))
    lev = [max(ph[idx[k]:idx[k + 1]]) for k in range(L)]
    iso = max(float(v) for v in analyse([-h / 2, mp.mpf(0), h / 2], s)["Phi"])
    print(f"s=3 R0={float(R0):.0e} L={L} h={float(h):.1e}: {len(t)} zeros; mu={[mp.nstr(m, 7) for m in mus]}; residual {mp.nstr(res, 3)}\n"
          f"   max Phi = {max(ph):.4g} at |t|={abs(float(t[zmax])):.1e}; Phi(triple) = {ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}; "
          f"max Phi per level = {[f'{v:.3g}' for v in lev]}; isolated triple {iso:.3g}  [{time.time()-t0:.0f}s, dps {mp.mp.dps}]", flush=True)
