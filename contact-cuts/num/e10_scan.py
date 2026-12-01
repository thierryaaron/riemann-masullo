import sys, numpy as np
import e10_region as E
alpha=1.0
for L in [40.0, 80.0]:
    for D in [0.5, 1.0, 2.0]:
        for b0 in [0.4, 0.6, 0.8]:
            for spread in [0.0, 0.3]:
                g, b, k = E.config(L, D, b0, spread=spread)
                n = L/(2*np.pi); vs = np.linspace(-0.97, 0.97, 161)
                tc = 2.5*D; xs = np.linspace(tc - 1.6*D, tc + 1.6*D, int(3.2*D*n*20)+1)
                P = E.phi_grid(g, b, xs, vs); mv = P.min(axis=0).max(); thr, _ = E.widest_path(P)
                print(f"L={L:3.0f} D={D} b0={b0} spread={spread} k={k}: best vertical {mv:7.2f}  region {thr:7.2f}  gain {thr-mv:6.2f}", flush=True)
