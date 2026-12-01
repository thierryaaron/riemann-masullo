"""Library for round5 (s = 3, sigma = 3/2).  python-flint arb.
Kernel (Lean besselKernel normalisation): k(x) = 2|x|K_1(|x|), k(0) = 2;  k_{5/2}(x) = (2/3)x^2 K_2(|x|);
k_{7/2}(x) = (2/15)|x|^3 K_3(|x|).
Family Z(R0, L, top): triple h{-1/2, 0, 1/2}; levels j = 1..L: +-d_j{1, mu, nu}, d_j = R0^j h,
h = top/(nu R0^L) (top-down, outer edge at `top`), exactly as round 4 (fix_family.py) and the referee
(indep_phi.py).  Ordering: triple (3 points), then per level (+d, -d, +mu d, -mu d, +nu d, -nu d)."""
import math
from flint import arb, arb_mat, ctx

STAR_MU = '1.44777129516704947243179155886993675485252819730340427817577'
STAR_NU = '6.71109741781024871623979042860451191975405474907874992789716'
NU4_MU = '2.98935876073925765298593490351269164403219383778511494385084'
NU4_NU = '4'
SCREENS = {'star': (STAR_MU, STAR_NU), 'nu4': (NU4_MU, NU4_NU)}
# 150-digit screens (hp_screens.py), used under the names 'star_hp' and 'nu4_hp'
import os as _os
_hp = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'centres_hp.txt')
if _os.path.exists(_hp):
    _l = [x.split() for x in open(_hp).read().strip().split('\n')]
    SCREENS['nu4_hp'] = (_l[0][0], _l[0][1]); SCREENS['star_hp'] = (_l[1][0], _l[1][1])


def kern(x, which=0):
    """k_{3/2}, k_{5/2}, k_{7/2} at x (arb)."""
    x = abs(x)
    if x == 0:
        return [arb(2), arb(4) / 3, arb(16) / 15][which]
    n = which + 1
    v = x ** n * x.bessel_k(n)
    return [2 * v, 2 * v / 3, 2 * v / 15][which]


def set_prec(R0, L, top='0.05', nu=7.0, pf=1.0, extra=0):
    hf = float(top) / (nu * float(R0) ** L)
    ctx.prec = int(pf * 3.33 * (6.6 * (-math.log10(hf)) + 80)) + extra


def config(screen, R0, L, top='0.05'):
    mu_s, nu_s = SCREENS[screen] if isinstance(screen, str) else screen
    mu = arb(mu_s); nu = arb(nu_s); R0 = arb(R0); top = arb(top)
    h = top / (nu * R0 ** L)
    t = [-h / 2, arb(0), h / 2]; lev = [0, 0, 0]
    d = h; ds = [h]
    for j in range(1, L + 1):
        d = d * R0; ds.append(d)
        for f in (arb(1), mu, nu):
            t += [f * d, -f * d]; lev += [j, j]
    return t, lev, ds, mu, nu


def gram(t, which=0):
    n = len(t)
    G = arb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            v = kern(t[i] - t[j], which) if i != j else kern(arb(0), which)
            G[i, j] = v; G[j, i] = v
    return G


def eye(n):
    E = arb_mat(n, n)
    for i in range(n):
        E[i, i] = 1
    return E


def phi2_from_c(c, K5, K7):
    """Phi^2 = sigma c^T[(2sigma-1)K_{5/2} - 2(sigma-1)K_{7/2}]c at sigma = 3/2 (referee's positive form)."""
    n = len(c)
    cm = arb_mat([[ci] for ci in c])
    M = 2 * K5 - K7
    return (arb(3) / 2) * (cm.transpose() * M * cm)[0, 0]


def n_from_c(c, K5):
    """N^2 = ||l||_{sigma-1}^2 = c^T K_{5/2} c."""
    cm = arb_mat([[ci] for ci in c])
    return (cm.transpose() * K5 * cm)[0, 0]
