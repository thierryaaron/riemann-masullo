"""BS12 sanity checks (numerical; nothing here is used in a proof).
Labels follow BS12.md [revised after review].
(a) Lemma 2.7(i) (mean values): int_{c-H/2}^{c+H/2} |sum_{M<=m<2M} a_m m^{it}|^2 dt <= (2H+48M) sum|a_m|^2.
(b) Prop. A (smoothed AFE) for zeta_{Q(i)} = zeta * L(.,chi_{-4}) at s = sigma + it:
    L(s) = S1(s) + Phi(s) P_N(s) - E1(s) - E2(s) - E3(s).
    S1, Phi*P_N, E1 and E2 are all computed (E2 through R_N = zeta_K(1-z) - P_N(z));
    only E3 (residue at the pole z = 1, of size ~ e^{-t^2}) is omitted.
(c) Exponent algebra of Secs. 6-7 (Theorem 1's choice X = T^kappa, Y = T^(1+kappa); thresholds 1 - 1/n).
"""
import numpy as np, mpmath as mp, sys

rng = np.random.default_rng(1)
print("(a) mean-value Lemma 2.7(i)")
worst = 0.0
for (M, H) in [(10, 5.0), (10, 100.0), (100, 3.0), (100, 1000.0), (500, 50.0), (2000, 20.0)]:
    n = np.arange(M, 2*M)
    for trial in range(3):
        a = rng.normal(size=n.size) + 1j*rng.normal(size=n.size)
        c = rng.uniform(0, 1e4)
        # adaptive-enough grid: frequencies <= log(2M), so step << 1
        npts = int(max(4000, 40*H*np.log(2*M)))
        t = np.linspace(c - H/2, c + H/2, npts)
        D = np.exp(1j*np.outer(t, np.log(n))) @ a
        lhs = np.trapezoid(np.abs(D)**2, t)
        rhs = (2*H + 48*M)*np.sum(np.abs(a)**2)
        worst = max(worst, lhs/rhs)
        print(f"  M={M:5d} H={H:7.1f}  lhs/rhs = {lhs/rhs:.4f}   lhs/((H)sum|a|^2) = {lhs/(H*np.sum(np.abs(a)**2)):.3f}")
print("  worst ratio lhs/rhs =", round(worst, 4), "(must be <= 1)")

print("(b) Prop. A (smoothed AFE) for zeta_{Q(i)}: S1, Phi*P_N, E1, E2 computed; E3 ~ e^{-t^2} omitted")
from scipy.special import erfc as np_erfc
mp.mp.dps = 25
NBIG = 3_000_000
nn = np.arange(NBIG + 1, dtype=np.float64)
c4 = np.zeros(NBIG + 1); c4[1::4] = 1.0; c4[3::4] = -1.0
lam_np = np.zeros(NBIG + 1)
for d in range(1, NBIG + 1, 2):           # lambda(n) = sum_{d|n} chi_{-4}(d), d odd
    lam_np[d::d] += c4[d]
lam = lam_np[:5001].astype(int).tolist()
Lfun = lambda s: mp.zeta(s)*mp.dirichlet(s, [0, 1, 0, -1])     # zeta_K, K = Q(i)
Phi = lambda z: mp.pi**(2*z-1)*mp.gamma(1-z)/mp.gamma(z)        # zeta_K(z) = Phi(z) zeta_K(1-z)
for (sig, t, Z, N, A) in [(0.6, 30, 30, 300, 2), (0.5, 50, 50, 600, 2), (0.75, 40, 20, 900, 3)]:
    s = mp.mpc(sig, t)
    n1 = nn[1:]
    terms = lam_np[1:]*np.exp(-(sig + 1j*t)*np.log(n1))*0.5*np_erfc(np.log(n1/Z)/2)
    S1 = complex(np.sum(terms[::-1]))                            # W(y) = erfc(log y / 2)/2
    PN = lambda z: mp.fsum(lam[n]*mp.power(n, z-1) for n in range(1, N+1) if lam[n])
    RN = lambda z: Lfun(1-z) - PN(z)                                # zeta_K is self-dual
    eps0 = (1-sig)/2
    f1 = lambda v: (lambda u: Phi(s+u)*PN(s+u)*mp.exp(u*u)*mp.power(Z, u)/u)(mp.mpc(eps0, v))
    f2 = lambda v: (lambda u: Phi(s+u)*RN(s+u)*mp.exp(u*u)*mp.power(Z, u)/u)(mp.mpc(-A, v))
    E1 = mp.quad(f1, [-7, -3, 0, 3, 7])/(2*mp.pi)
    E2 = mp.quad(f2, [-7, -3, 0, 3, 7])/(2*mp.pi)
    lhs = Lfun(s)
    rhs = S1 + Phi(s)*PN(s) - E1 - E2
    print(f"  s={sig}+{t}i Z={Z} N={N} A={A}: L(s)={mp.nstr(lhs,12)}  AFE={mp.nstr(rhs,12)}  |diff|={mp.nstr(abs(lhs-rhs),3)}"
          f"  |E1|={mp.nstr(abs(E1),3)} |E2|={mp.nstr(abs(E2),3)}  |Phi(s)| t^(2sig-1)={mp.nstr(abs(Phi(s))*t**(2*sig-1),6)}")

print("(c) exponents")
for s0 in np.linspace(0.51, 0.99, 7):
    k = 2*s0 - 1
    X, Y, eta = k, 1 + k, 0.0
    e1 = 1 - X*k
    e2 = Y*(2 - 2*s0)
    e3 = 1 + X*(1 - 2*eta) - Y*(k - 2*eta)
    print(f"  sigma0={s0:.2f}: e1={e1:.6f} e2={e2:.6f} e3={e3:.6f}  4s(1-s)={4*s0*(1-s0):.6f}")
for n in (2, 3, 4, 6):
    print(f"  degree {n}: Carlson route saves a power exactly for sigma > 1-1/n = {1-1/n:.4f}; (D) for delta > {0.5-1/n:.4f};"
          f" Hinz (finite order only): delta > {0.5-1/(2*n):.4f}")
