"""E8: zeros ON the strip boundary (b = +-alpha), Sobolev weight s (maxs2/maxs4).  Lattice of spacing h with two
gaps of k spacings (centres +-d/2).  kinds:
  mixb : centre-line lattice + boundary zeros at b=+alpha (and -alpha) at 6 heights near/inside the cluster
  allb : every zero on the line b = +alpha     (edge case |a - 1/2| = alpha under RH)
  halfb: even sites at b = 0, odd sites at b = +alpha
Cuts: 'centre' = gap centres (contact cuts of the interior potential where interior zeros exist), 'beside' = 0.5 into
the lattice next to each gap."""
import sys, time, numpy as np
from multiprocessing import Pool
import kls
from kl import Lam
alpha = 1.0
def run(args):
    kind, L, k, d, weight = args
    t0 = time.time(); h = 2*np.pi/L; H = 0.64*L + 10 + d/2
    # half-step grid: site n at idx 2n; boundary extras at odd idx
    N = int(H/h); n = np.arange(-N, N+1)
    c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
    rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
    sites = np.array([i for i in n if i not in rm])
    idx = 2*sites; b = np.zeros(len(idx))
    if kind == 'allb':
        b[:] = alpha
    elif kind == 'halfb':
        b[sites % 2 == 1] = alpha
    elif kind == 'mixb':
        extra = [2*(c1 + k//2) + 1, 2*(c1 + k//2) + 5, 2*(c2 - k//2) - 1, 2*(c2 - k//2) - 7, 2*c1 - 3, 2*c2 + 3]
        idx = np.concatenate([idx, extra]); b = np.concatenate([b, [alpha, -alpha, alpha, -alpha, alpha, -alpha]])
        o = np.argsort(idx, kind='stable'); idx = idx[o]; b = b[o]
    hq = h/2; g = idx*hq
    gl = (c1-(k-1)//2-1 + c1-(k-1)//2+k-1)/2*h; gr = (c2-(k-1)//2-1 + c2-(k-1)//2+k-1)/2*h
    J = np.where((g > gl - 1.5) & (g < gr + 1.5))[0]
    m = Lam(alpha, g, b, weight=weight, idx=idx, h=hq).prepare(J)
    out = []
    for nm, (a_, c_) in [("centre", (gl + 1e-9, gr - 1e-9)), ("beside", (gl + k*h/2 + 0.5 + h/4, gr - k*h/2 - 0.5 - h/4))]:
        K = np.where((g > a_) & (g < c_))[0]
        out.append(f"{nm}: |K|={len(K)} lam={m.lamK(K):.4g} pi={m.lamK(K,'pi'):.3g}")
    return f"{kind:5s} L={L:3.0f} k={k:2d} d={d} {weight} n={len(g)} prec={m.prec}  " + "  ".join(out) + f"  t={time.time()-t0:.0f}s"
if __name__ == "__main__":
    kinds = sys.argv[1].split(","); Ls = [float(x) for x in sys.argv[2].split(",")]; ks = [int(x) for x in sys.argv[3].split(",")]
    ws = sys.argv[4].split(",")
    jobs = [(kd, L, k, 6.0, w) for kd in kinds for L in Ls for k in ks for w in ws]
    with Pool(int(sys.argv[5]) if len(sys.argv) > 5 else 2) as p:
        for r in p.imap(run, jobs): print(r, flush=True)
