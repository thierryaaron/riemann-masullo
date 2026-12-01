# Why Theorem B3 escapes Prop B1: the residue term of a zero zeta_p at depth delta below dS, built with
#  (i)  the Szego kernel of S   (alpha):         K(z, w)/|b_w'(w)|,    |b_w'(w)| = sigma / cos(2 sigma Im w)    [Prop B1's term]
#  (ii) the Szego kernel of S'' (alpha + eta0):  K''(z, w)/|b''_w'(w)|                                        [the residue form of Xi_K]
# H_2 norm on dS = {Im = +-alpha}: (1/2pi) sum_pm (||f||^2 + ||f'||^2).  K_a(z, w) = sigma_a sech(sigma_a (z - conj w)), sigma_a = pi/(4a).
import numpy as np
from scipy.integrate import quad
alpha = 1.0
def h2norm(a, w):
    s = np.pi/(4*a)
    coef = np.cos(2*s*w.imag)/s                      # 1/|b_w'(w)| for the strip of half-width a (Im w = -(alpha - delta))
    tot = 0.0
    for v in (alpha, -alpha):
        f = lambda y: abs(s/np.cosh(s*(y + 1j*v - np.conj(w))))**2
        fp = lambda y: abs(s*s*np.tanh(s*(y + 1j*v - np.conj(w)))/np.cosh(s*(y + 1j*v - np.conj(w))))**2
        dl = max(alpha - abs(w.imag), 1e-12)
        brk = sorted(set([0.0] + [sg*dl*10.0**j for j in range(0, 14) if dl*10.0**j < 60 for sg in (-1, 1)]))
        for g in (f, fp):
            tot += quad(g, -60, 60, points=brk, limit=1000, epsabs=0, epsrel=1e-11)[0]
    return abs(coef)*np.sqrt(tot/(2*np.pi))
print(" delta    | S-kernel term (B1)  x delta^(1/2) | S''-kernel term, eta0 = 0.3 | eta0 = 0.1")
for d in (0.3, 0.1, 0.03, 0.01, 1e-3, 1e-4, 1e-6, 0.0):
    w = 0.0 - 1j*(alpha - d)
    b1 = h2norm(alpha, w) if d > 0 else np.inf
    print(f" {d:8.1e} | {b1:12.4e} {b1*np.sqrt(d) if d>0 else np.nan:10.4f}       | {h2norm(alpha+0.3, w):10.4f}          | {h2norm(alpha+0.1, w):10.4f}")
