"""Explicit constants of Theorem 2 (alpha = 1 by scale invariance; c = 0 line):
lambda' <= A0 + A1 (e^{q1} + e^{q2}),
A0 = pi^{-1/2} [ sqrt(2 pi) + (1/2pi) c1 sqrt(2) sqrt(2 pi) ],  c1 = int da / sqrt(sinh^2 a + 1/2),
A1 = pi^{-1/2} (1/2pi) int_{-1}^{1} K(v)^{1/2} J(v) dv,  K(v) = (pi/4) sec(pi v/2),
J(v)^2 = (pi/4) int e^{(8 kappa/pi)|a|} / (sinh^2 a + sin^2(pi v/4)) da."""
import numpy as np
from scipy.integrate import quad
c1 = quad(lambda a: 1/np.sqrt(np.sinh(a)**2 + 0.5), -np.inf, np.inf)[0]
A0 = (np.sqrt(2*np.pi) + c1*np.sqrt(2)*np.sqrt(2*np.pi)/(2*np.pi))/np.sqrt(np.pi)
for kap in [0.3, 0.5, 0.6, 0.7]:
    def J(v):
        s = np.sin(np.pi*v/4)**2
        f = lambda a: np.exp(8*kap/np.pi*abs(a))/(np.sinh(a)**2 + s)
        return np.sqrt(np.pi/4*2*(quad(f, 0, 1, points=[1e-6, 1e-3], limit=200)[0] + quad(f, 1, np.inf, limit=200)[0]))
    I = quad(lambda v: np.sqrt(np.pi/4/np.cos(np.pi*v/2))*J(v), -1, 1, points=[0], limit=200)[0]
    A1 = I/(2*np.pi)/np.sqrt(np.pi)
    print(f"kappa={kap}: c1={c1:.4f} A0={A0:.4f} A1={A1:.4f}  bound at contact cuts A0+2A1={A0+2*A1:.3f}")
