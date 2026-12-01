"""E6: a configuration satisfying IsRegularCut for every eps once L is large: period-1 modulation,
density r*n on [k, k+1/2) and (2-r)*n on [k+1/2, k+1) (every unit window has n +- O(1) zeros, gaps -> 0).
Compare lambda for a cluster with cuts in the dense halves vs cuts at contact points (sparse halves)."""
import sys, time, numpy as np
from multiprocessing import Pool
from kl import Pot, Lam
alpha = 1.0; cpar = 0.6
def run(args):
    L, r = args
    t0 = time.time(); n = L/(2*np.pi); H = 0.64*L + 14
    # integer grid of resolution h/q so that both spacings are integer multiples (exact Gram caching)
    q = 20; hq = 1/(n*q)
    sd = int(round(q/r)); ss = int(round(q/(2-r)))   # dense / sparse step in grid units
    pts = []; x = int(-H/hq)
    while x*hq < H:
        frac = (x*hq) % 1.0
        pts.append(x); x += sd if frac < 0.5 else ss
    idx = np.array(pts); g = idx*hq
    P = Pot(g, alpha); lo, hi = g[0]+1, g[-1]-1; grid = P.phi_real_fine(lo, hi)
    def mid_near(t): i = np.searchsorted(g, t); return (g[i-1]+g[i])/2
    dense = (mid_near(-2.75), mid_near(2.25))     # middles of dense halves [-3,-2.5) and [2, 2.5)
    tl = P.contact(-2.75, cpar, lo, hi, grid); tr = P.contact(2.25, cpar, lo, hi, grid)
    J = np.where((g > -4) & (g < 4))[0]
    m = Lam(alpha, g, weight='max', idx=idx, h=hq).prepare(J)
    out = []
    for nm, (a_, b_) in [("dense", dense), ("contact", (tl, tr))]:
        K = np.where((g > a_) & (g < b_))[0]
        out.append(f"{nm}: cuts ({a_:.3f},{b_:.3f}) lam={m.lamK(K):.4g} logkappa=({P.kappa(a_,cpar,lo,hi,grid):.2f},{P.kappa(b_,cpar,lo,hi,grid):.2f})")
    cnt = [np.sum((g >= u) & (g < u+1)) for u in np.arange(-3, 3, 0.25)]
    return f"L={L:4.0f} r={r} n/unit={n:.2f} unit-window counts in [{min(cnt)},{max(cnt)}] max gap={np.max(np.diff(g)):.3f}  " + "  ".join(out) + f"  t={time.time()-t0:.0f}s"
if __name__ == "__main__":
    Ls = [float(x) for x in sys.argv[1].split(",")]; rs = [float(x) for x in sys.argv[2].split(",")]
    with Pool(3) as p:
        for s in p.imap(run, [(L, r) for L in Ls for r in rs]): print(s, flush=True)
