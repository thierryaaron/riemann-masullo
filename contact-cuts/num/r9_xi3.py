# Round 9, Gap B, part 3: a wide cluster, to separate the two forms of the idempotent in the middle of the cluster.
# Claim (Lemma B3.2(ii), Remark 4 of Theorem B3): Xi_v - 1 decays like sum_i e^{mu(t_i) - sigma''|Re z - t_i|},
# while Xi_res - 1 = Xi_v - 1 - B'' H_K does not decay (B'' H_K = O(log(1/eta0)) inside the cluster).
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r9_xi import zeta, Xi, mu, alpha
from r9_xi2 import Xi_v, logB2

rng = np.random.default_rng(3)
g = np.arange(-50.0, 50.01, 0.5) + rng.uniform(-0.12, 0.12, 201)
b = rng.uniform(-0.6, 0.6, 201) * alpha; b[::3] = 0.0
t1, t2 = -25.05, 25.02
keep = (np.abs(g - t1) > 0.3) & (np.abs(g - t2) > 0.3); g, b = g[keep], b[keep]
for dl in (0.2, 0.0):
    gg = np.concatenate([g, [t1 + 0.35, t1 - 0.4, t2 - 0.35, t2 + 0.4]])
    bb = np.concatenate([b, [alpha - dl, -(alpha - dl), alpha - dl, -(alpha - dl)]])
    o = np.argsort(gg); gg, bb = gg[o], bb[o]; Z = zeta(gg, bb); inK = (gg > t1) & (gg < t2)
    for eta0 in (0.3, 0.1):
        a2 = alpha + eta0; s2 = np.pi / (4 * a2)
        m1, m2 = mu(t1, Z, a2), mu(t2, Z, a2)
        print(f"delta={dl:g} eta0={eta0}: {len(gg)} zeros, cuts ({t1},{t2}), mu = {m1:.2f}, {m2:.2f}")
        for y0 in (0.0, 10.0, 18.0, 22.0):
            ys = y0 + np.linspace(-1, 1, 21) + 0.0007
            ev = er = 0.0
            for v in (-alpha, 0.0, alpha):
                z = ys + 1j * v
                ev = max(ev, np.max(np.abs(Xi_v(z, Z, inK, t1, t2, a2) - 1)))
                xr, big = Xi(z, Z, inK, a2); er = max(er, np.max(np.abs(xr - 1)))
            env = max(np.exp(m1 - s2 * abs(y - t1)) + np.exp(m2 - s2 * abs(y - t2)) for y in ys)
            print(f"   |Re z - {y0:5.1f}| <= 1:  max|Xi_v - 1| = {ev:.3e}   max|Xi_res - 1| = {er:.3e}   envelope sum e^(mu - s''d) = {env:.3e}", flush=True)
