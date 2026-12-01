"""Check of Lemma 5.1(c) of round12_gapO_offhalf.md: for any population of zeros symmetric about Im = c and contained in the band
B = (2c - al, al), the height average of A = U - U o sigma at level v in [2c - al, c] equals 2 pi n c (c - v)/al
(n = total density), whatever the depths.  Exact 1-D computation with G1, random populations.
Usage: nice -n 10 python3 -I r12_g4_asym_formula.py"""
import numpy as np
def G1(v, vp, al): return (al - np.maximum(v, vp)) * (al + np.minimum(v, vp)) / (2 * al)
rng = np.random.default_rng(3)
worst = 0.0
for trial in range(2000):
    al = rng.uniform(0.3, 6); c = rng.uniform(0.01, al - 0.01)
    wmax = al - c                       # pairs c +- w stay in [2c - al, al]
    k = rng.integers(1, 6); w = rng.uniform(0, wmax, k); wt = rng.dirichlet(np.ones(k))
    lev = np.r_[c + w, c - w]; dens = np.r_[wt, wt] / 2          # total density 1
    v = rng.uniform(2 * c - al, c, 5)
    u = lambda vv: 2 * np.pi * np.sum(dens[None, :] * G1(vv[:, None], lev[None, :], al), axis=1)
    A = u(v) - u(2 * c - v)
    pred = 2 * np.pi * c * (c - v) / al
    worst = max(worst, np.max(np.abs(A - pred)))
print(f"2000 random symmetric populations: max |avg A - 2 pi c (c - v)/al| = {worst:.3e}")
