"""E4: zeros off the centre line.  Contact cuts for Phi on the line Im zeta = c (c = mean of -b), vertical cuts.
kinds:  shift_<b>       : all zeros (lattice with two gaps) at real part b  (RH-type, off-centre strip)
        frac_<p>_<b>    : lattice; each zero independently moved to real part +-b with probability p
        band_<w>        : Poisson heights, real parts uniform in [-w, w]   (2D-random, worst case)"""
import sys, time, numpy as np
from multiprocessing import Pool
from kl import Pot, Lam
alpha = 1.0; cpar = 0.6

def config(kind, L, R, seed):
    rng = np.random.default_rng(seed); n = L/(2*np.pi); h = 1/n; H = 0.64*L + 10 + R
    idx = np.arange(-int(H/h), int(H/h)+1)
    parts = kind.split('_')
    if parts[0] == 'shift':
        b0 = float(parts[1]); k = 8
        rm = set(range(-int(2/h) - k//2, -int(2/h) + k//2)) | set(range(int(2/h) - k//2, int(2/h) + k//2))
        idx = np.array([i for i in idx if i not in rm]); g = idx*h; b = np.full(len(g), b0)
        return g, b, idx, h
    if parts[0] == 'frac':
        p, b0 = float(parts[1]), float(parts[2]); g = idx*h
        b = np.where(rng.uniform(size=len(g)) < p, b0*rng.choice([-1, 1], size=len(g)), 0.0)
        return g, b, idx, h
    if parts[0] == 'band':
        w = float(parts[1]); N = rng.poisson(2*H*n); g = np.sort(rng.uniform(-H, H, N)); b = rng.uniform(-w, w, N)
        return g, b, None, None

def contact_on_line(P, c, t0, lo, hi):
    y = np.linspace(lo, hi, 60000)
    ph = P.phi(y, c)
    k = np.argmax(ph - (cpar/P.a)*np.abs(y - t0))
    yy = np.linspace(y[max(k-2,0)], y[min(k+2,len(y)-1)], 2001)
    ph2 = P.phi(yy, c); k2 = np.argmax(ph2 - (cpar/P.a)*np.abs(yy - t0))
    return yy[k2], (y, ph)

def run(args):
    kind, L, R, seed, weight = args
    t0 = time.time()
    g, b, idx, h = config(kind, L, R, seed)
    P = Pot(g, alpha, b)
    lo, hi = g[0] + 1, g[-1] - 1
    out = []
    for c in sorted(set([0.0, float(-np.median(b))])):
        tl, grid = contact_on_line(P, c, -2.0, lo, hi)
        tr, _ = contact_on_line(P, c, 2.0, lo, hi)
        if tr - tl < 0.5:
            tr, _ = contact_on_line(P, c, 4.0, lo, hi)
        y, ph = grid
        def q(t):   # sup_y [Phi(y+ic) - Phi(t+iv) - (cpar)|y-t|]  over v
            v, phv = P.vertical(t, nv=1601)
            return float(np.max(ph - (cpar/alpha)*np.abs(y - t)) - phv.min()), float(P.phi([t], c)[0] - phv.min())
        out.append((c, tl, tr, q(tl), q(tr)))
    tl_all = min(o[1] for o in out); tr_all = max(o[2] for o in out)
    J = np.where((g > tl_all - 1.0) & (g < tr_all + 1.0))[0]
    m = Lam(alpha, g, b, weight=weight, idx=idx, h=h).prepare(J)
    s = [f"## {kind} L={L} seed={seed} n={len(g)} offline={np.sum(b != 0)}"]
    for c, tl, tr, (q1, D1), (q2, D2) in out:
        K = np.where((g > tl) & (g < tr))[0]
        lam = m.lamK(K)
        # also: random vertical cuts for comparison (midpoints of heights)
        s.append(f"  line c={c:+.3f}: cuts ({tl:.3f},{tr:.3f}) |K|={len(K)} lam={lam:.4g}  q=({q1:.2f},{q2:.2f})  drop D=({D1:.2f},{D2:.2f})")
    s.append(f"  t={time.time()-t0:.0f}s")
    return "\n".join(s)

if __name__ == "__main__":
    kinds = sys.argv[1].split(","); Ls = [float(x) for x in sys.argv[2].split(",")]; R = float(sys.argv[3])
    seeds = [int(x) for x in sys.argv[4].split(",")]; weight = sys.argv[5]
    jobs = [(k, L, R, s, weight) for k in kinds for L in Ls for s in seeds]
    with Pool(int(sys.argv[6]) if len(sys.argv) > 6 else 2) as p:
        for r in p.imap(run, jobs): print(r, flush=True)
