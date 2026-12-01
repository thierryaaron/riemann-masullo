"""Numerics for the key lemma KL (contact-cuts programme).

One angular type.  Zeros rho_m = b_m + i gamma_m, |b_m| < alpha (b = 0: on the centre line).
Space W = L^2(R, w(x) dx), functionals ev_rho(u) = int u e^{rho x} dx, Riesz vectors
R = e^{conj(rho) x}/w, Gram G_ik = int e^{(rho_i + conj rho_k) x}/w dx.
Weights:  'cosh'  w = 2 cosh(2 a x)                 (exact Hardy space H^2 of the strip)
          'max'   w = e^{2a|x|}                      (the project's weight at s = 0)
          'max2'  w = e^{2a|x|} (1 + x^2)            (the project's weight at s = 2)
M_e = multiplication by e^{-4a|x|};  G_e = Gram of the M_e R.
lambda_K^2 = max eig( [G^{-1} G_e G^{-1}]_KK  G_KK )   (= ||M_e S P_K q||^2, as in the scope).

Fourier side (zeta = gamma - i b):  B(zeta) = prod_m b_m(zeta),
 log|b_m(y + i v)| = 1/2 log( (sinh^2 X + sin^2(pi(v + b_m)/4a)) / (sinh^2 X + cos^2(pi(v - b_m)/4a)) ),
 X = pi (y - gamma_m)/(4a).   Phi = log|B|.
"""
import sys
# requires python-flint (arb): pip install python-flint
import numpy as np
from flint import arb, acb, arb_mat, acb_mat, ctx


# ---------------------------------------------------------------- potentials (double precision)
def logabs_b(y, v, gam, b, alpha):
    """sum_m log|b_m(y + i v)| for arrays y (shape (k,)), scalar v."""
    y = np.atleast_1d(np.asarray(y, float))
    X = np.pi * (y[:, None] - gam[None, :]) / (4 * alpha)
    s2 = np.sinh(np.clip(X, -350, 350)) ** 2
    num = s2 + np.sin(np.pi * (v + b[None, :]) / (4 * alpha)) ** 2
    den = s2 + np.cos(np.pi * (v - b[None, :]) / (4 * alpha)) ** 2
    with np.errstate(divide='ignore'):
        r = 0.5 * (np.log(num) - np.log(den))
    return r.sum(axis=1)


class Pot:
    def __init__(self, gam, alpha, b=None):
        self.g = np.asarray(gam, float)
        self.b = np.zeros_like(self.g) if b is None else np.asarray(b, float)
        self.a = alpha

    def phi(self, y, v=0.0):
        return logabs_b(y, v, self.g, self.b, self.a)

    def phi_real_fine(self, lo, hi, per_gap=24):
        """Phi on the real line on a grid refined between consecutive zero heights."""
        gs = np.sort(self.g[(self.g > lo) & (self.g < hi)])
        pts = [np.linspace(lo, hi, 4000)]
        for u, w in zip(gs[:-1], gs[1:]):
            pts.append(np.linspace(u, w, per_gap + 2)[1:-1])
        y = np.unique(np.concatenate(pts))
        return y, self.phi(y)

    def vertical(self, t, nv=801, alpha_frac=0.999):
        v = np.linspace(-alpha_frac * self.a, alpha_frac * self.a, nv)
        return v, np.array([self.phi([t], vv)[0] for vv in v])

    def drop(self, t):
        """D(t) = sup_v [Phi(t) - Phi(t + i v)]  (<= 0 when all zeros are on the centre line)."""
        v, ph = self.vertical(t)
        return float(self.phi([t])[0] - ph.min())

    def kappa(self, t, c, lo, hi, grid=None):
        """log kappa_c(t) = sup_y [Phi(y) - Phi(t) - (c/alpha)|y - t|] over y in [lo, hi]."""
        if grid is None:
            grid = self.phi_real_fine(lo, hi)
        y, ph = grid
        return float(np.max(ph - (c / self.a) * np.abs(y - t)) - self.phi([t])[0])

    def contact(self, t0, c, lo, hi, grid=None):
        """maximiser of Phi(y) - (c/alpha)|y - t0| on [lo, hi] (a contact point of the c/alpha-Lipschitz envelope)."""
        if grid is None:
            grid = self.phi_real_fine(lo, hi)
        y, ph = grid
        k = int(np.argmax(ph - (c / self.a) * np.abs(y - t0)))
        # refine locally (Phi is concave between consecutive on-line zeros)
        from scipy.optimize import minimize_scalar
        a_, b_ = y[max(k - 1, 0)], y[min(k + 1, len(y) - 1)]
        r = minimize_scalar(lambda s: -(self.phi([s])[0] - (c / self.a) * abs(s - t0)), bounds=(a_, b_), method='bounded',
                            options={'xatol': 1e-12})
        return float(r.x)


# ---------------------------------------------------------------- Gram matrices (arb / acb)
def _beta_alt(w):
    """sum_{k>=0} (-1)^k/(w + k) = (psi((w+1)/2) - psi(w/2))/2  (acb)."""
    return ((w + 1) / 2).digamma() / 2 - (w / 2).digamma() / 2


def _F_ci_si(p):
    """int_0^inf e^{-p x}/(1 + x^2) dx = Ci(p) sin p - (Si(p) - pi/2) cos p  (Re p > 0, acb)."""
    return p.ci() * p.sin() - (p.si() - acb.pi() / 2) * p.cos()


def kernel(z, alpha, which, weight):
    """int e^{z x} m(x) dx  for the weight's G ('G') or G_e ('E'); z acb."""
    a = arb(alpha)
    if weight == 'max':
        r = 2 * a if which == 'G' else 10 * a
        return 2 * r / (r * r - z * z)
    if weight == 'cosh':
        if which == 'G':
            return (acb.pi() / (4 * a)) * (acb.pi() * z / (4 * a)).sec()
        # int e^{zx} e^{-8a|x|}/(2cosh 2ax) dx = (1/4a)[beta((10a - z)/4a) + beta((10a + z)/4a)]
        return (_beta_alt((10 * a - z) / (4 * a)) + _beta_alt((10 * a + z) / (4 * a))) / (4 * a)
    if weight == 'max2':
        r = 2 * a if which == 'G' else 10 * a
        return _F_ci_si(r - z) + _F_ci_si(r + z)
    raise ValueError(weight)


def default_prec(alpha, gam):
    import os
    gs = np.sort(np.asarray(gam, float))
    fac = float(os.environ.get('KL_PREC_FAC', '1.7')); add = int(os.environ.get('KL_PREC_ADD', '60'))
    med = max(np.median(np.diff(gs)), 1e-3)
    span = 2 * np.pi / med
    return int(64 + fac * alpha * span / np.log(2) + add)


class Lam:
    """lambda_K for subsets K of an index window J.  Zeros given by heights gam and real parts b.
    If idx (integers) and h are given, gam = idx * h EXACTLY (h a double) and entries are cached by idx difference;
    otherwise every entry is computed from the exact doubles (no caching: a cached near-equal difference would
    perturb an ill-conditioned Gram matrix by 1e-16 and destroy it)."""
    def __init__(self, alpha, gam, b=None, weight='max', prec=None, idx=None, h=None):
        self.a = alpha
        self.g = np.asarray(gam, float)
        self.b = np.zeros_like(self.g) if b is None else np.asarray(b, float)
        self.n = len(self.g)
        self.weight = weight
        self.prec = prec or default_prec(alpha, gam)
        ctx.prec = self.prec
        self.real = bool(np.all(self.b == 0))
        n = self.n
        cache = {}
        lat = idx is not None
        if lat:
            idx = [int(v) for v in idx]; ha = arb(float(h))
        def ent(i, k, which):
            if self.real:
                if lat:
                    key = (which, idx[i] - idx[k])
                    if key not in cache:
                        cache[key] = kernel_ref(acb(0, ha * (idx[i] - idx[k])), alpha, which, weight).real
                    return cache[key]
                z = acb(0, arb(float(self.g[i])) - arb(float(self.g[k])))
                return kernel(z, alpha, which, weight).real
            if lat:
                key = (which, float(self.b[i]), float(self.b[k]), idx[i] - idx[k])
                if key not in cache:
                    zz = acb(arb(float(self.b[i])) + arb(float(self.b[k])), ha * (idx[i] - idx[k]))
                    cache[key] = kernel_ref(zz, alpha, which, weight)
                return cache[key]
            zi = acb(arb(float(self.b[i])), arb(float(self.g[i])))
            zk = acb(arb(float(self.b[k])), -arb(float(self.g[k])))
            return kernel_ref(zi + zk, alpha, which, weight)
        Mt = arb_mat if self.real else acb_mat
        self.G = Mt(n, n); self.Ge = Mt(n, n)
        for i in range(n):
            for k in range(i, n):
                v = ent(i, k, 'G'); e = ent(i, k, 'E')
                self.G[i, k] = v; self.Ge[i, k] = e
                if self.real:
                    self.G[k, i] = v; self.Ge[k, i] = e
                else:
                    self.G[k, i] = v.conjugate(); self.Ge[k, i] = e.conjugate()

    def prepare(self, J):
        J = list(map(int, J))
        n, k = self.n, len(J)
        Mt = arb_mat if self.real else acb_mat
        E = Mt(n, k)
        for c, i in enumerate(J):
            E[i, c] = 1
        B = self.G.solve(E, algorithm="approx")
        C = B.transpose() * (self.Ge * B) if self.real else B.conjugate().transpose() * (self.Ge * B)
        P = B.transpose() * (self.G * B) if self.real else B.conjugate().transpose() * (self.G * B)
        self.J = J
        self.pos = {j: a for a, j in enumerate(J)}
        conv = (lambda x: float(x.mid())) if self.real else (lambda x: complex(float(x.real.mid()), float(x.imag.mid())))
        self.CJ = np.array([[conv(C[i, j]) for j in range(k)] for i in range(k)])
        self.PJ = np.array([[conv(P[i, j]) for j in range(k)] for i in range(k)])
        self.GJ = np.array([[conv(self.G[i, j]) for j in J] for i in J])
        return self

    def lamK(self, K, which='lam'):
        p = [self.pos[int(i)] for i in K]
        Cf = (self.CJ if which == 'lam' else self.PJ)[np.ix_(p, p)]
        Gf = self.GJ[np.ix_(p, p)]
        # max eig of C G = max eig of G^{1/2} C G^{1/2}
        w, V = np.linalg.eigh(Gf)
        w = np.clip(w, 0, None)
        S = V @ np.diag(np.sqrt(w)) @ V.conj().T
        M = S @ Cf @ S
        M = 0.5 * (M + M.conj().T)
        return float(np.sqrt(max(np.linalg.eigvalsh(M).max(), 0.0)))


def pad(core, h, H):
    a, b = core[0], core[-1]
    left = a - h * np.arange(1, int((a + H) / h) + 1)
    right = b + h * np.arange(1, int((H - b) / h) + 1)
    return np.concatenate([left[::-1], core, right])


def kernel_ref(z, alpha, which, weight):
    import kl as _k
    return _k.kernel(z, alpha, which, weight)
