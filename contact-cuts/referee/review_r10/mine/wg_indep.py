"""Referee's independent check of BS22 section 7 (well + guard family against vertical cuts).

Imports nothing from BS22. Green function of the strip |Im| < al evaluated through complex
exponentials (not the squared-modulus formula of pot.py):
  G(z, w) = -log|sinh(s(z-w))| + log|cosh(s(z-conj w))|,  s = pi/(4 al),
  log|sinh u| = |Re u| - log 2 + log|1 - exp(-2 sgn(Re u) u)|, same for cosh with +.
Quantities (alpha = 1, evaluation line c'):
  A_c(y)   = U(y + i c')                (S-potential of the zeros; envelope uses it)
  env(t)   = sup_y [ -A_c(y) - kap |y - t| ]
  S(t)     = sup_{|v| < al''} U''(t + i v)  (U'' = potential in the strip of half-width al'')
  q(t)     = env(t) + S(t)             vertical drop (round 9's Q-hat; al'' = al gives BS22's q)
  curved   = min over crossings of max [env(Re w) + U''(w)]  (Dijkstra minimax on a grid, upper half,
             using the v -> -v symmetry)
Usage: wg_indep.py L variant   (variant: base, kap018, eta05, eta05c, line25, spread, jitter, curved, plain)
"""
import numpy as np, sys, time, heapq

def zeros(L, H=0.4, w=0.5, f=3.2, P=3.0, spread=0.0, jitter=0.0, seed=1):
    n = L / (2 * np.pi)
    xs = (np.arange(int(round(n * P))) + 0.5) / n - P / 2
    keep = np.abs(xs) > H / 2
    rem = int((~keep).sum()); m = max(1, int(round(f * rem / 2)))
    on = xs[keep]
    if jitter > 0:
        rng = np.random.default_rng(seed)
        on = on + rng.uniform(-jitter, jitter, on.size) / n
    gx = (np.arange(m) - (m - 1) / 2) * spread if spread > 0 else np.zeros(m)
    g = np.concatenate([on, gx, gx]); v = np.concatenate([np.zeros(on.size), np.full(m, w), np.full(m, -w)])
    return g, v, m, rem, n

def replicate(g, v, P=3.0, R=7):
    k = np.arange(-R, R + 1)
    return (g[None, :] + P * k[:, None]).ravel(), np.tile(v, k.size)

def U(x, y, zg, zv, al=1.0, chunk=1500):
    """U(x + i y) for arrays x, y of equal shape (flattened), zeros zg + i zv (strip coordinates)."""
    x = np.asarray(x, float).ravel(); y = np.asarray(y, float)
    y = np.full(x.shape, float(y)) if y.ndim == 0 else y.ravel()
    s = np.pi / (4 * al); zw = zg + 1j * zv; zwb = np.conj(zw)
    out = np.empty(x.size)
    for i in range(0, x.size, chunk):
        z = (x[i:i + chunk] + 1j * y[i:i + chunk])[:, None]
        u1 = s * (z - zw[None, :]); u2 = s * (z - zwb[None, :])
        sg = np.where(u1.real >= 0, 1.0, -1.0)
        with np.errstate(divide='ignore'):
            t1 = np.log(np.abs(1 - np.exp(-2 * sg * u1)))
        t2 = np.log(np.abs(1 + np.exp(-2 * sg * u2)))
        out[i:i + chunk] = (-t1 + t2).sum(1)
    return out

def envelope(tq, yy, Ay, kap):
    f = np.where(np.isfinite(Ay), -Ay, -1e300)
    return np.array([np.max(f - kap * np.abs(yy - t)) for t in tq])

def vsup(t, zg, zv, al2, w, nv=160):
    V = np.unique(np.concatenate([np.linspace(0, 0.999 * al2, nv), np.clip(w + np.linspace(-0.06, 0.06, 61), 0, 0.999 * al2)]))
    TT, VV = np.meshgrid(t, V)
    M = U(TT, VV, zg, zv, al2).reshape(VV.shape)
    M = np.where(np.isfinite(M), M, 1e300)
    j = np.argmax(M, axis=0); best = M[j, np.arange(t.size)]
    lo = V[np.maximum(j - 1, 0)]; hi = V[np.minimum(j + 1, V.size - 1)]
    gr = (np.sqrt(5) - 1) / 2
    a, b = lo.copy(), hi.copy()
    c = b - gr * (b - a); d = a + gr * (b - a)
    fc = U(t, c, zg, zv, al2); fd = U(t, d, zg, zv, al2)
    for _ in range(25):
        left = fc > fd
        b = np.where(left, d, b); a = np.where(left, a, c)
        d_new = np.where(left, c, a + gr * (b - a)); c_new = np.where(left, b - gr * (b - a), d)
        c, d = c_new, d_new
        fc = U(t, c, zg, zv, al2); fd = U(t, d, zg, zv, al2)
    return np.maximum(best, np.maximum(fc, fd))

def curved(xg, vg, W):
    """minimax path value from row 0 (axis) to last row (top), 8-neighbour, node weights W[v, x]."""
    nv, nx = W.shape; INF = np.inf
    best = np.full(W.shape, INF); h = []
    for i in range(nx):
        best[0, i] = W[0, i]; heapq.heappush(h, (W[0, i], 0, i))
    while h:
        c, a, b = heapq.heappop(h)
        if c > best[a, b]: continue
        if a == nv - 1: return c
        for da in (-1, 0, 1):
            for db in (-1, 0, 1):
                aa, bb = a + da, b + db
                if 0 <= aa < nv and 0 <= bb < nx:
                    cc = max(c, W[aa, bb])
                    if cc < best[aa, bb]:
                        best[aa, bb] = cc; heapq.heappush(h, (cc, aa, bb))
    return INF

def run(L, variant):
    al = 1.0; kap = 0.15; eta = 0.0; cl = 0.0; spread = 0.0; jitter = 0.0
    if variant == 'kap018': kap = 0.018
    if variant in ('eta05', 'eta05c'): eta = 0.05
    if variant == 'line25': cl = 0.25
    if variant == 'spread': spread = 0.001
    if variant == 'jitter': jitter = 0.3
    g, v, m, rem, n = zeros(L, spread=spread, jitter=jitter)
    zg, zv = replicate(g, v)
    t0 = time.time()
    # evaluation-line potential (S-potential) over three periods, fine grid
    yy = np.linspace(-4.5, 4.5, 18001)
    Ay = U(yy, cl, zg, zv, al)
    ia = np.argmin(np.where(np.isfinite(Ay), Ay, np.inf))
    # coarse scan over a period, then fine near the best coarse point
    tc = np.linspace(-1.5, 1.5, 601)
    al2 = al + eta
    Sc = vsup(tc, zg, zv, al2, 0.5, nv=80)
    qc = envelope(tc, yy, Ay, kap) + Sc
    i0 = np.argmin(qc)
    tf = np.linspace(tc[i0] - 0.03, tc[i0] + 0.03, 601)
    # also the mirror side (the family is symmetric in x)
    tf = np.concatenate([tf, -tf])
    Sf = vsup(tf, zg, zv, al2, 0.5)
    qf = envelope(tf, yy, Ay, kap) + Sf
    j = np.argmin(qf)
    res = dict(L=L, var=variant, m=m, rem=rem, Amin=Ay[ia], xA=yy[ia], q_coarse=qc[i0], t_coarse=tc[i0],
               q=qf[j], t=tf[j], ubar_min=min(Sc.min(), Sf.min()))
    if variant in ('base', 'curved', 'kap018', 'eta05c'):
        xg = np.linspace(-0.45, 0.45, 361); vg = np.linspace(0, 0.995 * al2, 160)
        X, V = np.meshgrid(xg, vg)
        Ug = U(X, V, zg, zv, al2).reshape(V.shape)
        env_x = envelope(xg, yy, Ay, kap)
        Wt = np.where(np.isfinite(Ug), Ug, 1e300) + env_x[None, :]
        res['curved'] = curved(xg, vg, Wt)
        res['pistar_minus_Amin'] = curved(xg, vg, np.where(np.isfinite(Ug), Ug, 1e300)) - Ay[ia]
    res['sec'] = time.time() - t0
    return res

if __name__ == "__main__":
    L = float(sys.argv[1]); variants = sys.argv[2:] or ['base']
    for var in variants:
        r = run(L, var)
        s = (f"L={r['L']:4.0f} {r['var']:7s} m={r['m']:3d} removed={r['rem']:3d} | A_min {r['Amin']:9.4f} at {r['xA']:+.4f} | "
             f"min_t q {r['q']:8.4f} (q/L {r['q']/L:.5f}) at t={r['t']:+.4f} [coarse {r['q_coarse']:.4f} at {r['t_coarse']:+.3f}] | min ubar {r['ubar_min']:9.4f}")
        if 'curved' in r:
            s += f" | curved drop {r['curved']:.4f}, pi*-A_min {r['pistar_minus_Amin']:+.4f}"
        print(s + f" | {r['sec']:.0f}s", flush=True)
