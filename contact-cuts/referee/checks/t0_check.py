"""Starting heights: with the lower-order terms of Trudgian's Theorems 1, 2 halved (zeros at gamma = 0 ignored),
the effective one-sided coefficient is C(T) = C_S + c0/log T.  How large must log T be for beta < 1?"""
import math
from scipy.integrate import quad
from scipy.optimize import brentq
def g0(x, a):
    S = math.sinh(math.pi * x / (4 * a)) ** 2
    return -0.5 * math.log((S + math.sin(math.pi / (8 * a)) ** 2) / (S + math.cos(math.pi / (8 * a)) ** 2))
def beta(a, C, d):
    return d / 4 + (d / math.pi) * quad(lambda x: g0(x, a), 0, 2 * math.pi * C / d, limit=200)[0]
cases = [("real Dirichlet, k = 5", 1, 0.1585, (6.401 + 0.317 * math.log(5)) / 2, (2, 4, 5.5)),
         ("Dedekind d=2, d_K = 5", 2, 0.317, (6.333 * 2 + 3.482 + 0.317 * math.log(5)) / 2, (1.05, 1.15)),
         ("Dedekind d=3, d_K = 23", 3, 0.4755, (6.333 * 3 + 3.482 + 0.317 * math.log(23)) / 2, (0.675,))]
for name, d, CS, c0, alphas in cases:
    for a in alphas:
        f = lambda lT: beta(a, CS + c0 / lT, d) - 1
        lT = brentq(f, 5, 1e9) if f(1e9) < 0 and f(5) > 0 else None
        print(f"{name:24s} alpha = {a}: beta < 1 needs log T > {lT:.0f}" if lT else f"{name} alpha={a}: no crossing in range")
