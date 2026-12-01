"""Quick continuum exploration: two staggered rows of off-line charge (symmetric about v=0),
period P=1, linear density nu=1 on covered parts.  E(x) = max_v U(x,v) - U(x,0).
Fluctuation of a row: sum_k (P/(2k)) nu (2 sin(pi k f)/(pi k)) cos(2 pi k (x-xc)/P) e^{-2pi k |v-w|/P}.
Smooth part of a pair (+-w) with mean linear density lam: 2 pi lam (alpha - max(|v|, w))."""
import numpy as np
P=1.0; al=1.0
def U(x, v, rows, K=200):
    out = np.zeros(np.broadcast(x, v).shape)
    for (w, f, xc, nu) in rows:
        lam = nu*f
        out += 2*np.pi*lam*(al - np.maximum(np.abs(v), w))
        for k in range(1, K+1):
            ck = (P/(2*k))*nu*(2*np.sin(np.pi*k*f)/(np.pi*k))
            kk = 2*np.pi*k/P
            out += ck*np.cos(kk*(x-xc))*(np.exp(-kk*np.abs(v-w)) + np.exp(-kk*np.abs(v+w)))
    return out
x = np.linspace(0, P, 401)[:, None]
v = np.linspace(0, 0.9, 901)[None, :]
best = None
for f in [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8]:
    for D in [0.0, 0.02, 0.05, 0.1, 0.15, 0.2]:
        for rB in [1.0, 1.5, 2.0]:
            rows = [(0.3, f, 0.0, 1.0), (0.3+D, f, 0.5, rB)]
            Ug = U(x, v, rows)
            E = Ug.max(1) - Ug[:, 0]
            n = 2*f*(1.0 + rB)
            val = E.min()/n
            if best is None or val > best[0]: best = (val, f, D, rB)
            print(f"f={f:4.2f} D={D:4.2f} rB={rB:3.1f} minE={E.min():7.4f} n={n:5.2f} minE/n={val:7.4f}")
print("best", best)
