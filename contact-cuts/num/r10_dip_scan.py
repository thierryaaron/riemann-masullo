"""Fast scan of the 'well + obstacle' family against STRAIGHT cuts (a = 1/2, alpha = 1).
Discrete zeros: on-line spacing 1/n except a hole of length H at x = 0; an m-fold pair at (0, +-w),
m = round(f * removed / 2).  Period P = 3, replicated.  Inside the hole (the global minimum region of
the axis potential A by construction) we compute
   S(r)  = sup_v U(r, v)   (vertical max of the straight cut at r)
   drop_straight = min_{|r| < H/2} S(r) - min A      (a lower bound for min_t q(t) up to kap*H/2)
and report drop_straight / L.  The curved crossing value equals min A by the BS22 lemma."""
import numpy as np, sys, time
sys.path.insert(0, '.')
from r10_pot import logb, replicate

def config(L, H, w, f, P=3.0):
    n = L / (2 * np.pi)
    xs = (np.arange(int(round(n * P))) + 0.5) / n - P / 2
    keep = np.abs(xs) > H / 2
    rem = int((~keep).sum()); m = max(1, int(round(f * rem / 2)))
    g = np.concatenate([xs[keep], np.zeros(m), np.zeros(m)])
    v = np.concatenate([np.zeros(keep.sum()), np.full(m, w), np.full(m, -w)])
    return g, v, m, rem

def straight_drop(L, H, w, f, P=3.0, nr=300):
    g, v, m, rem = config(L, H, w, f, P)
    G, W = replicate(g, v, P, 8)
    r = np.linspace(-H / 2, H / 2, nr + 2)[1:-1]
    r = r[np.abs(r) > 1e-9]
    A = -logb(r, 0.0, G, W, 1.0)
    V = np.unique(np.concatenate([np.linspace(0, 0.95, 96), w + np.linspace(-0.05, 0.05, 41)]))
    V = V[(V >= 0) & (V < 0.999)]
    S = np.max(np.array([-logb(r, vv, G, W, 1.0) for vv in V]), axis=0)
    Amin = np.min(A[np.isfinite(A)])
    return (S.min() - Amin) / L, m, rem, r[np.argmin(S)], r[np.argmin(A)]

if __name__ == "__main__":
    L = float(sys.argv[1]) if len(sys.argv) > 1 else 120.
    best = (-1, None)
    t0 = time.time()
    for H in (0.1, 0.2, 0.35, 0.5, 0.8):
        for w in (0.03, 0.06, 0.1, 0.15, 0.2, 0.3, 0.45):
            for f in (0.5, 1.0, 1.5, 2.0):
                d, m, rem, rs, ra = straight_drop(L, H, w, f)
                print(f"L={L:4.0f} H={H:4.2f} w={w:4.2f} f={f:3.1f} m={m:3d} rem={rem:3d} | straight drop/L {d:7.4f} "
                      f"(argmin S r={rs:+.3f}, argmin A r={ra:+.3f})", flush=True)
                if d > best[0]: best = (d, (H, w, f))
    print("BEST", best, f"{time.time()-t0:.0f}s")
