"""Theorem SP geometry [N]: for a contact point p (here: the axis minimum, which is a contact point) and eps = 1,
the component C of {U + h < lambda}, lambda = U(p) + 2.5 eps, h = eps cosh(pi(x-p)/4al) cos(pi v/4al):
does it reach both boundary lines; its horizontal half-width vs X; the length of the shortest crossing inside C
(Dijkstra on the 8-neighbour grid graph) vs the bound 2al + 4X + 4 I0/eps; and max U on that crossing - U(p).
(Strip model S'' = S, al = 1, as in the scout's scripts.)"""
import numpy as np, sys, time
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
sys.path.insert(0, '.')
from r10_pot import logb, replicate
from r10_dip_refine import config as wg_config
al = 1.0
def run(name, gam, vz, P, eps=1.0, nx=700, nv=241, xpad=None):
    G, W = replicate(gam, vz, P, 10)
    xa = np.linspace(0, P, 4000, endpoint=False); A = -logb(xa, 0.0, G, W, al)
    p = xa[np.nanargmin(np.where(np.isfinite(A), A, np.inf))]; Up = np.nanmin(np.where(np.isfinite(A), A, np.inf))
    lam = Up + 2.5 * eps; Lp = Up + 3 * eps
    X = 4 * al / np.pi * np.arccosh(np.sqrt(2) * Lp / eps)
    xr = X + 1 if xpad is None else xpad
    x = np.linspace(p - xr, p + xr, nx); v = np.linspace(-al * 0.999, al * 0.999, nv)
    U = np.array([-logb(x, vv, G, W, al) for vv in v])
    h = eps * np.cosh(np.pi * (x[None, :] - p) / (4 * al)) * np.cos(np.pi * v[:, None] / (4 * al))
    u = U + h
    lab, _ = ndimage.label(u < lam, structure=np.ones((3, 3)))
    i0 = np.argmin(np.abs(v)); j0 = np.argmin(np.abs(x - p)); c = lab[i0, j0]
    Cm = lab == c
    reach = Cm[0].any() and Cm[-1].any()
    xs = x[Cm.any(0)]; halfw = max(p - xs.min(), xs.max() - p)
    # Dijkstra inside C: nodes = cells of C, 8-neighbour edges with Euclidean length
    idx = -np.ones(Cm.shape, int); nodes = np.argwhere(Cm); idx[Cm] = np.arange(len(nodes))
    dx = x[1] - x[0]; dv = v[1] - v[0]; rows, cols, wts = [], [], []
    for di, dj in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        a = nodes; b = nodes + [di, dj]
        ok = (b[:, 0] >= 0) & (b[:, 0] < Cm.shape[0]) & (b[:, 1] >= 0) & (b[:, 1] < Cm.shape[1])
        a, b = a[ok], b[ok]; ok2 = Cm[b[:, 0], b[:, 1]]; a, b = a[ok2], b[ok2]
        rows += list(idx[a[:, 0], a[:, 1]]); cols += list(idx[b[:, 0], b[:, 1]]); wts += [np.hypot(di * dv, dj * dx)] * len(a)
    Gm = coo_matrix((wts, (rows, cols)), shape=(len(nodes), len(nodes))).tocsr()
    bot = idx[0][Cm[0]]; top = set(idx[-1][Cm[-1]])
    dist, pred, _src = dijkstra(Gm, directed=False, indices=bot, min_only=True, return_predecessors=True)
    tops = np.array(sorted(top)); k = tops[np.argmin(dist[tops])]; plen = dist[k]
    path = [k]
    while pred[path[-1]] >= 0: path.append(pred[path[-1]])
    pn = nodes[path]; Umax_path = U[pn[:, 0], pn[:, 1]].max(); exc = np.ptp(x[pn[:, 1]])
    straight_ok = any(Cm[:, j].all() for j in range(Cm.shape[1]))
    # I0 bound from the grid gradient of u (finite differences, |grad u| capped where u > Lp + eps)
    gv, gx = np.gradient(np.minimum(u, Lp + eps), dv, dx); I0 = np.sum(np.hypot(gx, gv)) * dx * dv
    bound = 2 * al + 4 * X + 4 * I0 / eps
    print(f"{name:26s} U(p)={Up:8.3f} | reaches both lines: {reach} | half-width {halfw:5.2f} <= X = {X:5.2f} | "
          f"shortest crossing in C: length {plen:6.2f} (bound (iii) {bound:8.1f}), x-excursion {exc:5.3f}, a vertical line inside C: {straight_ok} | max U on it - U(p) = {Umax_path-Up:6.3f} (<= {2.5*eps:.3f})", flush=True)
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "tight":
        # small eps, L = 240 well+guard: the crossing must go round the guard (straight excess 0.35 > 2.5 eps)
        g2, v2, m, rem = wg_config(240., 0.4, 0.5, 3.2, P=3.0)
        run("well+guard L=240 eps=0.05", g2 + 1.5, v2, 3.0, eps=0.05, nx=1600, nv=321, xpad=1.0)
    else:
        rng = np.random.default_rng(5)
        for L in (60., 120.):
            n = L / (2 * np.pi); P = 4.0; k = int(round(n * P / 2))
            g = np.sort(rng.uniform(0, P, k)); w = rng.uniform(0, 0.5, k)
            run(f"sym random pairs L={L:.0f}", np.r_[g, g], np.r_[w, -w], P)
            g2, v2, m, rem = wg_config(L, 0.4, 0.5, 3.2, P=3.0)
            run(f"well+guard L={L:.0f}", g2 + 1.5, v2, 3.0)
