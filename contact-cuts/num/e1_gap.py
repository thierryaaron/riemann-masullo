"""E1: lattice with one gap; lambda for clusters (c1, c2) vs kappa at the cuts.  Both weights."""
import sys, time, numpy as np
from kl import Pot, Lam, pad
alpha = 1.0
L = float(sys.argv[1]); k = int(sys.argv[2]); weight = sys.argv[3]; cpar = 0.6
h = 2*np.pi/L
H = 0.64*L + 10
core = np.concatenate([-(k*h)/2 - h*np.arange(0, 3)[::-1], (k*h)/2 + h*np.arange(0, 3)])
g = pad(core, h, H)
t0 = time.time()
P = Pot(g, alpha)
grid = P.phi_real_fine(-H + 2, H - 2)
mids = (g[1:] + g[:-1])/2
W = 6.0
cuts = mids[np.abs(mids) <= W]
kap = {c: P.kappa(c, cpar, -H+2, H-2, grid) for c in cuts}
J = np.where(np.abs(g) < W + 2.5)[0]
m = Lam(alpha, g, weight=weight).prepare(J)
print(f"# L={L} k={k} weight={weight} n={len(g)} prec={m.prec} setup {time.time()-t0:.0f}s", flush=True)
# contact cut nearest to 0 and to +-3
for t0_ in [0.0, 3.0, -3.0]:
    print(f"# contact from {t0_}: {P.contact(t0_, cpar, -H+2, H-2, grid):.4f}")
rows = []
for c1 in cuts:
    for width in [1.0, 2.0]:
        c2 = cuts[np.argmin(np.abs(cuts - (c1 + width)))]
        if c2 <= c1: continue
        K = np.where((g > c1) & (g < c2))[0]
        if len(K) == 0 or not set(K) <= set(J): continue
        lam = m.lamK(K)
        rows.append((c1, c2, lam, kap[c1], kap[c2]))
rows = np.array(rows)
np.save(f"out_e1_L{int(L)}_k{k}_{weight}.npy", rows)
lk = np.log(1 + np.exp(rows[:,3]) + np.exp(rows[:,4]))
ratio = np.log(rows[:,2]) - lk
print(f"max lambda {rows[:,2].max():.4g}; min lambda {rows[:,2].min():.4g}")
print(f"log lam - log(1+k1+k2): max {ratio.max():.3f} min {ratio.min():.3f}")
# best cuts: both kappas small
good = (rows[:,3] < 0.5) & (rows[:,4] < 0.5)
print(f"clusters with both log kappa < 0.5: {good.sum()}, max lambda there {rows[good,2].max() if good.any() else float('nan'):.4g}")
for r in rows[np.argsort(-rows[:,2])][:6]:
    print("worst: c1=%.3f c2=%.3f lam=%.4g logk1=%.2f logk2=%.2f" % tuple(r))
print(f"time {time.time()-t0:.0f}s")
