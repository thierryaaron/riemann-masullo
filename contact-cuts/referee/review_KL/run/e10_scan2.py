import numpy as np
import e10_region as E
lev4 = [0.75, 0.25, -0.25, -0.75]
for L in [40.0, 80.0]:
    for D in [0.15, 0.25, 0.4]:
        for spread in [0.05, 0.2]:
            g, b, k = E.config(L, D, 0, spread=spread, levels=lev4)
            n = L/(2*np.pi); vs = np.linspace(-0.97, 0.97, 195)
            tc = 2.5; xs = np.linspace(tc - 1.6, tc + 1.6, int(3.2*n*25)+1)
            P = E.phi_grid(g, b, xs, vs); mv = P.min(axis=0).max(); thr, _ = E.widest_path(P)
            print(f"L={L:3.0f} D={D} spread={spread} k={k}: best vertical {mv:7.2f}  region {thr:7.2f}  gain {thr-mv:6.2f}", flush=True)
