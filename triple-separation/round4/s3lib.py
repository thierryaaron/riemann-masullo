"""Round 4 library (s = 3, sigma = 3/2), python-flint arb.  Independent of mpconf/lib (own kernel, own Phi).
Kernel normalisation (round 2 Sec. 0, Lean `besselKernel`): k_mu(x) = int (1+tau^2)^{-mu} cos(x tau) dtau
   = 2 sqrt(pi)/Gamma(mu) (|x|/2)^{mu-1/2} K_{mu-1/2}(|x|).
 s = 3:  k(x)   = k_{3/2}(x) = 2|x| K_1(|x|),          k(0) = 2
         k_{5/2}(x) = (2/3) x^2 K_2(|x|),               k_{5/2}(0) = 4/3
         k_{7/2}(x) = (2/15)|x|^3 K_3(|x|),             k_{7/2}(0) = 16/15
Phi_z^2 = 4 sigma^2 c^T (K_{5/2} - K_{7/2}) c - u^T G u,  c = G^{-1} e_z, u_i = (t_i - t_z) c_i
(round 2 / mpconf formula, re-derived by the round-3 referee from (xk)~ = i d_tau k~).
Configuration (round 2 Sec. 2.4, s3_screens3.py):  triple {-h/2, 0, h/2}; level k = 1..L:
   +-d_k {1, mu_k, nu}, nu = 4, d_k = R0^k h.  Ordering: triple (3), then per level (+d, -d, +mu d, -mu d, +nu d, -nu d)."""
from flint import arb, arb_mat, ctx
import kser

def kern(x, which=0):
    x = abs(x)
    if x == 0:
        return [arb(2), arb(4) / 3, arb(16) / 15][which]
    if which == 0:
        return 2 * x * x.bessel_k(1)
    if which == 1:
        return 2 * x * x * x.bessel_k(2) / 3
    return 2 * x * x * x * x.bessel_k(3) / 15

def config(h, R0, mus, nu=4):
    h = arb(h); R0 = arb(R0)
    t = [-h / 2, arb(0), h / 2]; lev = [0, 0, 0]
    d = R0 * h
    for k, mu in enumerate(mus):
        for f in (arb(1), arb(mu), arb(nu)):
            t += [f * d, -f * d]; lev += [k + 1, k + 1]
        d = d * R0
    return t, lev

def gram(t, which=0):
    n = len(t)
    G = arb_mat(n, n)
    cache = {}
    for i in range(n):
        for j in range(i, n):
            v = kser.kern(0, which) if i == j else kser.kern(t[i] - t[j], which)
            G[i, j] = v; G[j, i] = v
    return G

def lifts(G):
    """all cardinal coefficient vectors: columns of G^{-1}"""
    n = G.nrows()
    return G.solve(arb_mat.convert([[1 if i == j else 0 for j in range(n)] for i in range(n)]) if False else _eye(n))

def _eye(n):
    E = arb_mat(n, n)
    for i in range(n):
        E[i, i] = 1
    return E

def phi_all(t, G=None, Ginv=None):
    n = len(t)
    if G is None:
        G = gram(t, 0)
    if Ginv is None:
        Ginv = G.solve(_eye(n))
    K2 = gram(t, 1) - gram(t, 2)
    sig = arb(3) / 2
    out = []
    for z in range(n):
        c = arb_mat([[Ginv[i, z]] for i in range(n)])
        u = arb_mat([[(t[i] - t[z]) * Ginv[i, z]] for i in range(n)])
        val = 4 * sig * sig * (c.transpose() * K2 * c)[0, 0] - (u.transpose() * G * u)[0, 0]
        out.append(val.sqrt() if val > 0 else val)
    return out, Ginv

def round2_equations(h, R0, mus, nu=4, G=None):
    """F_k of s3_screens3.py (semantics re-implemented): for k = 0..L-1, source = odd pair of
    the triple ends (k=0) or of the +-d_k anchors of level k (k>=1); c = G^{-1} e (full configuration);
    F_k = (first moment of c over levels <= k+1) / (first moment of c over the source level)."""
    t, lev = config(h, R0, mus, nu)
    n = len(t)
    if G is None:
        G = gram(t)
    L = len(mus)
    E = arb_mat(n, L)
    for k in range(L):
        if k == 0:
            E[2, k] = 1; E[0, k] = -1
        else:
            a = 3 + 6 * (k - 1)
            E[a, k] = 1; E[a + 1, k] = -1
    C = G.solve(E)
    F = []
    for k in range(L):
        own = sum((C[i, k] * t[i] for i in range(n) if lev[i] == k), arb(0))
        tot = sum((C[i, k] * t[i] for i in range(n) if lev[i] <= k + 1), arb(0))
        F.append(tot / own)
    return F
