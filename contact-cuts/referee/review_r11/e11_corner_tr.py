"""E11 referee, test B: the true trace norm of the corner operator X = A G M_e Pi'_K in M0, for finite zero sets.

Fourier model of num/r5_keylemma.py (two boundary lines, FFT, CG for (1 + P'M_eP')^{-1}), re-implemented
here at N = 2^15, dy = 0.1, with a finite zero set.  Pi'_K = sum_{q in K} v_q (x) k_q^*, v_q the dual vectors in K_B.
  X = sum_q (A G M_e v_q) (x) k_q^*,  ||X||_1 from the |K| x |K| SVD.
Compared, for cluster widths L and straddling pairs of size eps at both cuts, with
  * ||R_c|| (c = 0), ||R_c||_HS, |K|  (R_c = real-line restriction of Pi'_K, exact finite rank);
  * Psi(tau) = A G p_tau at tau = t1, (t1+t2)/2, t2  (Key-Lemma calibration);
  * Thm 5.7's main-term shape  (int_N ||Psi||^2)^{1/2} |K|^{1/2} ||R_c||,
    and the first step shared by both routes  (int_N ||Psi||^2)^{1/2} ||R_c||_HS   (N = [t1 - 8, t2 + 8]).
usage: python3 e11_corner_tr.py L [L ...]
"""
import sys, time
import numpy as np
from scipy.special import expit

alpha = 1.0
N = 2 ** 15
dy = 0.1
y = (np.arange(N) - N // 2) * dy
x = 2 * np.pi * np.fft.fftfreq(N, d=dy)
ax = np.abs(x)
mpp = expit(-4 * alpha * x); mmm = expit(4 * alpha * x)
mpm = np.exp(-2 * alpha * ax) / (1 + np.exp(-4 * alpha * ax))
me = np.exp(-4 * alpha * ax)
sg = np.pi / (4 * alpha)

def Pplus(fp, fm):
    cp, cm = np.fft.fft(fp), np.fft.fft(fm)
    return np.fft.ifft(mpp * cp + mpm * cm), np.fft.ifft(mpm * cp + mmm * cm)

def Me(fp, fm):
    return np.fft.ifft(me * np.fft.fft(fp)), np.fft.ifft(me * np.fft.fft(fm))

def ip(f, g):
    return (np.vdot(g[0], f[0]) + np.vdot(g[1], f[1])) * dy / (2 * np.pi)

def nrm(f):
    return np.sqrt(ip(f, f).real)

def sech(z):
    z = np.asarray(z, complex); zz = np.where(z.real >= 0, z, -z)
    return 2 * np.exp(-zz) / (1 + np.exp(-2 * zz))

def Kker(z, w):
    return sg * sech(sg * (z - np.conj(w)))

def logsinh(a):
    pos = a.real >= 0; ap = np.where(pos, a, -a)
    return ap - np.log(2) + np.log1p(-np.exp(-2 * ap)) + np.where(pos, 0, 1j * np.pi)

def logcosh(b):
    bp = np.where(b.real >= 0, b, -b)
    return bp - np.log(2) + np.log1p(np.exp(-2 * bp))

def logB(z, zs, ch=1024):
    z = np.asarray(z, complex); out = np.empty(z.shape, complex)
    for s in range(0, len(z), ch):
        zz = z[s:s + ch, None]
        out[s:s + ch] = np.sum(logsinh(sg * (zz - zs)) - logcosh(sg * (zz - np.conj(zs))), axis=1)
    return out

class Config:
    def __init__(self, zs):
        self.zs = np.asarray(zs, complex)
        Lp = logB(y + 1j * alpha, self.zs); Lm = logB(y - 1j * alpha, self.zs)
        self.unimod = max(np.abs(Lp.real).max(), np.abs(Lm.real).max())
        self.Bp, self.Bm = np.exp(1j * Lp.imag), np.exp(1j * Lm.imag)

    def Gp(self, f):
        a, b = Pplus(np.conj(self.Bp) * f[0], np.conj(self.Bm) * f[1])
        return self.Bp * a, self.Bm * b

    def Pp(self, f):
        p = Pplus(*f); g = self.Gp(f)
        return p[0] - g[0], p[1] - g[1]

    def Aop(self, f):
        q = self.Pp(f); q = Me(*q); q = self.Pp(q)
        return f[0] + q[0], f[1] + q[1]

    def solve(self, rhs, tol=1e-12, maxit=300):
        xk = (np.zeros(N, complex), np.zeros(N, complex))
        r = rhs; p = r; rr = ip(r, r).real; r0 = np.sqrt(rr)
        if r0 == 0:
            return xk, 0
        for it in range(maxit):
            Ap = self.Aop(p); a = rr / ip(Ap, p).real
            xk = (xk[0] + a * p[0], xk[1] + a * p[1]); r = (r[0] - a * Ap[0], r[1] - a * Ap[1])
            rn = ip(r, r).real
            if np.sqrt(rn) < tol * r0:
                return xk, it + 1
            p = (r[0] + rn / rr * p[0], r[1] + rn / rr * p[1]); rr = rn
        return xk, maxit

    def G_of(self, f):
        """max-weight projection G f = G'f - G'M_e(1 + P'M_eP')^{-1}P'f  (writeup Lemma 4.1)"""
        g = self.Gp(f); yt, its = self.solve(self.Pp(f)); corr = self.Gp(Me(*yt))
        return (g[0] - corr[0], g[1] - corr[1]), its

# test function phi as in r5_keylemma.py
xs = np.linspace(-1, 1, 4001)[1:-1]
phi = np.exp(-1 / (1 - xs ** 2)) * (1 + 0.4 * xs); phi /= np.trapezoid(phi, xs)
def phihat(sgn):
    out = np.zeros(N, complex); sel = np.abs(y) < 600; ys = y[sel]
    w = phi * np.exp(-sgn * alpha * xs) * (xs[1] - xs[0]); res = np.empty(len(ys), complex)
    for s in range(0, len(ys), 2000):
        res[s:s + 2000] = np.exp(1j * np.outer(ys[s:s + 2000], xs)) @ w
    out[sel] = res
    return out
PHp, PHm = phihat(+1), phihat(-1)
def Aphi(f):
    return PHp * f[0], PHm * f[1]

def Ptau(tau):
    z1 = y + 1j * alpha - tau; z2 = y - 1j * alpha - tau
    return (8 * alpha / (16 * alpha ** 2 + z1 ** 2)) / (2 * np.pi), (8 * alpha / (16 * alpha ** 2 + z2 ** 2)) / (2 * np.pi)

def kvec(zp):
    return Kker(y + 1j * alpha, zp), Kker(y - 1j * alpha, zp)

def run(name, zs, t1, t2):
    T0 = time.time()
    cfg = Config(zs); zs = cfg.zs
    inK = (zs.real > t1) & (zs.real < t2); idx = np.where(inK)[0]; nK = len(idx)
    G = Kker(zs[:, None], zs[None, :]); Ginv = np.linalg.inv(G)
    # discretisation check of the kernel inner products
    p0, p1 = idx[0], idx[min(3, nK - 1)]
    e_ip = abs(ip(kvec(zs[p0]), kvec(zs[p1])) - Kker(zs[p1], zs[p0])) / abs(Kker(zs[p0], zs[p0]))
    Ak = G[np.ix_(inK, inK)]; Lc = np.linalg.cholesky(Ak)
    # R_c (c = 0), exact
    yy = np.arange(t1 - 40, t2 + 40, 0.01)
    F = Kker(yy[:, None], zs[None, :]) @ Ginv[:, inK]
    sR = np.linalg.svd(F @ Lc * np.sqrt(0.01), compute_uv=False)
    Rop, Rhs = sR[0], np.sqrt(np.sum(sR ** 2))
    # corner operator columns z_q = A G M_e v_q
    kb0 = Kker(y[None, :] + 1j * alpha, zs[:, None]); kb1 = Kker(y[None, :] - 1j * alpha, zs[:, None])
    V0 = Ginv[:, inK].T @ kb0; V1 = Ginv[:, inK].T @ kb1
    Z = np.zeros((2 * N, nK), complex); its_max = 0
    for j, q in enumerate(idx):
        vq0, vq1 = V0[j], V1[j]
        g, its = cfg.G_of(Me(vq0, vq1)); its_max = max(its_max, its)
        a = Aphi(g); Z[:N, j] = a[0]; Z[N:, j] = a[1]
    sX = np.linalg.svd((Z @ Lc) * np.sqrt(dy / (2 * np.pi)), compute_uv=False)
    Xtr, Xop = np.sum(sX), sX[0]
    # Key-Lemma calibration
    cal = []
    for tau in (t1, 0.5 * (t1 + t2), t2):
        g, _ = cfg.G_of(Ptau(tau)); cal.append(tau ** 2 * nrm(Aphi(g)))
    Wn = 8.0
    taus = np.linspace(t1 - Wn, t2 + Wn, 400)
    Cint = np.interp(taus, [t1 - Wn, t1, 0.5 * (t1 + t2), t2, t2 + Wn], [cal[0], cal[0], cal[1], cal[2], cal[2]])
    JN = np.sqrt(np.trapezoid((Cint / taus ** 2) ** 2, taus))
    print(f"--- {name}: |Lambda|={len(zs)}, |K|={nK}, t1={t1}, t2={t2}  (kernel ip err {e_ip:.1e}, |Re log B| {cfg.unimod:.0e},"
          f" CG<= {its_max}, {time.time()-T0:.0f}s)", flush=True)
    print(f"   ||X||_1={Xtr:.4e}  ||X||={Xop:.4e}  tau^2||Psi|| at t1,mid,t2 = {cal[0]:.3f},{cal[1]:.3f},{cal[2]:.3f}"
          f"  ||J 1_N||_HS={JN:.3e}", flush=True)
    print(f"   ||R_c||={Rop:.4g}  ||R_c||_HS={Rhs:.4g}  |K|^1/2||R_c||={np.sqrt(nK)*Rop:.4g}   "
          f"shared step ||J1_N||_HS*||R_c||_HS={JN*Rhs:.3e}   Thm 5.7 shape ||J1_N||_HS|K|^1/2||R_c||={JN*np.sqrt(nK)*Rop:.3e}"
          f"   ||X||_1*t1^2/||R_c||={Xtr*t1**2/Rop:.4f}", flush=True)
    return Xtr, Rop, nK

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    T = 50.0
    nojit = "nojit" in sys.argv[1:]
    epss = (None, 0.01) if nojit else (None, 0.05, 0.01)
    for Lw in [float(a) for a in sys.argv[1:] if a != "nojit"] or [8.0, 16.0]:
        t1, t2 = T, T + Lw
        g = np.arange(T - 15, T + Lw + 15, 0.5) + 0.25
        g = g + (0.0 if nojit else rng.uniform(-0.1, 0.1, len(g)))
        base = g + 0j
        res = []
        for eps in epss:
            zs = base if eps is None else np.concatenate([base, [t1 - eps / 2, t1 + eps / 2, t2 - eps / 2, t2 + eps / 2]])
            res.append(run(f"L={Lw:g}, " + ("no pair" if eps is None else f"pairs eps={eps}"), zs, t1, t2))
        X0, R0, _ = res[0]
        for (Xe, Re, _), eps in zip(res[1:], epss[1:]):
            print(f"   L={Lw:g}: (||X||_1 - ||X||_1[no pair]) * t1^2 = {(Xe-X0)*t1**2:.4f},  divided by ||R_c||: {(Xe-X0)/Re*t1**2:.4f}"
                  f" (eps {eps})", flush=True)
