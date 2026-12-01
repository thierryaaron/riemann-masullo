"""Explicit Schur bounds for the commutator kernels in Lemma CT (s = 2), alpha = 1 by scaling.
Strip Szego projection traces (normalisation <f,g> = (1/2pi) sum_+- int f gbar):
 same line:      k1(u) = (1/(8 alpha)) / sinh(b u)   (principal value; the delta/2 part drops out of commutators)
 opposite lines: k2(u) = (1/(8 alpha)) sech(b u),     b = pi/(4 alpha).
Dt_w = e^w P e^-w - e^-w P e^w has kernel k(u) * 2 sinh(w(y) - w(y')).  Weights: |w'| <= mu, |w''| <= mu/alpha.
c1: ||Dt_w|| <= c1 * alpha * mu ;  c2: ||d/dy Dt_w|| <= c2 * mu   (Schur, pointwise majorants)."""
import numpy as np
from scipy.integrate import quad
a = 1.0; b = np.pi/(4*a); k0 = 1/(8*a)
def schur_D(mu):
    f1 = lambda u: k0*2*np.sinh(mu*u)/np.sinh(b*u) if u > 0 else 2*k0*mu/b
    f2 = lambda u: k0*2*np.sinh(mu*u)/np.cosh(b*u)
    return 2*(quad(f1, 0, np.inf, limit=400)[0] + quad(f2, 0, np.inf, limit=400)[0])
def schur_dD(mu):
    # same line: 2|w'||(u k)'| + 2|k'|(|r| + |S3|) + 2|k| C2 |w'|,  r <= (mu/2a)u^2, S3 <= (mu u)^3 cosh(mu u)/6, C2 <= (mu u)^2 cosh(mu u)/2
    def g(u):
        s, c = np.sinh(b*u), np.cosh(b*u)
        uk_p = k0*abs(s - b*u*c)/s**2
        kp = k0*b*c/s**2
        t1 = 2*mu*uk_p
        t2 = 2*kp*((mu/(2*a))*u**2 + (mu*u)**3*np.cosh(mu*u)/6)
        t3 = 2*(k0/s)*((mu*u)**2*np.cosh(mu*u)/2)*mu
        return t1 + t2 + t3
    def h(u):   # opposite line: 2|k2'| sinh(mu u) + 2 k2 cosh(mu u) mu
        return 2*k0*b*np.tanh(b*u)/np.cosh(b*u)*np.sinh(mu*u) + 2*k0/np.cosh(b*u)*np.cosh(mu*u)*mu
    return 2*(quad(g, 1e-9, np.inf, limit=400)[0] + quad(h, 0, np.inf, limit=400)[0])
for mu in [1/64, 1/32, 1/16, 1/8]:
    D = schur_D(mu); dD = schur_dD(mu)
    print(f"alpha*mu={mu:.4f}: ||Dt|| <= {D:.4f}  => c1 = {D/mu:.3f};   ||dDt|| <= {dD:.4f} => c2 = {dD/mu:.3f}")
