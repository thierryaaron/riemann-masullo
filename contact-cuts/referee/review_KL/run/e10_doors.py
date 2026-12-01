"""Two horizontal lines of k-clusters at zeta-heights +-0.5 (b = -+0.5) with doors (missing clusters) at offset heights:
upper door |y| < M, lower door |y - Dd| < M.  Centre-line lattice outside |y| < W0 (padding).  Potential-only:
best vertical cut value vs maximin crossing-path value (pass-level gain)."""
import sys, numpy as np
import e10_region as E
alpha = 1.0
def config(L, k, M, Dd, W0=8.0, spread=0.03):
    n = L/(2*np.pi); h = 1/n; H = 0.64*L + 10 + W0; Delta = 2*k/n
    g = []; b = []
    for j in range(int(-W0/Delta), int(W0/Delta) + 1):
        y = j*Delta
        for sgn, door in ((+1, abs(y) < M), (-1, abs(y - Dd) < M)):
            if door: continue
            for i in range(k):
                g.append(y + 1e-3*i); b.append(-sgn*0.5 + spread*(i - (k-1)/2)/max(k-1, 1))
    lat = np.arange(-H, H, h); lat = lat[np.abs(lat) > W0 + Delta]
    g = np.concatenate([np.array(g), lat]); b = np.concatenate([np.array(b), np.zeros(len(lat))])
    o = np.argsort(g, kind='stable'); return g[o], b[o], Delta
if __name__ == "__main__":
    for L in [40.0, 80.0, 160.0]:
        for k in [1, 2, 4]:
            for M in [0.5, 1.0]:
                Dd = 2.5*M
                g, b, Delta = config(L, k, M, Dd)
                n = L/(2*np.pi); vs = np.linspace(-0.97, 0.97, 195)
                xs = np.linspace(-1.5*M - 1, Dd + 1.5*M + 1, int((Dd + 3*M + 2)*n*20) + 1)
                P = E.phi_grid(g, b, xs, vs); mv = P.min(axis=0).max(); thr, mask = E.widest_path(P)
                cols = np.where(mask.any(axis=0))[0]
                print(f"L={L:4.0f} k={k} M={M} Delta={Delta:.3f}: best vertical {mv:8.2f}  region {thr:8.2f}  gain {thr-mv:6.2f}  path spans heights [{xs[cols.min()]:.2f},{xs[cols.max()]:.2f}]", flush=True)
