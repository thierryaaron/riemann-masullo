"""E13 (round 5, Task 2): zeros near / on the strip boundary.
Centre-line lattice (spacing h = 2 pi/L) with two gaps of k sites (centres +-d/2), plus 6 extra zeros at depth delta
from the boundary (b = +-(alpha - delta)), on the half-step grid, near and inside the cluster.  delta = 0: on the
boundary (only meaningful for s > 1).  Cuts:
  'contact' : gap centres (contact cuts of the interior potential);
  'shadow'  : the left cut moved to 0.01 above the height of an extra near-boundary zero placed in the left gap
              (the vertical cut passes through the zero's 'shadow'; drop D ~ log(delta/0.01) for delta >> 0.01).
Weights: 'max' (s = 0, delta > 0 only) and 'max2' (s = 2).  Output: lambda_K, ||Pi_K||, and the drop D(t1) of the
interior potential (all zeros with |b| < alpha) at the left cut."""
import sys, time, numpy as np
from multiprocessing import Pool
import kls
from kl import Lam, Pot
alpha = 1.0

def run(args):
    L, k, d, delta, weight, cut = args
    t0 = time.time(); h = 2*np.pi/L; H = 0.64*L + 10 + d/2
    N = int(H/h); n = np.arange(-N, N+1)
    c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
    rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
    sites = np.array([i for i in n if i not in rm])
    idx = 2*sites; b = np.zeros(len(idx))
    bb = alpha - delta
    # one extra zero in the middle of the left gap (height = left gap centre, on the half grid), five near/inside cluster
    gl_idx = (c1-(k-1)//2-1 + c1-(k-1)//2+k-1)          # 2 * (left gap centre)/h  (an integer)
    extra = [gl_idx, 2*(c1 + k//2) + 5, 2*(c2 - k//2) - 1, 2*(c2 - k//2) - 7, 2*c1 + 9, 2*c2 + 3]
    ext_b = [bb, -bb, bb, -bb, bb, -bb]
    idx = np.concatenate([idx, extra]); b = np.concatenate([b, ext_b])
    o = np.argsort(idx, kind='stable'); idx = idx[o]; b = b[o]
    hq = h/2; g = idx*hq
    gl = gl_idx*hq; gr = (c2-(k-1)//2-1 + c2-(k-1)//2+k-1)/2*h
    if cut == 'contact':
        t1 = gl - 0.25*h          # in the left gap, 0.25 h below the extra zero (outside its shadow when delta small)
    else:
        t1 = gl + 0.01            # 0.01 above the extra zero's height
    t2 = gr + 1e-9
    J = np.where((g > t1 - 1.5) & (g < t2 + 1.5))[0]
    m = Lam(alpha, g, b, weight=weight, idx=idx, h=hq).prepare(J)
    K = np.where((g > t1) & (g < t2))[0]
    interior = np.abs(b) < alpha
    P = Pot(g[interior], alpha, b[interior])
    D = P.drop(t1)
    return (f"L={L:3.0f} k={k} delta={delta:<6g} {weight:5s} {cut:7s} |K|={len(K):3d} lam={m.lamK(K):9.4g} "
            f"|Pi|={m.lamK(K, 'pi'):9.3g} drop(t1)={D:6.3f} prec={m.prec} t={time.time()-t0:.0f}s")

if __name__ == "__main__":
    Ls = [float(v) for v in sys.argv[1].split(",")]
    deltas = [float(v) for v in sys.argv[2].split(",")]
    weights = sys.argv[3].split(",")
    jobs = [(L, 8, 6.0, dl, w, c) for L in Ls for w in weights for dl in deltas for c in ("contact", "shadow")
            if not (w == "max" and dl == 0)]
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 3) as p:
        for r in p.imap(run, jobs):
            print(r, flush=True)
