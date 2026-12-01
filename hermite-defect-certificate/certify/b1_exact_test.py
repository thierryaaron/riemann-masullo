"""Tests of b1_exact.py (see also b1_exact_test2.py): (1) |1_[0,1]|^2 in Hdot^s vs closed form; (2) s = 0 vs exact L2;
(3) negative s vs direct Fourier quadrature; (4) Dr, Nw of b1_opt.py (Legendre K <= 9, delta = 0.25)."""
from fractions import Fraction as Fr
import numpy as np, mpmath as mp
from scipy.integrate import quad
from flint import arb
import b1_exact as E

# (1) indicator of [0,1] = piece 1 only
ind = {1: [Fr(1)]}
for s in [Fr(1, 4), Fr(-1, 3), Fr(2, 5)]:
    v = E.bilinear(ind, ind, s, 0)
    sf = float(s)
    exact = 1 / (mp.gamma(2 - 2 * sf) * mp.cos(mp.pi * sf))
    print("indicator s=", s, v.mid(), float(exact))
# (2) s = 0, random piecewise polynomial vs exact L2
f = E.fcomb([(Fr(3, 7), E.leg_half(4, 'L')), (Fr(-2, 5), E.leg_half(5, 'R')), (1, E.PSI), (Fr(1, 3), E.F0)])
print("L2 exact", float(E.l2(f, f)), "kernel s=0 K=5:", E.bilinear(f, f, Fr(0), 5).mid(), " K=9:", E.bilinear(f, f, Fr(0), 9).mid())
# (3) psi in Hdot^{-1/4} and Hdot^{1/4} vs quadrature of |psihat|^2 |tau|^{2s}
def psihat2(t):
    return (2 * (np.sin(t) / (2 * t) + (np.cos(t) - 1) / t ** 2)) ** 2
for s in [-0.25, 0.25]:
    I = 0.0
    edges = np.concatenate([[1e-9], np.arange(1, 20001, 1.0) * np.pi])
    for a, b in zip(edges[:-1], edges[1:]):
        I += quad(lambda t: psihat2(t) * t ** (2 * s), a, b)[0]
    I += 0.5 * (edges[-1] ** (2 * s - 1)) / (1 - 2 * s)  # tail: average 1/(2 t^2) * 2 ... jumps +-1/2
    print("psi s=%+.2f: kernel %.8f  quadrature %.8f" % (s, float(E.bilinear(E.PSI, E.PSI, Fr(s), 1).mid()), I / np.pi))

