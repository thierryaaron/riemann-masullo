# Independent recomputation of alpha* (Prop O10, zeta, a = 1/2, d = 1): beta(alpha) = 1/4 + (1/pi) int_0^{2 pi C_S} G(x, i/2) dx,
# G(x, iw) = Green function of {|Im| < alpha} at height 0, pole at i w:  G = -log|b|,
# |b|^2 = (sinh^2 X + sin^2(pi w/4alpha)) / (sinh^2 X + cos^2(pi w/4alpha)), X = pi x/(4 alpha).
# scipy quad + brentq (round 9 used mpmath quad + findroot).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def G(x, a, w=0.5):
    X = np.pi*x/(4*a); s2 = np.sinh(X)**2
    return -0.5*np.log((s2 + np.sin(np.pi*w/(4*a))**2)/(s2 + np.cos(np.pi*w/(4*a))**2))
def beta(a, CS):
    v, e = quad(G, 0, 2*np.pi*CS, args=(a,), epsabs=1e-14, epsrel=1e-13, limit=200)
    return 0.25 + v/np.pi
for CS in (0.111, 0.112):
    r = brentq(lambda a: beta(a, CS) - 1, 5, 40, xtol=1e-12)
    print(f"C_S = {CS}: alpha* = {r:.6f}; beta(14.35) = {beta(14.35, CS):.8f}, beta(14.36) = {beta(14.36, CS):.8f}")
# closed-form upper bound 1/4 + 2 C_S log cot(pi/(8 alpha)) for comparison
for CS in (0.111,):
    r = brentq(lambda a: 0.25 + 2*CS*np.log(1/np.tan(np.pi/(8*a))) - 1, 1, 100)
    print(f"closed-form bound threshold (C_S = {CS}): {r:.4f}")
