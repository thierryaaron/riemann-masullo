"""Referee's independent Phi code for the s = 3 families of round 4 (ball arithmetic, python-flint arb).
Independent of round 4's kser.py and s3lib.py:
  - kernel from arb's bessel_k directly:  k_m(x) = 2 sqrt(pi)/Gamma(m) (|x|/2)^{m-1/2} K_{m-1/2}(|x|)
    (the Lean besselKernel normalisation, k_m(x) = int (1+tau^2)^{-m} cos(x tau) dtau);
  - Phi from the positive form  Phi^2 = sigma c^T [(2 sigma - 1) K_{sigma+1} - 2(sigma - 1) K_{sigma+2}] c,
    which uses <l, (x-z)^2 l> = 0 (round 2 Sec. 1.2 step 6:  Phi^2 = (1/2) int W'' |l~|^2);
    the round-4 formula 4 sigma^2 c^T(K+ - K++)c - u^T G u is also computed, as a cross-check of the identity.
Family: triple h{-1/2, 0, 1/2}; levels j = 1..L: +-d_j{1, mu, nu}, d_j = R0^j h, h = top/(nu R0^L) (top-down).
usage: python3 indep_phi.py nu mu R0 L1 L2 [precfactor=1] [top=0.05]
       nu, mu are decimal strings (used exactly as arb(str))."""
import sys, math, time
from flint import arb, arb_mat, ctx

def kern_m(x, m2):
    """k_{m}(x) with m = m2/2 (m2 odd: 3, 5, 7), x an arb >= 0."""
    m = arb(m2) / 2
    if x == 0:
        return arb.pi().sqrt() * (m - arb(1) / 2).gamma() / m.gamma()
    nu_ = m - arb(1) / 2
    return 2 * arb.pi().sqrt() / m.gamma() * (x / 2) ** nu_ * x.bessel_k(nu_)

def run(nu_s, mu_s, R0_s, L, pf, top_s):
    nu = arb(nu_s); mu = arb(mu_s); R0 = arb(R0_s); top = arb(top_s)
    hf = float(top_s) / (float(nu_s) * float(R0_s) ** L)
    ctx.prec = int(pf * 3.33 * (6.6 * (-math.log10(hf)) + 80))
    nu = arb(nu_s); mu = arb(mu_s); R0 = arb(R0_s); top = arb(top_s)
    h = top / (nu * R0 ** L)
    t = [-h / 2, arb(0), h / 2]; lev = [0, 0, 0]
    d = h
    for j in range(1, L + 1):
        d = d * R0
        for fct in (arb(1), mu, nu):
            t += [fct * d, -fct * d]; lev += [j, j]
    n = len(t)
    K = {3: arb_mat(n, n), 5: arb_mat(n, n), 7: arb_mat(n, n)}
    for i in range(n):
        for j in range(i, n):
            x = abs(t[i] - t[j]) if i != j else arb(0)
            for m2 in (3, 5, 7):
                v = kern_m(x, m2)
                K[m2][i, j] = v; K[m2][j, i] = v
    G = K[3]
    E = arb_mat(n, n)
    for i in range(n):
        E[i, i] = 1
    Gi = G.solve(E)
    sig = arb(3) / 2
    Mpd = (2 * sig - 1) * K[5] - 2 * (sig - 1) * K[7]
    Kd = K[5] - K[7]
    phis = []; diffs = []
    for z in range(n):
        c = arb_mat([[Gi[i, z]] for i in range(n)])
        u = arb_mat([[(t[i] - t[z]) * Gi[i, z]] for i in range(n)])
        p2 = sig * (c.transpose() * Mpd * c)[0, 0]
        r2 = 4 * sig * sig * (c.transpose() * Kd * c)[0, 0] - (u.transpose() * G * u)[0, 0]
        phis.append(p2.sqrt() if p2 > 0 else p2)
        diffs.append(abs(p2 - r2))
    return t, lev, phis, diffs

if __name__ == '__main__':
    nu_s, mu_s, R0_s = sys.argv[1], sys.argv[2], sys.argv[3]
    L1, L2 = int(sys.argv[4]), int(sys.argv[5])
    pf = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    top_s = sys.argv[7] if len(sys.argv) > 7 else '0.05'
    print(f"nu={nu_s[:20]} mu={mu_s[:20]} R0={R0_s} precfactor={pf}")
    for L in range(L1, L2 + 1):
        t0 = time.time()
        t, lev, ph, df = run(nu_s, mu_s, R0_s, L, pf, top_s)
        mx = max(range(len(ph)), key=lambda i: ph[i].mid())
        lm = [max((ph[i] for i in range(len(t)) if lev[i] == a), key=lambda x: x.mid()) for a in range(L + 1)]
        maxdiff = max(df, key=lambda x: x.mid())
        print(f"L={L} prec={ctx.prec}: max Phi={ph[mx].str(10)} (zero {mx}, level {lev[mx]})  Phi(middle)={ph[1].str(9)}  "
              f"per level: " + " ".join(f"{float(v.mid()):.5g}" for v in lm)
              + f"  |PD form - round-4 form| <= {maxdiff.upper().str(2, radius=False)}  [{time.time()-t0:.0f}s]", flush=True)
