"""E14 (round 5): zeros on a common horizontal line Im zeta = c (the case a != 1/2: on-line zeros have offset b = 1/2 - a,
zeta = gamma - i b, c = a - 1/2).  Lattice (spacing 2pi/L) and jittered lattice.  For the evaluation line Im = c' in
{0, c}: contact cut t of Phi_{c'}(y) = Phi(y + i c') (kappa = 0.6) near 0, and the drop D_{c'}(t) = Phi(t + i c') - inf_v Phi(t + i v).
Prediction (horizontal average of the Green function): D_0 ~ L c (alpha - |c|)/(2 alpha) grows with L;  D_c = O(1)."""
import numpy as np
from kl import Pot
alpha = 1.0
rng = np.random.default_rng(3)
def drop_line(P, t, cp, nv=2001):
    v = np.linspace(-0.999*alpha, 0.999*alpha, nv)
    ph = np.array([P.phi([t], vv)[0] for vv in v])
    return P.phi([t], cp)[0] - ph.min(), v[np.argmin(ph)]
def contact_line(P, cp, kappa=0.6, lo=-8, hi=8):
    y = np.linspace(lo, hi, 16001); ph = P.phi(y, cp)
    k = np.argmax(ph - (kappa/alpha)*np.abs(y)); return y[k]
print(" c    L  jitter |  D_0 at contact(Phi_0)  pred L c(a-c)/2a |  D_c at contact(Phi_c)  argmin v")
for c in [0.3, 0.6, 0.9]:
    for L in [20, 40, 80]:
        for jit in [0.0, 0.3]:
            h = 2*np.pi/L; n = np.arange(-int(60/h), int(60/h)+1)
            g = (n + 0.37 + jit*rng.uniform(-0.5, 0.5, len(n)))*h
            P = Pot(g, alpha, -c*np.ones(len(g)))      # zeta = gamma - i b, b = -c  ->  Im zeta = c
            t0 = contact_line(P, 0.0); d0, _ = drop_line(P, t0, 0.0)
            tc = contact_line(P, c); dc, vm = drop_line(P, tc, c)
            print(f"{c:.1f} {L:4d}  {jit:.1f}   | {d0:10.3f}             {L*c*(alpha-c)/(2*alpha):8.3f}        | {dc:10.4f}           {vm:+.3f}")
