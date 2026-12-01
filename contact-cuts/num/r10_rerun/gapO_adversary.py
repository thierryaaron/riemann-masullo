"""Round-2 scout, BS-G1: adversarial search against the best-cut selection.
Periodic (Z2)-symmetric configurations: k pairs (x_i, +-w_i) per period P, x_i in [0,P), w_i in [0, 1/2]
((Z1) with alpha = 1, a = 1/2), density fixed at L/(2 pi) zeros per unit height (k = round(P L / 4 pi)).
Objective (to be MAXIMISED by the adversary):   min over cuts t in one period of q_0(t),
   q_0(t) = sup_y [Phi_0(y) - kap|y-t|] + sup_v U(t+iv),   U = -Phi.
If the adversary cannot push min_t q_0 / L above a small constant, the best-cut selection beats the
averaging bounds (mean q / L ~ 0.05-0.13 in gapO_bestcut.out) by a wide margin."""
import numpy as np, sys, time
al = 1.0

def U_grid(t, V, xs, ws, P, nper=12):
    # U(t+iv) = -sum log|b|, zeros at x + m P +- i w, m = -nper..nper
    m = np.arange(-nper, nper + 1)
    gx = (xs[None, :] + P * m[:, None]).ravel(); gw = np.tile(ws, len(m))
    gam = np.concatenate([gx, gx]); vz = np.concatenate([gw, -gw])
    X = np.pi * (t[:, None] - gam[None, :]) / (4 * al)
    s2 = np.sinh(np.clip(X, -300, 300)) ** 2
    out = []
    for v in V:
        num = s2 + np.sin(np.pi * (v - vz[None, :]) / (4 * al)) ** 2
        den = s2 + np.cos(np.pi * (v + vz[None, :]) / (4 * al)) ** 2
        with np.errstate(divide='ignore'):
            out.append(-0.5 * (np.log(num) - np.log(den)).sum(1))
    return np.array(out)          # (nv, nt)

def objective(xs, ws, P, kap, dt=0.01):
    t = np.arange(0, P, dt)
    V = np.concatenate([np.linspace(0, 0.995, 34), ws])
    Ug = U_grid(t, V, xs, ws, P)
    U0 = Ug[0]; ubar = Ug.max(0)
    U0f = np.where(np.isfinite(U0), U0, 1e9)
    # periodic inf-convolution: min_y [U0(y) + kap |y - t|] over y in t +- 3P
    best = np.full(len(t), np.inf)
    for sh in range(-3, 4):
        yy = t + sh * P
        best = np.minimum(best, (U0f[None, :] + kap * np.abs(yy[None, :] - t[:, None])).min(1))
    q = ubar - best
    q = np.where(np.isfinite(q), q, np.inf)
    return q.min(), q.mean()

def search(Lf, P, kap, iters, seed):
    rng = np.random.default_rng(seed)
    k = max(1, int(round(P * Lf / (4 * np.pi))))
    best = None
    # start from structured guesses and random ones
    starts = []
    xs0 = (np.arange(k) + 0.5) * P / k
    starts.append((xs0, np.full(k, 0.5) * (np.arange(k) < k // 2)))          # step inside the period
    starts.append((np.sort(np.concatenate([np.full(k // 2, P / 2), xs0[: k - k // 2]])), np.r_[np.full(k // 2, 0.5), np.zeros(k - k // 2)]))  # dip
    for _ in range(4):
        starts.append((np.sort(rng.uniform(0, P, k)), rng.uniform(0, 0.5, k)))
    for xs, ws in starts:
        f, _ = objective(xs, ws, P, kap)
        if best is None or f > best[0]:
            best = (f, xs.copy(), ws.copy())
    f, xs, ws = best
    step = 0.3
    for it in range(iters):
        nx = np.mod(xs + rng.normal(0, step * P / k, k) * (rng.random(k) < 0.4), P)
        nw = np.clip(ws + rng.normal(0, 0.15, k) * (rng.random(k) < 0.4), 0, 0.5)
        g, _ = objective(nx, nw, P, kap)
        if g > f:
            f, xs, ws = g, nx, nw
        if it % 50 == 49:
            step *= 0.8
    return f, xs, ws, k

if __name__ == "__main__":
    kap = 0.15
    for Lf in [float(a) for a in sys.argv[1:]] or [40.]:
        for P in (1.0, 2.0, 4.0):
            t0 = time.time()
            f, xs, ws, k = search(Lf, P, kap, iters=150, seed=int(P * 10 + Lf))
            fm, mm = objective(xs, ws, P, kap)
            print(f"L={Lf:5.0f} P={P:3.1f} k={k:3d} pairs/period | adversary's best min_t q/L = {f/Lf:7.4f}"
                  f" (mean q/L there {mm/Lf:6.3f}) | off-line pairs {np.sum(ws>0.05):3d}/{k} | {time.time()-t0:5.1f}s", flush=True)
            np.save(f"adv_L{int(Lf)}_P{P}.npy", np.vstack([xs, ws]))
