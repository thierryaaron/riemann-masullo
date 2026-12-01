"""E6b: period-1 modulation satisfying IsRegularCut: on each [k, k+1/2) m1 equally spaced zeros, on [k+1/2, k+1) m2,
m1 + m2 = round(n) (n = L/2pi), m1/m2 ~ r/(2-r).  Every window of length >= 1 has count n +- 2, max gap 1/(2 m2) -> 0.
Cuts in the middle of a dense half vs contact cuts."""
import sys, time, numpy as np
from multiprocessing import Pool
from kl import Pot, Lam
alpha = 1.0; cpar = 0.6
def run(args):
    L, r = args
    t0 = time.time(); n = L/(2*np.pi); H = 0.64*L + 14
    N = int(round(n)); m1 = int(round(r*N/2)); m2 = N - m1
    Q = 4*m1*m2
    idx = []
    for k in range(-int(H) - 1, int(H) + 2):
        idx += [k*Q + m2 + j*2*m2 for j in range(m1)]            # dense half: step Q/(2 m1) = 2 m2
        idx += [k*Q + Q//2 + m1 + j*2*m1 for j in range(m2)]     # sparse half: step 2 m1
    idx = np.array(sorted(idx)); hq = 1.0/Q; g = idx*hq
    sel = np.abs(g) < H; idx = idx[sel]; g = g[sel]
    P = Pot(g, alpha); lo, hi = g[0]+1, g[-1]-1; grid = P.phi_real_fine(lo, hi)
    def mid_near(t): i = np.searchsorted(g, t); return (g[i-1]+g[i])/2
    dense = (mid_near(-2.75), mid_near(2.25))
    tl = P.contact(-2.5, cpar, lo, hi, grid); tr = P.contact(2.5, cpar, lo, hi, grid)
    J = np.where((g > -4) & (g < 4))[0]
    m = Lam(alpha, g, weight='max', idx=idx, h=hq).prepare(J)
    out = []
    for nm, (a_, b_) in [("dense", dense), ("contact", (tl, tr))]:
        K = np.where((g > a_) & (g < b_))[0]
        out.append(f"{nm}: ({a_:.3f},{b_:.3f}) lam={m.lamK(K):.4g} logk=({P.kappa(a_,cpar,lo,hi,grid):.2f},{P.kappa(b_,cpar,lo,hi,grid):.2f})")
    cnt = [np.sum((g >= u) & (g < u+1)) for u in np.arange(-3, 3, 0.05)]
    return f"L={L:4.0f} r={r} n={n:.2f} m1,m2={m1},{m2} unit counts [{min(cnt)},{max(cnt)}] maxgap={np.max(np.diff(g)):.3f}  " + "  ".join(out) + f"  t={time.time()-t0:.0f}s"
if __name__ == "__main__":
    Ls = [float(x) for x in sys.argv[1].split(",")]; rs = [float(x) for x in sys.argv[2].split(",")]
    with Pool(3) as p:
        for s in p.imap(run, [(L, r) for L in Ls for r in rs]): print(s, flush=True)
