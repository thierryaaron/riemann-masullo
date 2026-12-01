"""E3: irregular configurations.  For each, the contact set C_c = {t : Phi(t) >= Phi(y) - (c/alpha)|y-t| for all y}
in the central window, lambda (max weight; optionally max2) for clusters between consecutive contact cuts, and for
clusters between random midpoint cuts (with their log kappa)."""
import sys, time, numpy as np
from multiprocessing import Pool
from kl import Pot, Lam
alpha = 1.0; cpar = 0.6

def config(kind, L, R, seed):
    rng = np.random.default_rng(seed)
    n = L/(2*np.pi); H = 0.64*L + 10 + R
    if kind == 'poisson':
        N = rng.poisson(2*H*n); g = np.sort(rng.uniform(-H, H, N))
    elif kind == 'sine':   # CUE eigenangles scaled: determinantal, sine-kernel locally
        N = int(2*H*n)
        Z = (rng.standard_normal((N, N)) + 1j*rng.standard_normal((N, N)))/np.sqrt(2)
        Q, Rr = np.linalg.qr(Z); Q = Q*(np.diag(Rr)/np.abs(np.diag(Rr)))
        th = np.sort(np.angle(np.linalg.eigvals(Q)))
        g = th/(2*np.pi)*2*H
    elif kind.startswith('sparse'):   # lattice, every m-th site kept on [0, W]; sparse3_2 = m 3, W 2
        _, m, W = kind.split('_'); m = int(m); W = float(W)
        h = 1/n; idx = np.arange(-int(H/h), int(H/h)+1)
        keep = [i for i in idx if not (0 < i*h < W and i % m != 0)]
        g = np.array(keep)*h
    elif kind.startswith('cluster'):  # GUE-like jitter + clumping: lattice, zeros paired at distance h/4 on [0, W]
        _, W = kind.split('_'); W = float(W); h = 1/n
        idx = np.arange(-int(H/h), int(H/h)+1).astype(float)
        sel = (idx*h > 0) & (idx*h < W)
        idx[sel] = np.where(idx[sel] % 2 == 0, idx[sel] + 0.375, idx[sel] - 0.375)
        g = np.sort(idx*h)
    return g

def contact_set(P, lo, hi, R, c):
    y, ph = P.phi_real_fine(lo, hi, per_gap=40)
    # upper envelope via two sweeps (distance transform for |.|)
    env = ph.copy()
    for i in range(1, len(y)):
        env[i] = max(env[i], env[i-1] - (c/P.a)*(y[i]-y[i-1]))
    for i in range(len(y)-2, -1, -1):
        env[i] = max(env[i], env[i+1] - (c/P.a)*(y[i+1]-y[i]))
    sel = (np.abs(y) <= R) & (ph >= env - 1e-9)
    pts = y[sel]
    # merge contact points closer than 1e-3 (same local max)
    out = []
    for p in pts:
        if not out or p - out[-1] > 1e-3: out.append(p)
    return np.array(out), (y, ph)

def run(args):
    kind, L, R, seed, weights = args
    t0 = time.time()
    g = config(kind, L, R, seed)
    P = Pot(g, alpha)
    lo, hi = g[0] + 1, g[-1] - 1
    cs, grid = contact_set(P, lo, hi, R, cpar)
    lines = [f"## {kind} L={L} seed={seed} n={len(g)} contact points in [-{R},{R}]: {len(cs)}  " + " ".join(f"{c:.3f}" for c in cs)]
    J = np.where(np.abs(g) < R + 1.0)[0]
    for weight in weights:
        m = Lam(alpha, g, weight=weight).prepare(J)
        lc = []
        for a_, b_ in zip(cs[:-1], cs[1:]):
            K = np.where((g > a_) & (g < b_))[0]
            if len(K) == 0: continue
            lc.append((a_, b_, len(K), m.lamK(K)))
        # random cuts: midpoints, clusters of width ~1
        rng = np.random.default_rng(seed + 1)
        mids = (g[1:] + g[:-1])/2; mids = mids[np.abs(mids) <= R - 1]
        lr = []
        for _ in range(40):
            a_ = rng.choice(mids); b_ = mids[np.argmin(np.abs(mids - (a_ + 1.0)))]
            K = np.where((g > a_) & (g < b_))[0]
            if len(K) == 0: continue
            lr.append((a_, b_, m.lamK(K), P.kappa(a_, cpar, lo, hi, grid), P.kappa(b_, cpar, lo, hi, grid)))
        lr = np.array(lr)
        lines.append(f"  [{weight}] contact clusters: " + "; ".join(f"({a_:.2f},{b_:.2f}) n={k_} lam={l_:.3g}" for a_, b_, k_, l_ in lc))
        if len(lc): lines.append(f"  [{weight}] max lambda at contact cuts = {max(l for *_, l in lc):.4g}")
        lines.append(f"  [{weight}] random cuts: max lambda {lr[:,2].max():.4g}, median {np.median(lr[:,2]):.3g}; "
                     f"max of log lam - log(1+k1+k2) = {np.max(np.log(lr[:,2]) - np.log(1+np.exp(lr[:,3])+np.exp(lr[:,4]))):.2f}; "
                     f"median log kappa {np.median(lr[:,3]):.2f}")
    lines.append(f"  t={time.time()-t0:.0f}s")
    return "\n".join(lines)

if __name__ == "__main__":
    kinds = sys.argv[1].split(","); Ls = [float(x) for x in sys.argv[2].split(",")]; R = float(sys.argv[3])
    seeds = [int(x) for x in sys.argv[4].split(",")]; weights = sys.argv[5].split(",")
    jobs = [(k, L, R, s, weights) for k in kinds for L in Ls for s in seeds]
    with Pool(int(sys.argv[6]) if len(sys.argv) > 6 else 4) as p:
        for r in p.imap(run, jobs): print(r, flush=True)
