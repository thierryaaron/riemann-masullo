"""Referee's numerical checks [N] of the kernel facts of round3.md Sec. 1.2, all against the Lean formula
besselKernel_eq_integral_heatKernel:  k(x) = Gamma(sig)^{-1} int_0^oo r^{sig-1} e^{-r} sqrt(pi/r) e^{-x^2/(4r)} dr.
(1) the closed form used by the referee's own Phi code, kM(x) = 2 sqrt(pi)/Gamma(mu) (|x|/2)^(mu-1/2) K_{mu-1/2}(|x|)
    [M, Matern form], agrees with the subordination integral, for mu = sig, sig+1, sig+2;
(2) Lemma K1 on the sector: rho_k(z) = k(z) - k(0) + A z^beta satisfies |rho_k| <= C_rho |z|^2 (complex z, |arg z| < pi/4);
(3) Lemma K2 Cauchy bounds for b = 1..6 at a few xi;
(4) Lemma K3: max over x in [1, 40] of |k^(j)(x)| e^{x/2} / (1+x)^j for j = 0..3 (should be bounded; also the
    true rate is e^{-x}, so the ratio decays)."""
import mpmath as mp
mp.mp.dps = 30


def k_sub(sig, z):
    """subordination integral, analytically continued in z (Re z^2 > 0)."""
    f = lambda r: r ** (sig - mp.mpf(3) / 2) * mp.exp(-r - z * z / (4 * r))
    pts = [0] + [mp.mpf(2) ** (-k) for k in range(40, 0, -1)] + [1, 2, 4, 8, 16, 64, mp.inf]   # fine near 0: oscillation for complex z
    return mp.sqrt(mp.pi) / mp.gamma(sig) * mp.quad(f, pts)


def k_closed(mu, x):
    x = abs(x)
    if x == 0:
        return mp.sqrt(mp.pi) * mp.gamma(mu - mp.mpf(1) / 2) / mp.gamma(mu)
    return 2 * mp.sqrt(mp.pi) / mp.gamma(mu) * (x / 2) ** (mu - mp.mpf(1) / 2) * mp.besselk(mu - mp.mpf(1) / 2, x)


for s in ('2.25', '2.6', '2.75', '2.95'):
    s = mp.mpf(s); sig = s / 2; beta = s - 1; al = sig - mp.mpf(1) / 2
    print(f"=== s = {s}")
    # (1)
    err = 0
    for mu in (sig, sig + 1, sig + 2):
        for x in ('0', '1e-3', '0.3', '2', '7'):
            x = mp.mpf(x)
            a, b = k_sub(mu, x), k_closed(mu, x)
            err = max(err, abs(a - b) / abs(b))
    print(f"(1) closed form vs Lean subordination integral, mu in {{sig, sig+1, sig+2}}, 5 points: max rel err {mp.nstr(err, 3)}")
    # (2)
    A = -mp.sqrt(mp.pi) * mp.gamma(-al) / (2 ** beta * mp.gamma(sig))
    Crho = mp.sqrt(mp.pi) * (1 / al + 1 / (1 - al)) / (4 * mp.gamma(sig))
    k0 = k_closed(sig, 0)
    worst = 0
    for R in ('1e-3', '0.1', '0.5', '1', '3'):
        for th in (0, 0.3, 0.6, 0.78):
            z = mp.mpf(R) * mp.expj(th)
            rk = k_sub(sig, z) - k0 + A * z ** beta
            worst = max(worst, abs(rk) / (Crho * abs(z) ** 2))
    print(f"(2) A = {mp.nstr(A, 6)}, C_rho = {mp.nstr(Crho, 5)};  max |rho_k(z)|/(C_rho|z|^2) over |z| in [1e-3,3], arg in [0,0.78]: {mp.nstr(worst, 4)} (<= 1 required)")
    # (3)
    worst3 = 0
    for xi in ('0.01', '0.2', '1.5'):
        xi = mp.mpf(xi)
        for b in range(1, 7):
            qb = (-1) ** b * mp.diff(lambda x: k_closed(sig, x), xi, b) / mp.factorial(b)
            bound = (A * mp.mpf(1.5) ** beta * xi ** beta + Crho * mp.mpf(9) / 4 * xi ** 2) * (2 / xi) ** b
            worst3 = max(worst3, abs(qb) / bound)
    print(f"(3) Cauchy bound K2, b = 1..6, xi in {{0.01, 0.2, 1.5}}: max |q_b|/bound = {mp.nstr(worst3, 4)} (<= 1 required)")
    # (4)
    out = []
    for j in range(4):
        vals = []
        for x in (1, 2, 5, 10, 20, 40):
            d = mp.diff(lambda t: k_closed(sig, t), mp.mpf(x), j)
            vals.append(abs(d) * mp.exp(mp.mpf(x) / 2) / (1 + x) ** j)
        out.append("j=%d: " % j + " ".join(mp.nstr(v, 3) for v in vals))
    print("(4) |k^(j)(x)| e^{x/2}/(1+x)^j at x = 1,2,5,10,20,40:  " + ";  ".join(out))
