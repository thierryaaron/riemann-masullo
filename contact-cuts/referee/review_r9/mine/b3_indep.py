# Referee r9: an independent numerical test of Theorem B3 (the wide-strip idempotent), written from scratch.
# Nothing from num/ (kl.py, kls.py, r9_*.py) is imported.
#
# Model: alpha = 1, s = 2, H_2 = W^2_cosh, ||u||^2 = int |u|^2 2cosh(2 alpha x)(1 + x^2) dx
#        = (1/2pi) sum_pm (||U_pm||^2 + ||U'_pm||^2)  on dS = {Im = pm alpha}.
# Zeros zeta_q = gamma_q - i b_q (offset b_q in [-alpha, alpha]) with multiplicity m_q.
# Jets at s = 2: m_q inside the strip, min(m_q, 1) on the boundary |b_q| = alpha.
#
# Xi_K is computed in the VERTICAL form of round 9, by direct quadrature:
#   Xi_K(z) = 1_{(t1+s1, t2+s2)}(Re z) - B''(z) [J_2(z) - J_1(z)],
#   J_i(z) = (1/2 pi i) int_{path_i} k''(w - z)/B''(w) dw,   k''(u) = sigma''/sinh(sigma'' u),  sigma'' = pi/(4 alpha''),
# where path_i runs upward from t_i - i alpha'' to t_i + i alpha''; when z is within h of the segment the path is
# moved to Re w = t_i + s_i (s_i = +-2h) with horizontal connectors on dS'' (|B''| = 1 there).  This is the analytic
# continuation of round 9's formula (residue theorem on the thin box, which contains no zero).
#
# Tests, for a zero configuration with
#   P1 in K : a DOUBLE zero at depth delta in the middle of the cluster (2 jets for delta > 0, 1 jet at delta = 0),
#   P2 in K : a simple zero at depth delta at the right edge of the cluster (t2 - 0.15, lower boundary side),
#   Q1 not in K : a simple zero at depth delta just outside the right cut (t2 + 0.20, upper boundary side),
#   Q2 not in K : a zero exactly on dS just outside the left cut (t1 - 0.18),
#   plus deep "bulk" zeros,
# as delta -> 0:
#   (1) interpolation: Xi(zeta_p) = 1 on K, Xi'(zeta_P1) = 0, Xi(zeta_q) = 0 off K; continuity across the cut;
#   (2) mu(t_i) = -inf_v Phi''(t_i + iv), sup_{|Im| <= alpha + eta0/2} |Xi|, sup_dS |Xi|, sup_dS |Xi'|;
#   (3) the B3(a) bracket L0 (1 + e^mu1 + e^mu2) and the ratio sup|Xi| / bracket;
#   (4) the true ||Pi'_K||_{H_2} from an exact Gram matrix (residue-series formula for the kernel, mpmath, 60 digits),
#       against the rigorous bound ||Pi'_K|| <= ||Xi||_mult(H_2) <= sup_dS|Xi| + sup_dS|Xi'|;
#   (5) for contrast, the H_2^*-norm of the derivative jet at P1, which blows up like delta^{-1/2}.
import sys, time
import numpy as np
import mpmath as mp

alpha = 1.0
T1, T2 = -2.6, 2.4

def config(delta):
    rng = np.random.default_rng(2026)
    g = np.arange(-9.0, 9.01, 0.7) + rng.uniform(-0.15, 0.15, 26)
    b = rng.uniform(-0.55, 0.55, 26)
    keep = (np.abs(g - T1) > 0.35) & (np.abs(g - T2) > 0.35) & (np.abs(g - 0.3) > 0.3)
    g, b = list(g[keep]), list(b[keep]); m = [1] * len(g)
    bb = alpha - delta
    g += [0.3, T2 - 0.15, T2 + 0.20, T1 - 0.18]
    b += [bb, -bb, bb, alpha]
    m += [2, 1, 1, 1]
    tag = [''] * (len(g) - 4) + ['P1', 'P2', 'Q1', 'Q2']
    o = np.argsort(g)
    return np.array(g)[o], np.array(b)[o], np.array(m)[o], [tag[i] for i in o]

# ---------------- the wide-strip objects ----------------
def logBpp(z, Z, M, a2):
    s2 = np.pi / (4 * a2)
    z = np.asarray(z, complex)
    out = np.zeros(z.shape, complex)
    for zq, mq in zip(Z, M):
        out += mq * (np.log(np.sinh(s2 * (z - zq))) - np.log(np.cosh(s2 * (z - np.conj(zq)))))
    return out

def mu_of(t, Z, M, a2):
    v = np.linspace(-a2 + 1e-9, a2 - 1e-9, 40001)
    phi = np.real(logBpp(t + 1j * v, Z, M, a2))
    i = int(np.argmin(phi))
    # golden refinement around the grid minimum
    lo, hi = v[max(i - 1, 0)], v[min(i + 1, len(v) - 1)]
    f = lambda vv: float(np.real(logBpp(np.array([t + 1j * vv]), Z, M, a2))[0])
    gr = (np.sqrt(5) - 1) / 2
    c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
    for _ in range(80):
        if f(c) < f(d): hi = d
        else: lo = c
        c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
    return -min(f(0.5 * (lo + hi)), phi[i])

xg, wg = np.polynomial.legendre.leggauss(20)

def path_nodes(t, shift, a2, npan=80):
    """upward path from t - i a2 to t + i a2 through Re = t + shift; returns nodes w and weights dw."""
    W, D = [], []
    def seg(z0, z1, n):
        e = np.linspace(0, 1, n + 1)
        for lo, hi in zip(e[:-1], e[1:]):
            s = 0.5 * (hi - lo) * xg + 0.5 * (hi + lo)
            W.append(z0 + (z1 - z0) * s); D.append((z1 - z0) * 0.5 * (hi - lo) * wg)
    if shift != 0.0:
        seg(t - 1j * a2, t + shift - 1j * a2, 6)
    seg(t + shift - 1j * a2, t + shift + 1j * a2, npan)
    if shift != 0.0:
        seg(t + shift + 1j * a2, t + 1j * a2, 6)
    return np.concatenate(W), np.concatenate(D)

class Xi:
    def __init__(self, Z, M, a2, h=0.04):
        self.Z, self.M, self.a2, self.h = Z, M, a2, h
        self.s2 = np.pi / (4 * a2)
        self.P = {}
        for t in (T1, T2):
            for sh in (0.0, 2 * h, -2 * h):
                w, dw = path_nodes(t, sh, a2)
                self.P[(t, sh)] = (w, dw * np.exp(-logBpp(w, Z, M, a2)))
    def J(self, z, t, sh):
        w, f = self.P[(t, sh)]
        k = self.s2 / np.sinh(self.s2 * (w[None, :] - z[:, None]))
        return (k * f[None, :]).sum(axis=1) / (2j * np.pi)
    def __call__(self, z):
        z = np.atleast_1d(np.asarray(z, complex)); out = np.empty(z.shape, complex)
        x = z.real
        sh = {}
        for t in (T1, T2):
            s = np.zeros(z.shape)
            near = np.abs(x - t) < self.h
            s[near & (x <= t)] = 2 * self.h; s[near & (x > t)] = -2 * self.h
            sh[t] = s
        with np.errstate(all='ignore'):
            lb = logBpp(z, self.Z, self.M, self.a2)
            B = np.exp(lb)
        B[np.isneginf(lb.real) | np.isnan(lb.real)] = 0.0
        for s1 in np.unique(sh[T1]):
            for s2_ in np.unique(sh[T2]):
                sel = (sh[T1] == s1) & (sh[T2] == s2_)
                if not sel.any(): continue
                zz = z[sel]
                ind = ((zz.real > T1 + s1) & (zz.real < T2 + s2_)).astype(float)
                out[sel] = ind - B[sel] * (self.J(zz, T2, s2_) - self.J(zz, T1, s1))
        return out
    def deriv(self, z0, r):
        th = np.linspace(0, 2 * np.pi, 32, endpoint=False)
        z0 = np.atleast_1d(np.asarray(z0, complex))
        pts = (z0[:, None] + r * np.exp(1j * th)[None, :]).ravel()
        f = self(pts).reshape(len(z0), len(th))
        return (f * np.exp(-1j * th)[None, :]).mean(axis=1) / r

# ---------------- the exact Gram matrix in H_2 = W^2_cosh ----------------
mp.mp.dps = 60
A = mp.mpf(alpha)
def Fn(z, n):
    """d^n/dz^n of F(z) = int e^{izx}/(2cosh(2 alpha x)(1+x^2)) dx, Re z != 0 (residue series)."""
    if mp.re(z) < 0:
        return (-1) ** n * Fn(-z, n)
    tot = mp.pi * (-1) ** n * mp.exp(-z) / (2 * mp.cos(2 * A))
    s = mp.mpf(0); k = 0
    while True:
        c = (2 * k + 1) * mp.pi / (4 * A)
        t = (-1) ** k * (-c) ** n * mp.exp(-z * c) / (1 - c ** 2)
        s += t; k += 1
        if k > 10 and abs(t) < mp.mpf(10) ** (-70): break
    return tot + mp.pi / (2 * A) * s

def diag_entry(b, k):
    """int x^k e^{2bx} / (2cosh(2 alpha x)(1+x^2)) dx, |b| <= alpha (k = 0, 1, 2); real."""
    b = mp.mpf(b)
    f = lambda x: x ** k * mp.exp(2 * b * x) / (2 * mp.cosh(2 * A * x) * (1 + x ** 2))
    dl = A - abs(b)
    pts = [0, 1, 10]
    if dl > 0:
        X = 10
        while X < 200 / dl: X *= 10; pts.append(X)
    pts.append(mp.inf)
    if b >= 0: return mp.quad(f, [-mp.inf, -1, 0]) + mp.quad(f, pts)
    return mp.quad(f, [-x for x in pts[::-1]]) + mp.quad(f, [0, 1, mp.inf])

def gram(g, b, M):
    jets = []
    for q in range(len(g)):
        nj = M[q] if abs(abs(b[q]) - alpha) > 0 else min(M[q], 1)
        for r in range(nj): jets.append((q, r))
    n = len(jets); G = mp.matrix(n, n)
    for i, (q, r) in enumerate(jets):
        for j, (p, rp) in enumerate(jets):
            if j < i: continue
            k = r + rp
            if q == p:
                val = mp.mpf(diag_entry(b[q], k))
            else:
                # Gamma_{(q,r),(p,r')} = int x^{r+r'} e^{(rho_q + conj rho_p) x}/w dx = (-i)^k F^(k)(z), z = (g_q - g_p) - i(b_q + b_p)
                z = mp.mpc(g[q] - g[p], -(b[q] + b[p]))
                val = (-1j) ** k * Fn(z, k)
            G[i, j] = val; G[j, i] = mp.conj(val)
    return G, jets

def proj_norm2(G, jets, inK):
    L = mp.cholesky(G)
    n = G.rows
    E = mp.matrix(n, n)
    for i, (q, r) in enumerate(jets):
        if inK[q]: E[i, i] = 1
    Mx = mp.inverse(L) * E * L
    S = mp.svd_c(Mx, compute_uv=False)
    return float(max(abs(x) for x in S))

# ---------------- run ----------------
def run(delta, eta0, do_gram=True):
    g, b, M, tag = config(delta)
    Z = g - 1j * b
    a2 = alpha + eta0
    inK = (g > T1) & (g < T2)
    X = Xi(Z, M, a2)
    # (1) interpolation
    vals = X(Z)
    err_val = np.max(np.abs(vals - inK.astype(float)))
    iP1 = tag.index('P1')
    d1 = X.deriv(Z[iP1], 0.05)[0]
    # continuity across the cuts: Xi at points within h of the segment, by both path shifts
    zc = np.array([T2 + 0.01 + 0.3j, T2 - 0.01 - 0.7j, T1 + 0.015 + 0.95j, T2 + 0.0 + 1.0j])
    cont = 0.0
    for z0 in zc:
        vals2 = []
        for s1, s2_ in ((2 * X.h, 2 * X.h), (-2 * X.h, -2 * X.h)):
            ind = float((z0.real > T1 + s1) and (z0.real < T2 + s2_))
            B = np.exp(logBpp(np.array([z0]), Z, M, a2))[0]
            vals2.append(ind - B * (X.J(np.array([z0]), T2, s2_)[0] - X.J(np.array([z0]), T1, s1)[0]))
        cont = max(cont, abs(vals2[0] - vals2[1]))
    # (2) sizes
    m1, m2 = mu_of(T1, Z, M, a2), mu_of(T2, Z, M, a2)
    ys = np.arange(-12.0, 12.0, 0.01) + 0.0007
    sup_wide = 0.0
    for v in np.linspace(-(alpha + eta0 / 2), alpha + eta0 / 2, 11):
        sup_wide = max(sup_wide, np.max(np.abs(X(ys + 1j * v))))
    sup_dS = max(np.max(np.abs(X(ys + 1j * v))) for v in (-alpha, alpha))
    yd = ys[::3]
    sup_d1 = max(np.max(np.abs(X.deriv(yd + 1j * v, eta0 / 4))) for v in (-alpha, alpha))
    L0 = np.log(2 + alpha / eta0)
    bracket = L0 * (1 + np.exp(m1) + np.exp(m2))
    nrm = jetnorm = np.nan
    if do_gram:
        G, jets = gram(g, b, M)
        nrm = proj_norm2(G, jets, inK)
        # norm of the derivative jet at P1 (Riesz representative norm = sqrt of the diagonal entry)
        for i, (q, r) in enumerate(jets):
            if q == iP1 and r == 1: jetnorm = float(mp.sqrt(mp.re(G[i, i])))
        njets = len(jets)
    print(f" {delta:8.1e} | {err_val:8.1e} {abs(d1):8.1e} {cont:8.1e} | {m1:6.3f} {m2:6.3f} | {sup_wide:9.3f} {sup_dS:8.3f} {sup_d1:9.3f} |"
          f" {bracket:9.2f} {sup_wide/bracket:6.4f} | {nrm:9.4f} {sup_dS+sup_d1:9.3f} {(sup_dS+sup_d1)/nrm if nrm==nrm else np.nan:6.2f} | {jetnorm:10.3e} | {njets if do_gram else 0}",
          flush=True)

if __name__ == '__main__':
    t0 = time.time()
    g, b, M, tag = config(0.1)
    print(f"alpha = {alpha}, s = 2 (H_2 = W^2_cosh), cuts ({T1}, {T2}); {len(g)} zeros, "
          f"{int(np.sum((g > T1) & (g < T2)))} in K; special zeros: P1 (double, in K, mid-cluster), P2 (in K, t2 - 0.15), "
          f"Q1 (not in K, t2 + 0.20), Q2 (boundary zero, t1 - 0.18)")
    for eta0 in (0.3, 0.15):
        print(f"\n=== eta0 = {eta0} ===")
        print("   delta  | interp: max|Xi(z_p)-1_K| |Xi'(P1)| cont-jump | mu(t1) mu(t2) | sup_{|Im|<=a+eta0/2}|Xi| sup_dS|Xi| sup_dS|Xi'| |"
              " L0(1+e^mu1+e^mu2) ratio | true ||Pi'_K||_H2  sup|Xi|+sup|Xi'|  factor | ||jet'(P1)||_{H2*} | #jets")
        for dl in (0.3, 0.1, 3e-2, 1e-2, 1e-3, 1e-4, 1e-6, 0.0):
            run(dl, eta0, do_gram=(eta0 == 0.3))
    print(f"\nelapsed {time.time() - t0:.0f} s")
