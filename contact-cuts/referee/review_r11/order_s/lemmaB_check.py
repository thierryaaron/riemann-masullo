"""Referee check of E11s Lemma B and of the sup bound for g_i in Theorem 2, step 4 (independent implementation).

Xi_K(z) = 1_{(t1,t2)}(Re z) - B''(z) [I_2(z) - I_1(z)],   I_j(z) = (1/2pi) int_{-a''}^{a''} k''(t_j + iv - z)/B''(t_j + iv) dv,
k''(u) = s''/sinh(s'' u), s'' = pi/(4 a''), a'' = alpha + eta0, B'' = S''-Blaschke product of all zeros (round9.md:341).
The v-integral uses composite Gauss-Legendre panels graded geometrically towards v = Im z.
Checks:
  (0) holomorphy across the cuts (mean-value property on circles crossing V''(t_j)) and continuity across Re z = t_j;
  (1) Lemma B: |Xi_K - 1_{(t1,t2)}| <= 4.2 L0 sum_j e^{mu(t_j)} e^{-s''|Re z - t_j|} on |Im z| <= alpha + eta0/2;
  (2) step 4: sup|g_i| <= 5.2 e^{mu_w(5a/4 + A)} L0 (e^{mu(t_i)} + e^{-s''D/4} e^{mu(t_i')}), g_i = h_i psi_i (Xi_K - chi),
      at the largest admissible mu_w = s''/4.
usage: python3 lemmaB_check.py
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(3)

def logB2(z, zs, a2):
    sg = np.pi / (4 * a2)
    z = np.asarray(z, complex)[..., None]
    a = sg * (z - zs); b = sg * (z - np.conj(zs))
    pa = a.real >= 0; ap = np.where(pa, a, -a)
    ls = ap - np.log(2) + np.log1p(-np.exp(-2 * ap)) + np.where(pa, 0, 1j * np.pi)
    bp = np.where(b.real >= 0, b, -b)
    lc = bp - np.log(2) + np.log1p(np.exp(-2 * bp))
    return np.sum(ls - lc, axis=-1)

def graded_nodes(a2, centers, n=12, hmin=1e-7):
    """Gauss panels on (-a2, a2), geometrically refined towards every point of `centers` inside (-a2, a2)."""
    g, w = leggauss(n)
    edges = {-a2, a2}
    for yc in centers:
        if -a2 < yc < a2:
            for lim, sgn in ((a2 - yc, 1), (a2 + yc, -1)):
                h = lim
                while h > hmin:
                    edges.add(yc + sgn * h); h *= 0.5
            edges.add(yc)
    e = np.array(sorted(edges))
    V, Wt = [], []
    for lo, hi in zip(e[:-1], e[1:]):
        V.append(0.5 * (hi - lo) * g + 0.5 * (hi + lo)); Wt.append(0.5 * (hi - lo) * w)
    return np.concatenate(V), np.concatenate(Wt)

def Xi_minus_ind(zr, yim, zs, t1, t2, a2):
    """Xi_K - 1_{(t1,t2)} at z = zr + i yim (zr array), via the vertical form; also returns B''I_j separately."""
    sg = np.pi / (4 * a2)
    lBz = logB2(zr + 1j * yim, zs, a2)
    out = []
    for t in (t1, t2):
        nearz = zs[np.abs(zs.real - t) < 1.0]
        v, wv = graded_nodes(a2, [yim] + list(nearz.imag), hmin=1e-7)
        invB = np.exp(-logB2(t + 1j * v, zs, a2))
        u = (t + 1j * v)[None, :] - (zr + 1j * yim)[:, None]
        kk = sg / np.sinh(sg * u)
        I = (kk * invB[None, :]) @ wv / (2 * np.pi)
        out.append(np.exp(lBz) * I)
    BI1, BI2 = out
    return BI1 - BI2, BI1, BI2      # Xi - 1 = -B''(I2 - I1)

def mu_of(t, zs, a2):
    v = np.linspace(-a2 * 0.99999, a2 * 0.99999, 40001)
    return -np.min(logB2(t + 1j * v, zs, a2).real)

def check(name, zs, t1, t2, alpha, eta0):
    a2 = alpha + eta0; sg = np.pi / (4 * a2); L0 = np.log(2 + alpha / eta0)
    zs = np.asarray(zs, complex)
    inK = (zs.real > t1) & (zs.real < t2)
    mu1, mu2 = mu_of(t1, zs, a2), mu_of(t2, zs, a2)
    # (0) holomorphy across the cuts: mean-value property on circles that cross V''(t_j), and continuity
    def Xi_at(z):
        d, _, _ = Xi_minus_ind(np.array([z.real]), z.imag, zs, t1, t2, a2)
        return d[0] + (1.0 if t1 < z.real < t2 else 0.0)
    errs = []
    for t in (t1, t2):
        for z0 in (t + 0.01 + 0.2j * alpha, t - 0.02 - 0.7j * alpha, t + 0.003 + (alpha + 0.3 * eta0) * 1j):
            r = 0.04 * min(1.0, eta0 / 0.3)
            th = 2 * np.pi * (np.arange(96) + 0.5) / 96
            vals = np.array([Xi_at(z0 + r * np.exp(1j * a)) for a in th])
            errs.append(abs(vals.mean() - Xi_at(z0)) / max(1.0, abs(Xi_at(z0))))
    cont = []
    for t in (t1, t2):
        for yim in (0.0, 0.5 * alpha, -0.9 * alpha, alpha + 0.4 * eta0):
            zr2 = np.array([t - 1e-6, t + 1e-6])
            d, _, _ = Xi_minus_ind(zr2, yim, zs, t1, t2, a2)
            ind = ((zr2 > t1) & (zr2 < t2)).astype(float)
            cont.append(abs((d[0] + ind[0]) - (d[1] + ind[1])))
    # (1) Lemma B ratio on a grid, refined near the cuts
    base = np.linspace(t1 - 4, t2 + 4, 1601)
    near = np.concatenate([t + s * np.geomspace(1e-5, 1.0, 120) for t in (t1, t2) for s in (-1, 1)])
    zr = np.unique(np.concatenate([base, near]))
    zr = zr[(np.abs(zr - t1) > 5e-6) & (np.abs(zr - t2) > 5e-6)]
    worst, wloc = 0.0, None
    worst_near, worst_far = 0.0, 0.0
    # (2) g_i sup bound at mu_w = sg/4
    A = max(1.5 * alpha, 1.0); mw = sg / 4; sig = np.pi / (4 * alpha); tm = 0.5 * (t1 + t2); D = t2 - t1
    lsig = lambda z: 1 / (1 + np.exp(-sig * z))
    gratio = [0.0, 0.0]
    for yim in np.linspace(-(alpha + eta0 / 2), alpha + eta0 / 2, 9):
        d, BI1, BI2 = Xi_minus_ind(zr, yim, zs, t1, t2, a2)
        env = L0 * (np.exp(mu1 - sg * np.abs(zr - t1)) + np.exp(mu2 - sg * np.abs(zr - t2)))
        r = np.abs(d) / env
        k = np.argmax(r)
        if r[k] > worst:
            worst, wloc = r[k], (zr[k], yim)
        nearmask = (np.abs(zr - t1) < eta0 / 2) | (np.abs(zr - t2) < eta0 / 2)
        worst_near = max(worst_near, r[nearmask].max()); worst_far = max(worst_far, r[~nearmask].max())
        z = zr + 1j * yim
        ind = ((zr > t1) & (zr < t2)).astype(float)
        XmC = d + ind - (lsig(z - t1) - lsig(z - t2))
        for i, (ti, mi, mo) in enumerate(((t1, mu1, mu2), (t2, mu2, mu1))):
            psi = 1 - lsig(z - tm) if i == 0 else lsig(z - tm)
            h = np.exp(mw * np.sqrt((z - ti) ** 2 + A ** 2))
            g = h * psi * XmC
            bound = 5.2 * np.exp(mw * (1.25 * alpha + A)) * L0 * (np.exp(mi) + np.exp(-sg * D / 4) * np.exp(mo))
            gratio[i] = max(gratio[i], np.abs(g).max() / bound)
    print(f"--- {name}: alpha={alpha}, eta0={eta0}, |Lambda|={len(zs)}, |K|={int(inK.sum())}, t1={t1:.4f}, t2={t2:.4f},"
          f" mu(t1)={mu1:.3f}, mu(t2)={mu2:.3f}, L0={L0:.3f}", flush=True)
    print(f"   (0) mean-value property on circles crossing the cuts: max rel err {max(errs):.1e}; jump across the cuts (at +-1e-6) max {max(cont):.1e}", flush=True)
    print(f"   (1) Lemma B: max |Xi - 1|/(L0 sum e^mu e^-s''|x|) = {worst:.3f} at Re z = {wloc[0]:.6f}, Im z = {wloc[1]:.3f}"
          f"  (within eta0/2 of a cut: {worst_near:.3f}; elsewhere: {worst_far:.3f}; claimed <= 4.2)", flush=True)
    print(f"   (2) step 4 at mu_w = s''/4 = {mw:.4f}: max |g_i| / bound = {gratio[0]:.3f} (i=1), {gratio[1]:.3f} (i=2)  (claimed <= 1)", flush=True)

if __name__ == "__main__":
    import sys
    only = sys.argv[1] if len(sys.argv) > 1 else None
    al = 1.0
    # A: random depths incl. boundary zeros, lattice heights, cuts at gap centres
    g = np.arange(0.25, 40, 0.5) + rng.uniform(-0.1, 0.1, 80)
    v = rng.uniform(-al, al, 80); v[::7] = al; v[3::11] = -al
    zs = g + 1j * v
    h = np.sort(g)
    def gc(t):
        k = np.searchsorted(h, t); return 0.5 * (h[k - 1] + h[k])
    if only is None: check("A, random depths, boundary zeros", zs, gc(10.0), gc(25.0), al, 0.3)
    if only is None: check("A', same, eta0 = 0.05", zs, gc(10.0), gc(25.0), al, 0.05)
    # B: shallow zeros hugging both cuts (large mu), at distance 0.02 across the cut, near the boundary
    t1, t2 = gc(10.0), gc(25.0)
    zsB = np.concatenate([zs, [t1 - 0.02 + 0.98j, t1 + 0.02 - 0.97j, t2 - 0.01 + 1.0j, t2 + 0.01 + 0.95j]])
    if only is None: check("B, shallow pairs across both cuts", zsB, t1, t2, al, 0.3)
    if only is None: check("B', same, eta0 = 0.05", zsB, t1, t2, al, 0.05)
    # C: shortest admissible cluster, t2 - t1 = eta0, with zeros near both cuts
    t1c = 20.0; eta = 0.3; t2c = t1c + eta
    zsC = np.concatenate([zs[np.abs(zs.real - 20.15) > 0.6], [t1c - 0.01 + 0.5j, t1c + 0.15 + 0j, t2c + 0.01 - 0.99j]])
    if only is None: check("C, cluster of width eta0", zsC, t1c, t2c, al, eta)
    # D: alpha = 0.4 (small strip), eta0 = alpha/2
    zsD = g + 1j * 0.4 * v
    check("D, alpha = 0.4", zsD, gc(10.0), gc(25.0), 0.4, 0.2)
