"""alpha* for Prop O10 at a = 1/2 with the halved Trudgian coefficients, two ways:
(1) the referee script's beta() and thresh() (imported), (2) an independent scipy/brentq version with
a closed-form antiderivative-free quadrature.  beta(alpha, C, d) = d/4 + (d/pi) int_0^{2 pi C/d} g0(x, alpha) dx."""
import sys, math
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'review_r6', 'mine'))
import importlib.util
spec = importlib.util.spec_from_file_location("r7t", os.path.join(HERE, "..", "review_r6", "mine", "r7_threshold.py"))
# import only the functions (the module prints when executed): exec the definitions part
src = open(spec.origin).read().split('print("check vs author')[0]
ns = {}; exec(src, ns)
from scipy.integrate import quad
from scipy.optimize import brentq
def g0(x, a):
    S = math.sinh(math.pi * x / (4 * a)) ** 2
    return -0.5 * math.log((S + math.sin(math.pi / (8 * a)) ** 2) / (S + math.cos(math.pi / (8 * a)) ** 2))
def beta(a, C, d):
    return d / 4 + (d / math.pi) * quad(lambda x: g0(x, a), 0, 2 * math.pi * C / d, limit=200)[0]
for name, C, d in (("zeta (Trudgian 1208.5846)", 0.111, 1), ("real Dirichlet, halved", 0.1585, 1),
                   ("Dedekind d=2, halved", 0.317, 2), ("Dedekind d=3, halved", 0.4755, 3),
                   ("real Dirichlet, NOT halved", 0.317, 1), ("Dedekind d=2, NOT halved", 0.634, 2),
                   ("Dedekind d=3, NOT halved", 0.951, 3)):
    a1 = ns['thresh'](C, d)
    a2 = brentq(lambda a: beta(a, C, d) - 1, 0.5, 1e4) if beta(0.5, C, d) < 1 else None
    closed = math.pi / 8 / math.atan(math.exp(-(1 - d / 4) / (2 * C)))   # 1/4-type closed form: d/4 + 2C log cot(pi/8a) = 1
    print(f"{name:28s} C_S={C:<7} d={d}: alpha* = {a1:.4f} (referee script)  {a2:.4f} (independent)   closed-form bound gives {closed:.4f}")
