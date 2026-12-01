"""Referee's independent [N] test of Theorem A (round3.md Sec. 1.3 family), own code, ball arithmetic.
Nothing from the round's scripts or research_7406_mid is imported.

Family: s, beta = s-1, sigma = s/2; symmetric triple h*{-1/2,0,1/2}; levels S_k = d_k*{+-1,+-mu,+-nu},
top-down scales d_L = D, d_{k-1} = d_k^(1/rho), h = d_0.  (mu,nu) = perfect screen, solved here by our own
Newton to SCREEN_DIGITS digits (or deliberately truncated, for a control).
Phi_z^2 = ||(x - t_z) l_z||_sigma^2 = 4 sigma^2 c^T K2 c - u^T G u,  c = G^{-1} e_z, u_i = c_i (t_i - t_z),
K2 = (k_{sigma+1} - k_{sigma+2})(t_i - t_j), G = k_sigma(t_i - t_j)  [derivation: (x k)~ = i d/dtau k~, and
|d/dtau (1+tau^2)^-sigma|^2 (1+tau^2)^sigma = 4 sigma^2 tau^2 (1+tau^2)^(-sigma-2); cross term = -2 u^T G u].
Kernel: k_mu(x) = 2 sqrt(pi)/Gamma(mu) (|x|/2)^(mu-1/2) K_{mu-1/2}(|x|)  ([M], checked against the Lean
subordination formula in kernel_check.out).  All in python-flint arb: the printed balls are rigorous
enclosures of Phi for the stated finite configuration (centre of the screen as a 1000-digit decimal).
usage: python3 indep_family.py s rho D L1,L2,... [screen_digits=1000] [extra_bits=400]"""
import sys, time
from fractions import Fraction
import mpmath as mp
from flint import arb, arb_mat, ctx

s_str, rho_str, D_str, Ls = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")]
screen_digits = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
extra_bits = int(sys.argv[6]) if len(sys.argv) > 6 else 400
sF, rhoF = Fraction(s_str), Fraction(rho_str)
beta_f = float(sF) - 1

# ---------- screen (own Newton, mpmath, analytic-free: finite differences) ----------
mp.mp.dps = 1100


def Fhom(b, m, n):
    P = [mp.mpf(1), -1, m, -m, n, -n]
    G = mp.matrix([[abs(x) ** b + abs(y) ** b - abs(x - y) ** b for y in P] for x in P])
    r0 = mp.matrix([abs(x) ** b for x in P]); q = mp.matrix([b * abs(x) ** (b - 1) * mp.sign(x) for x in P])
    return [1 - (r0.T * mp.lu_solve(G, mp.matrix([1] * 6)))[0], 1 - (mp.matrix(P).T * mp.lu_solve(G, q))[0]]


guess = {Fraction(5, 2): (1.9128361, 12.637818), Fraction(13, 5): (1.7766941, 10.610426),
         Fraction(11, 4): (1.6254593, 8.6445144), Fraction(9, 4): (2.5781483, 26.294110),
         Fraction(59, 20): (1.4784941, 7.0168616), Fraction(41, 20): (5.6559069, 202.93294)}[sF]
b_mp = mp.mpf(sF.numerator) / sF.denominator - 1
m, n = mp.mpf(guess[0]), mp.mpf(guess[1])
for it in range(30):
    f0 = Fhom(b_mp, m, n); hh = mp.mpf(10) ** -500
    fm = Fhom(b_mp, m + hh, n); fn = Fhom(b_mp, m, n + hh)
    J = [[(fm[0] - f0[0]) / hh, (fn[0] - f0[0]) / hh], [(fm[1] - f0[1]) / hh, (fn[1] - f0[1]) / hh]]
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    dm = (J[1][1] * f0[0] - J[0][1] * f0[1]) / det; dn = (-J[1][0] * f0[0] + J[0][0] * f0[1]) / det
    m, n = m - dm, n - dn
    if abs(dm) + abs(dn) < mp.mpf(10) ** -1050:
        break
res = max(abs(x) for x in Fhom(b_mp, m, n))
mu_s, nu_s = mp.nstr(m, screen_digits), mp.nstr(n, screen_digits)
print(f"screen s={s_str}: mu*={mp.nstr(m, 15)} nu*={mp.nstr(n, 15)} (Newton residual {mp.nstr(res, 3)}); used to {screen_digits} digits", flush=True)

for L in Ls:
    t0 = time.time()
    log10h = float(Fraction(D_str.replace('1e', '')) if False else 0)
    D_log10 = float(mp.log10(mp.mpf(D_str)))
    log10h = D_log10 * float((1 / rhoF) ** L)
    digits = (3 * beta_f + 0.6) * abs(log10h) + 60
    ctx.prec = int(digits * 3.33) + extra_bits
    sig = arb(sF.numerator) / (2 * sF.denominator)
    beta = 2 * sig - 1
    mu, nu = arb(mu_s), arb(nu_s)
    D = arb(D_str)
    rho = arb(rhoF.numerator) / rhoF.denominator
    ds = [D]
    for _ in range(L):
        ds.insert(0, (ds[0].log() / rho).exp())     # d_{k-1} = d_k^(1/rho)
    h = ds[0]
    t = [-h / 2, arb(0), h / 2]
    for d in ds[1:]:
        t += [d, -d, mu * d, -mu * d, nu * d, -nu * d]
    N = len(t)
    refl = [2, 1, 0] + [i + 1 if (i - 3) % 2 == 0 else i - 1 for i in range(3, N)]   # index of -t_i
    sqpi = arb.pi().sqrt()

    def kern(muo, x):
        if x == 0:
            return sqpi * (muo - arb(1) / 2).gamma() / muo.gamma()
        nuo = muo - arb(1) / 2
        return 2 * sqpi / muo.gamma() * (x / 2) ** nuo * x.bessel_k(nuo)

    G = arb_mat(N, N); K2 = arb_mat(N, N)
    done = {}
    for i in range(N):
        for j in range(i, N):
            key = (i, j)
            mirror = tuple(sorted((refl[i], refl[j])))
            if mirror in done:
                g, k2 = done[mirror]
            else:
                x = abs(t[i] - t[j])
                if i == j:
                    x = 0
                g = kern(sig, x); k2 = kern(sig + 1, x) - kern(sig + 2, x)
                done[key] = (g, k2)
            G[i, j] = G[j, i] = g
            K2[i, j] = K2[j, i] = k2
    t1 = time.time()
    C = G.inv()
    t2 = time.time()
    K2C = K2 * C
    U = arb_mat(N, N)
    for i in range(N):
        for z in range(N):
            U[i, z] = C[i, z] * (t[i] - t[z])
    GU = G * U
    four_s2 = 4 * sig * sig
    phi = []
    for z in range(N):
        a = sum((C[i, z] * K2C[i, z] for i in range(N)), arb(0))
        bq = sum((U[i, z] * GU[i, z] for i in range(N)), arb(0))
        phi2 = four_s2 * a - bq
        phi.append(phi2.sqrt() if phi2 > 0 else phi2)
    t3 = time.time()
    lev = [max(float(p.mid()) for p in phi[0:3])] + [max(float(p.mid()) for p in phi[3 + 6 * k: 9 + 6 * k]) for k in range(L)]
    imax = max(range(N), key=lambda z: float(phi[z].mid()))
    pm = phi[imax]
    relrad = max(float(p.rad()) / max(float(abs(p).mid()), 1e-300) for p in phi)
    rmin = min(float((ds[k] / ds[k - 1]).mid()) for k in range(1, L + 1))
    Dbm1 = (D ** (beta - 1))
    print(f"s={s_str} rho={rho_str} D={D_str} L={L}: h=1e{log10h:.1f}, {N} zeros, min ratio {rmin:.3g}, prec {ctx.prec} bits; "
          f"max Phi = {pm.str(8)} (zero #{imax}, level {'triple' if imax < 3 else (imax - 3) // 6 + 1}); "
          f"max Phi*D^(beta-1) = {(pm * Dbm1).str(6)}; max rel. radius of all Phi balls {relrad:.1e}", flush=True)
    print("    per level max Phi (triple .. top): " + " ".join(f"{v:.3g}" for v in lev)
          + f"   [kernels {t1 - t0:.0f}s, inverse {t2 - t1:.0f}s, rest {t3 - t2:.0f}s]", flush=True)
