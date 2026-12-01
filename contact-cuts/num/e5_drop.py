"""E5: potential-only test at large alpha*L.  For configurations with off-line zeros, find the contact points of
Phi (centre line, Lipschitz kappa/alpha) in a central window and report q(t) = sup_y[Phi(y) - (kappa/alpha)|y-t|]
- min_v Phi(t+iv) at each contact point (q = vertical drop D at a contact point).  Theorem 2 gives
lambda' <= A0 + A1 (e^{q1} + e^{q2})."""
import sys, numpy as np
alpha = 1.0; kap = 0.6; RC = 25.0

def logb(y, v, g, b):
    X = np.pi*(y[:, None] - g[None, :])/(4*alpha)
    s2 = np.sinh(np.clip(X, -60, 60))**2
    num = s2 + np.sin(np.pi*(v + b[None, :])/(4*alpha))**2
    den = s2 + np.cos(np.pi*(v - b[None, :])/(4*alpha))**2
    with np.errstate(divide='ignore'):
        return 0.5*(np.log(num) - np.log(den)).sum(axis=1)

def phi(y, v, g, b, chunk=2000):
    out = np.empty(len(y))
    for i in range(0, len(y), chunk):
        yy = y[i:i+chunk]
        lo, hi = np.searchsorted(g, [yy[0] - RC, yy[-1] + RC])
        out[i:i+chunk] = logb(yy, v, g[lo:hi], b[lo:hi])
    return out

def config(kind, L, H, rng):
    n = L/(2*np.pi)
    p = kind.split('_')
    if p[0] == 'band':      # Poisson heights, real parts uniform in [-w, w]
        w = float(p[1]); N = rng.poisson(2*H*n); g = np.sort(rng.uniform(-H, H, N)); b = rng.uniform(-w, w, N)
    elif p[0] == 'gueband':  # sine-process-like heights (jittered lattice, a cheap stand-in), real parts uniform in [-w, w]
        w = float(p[1]); h = 1/n; g = np.arange(-H, H, h) + rng.normal(0, 0.25*h, int(2*H/h)+1)[:len(np.arange(-H, H, h))]
        g = np.sort(g); b = rng.uniform(-w, w, len(g))
    elif p[0] == 'frac':     # lattice heights, fraction p moved to +-b0
        q, b0 = float(p[1]), float(p[2]); h = 1/n; g = np.arange(-H, H, h)
        b = np.where(rng.uniform(size=len(g)) < q, b0*rng.choice([-1, 1], size=len(g)), 0.0)
    elif p[0] == 'poisson':  # on-line Poisson (control)
        N = rng.poisson(2*H*n); g = np.sort(rng.uniform(-H, H, N)); b = np.zeros(N)
    return g, b

def run(kind, L, seed):
    rng = np.random.default_rng(seed)
    W = 10.0
    H = (alpha/kap)*(alpha*L/2)*1.3 + W + 2*RC
    g, b = config(kind, L, H, rng)
    # grid: uniform + per-gap points
    span = H - RC
    y = np.unique(np.concatenate([np.linspace(-span, span, int(40*L*span/np.pi)), (g[1:]+g[:-1])/2]))
    y = y[np.abs(y) < span]
    ph = phi(y, 0.0, g, b)
    env = ph.copy()
    for i in range(1, len(y)): env[i] = max(env[i], env[i-1] - (kap/alpha)*(y[i]-y[i-1]))
    for i in range(len(y)-2, -1, -1): env[i] = max(env[i], env[i+1] - (kap/alpha)*(y[i+1]-y[i]))
    cs = y[(np.abs(y) <= W) & (ph >= env - 1e-9)]
    # merge
    pts = []
    for c in cs:
        if not pts or c - pts[-1] > 1e-2: pts.append(c)
    vs = np.linspace(-0.999*alpha, 0.999*alpha, 801)
    qs = []
    for t in pts:
        mv = min(phi(np.array([t]), v, g, b)[0] for v in vs)
        qs.append(float(np.max(ph - (kap/alpha)*np.abs(y - t)) - mv))
    return len(pts), qs

if __name__ == "__main__":
    kinds = sys.argv[1].split(","); Ls = [float(x) for x in sys.argv[2].split(",")]; seeds = [int(x) for x in sys.argv[3].split(",")]
    for kind in kinds:
        for L in Ls:
            allq = []; npts = []
            for s in seeds:
                k, qs = run(kind, L, s); npts.append(k); allq.append(min(qs) if qs else np.nan)
            print(f"{kind:14s} aL={L:5.0f}  #contact/window(20): {npts}  min q per seed: " + " ".join(f"{q:.2f}" for q in allq), flush=True)
