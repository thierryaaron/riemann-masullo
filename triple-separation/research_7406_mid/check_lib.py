"""Checks of lib.py: kernel vs quadrature, the Phi identity vs a tau-side brute force,
the full row vs sqrt(k0)|M'(gamma)| Phi, double vs mpmath."""
import numpy as np
from scipy.integrate import quad
from lib import *

print("# kernel vs quadrature")
for s in (2.0, 2.5, 3.0):
    sig = s / 2
    for t in (0.0, 0.1, 0.7, 2.3):
        q = 2 * quad(lambda x: (1 + x * x) ** (-sig), 0, np.inf, weight="cos", wvar=t)[0] if t > 0 else \
            2 * quad(lambda x: (1 + x * x) ** (-sig), 0, np.inf)[0]
        print(f"  s={s} t={t}: formula {kern(np.array([t]), sig)[0]:.12f} quad {q:.12f}")

print("# Phi identity vs tau-side brute force (b(tau) = (1+tau^2)^-sig [sum c(t-g)e - 2i sig tau/(1+tau^2) sum c e])")
rng = np.random.default_rng(1)
for s in (2.5, 3.0):
    sig = s / 2
    t = np.sort(rng.uniform(-4, 4, 9)); t[4] = t[3] + 0.05
    cf = Conf(t, s)
    tau = np.linspace(-3000, 3000, 2_400_001); dt = tau[1] - tau[0]
    for z in (3, 4, 6):
        c = cf.C[:, z]; g = t[z]
        E = np.exp(-1j * np.outer(tau, t))
        S0 = E @ c; S1 = E @ (c * (t - g))
        b = (1 + tau ** 2) ** (-sig) * (S1 - 2j * sig * tau / (1 + tau ** 2) * S0)
        brute = np.sum((1 + tau ** 2) ** sig * np.abs(b) ** 2) * dt
        print(f"  s={s} z={z}: Phi^2 identity {cf.phi(z)[1]:.8e}  brute {brute:.8e}  (tail ~ {np.sum((c*(t-g))**2)*2*3000**(1-s)/(s-1):.1e})")
    # interpolation check
    tt = t.copy()
    print("  max |xh_z(t_l) - delta| =", np.max(np.abs(np.array([cf.xhat(z, tt) for z in range(len(t))]) - np.eye(len(t)))))

print("# full row (Gaussian test) vs sqrt(k0)|M'| Phi")
for s in (2.5, 3.0):
    t = np.concatenate([np.arange(-12, 13) * 1.0, [0.02]])
    t = np.sort(t)
    zs = [int(np.argmin(np.abs(t - 0))), int(np.argmin(np.abs(t - 0.02))), int(np.argmin(np.abs(t - 3)))]
    cf = Conf(t, s)
    for sg in (0.1, 0.05):
        b, tl = rows_gaussian_test(t, s, zs, y0=1.0, sg=sg)
        for z, bb, tt_ in zip(zs, b, tl):
            lin = np.sqrt(k0(s / 2)) * abs(dMgauss(t[z], 1.0, sg)) * cf.phi(z)[0]
            print(f"  s={s} sg={sg} gamma={t[z]:+.3f}: row {bb:.5f}  lin {lin:.5f}  ratio {bb/lin:.4f}  tail/total {tt_:.1e}")

print("# double vs mpmath, isolated pair in a unit lattice")
for s in (2.5, 3.0):
    for h in (1e-2, 1e-3, 1e-4):
        t = np.sort(np.concatenate([np.arange(-6, 7) * 1.0, [h]]))
        z = int(np.argmin(np.abs(t)))
        d = Conf(t, s).phi(z)[0]
        m = ConfMP(t, s, dps=40).phi(z)[0]
        print(f"  s={s} h={h:.0e}: double {d:.10e}  mp {mp.nstr(m, 12)}")
