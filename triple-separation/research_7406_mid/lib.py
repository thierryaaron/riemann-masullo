"""Single-zero geometric blocks of #7406 on the line alpha = 0, one angular type.

Model (derived from the PR descriptions of #7886/#7892/#7899, checked in check_lib.py):
  space   u in L^2((1+x^2)^sigma dx), sigma = s/2, transform  F(t) = int u(x) e^{itx} dx  (H = H^sigma);
  kernel  k(t) = int (1+tau^2)^{-sigma} e^{i t tau} d tau = 2 sqrt(pi)/Gamma(sigma) (|t|/2)^{sigma-1/2} K_{sigma-1/2}(|t|);
  Riesz vector of the zero at t_j has transform k(. - t_j); <k_i, k_j>_H = k(t_i - t_j);
  S x_z has transform the cardinal interpolant  xh_z = sum_j c_j k(. - t_j),  c = G^{-1} e_z;
  row (= trace norm of the rank-one block)  b_z = ||f_z o q|| * ||G A S x_z|| = sqrt(k(0)) * ||(M - M(gamma_z)) xh_z||_H
  (the constant of `lineTwoScalar` cancels).
  Linearised factor  Phi_z = ||(t - gamma_z) xh_z||_H, exact:  Phi^2 = 4 sigma^2 c^T K2 c - u^T G u,
  u = (t - gamma_z) * c,  K2 = k_{sigma+1} - k_{sigma+2}  (Gram matrix of the g_j = (t - t_j) k(t - t_j)).
"""
import numpy as np
from scipy.special import kv, gamma as Gam
import mpmath as mp


# ---------------------------------------------------------------- kernels (double)
def k0(sig):
    return np.sqrt(np.pi) * Gam(sig - 0.5) / Gam(sig)


def kern(t, sig):
    t = np.abs(np.asarray(t, dtype=float))
    nu = sig - 0.5
    out = np.full(t.shape, k0(sig))
    m = t > 0
    out[m] = 2 * np.sqrt(np.pi) / Gam(sig) * (t[m] / 2) ** nu * kv(nu, t[m])
    return out


def kern2(t, sig):
    """kernel of <g_i, g_j> / (4 sigma^2)."""
    return kern(t, sig + 1) - kern(t, sig + 2)


# ---------------------------------------------------------------- kernels (mpmath)
def kern_mp(t, sig):
    t = abs(t)
    sig = mp.mpf(sig)
    if t == 0:
        return mp.sqrt(mp.pi) * mp.gamma(sig - mp.mpf(1) / 2) / mp.gamma(sig)
    nu = sig - mp.mpf(1) / 2
    return 2 * mp.sqrt(mp.pi) / mp.gamma(sig) * (t / 2) ** nu * mp.besselk(nu, t)


# ---------------------------------------------------------------- configuration (double)
class Conf:
    def __init__(self, t, s):
        self.t = np.asarray(t, dtype=float)
        self.s = s
        self.sig = s / 2
        D = self.t[:, None] - self.t[None, :]
        self.G = kern(D, self.sig)
        self.K2 = kern2(D, self.sig)
        self.C = np.linalg.solve(self.G, np.eye(len(self.t)))   # columns: cardinal coefficients
        self.C = 0.5 * (self.C + self.C.T)

    def phi(self, z):
        """Phi_z = ||(t - gamma_z) xh_z||_H."""
        c = self.C[:, z]
        u = (self.t - self.t[z]) * c
        val = 4 * self.sig ** 2 * c @ self.K2 @ c - u @ self.G @ u
        return np.sqrt(max(val, 0.0)), val

    def norm(self, z):
        return np.sqrt(self.C[z, z])

    def xhat(self, z, tt):
        return kern(np.asarray(tt)[:, None] - self.t[None, :], self.sig) @ self.C[:, z]

    def moment1(self, z, idx, centre=None):
        """first moment sum_{j in idx} c_j (t_j - centre) of the cardinal coefficients of z."""
        idx = np.asarray(idx)
        centre = np.mean(self.t[idx]) if centre is None else centre
        return np.sum(self.C[idx, z] * (self.t[idx] - centre))


# ---------------------------------------------------------------- configuration (mpmath)
class ConfMP:
    def __init__(self, t, s, dps=50):
        mp.mp.dps = dps
        self.t = [mp.mpf(x) for x in t]
        self.s = mp.mpf(s)
        self.sig = self.s / 2
        n = len(self.t)
        cache = {}

        def K(d, sg):
            key = (mp.nstr(abs(d), dps), mp.nstr(sg, 10))
            if key not in cache:
                cache[key] = kern_mp(abs(d), sg)
            return cache[key]
        self.G = mp.matrix(n, n)
        self.K2 = mp.matrix(n, n)
        for i in range(n):
            for j in range(i, n):
                d = self.t[i] - self.t[j]
                g = K(d, self.sig)
                k2 = K(d, self.sig + 1) - K(d, self.sig + 2)
                self.G[i, j] = self.G[j, i] = g
                self.K2[i, j] = self.K2[j, i] = k2
        self.LU = mp.lu(self.G) if hasattr(mp, "lu") else None
        self._C = {}

    def coef(self, z):
        if z not in self._C:
            n = len(self.t)
            e = mp.matrix(n, 1)
            e[z] = 1
            self._C[z] = mp.lu_solve(self.G, e)
        return self._C[z]

    def phi(self, z):
        c = self.coef(z)
        n = len(self.t)
        u = mp.matrix(n, 1)
        for j in range(n):
            u[j] = (self.t[j] - self.t[z]) * c[j]
        v1 = (c.T * self.K2 * c)[0]
        v2 = (u.T * self.G * u)[0]
        val = 4 * self.sig ** 2 * v1 - v2
        return mp.sqrt(val) if val > 0 else mp.mpf(0), val

    def norm(self, z):
        return mp.sqrt(self.coef(z)[z])

    def xhat(self, z, tt):
        c = self.coef(z)
        return [mp.fsum(c[j] * kern_mp(mp.mpf(x) - self.t[j], self.sig) for j in range(len(self.t))) for x in tt]

    def moment1(self, z, idx, centre=None):
        c = self.coef(z)
        if centre is None:
            centre = mp.fsum(self.t[j] for j in idx) / len(idx)
        return mp.fsum(c[j] * (self.t[j] - centre) for j in idx)


# ---------------------------------------------------------------- full row for a Gaussian test
def rows_gaussian_test(t, s, zs, y0=1.0, sg=0.1, X=None, dtau=None, chunk=8):
    """b_z = sqrt(k(0)) ||(M - M(gamma_z)) xh_z||_H for M(t) = exp(i y0 t - sg^2 t^2 / 2),
    the Mellin transform of the Gaussian density N(y0, sg^2) (the window must be centred at 0).
    Computed on the x (= tau) side: a_F = phi * a - M(gamma) a, ||F||^2 = int (1+tau^2)^sigma |a_F|^2.
    Returns (b, tail_estimate)."""
    t = np.asarray(t, float)
    sig = s / 2
    W = np.max(np.abs(t))
    if dtau is None:
        dtau = min(0.25 / max(W, 1.0), sg / 6)
    if X is None:
        gaps = np.diff(np.sort(t))
        X = max(400.0, 40.0 / max(gaps.min(), 1e-6))
    N = int(2 * X / dtau)
    N += N % 2
    tau = (np.arange(N) - N // 2) * dtau
    w = (1 + tau ** 2) ** (-sig)
    cf = Conf(t, s)
    K = int(np.ceil((abs(y0) + 8 * sg) / dtau))
    yk = np.arange(-K, K + 1) * dtau
    ph = np.exp(-0.5 * ((yk - y0) / sg) ** 2) / (np.sqrt(2 * np.pi) * sg) * dtau
    from scipy.signal import fftconvolve
    M = lambda x: np.exp(1j * y0 * x - 0.5 * sg ** 2 * x ** 2)
    out, tails = [], []
    for a0 in range(0, len(zs), chunk):
        zz = zs[a0:a0 + chunk]
        Cz = cf.C[:, zz]                                       # n x m
        A = np.zeros((N, len(zz)), complex)
        for b0 in range(0, N, 65536):
            b1 = min(b0 + 65536, N)
            E = np.exp(-1j * np.outer(tau[b0:b1], t))
            A[b0:b1] = (w[b0:b1, None]) * (E @ Cz)
        conv = fftconvolve(A, ph[:, None], mode="full", axes=0)  # index i + K  <->  tau_i (kernel centred)
        conv = conv[K:K + N]
        for m, z in enumerate(zz):
            aF = conv[:, m] - M(t[z]) * A[:, m]
            val = np.sum((1 + tau ** 2) ** sig * np.abs(aF) ** 2) * dtau
            d = Cz[:, m] * (M(t) - M(t[z]))
            tail = np.sum(np.abs(d) ** 2) * 2 * X ** (1 - s) / (s - 1)
            out.append(np.sqrt(k0(sig) * (val + tail)))
            tails.append(tail / max(val, 1e-300))
    return np.array(out), np.array(tails)


def Mgauss(x, y0=1.0, sg=0.1):
    return np.exp(1j * y0 * x - 0.5 * sg ** 2 * x ** 2)


def dMgauss(x, y0=1.0, sg=0.1):
    return (1j * y0 - sg ** 2 * x) * Mgauss(x, y0, sg)
