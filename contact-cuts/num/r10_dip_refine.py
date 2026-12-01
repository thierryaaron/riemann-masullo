"""Refined well+guard adversary against straight cuts: exact q(t) = env(t) + ubar(t) (kap-envelope, periodic),
evaluated on a fine grid concentrated on the hole; curved value from the BS22 lemma (= A_min) and the
grid bottleneck. Arguments: L H w f [kap]."""
import numpy as np, sys, time
sys.path.insert(0, '.')
from r10_pot import logb, replicate, envelope
from r10_dip_adversary import dip as _unused
def config(L, H, w, f, P=3.0):
    n = L / (2 * np.pi)
    xs = (np.arange(int(round(n * P))) + 0.5) / n - P / 2
    keep = np.abs(xs) > H / 2
    rem = int((~keep).sum()); m = max(1, int(round(f * rem / 2)))
    g = np.concatenate([xs[keep], np.zeros(m), np.zeros(m)])
    v = np.concatenate([np.zeros(keep.sum()), np.full(m, w), np.full(m, -w)])
    return g, v, m, rem
def run(L, H, w, f, kap=0.15, P=3.0):
    g, v, m, rem = config(L, H, w, f, P)
    G, W = replicate(g, v, P, 8)
    x = np.linspace(-P / 2, P / 2, 3000, endpoint=False)
    A = -logb(x, 0.0, G, W, 1.0)
    env = envelope(A, x, kap, periodic_P=P)
    hole = np.ones_like(x, bool)   # whole period (fixes the hole-window artefact)
    xh = x[hole]
    V = np.unique(np.concatenate([np.linspace(0, 0.98, 99), np.clip(w + np.linspace(-0.04, 0.04, 81), 0, 0.98)]))
    S = np.max(np.array([-logb(xh, vv, G, W, 1.0) for vv in V]), axis=0)
    q = env[hole] + S
    Amin = np.min(A[np.isfinite(A)])
    i = np.argmin(q)
    ia = np.argmin(np.where(np.isfinite(A), A, np.inf))
    return dict(xA=x[ia], m=m, rem=rem, Amin=Amin, q_straight=q[i], t=xh[i], Smin=S.min(), q_mean=np.mean((env + np.maximum(A, 0))[np.isfinite(A)]))
if __name__ == "__main__":
    a = [float(s) for s in sys.argv[1:]]
    L, H, w, f = a[:4]; kap = a[4] if len(a) > 4 else 0.15
    t0 = time.time(); r = run(L, H, w, f, kap)
    print(f"L={L:5.0f} H={H:4.2f} w={w:4.2f} f={f:5.2f} kap={kap:4.2f} m={r['m']:4d} removed={r['rem']:3d} | A_min {r['Amin']:9.3f} "
          f"min ubar {r['Smin']:9.3f} | q_straight {r['q_straight']:8.4f}  q_straight/L {r['q_straight']/L:8.5f} at t={r['t']:+.4f} "
          f"| argmin A x={r['xA']:+.4f} | curved (lemma) ~ 0 | {time.time()-t0:5.1f}s", flush=True)
