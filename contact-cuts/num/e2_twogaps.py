"""E2: lattice with two gaps of k spacings, centres at -d/2 and +d/2.  K = zeros between the gap centres
(both cuts at contact points) versus K' = zeros between cuts placed one spacing-cluster away from the gaps."""
import sys, time, numpy as np
from multiprocessing import Pool
from kl import Pot, Lam, pad
alpha = 1.0; cpar = 0.6
def run(args):
    L, k, d, weight = args
    t0 = time.time()
    h = 2*np.pi/L
    H = 0.64*L + 10 + d/2
    # integer lattice positions n*h, remove two runs of k-1 sites
    N = int(H/h)
    n = np.arange(-N, N+1)
    c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
    rm = set(range(c1 - (k-1)//2, c1 - (k-1)//2 + k - 1)) | set(range(c2 - (k-1)//2, c2 - (k-1)//2 + k - 1))
    keep = np.array([i for i in n if i not in rm])
    g = keep*h
    P = Pot(g, alpha)
    lo, hi = g[0] + 2, g[-1] - 2
    grid = P.phi_real_fine(lo, hi)
    # gap centres
    gl = (c1 - (k-1)//2 - 1 + c1 - (k-1)//2 + k - 1)/2*h
    gr = (c2 - (k-1)//2 - 1 + c2 - (k-1)//2 + k - 1)/2*h
    tl = P.contact(gl, cpar, lo, hi, grid); tr = P.contact(gr, cpar, lo, hi, grid)
    J = np.where((g > tl - 1.5) & (g < tr + 1.5))[0]
    m = Lam(alpha, g, weight=weight, idx=keep, h=h).prepare(J)
    out = []
    K = np.where((g > tl) & (g < tr))[0]
    out.append(("contact", tl, tr, m.lamK(K), P.kappa(tl, cpar, lo, hi, grid), P.kappa(tr, cpar, lo, hi, grid)))
    # bad cuts: one spacing beyond the gap edges, i.e. at the first lattice midpoint after the gap + 1.0
    for off in [0.5, 1.0]:
        bl = gl + k*h/2 + off; br = gr - k*h/2 - off
        bl = g[np.argmin(np.abs(g - bl))] + h/2; br = g[np.argmin(np.abs(g - br))] - h/2
        if br <= bl: continue
        K = np.where((g > bl) & (g < br))[0]
        out.append((f"off{off}", bl, br, m.lamK(K), P.kappa(bl, cpar, lo, hi, grid), P.kappa(br, cpar, lo, hi, grid)))
    s = f"L={L:5.0f} k={k:3d} d={d:4.1f} {weight:5s} n={len(g):5d} " + "  ".join(f"{nm}: lam={lam:9.4g} lk=({k1:5.2f},{k2:5.2f})" for nm, _, _, lam, k1, k2 in out)
    return s + f"  t={time.time()-t0:.0f}s"
if __name__ == "__main__":
    Ls = [float(x) for x in sys.argv[1].split(",")]; ks = [int(x) for x in sys.argv[2].split(",")]
    ds = [float(x) for x in sys.argv[3].split(",")]; ws = sys.argv[4].split(",")
    jobs = [(L, k, d, w) for L in Ls for k in ks for d in ds for w in ws]
    with Pool(int(sys.argv[5]) if len(sys.argv) > 5 else 4) as p:
        for r in p.imap(run, jobs): print(r, flush=True)
