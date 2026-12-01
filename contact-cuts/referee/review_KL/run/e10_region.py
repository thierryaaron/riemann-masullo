"""E10: region cuts (O3) vs vertical contact cuts on adversarial off-line configurations.
Inside |height| < W0: 'columns' of k zeros at heights j*Delta, real parts b = (-1)^j * b0 (+ small spread in b),
so that every vertical cut passes close to dense off-line columns, while a crossing path can weave between them.
Outside: centre-line lattice of the same density (padding).  zeta-height of a zero = -b.
Region cut = maximin top-bottom path of Phi on a grid (widest path); cluster = zeros between the two region paths
(flood fill).  Vertical cut = contact-style best vertical in the same window (max of min_v Phi, Lipschitz-penalised)."""
import sys, time, numpy as np
from collections import deque
from kl import Pot, Lam, logabs_b
alpha = 1.0; kap = 0.6

def config(L, Delta, b0, W0=8.0, spread=0.15, seed=0, levels=None):
    n = L/(2*np.pi); h = 1/n; H = 0.64*L + 10 + W0
    k = max(1, int(round(n*Delta)))
    g = []; b = []
    lev = [((-1)**j)*b0 for j in range(2)] if levels is None else levels
    for j in range(int(-W0/Delta), int(W0/Delta) + 1):
        for i in range(k):
            g.append(j*Delta); b.append(lev[j % len(lev)] + spread*(i - (k-1)/2)/max(k-1, 1))
    lat = np.arange(-H, H, h); lat = lat[np.abs(lat) > W0 + Delta/2]
    g = np.concatenate([np.array(g), lat]); b = np.concatenate([np.array(b), np.zeros(len(lat))])
    o = np.argsort(g, kind='stable'); return g[o], b[o], k

def phi_grid(g, b, xs, vs):
    P = np.empty((len(vs), len(xs)))
    for i, v in enumerate(vs):
        P[i] = logabs_b(xs, v, g, b, alpha)
    return P

def widest_path(P):
    """maximin path from top row to bottom row (4-neighbour grid). Returns threshold and boolean mask of the path."""
    nv, nx = P.shape
    order = np.argsort(-P, axis=None)
    parent = np.arange(nv*nx + 2); TOP, BOT = nv*nx, nv*nx + 1
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    def union(a, c):
        ra, rc = find(a), find(c)
        if ra != rc: parent[ra] = rc
    on = np.zeros(nv*nx, bool)
    for idx in order:
        on[idx] = True
        i, j = divmod(idx, nx)
        if i == 0: union(idx, TOP)
        if i == nv - 1: union(idx, BOT)
        for di, dj in ((1,0),(-1,0),(0,1),(0,-1)):
            ii, jj = i + di, j + dj
            if 0 <= ii < nv and 0 <= jj < nx and on[ii*nx + jj]: union(idx, ii*nx + jj)
        if find(TOP) == find(BOT):
            thr = P.flat[idx]; break
    # extract a path within {P >= thr} by BFS
    ok = P >= thr
    prev = -np.ones(nv*nx, int); dq = deque()
    for j in range(nx):
        if ok[0, j]: dq.append(j); prev[j] = j
    end = None
    while dq:
        c = dq.popleft(); i, j = divmod(c, nx)
        if i == nv - 1: end = c; break
        for di, dj in ((1,0),(0,1),(0,-1),(-1,0)):
            ii, jj = i + di, j + dj
            if 0 <= ii < nv and 0 <= jj < nx and ok[ii, jj] and prev[ii*nx + jj] < 0:
                prev[ii*nx + jj] = c; dq.append(ii*nx + jj)
    mask = np.zeros((nv, nx), bool); c = end
    while True:
        i, j = divmod(c, nx); mask[i, j] = True
        if prev[c] == c: break
        c = prev[c]
    return thr, mask

def left_of(mask, xs, vs, g, b):
    """True for zeros left of the path (flood fill from the left column in the complement of the path)."""
    nv, nx = mask.shape; seen = np.zeros_like(mask); dq = deque()
    for i in range(nv):
        if not mask[i, 0]: seen[i, 0] = True; dq.append((i, 0))
    while dq:
        i, j = dq.popleft()
        for di, dj in ((1,0),(-1,0),(0,1),(0,-1)):
            ii, jj = i + di, j + dj
            if 0 <= ii < nv and 0 <= jj < nx and not mask[ii, jj] and not seen[ii, jj]:
                seen[ii, jj] = True; dq.append((ii, jj))
    out = np.zeros(len(g), bool)
    for m in range(len(g)):
        if g[m] < xs[0]: out[m] = True; continue
        if g[m] > xs[-1]: continue
        j = int(np.clip(np.searchsorted(xs, g[m]), 0, nx - 1)); i = int(np.argmin(np.abs(vs - (-b[m]))))
        out[m] = seen[i, j]
    return out

def run(L, Delta, b0, weight='max', spread=0.15, levels=None):
    t0 = time.time()
    g, b, k = config(L, Delta, b0, spread=spread, levels=levels)
    n = L/(2*np.pi)
    res = {}
    vs = np.linspace(-0.97*alpha, 0.97*alpha, 241)
    cuts = {}
    for side, tc in (('L', -2.0*Delta - Delta/2), ('R', 2.0*Delta + Delta/2)):
        xs = np.linspace(tc - 1.6*Delta, tc + 1.6*Delta, int(3.2*Delta*n*30) + 1)
        P = phi_grid(g, b, xs, vs)
        mvert = P.min(axis=0)                       # vertical-cut value at each x
        # best vertical cut avoiding zero heights
        jbest = int(np.argmax(mvert)); tv = xs[jbest]
        thr, mask = widest_path(P)
        cuts[side] = dict(tv=tv, mv=mvert[jbest], mreg=thr, mask=mask, xs=xs)
    # clusters
    Kv = np.where((g > cuts['L']['tv']) & (g < cuts['R']['tv']))[0]
    leftL = left_of(cuts['L']['mask'], cuts['L']['xs'], vs, g, b)
    leftR = left_of(cuts['R']['mask'], cuts['R']['xs'], vs, g, b)
    Kr = np.where((~leftL) & leftR)[0]
    J = np.where((g > cuts['L']['xs'][0] - 1.0) & (g < cuts['R']['xs'][-1] + 1.0))[0]
    m = Lam(alpha, g, b, weight=weight).prepare(J)
    lv = m.lamK(Kv); lr = m.lamK(Kr)
    return (f"L={L} Delta={Delta} b0={b0} k={k} n={len(g)} prec={m.prec}: "
            f"vertical: m=({cuts['L']['mv']:.2f},{cuts['R']['mv']:.2f}) |K|={len(Kv)} lam={lv:.4g} || "
            f"region: m*=({cuts['L']['mreg']:.2f},{cuts['R']['mreg']:.2f}) |K|={len(Kr)} lam={lr:.4g} || "
            f"pass-level gain=({cuts['L']['mreg']-cuts['L']['mv']:.2f},{cuts['R']['mreg']-cuts['R']['mv']:.2f})  t={time.time()-t0:.0f}s")

if __name__ == "__main__":
    for L in [float(x) for x in sys.argv[1].split(",")]:
        for D in [float(x) for x in sys.argv[2].split(",")]:
            for b0 in [float(x) for x in sys.argv[3].split(",")]:
                print(run(L, D, b0, weight=sys.argv[4] if len(sys.argv) > 4 else 'max'), flush=True)
