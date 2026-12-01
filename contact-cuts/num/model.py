"""One angular type, Mellin side: a numerical model of the geometric cluster blocks (#7406).

Space: functions u on a grid x in dx*Z, |x| <= X  (x = log of the idele norm), with
    <u, v>_w = sum_i conj(v_i) u_i w(x_i) dx,
    w_max(x)  = max(e^{-2 a x}, e^{2 a x}) (1 + x^2)^{s/2}      (the project's intervalSobolevDensity (-a) a s)
    w_cosh(x) = 2 cosh(2 a x) (1 + x^2)^{s/2}                   (#7871's coshSobolevDensity a s)
Zeros: a finite set rho = b + i gamma with |b| < a.  Jet functional ev_rho(u) = sum u(x) e^{rho x} dx.
Theta = common kernel of the ev_rho (the same subspace for both weights).
Riesz vector of ev_rho:  R_rho = conj(e^{rho x}) / w.   Theta^perp = V = span R_rho.
A = convolution with a compactly supported test phi; it preserves Theta exactly on the grid.
S x_rho = dual basis of the R_rho inside V (the isometric section of the biorthogonal vectors).
Cluster block for a set C of zeros:
    B_C = G A Pi_C,   Pi_C = sum_{rho in C} ev_rho (x) S x_rho,   G = orthogonal projection on Theta.
All trace norms are computed in an orthonormal basis of V (QR of the scaled Riesz vectors), so
nearly coincident zeros inside one cluster do no harm.
"""
import numpy as np
import scipy.linalg as la


def bump(t, delta, skew=0.4):
    out = np.zeros_like(t, dtype=float)
    m = np.abs(t) < delta
    tt = t[m] / delta
    out[m] = np.exp(-1.0 / (1.0 - tt ** 2)) * (1.0 + skew * tt)
    return out


class Model:
    def __init__(self, alpha, s, rho, weight="max", X=None, dx=0.004, delta=1.0, skew=0.4,
                 phi_shift=0.0, sigma=None, verbose=False):
        self.alpha, self.s, self.weight = alpha, s, weight
        self.rho = np.asarray(rho, dtype=complex)
        n = len(self.rho)
        bmax = np.max(np.abs(self.rho.real)) if n else 0.0
        if X is None:
            # scaled Riesz vectors decay like exp(-(alpha-|b|)|x|) (1+x^2)^(-s/4)
            rate = max(alpha - bmax, 1e-9)
            X = min(34.0 / rate, 400.0)
        N = int(round(X / dx))
        x = np.arange(-N, N + 1) * dx
        self.x, self.dx = x, dx
        if weight == "max":
            logw = 2 * alpha * np.abs(x) + 0.5 * s * np.log1p(x ** 2)
        elif weight == "cosh":
            logw = np.logaddexp(2 * alpha * x, -2 * alpha * x) + 0.5 * s * np.log1p(x ** 2)
        else:
            raise ValueError(weight)
        self.logw = logw
        # scaled Riesz vectors  W^{1/2} R_rho sqrt(dx): Euclidean inner products from here on
        Rs = np.exp(np.conj(self.rho)[None, :] * x[:, None] - 0.5 * logw[:, None]) * np.sqrt(dx)
        self.Q, self.T = la.qr(Rs, mode="economic")
        # test function and its grid Mellin transform
        self.delta = delta
        K = int(np.ceil((delta + abs(phi_shift)) / dx)) + 1
        k = np.arange(-K, K + 1)
        ph = bump(k * dx - phi_shift, delta, skew)
        if sigma is not None:      # nearly band-limited test: Gaussian of width sigma times the bump
            ph = ph * np.exp(-0.5 * ((k * dx - phi_shift) / sigma) ** 2)
        ph = ph / (ph.sum() * dx)
        self.k, self.ph = k, ph
        self.M = np.array([(ph * np.exp(r * k * dx)).sum() * dx for r in self.rho])
        # scaled convolution applied to the columns of Q
        AQ = self._apply_A_scaled(self.Q)
        self.Aspec = self.Q.conj().T @ AQ            # matrix of P A P on V
        Z = AQ - self.Q @ self.Aspec                 # G A restricted to V
        self.QZ, self.TZ = la.qr(Z, mode="economic")
        self._loc = {}

    def _apply_A_scaled(self, Y, chunk=4.0):
        """(W^{1/2} A W^{-1/2}) Y with the kernel phi(x_i-x_j) exp((logw_i-logw_j)/2) dx.
        FFT convolution chunk by chunk in x, so that the weight ratio stays of moderate size."""
        from scipy.signal import fftconvolve
        hw = 0.5 * self.logw
        n = Y.shape[0]
        K = (len(self.k) - 1) // 2
        out = np.zeros_like(Y, dtype=complex)
        L = max(int(round(chunk / self.dx)), 1)
        ker = (self.ph * self.dx)[:, None]
        for a in range(0, n, L):
            b = min(a + L, n)
            ref = hw[(a + b) // 2]
            piece = np.exp(ref - hw[a:b])[:, None] * Y[a:b]
            cv = fftconvolve(piece, ker, mode="full", axes=0)     # index r <-> output i = a + r - K
            lo, hi = a - K, b - 1 + K
            i0, i1 = max(lo, 0), min(hi, n - 1)
            out[i0:i1 + 1] += np.exp(hw[i0:i1 + 1] - ref)[:, None] * cv[i0 - lo:i1 - lo + 1]
        return out

    def _apply_A_scaled_direct(self, Y):
        hw = 0.5 * self.logw
        n = Y.shape[0]
        out = np.zeros_like(Y, dtype=complex)
        for kk, pv in zip(self.k, self.ph):
            if pv == 0.0:
                continue
            # out[i] += pv dx exp(hw_i - hw_{i-kk}) Y[i-kk]
            if kk >= 0:
                i = slice(kk, n); j = slice(0, n - kk)
            else:
                i = slice(0, n + kk); j = slice(-kk, n)
            fac = np.exp(hw[i] - hw[j]) * (pv * self.dx)
            out[i] += fac[:, None] * Y[j]
        return out

    # ---- cluster quantities -------------------------------------------------
    # In the orthonormal basis Q of V, Pi_C has the matrix T^{-*} 1_C T^* = X_C Y_C^*,
    # X_C = (T^{-*})[:, C], Y_C = T[:, C]; so F Pi_C = (F T^{-*})[:, C] (T[:, C])^* for every F.
    def _tinv(self):
        if not hasattr(self, "_TinvH"):
            n = len(self.rho)
            self._TinvH = la.solve_triangular(self.T.conj().T, np.eye(n), lower=True)
            self._Fgeo = self.TZ @ self._TinvH
            self._Fspec = self.Aspec @ self._TinvH
        return self._TinvH

    def E(self, idx):
        """matrix of Pi_C in the orthonormal basis Q:  T^{-*} 1_C T^*."""
        idx = np.asarray(idx, dtype=int)
        return self._tinv()[:, idx] @ self.T[:, idx].conj().T

    @staticmethod
    def nuc(Mx):
        return la.svdvals(Mx).sum()

    def _sv(self, F, idx):
        """singular values of F[:, C] (T[:, C])^*  (rank <= |C|)."""
        idx = np.asarray(idx, dtype=int)
        Ra = la.qr(F[:, idx], mode="r")[0][:len(idx)]
        Rb = la.qr(self.T[:, idx], mode="r")[0][:len(idx)]
        return la.svdvals(Ra @ Rb.conj().T)

    def block_norms(self, idx):
        """trace norms of the geometric and spectral cluster blocks, and ||Pi_C||."""
        self._tinv()
        return (self._sv(self._Fgeo, idx).sum(), self._sv(self._Fspec, idx).sum(),
                self._sv(self._TinvH, idx)[0])

    def local_norm(self, idx, rate=None):
        """|| M_e Pi_C ||, M_e = multiplication by exp(-rate |x|) (default rate 4 alpha)."""
        rate = 4 * self.alpha if rate is None else rate
        if rate not in self._loc:
            Y = np.exp(-rate * np.abs(self.x))[:, None] * self.Q
            self._loc[rate] = la.qr(Y, mode="r")[0] @ self._tinv()
        return self._sv(self._loc[rate], idx)[0]

    def total_geometric_norm(self):
        """trace norm of G A P (all zeros)."""
        return self.nuc(self.TZ)


def zeta_zeros(n, cache="zeta_zeros.npy"):
    import os
    if os.path.exists(cache):
        z = np.load(cache)
        if len(z) >= n:
            return z[:n]
    import mpmath
    mpmath.mp.dps = 20
    z = np.array([float(mpmath.zetazero(k).imag) for k in range(1, n + 1)])
    np.save(cache, z)
    return z


def window_clusters(gam, win=1.0):
    """group sorted ordinates into clusters: after at least `win`, cut at the largest gap met
    within the next `win`.  Returns a list of index lists."""
    order = np.argsort(gam)
    g = gam[order]
    clusters, cur = [], [order[0]]
    start = g[0]
    i = 1
    n = len(g)
    while i < n:
        if g[i] - start < win:
            cur.append(order[i]); i += 1
            continue
        # candidates: gaps (g[j-1], g[j]) with g[j-1] - start < 2 win, j >= i
        j = i
        best, bestgap = i, g[i] - g[i - 1]
        while j < n and g[j - 1] - start < 2 * win:
            if g[j] - g[j - 1] > bestgap:
                best, bestgap = j, g[j] - g[j - 1]
            j += 1
        cur.extend(order[i:best])
        clusters.append(cur)
        cur = [order[best]]
        start = g[best]
        i = best + 1
    clusters.append(cur)
    return clusters


class Transfer:
    """The three terms of  G A S Pi = G' A S' Pi + G S' A_q Pi - A (S' - S) Pi  for the max-weight model m,
    all measured in the trace norm of the max-weight space.  b = w_cosh / w_max = 1 + exp(-4 alpha |x|)."""
    def __init__(self, m):
        assert m.weight == "max"
        self.m = m
        b = 1.0 + np.exp(-4 * m.alpha * np.abs(m.x))
        Q = m.Q
        BQ = Q / b[:, None]                                   # B^{-1} Q
        Y = np.linalg.inv(Q.conj().T @ BQ)
        Sp = BQ @ Y                                           # S' in the coordinates of H given by Q
        ASp = m._apply_A_scaled(Sp)
        t1 = ASp - Sp @ (Q.conj().T @ ASp)                    # G' A S' = A S' - S' q A S'
        GSp = Sp - Q @ (Q.conj().T @ Sp)                      # G S' = S' - S
        t2 = GSp @ m.Aspec                                    # G S' A_q
        t3 = m._apply_A_scaled(GSp)                           # A (S' - S)
        self.R = [la.qr(t, mode="r")[0] for t in (t1, t2, t3)]
        self.resid = np.linalg.norm(m.QZ @ m.TZ - (t1 + t2 - t3)) / np.linalg.norm(m.TZ)

    def terms(self, idx):
        ti = self.m._tinv()
        return [self.m._sv(R @ ti, idx).sum() for R in self.R]
