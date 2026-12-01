"""Lemma P (pointwise wide-strip price on the evaluation line c = 0) [N check].
U = S-potential of the interior zeros (|v| < al), U'' = S''-potential (al'' = al + eta0) of all zeros in |v| <= al.
Claim [P]: 0 <= U''(x) - U(x) <= C(al) eta0 * (zeros within O(al) of x), i.e. LINEAR in eta0 on the axis,
whereas the sup over |v| <= al (Lemma B4's D(eta0)) carries eta0*log(1/eta0).
Config: density 4 per unit height, 25% shallow (depth < 1e-3), 10% on the boundary lines, rest uniform."""
import numpy as np, sys
sys.path.insert(0, '.')
from r10_pot import logb
rng = np.random.default_rng(3)
al = 1.0
N = 400; gam = rng.uniform(-50, 50, N)
u = rng.random(N)
v = np.where(u < 0.25, (al - rng.uniform(0, 1e-3, N)), np.where(u < 0.35, al, rng.uniform(0, al, N)))
v = v * np.where(rng.random(N) < 0.5, 1, -1)
g2 = np.concatenate([gam, gam]); v2 = np.concatenate([v, -v])        # (Z2)-symmetric
inter = np.abs(v2) < al
x = np.linspace(-20, 20, 8001)
U = -logb(x, 0.0, g2[inter], v2[inter], al)
print(" eta0   max_axis(U''-U)  mean_axis(U''-U)  ratio max/eta0   sup_{|v|<=al}(U''-U) at x-grid (coarse)")
for eta in [0.3, 0.1, 0.03, 0.01, 0.003, 0.001]:
    U2 = -logb(x, 0.0, g2, v2, al + eta)
    d = U2 - U
    fin = np.isfinite(d)
    # sup over v on a coarse x grid (v up to al): includes points near boundary zeros
    xs = x[::40]; best = np.zeros_like(xs)
    for vv in np.concatenate([np.linspace(0, al, 41), al - np.logspace(-6, -1, 11)]):
        Ui = -logb(xs, vv, g2[inter], v2[inter], al); U2i = -logb(xs, vv, g2, v2, al + eta)
        dd = U2i - Ui; best = np.maximum(best, np.where(np.isfinite(dd), dd, 0))
    print(f"{eta:6.3f}   {d[fin].max():12.4f}   {d[fin].mean():12.4f}   {d[fin].max()/eta:10.3f}       {best.max():10.4f} (mean over x {best.mean():.4f})")
