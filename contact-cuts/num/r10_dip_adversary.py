"""BS22 straight-cut adversary ('well + obstacle'): periodic, (Z2)-symmetric, (Z1) (|v| <= 1/2), alpha = 1.
On-line zeros at spacing 1/n (density n = L/2pi) except a hole of length H centred at x = P/2 in each
period; at the hole centre an m-fold off-line pair at +-w (m zeros at each of P/2 +- i w).
Count per period: n P - (removed) + 2m; we keep 2m <= removed + 2 (so the window count never exceeds
the mean by more than O(1) zeros per period: an upper count with A = d/2pi + o(1) and an RvM-type
deviation O(n) only inside the hole).
Reports q_straight / L (best straight cut), q_curved / L (best crossing, bottleneck), A_min, pi*."""
import numpy as np, sys, time
sys.path.insert(0, '.')
from r10_pot import analyse_periodic

def dip(L, P, H, w, mfrac):
    n = L / (2 * np.pi)
    xs = (np.arange(int(round(n * P))) + 0.5) / n
    keep = np.abs(xs - P / 2) > H / 2
    removed = int((~keep).sum())
    m = max(1, int(round(mfrac * removed / 2)))
    g = np.concatenate([xs[keep], np.full(m, P / 2), np.full(m, P / 2)])
    v = np.concatenate([np.zeros(keep.sum()), np.full(m, w), np.full(m, -w)])
    return g, v, m, removed

if __name__ == "__main__":
    L = float(sys.argv[1]) if len(sys.argv) > 1 else 120.
    P = 3.0
    cases = [(H, w, mf) for H in (0.3, 0.6, 1.0) for w in (0.15, 0.3, 0.5) for mf in (1.0,)]
    if len(sys.argv) > 2: cases = cases[int(sys.argv[2])::int(sys.argv[3])]
    for (H, w, mf) in cases:
        g, v, m, rem = dip(L, P, H, w, mf)
        t0 = time.time()
        r = analyse_periodic(g, v, P, nx=1500, nv=90, nper=10)
        print(f"L={L:4.0f} H={H:4.2f} w={w:4.2f} m={m:3d} removed={rem:3d} | Amin {r['Amin']:8.3f} pi* {r['pi_curved']:8.3f} "
              f"min ubar {r['ubar_min']:8.3f} | q_straight/L {r['q_straight']/L:7.4f} (t={r['t_straight']:.3f}) "
              f"q(argmin ubar)/L {r['q_at_argmin_ubar']/L:7.4f} q_curved/L {r['q_curved']/L:7.4f} mean q/L {r['q_mean']/L:6.3f} | {time.time()-t0:5.1f}s", flush=True)
