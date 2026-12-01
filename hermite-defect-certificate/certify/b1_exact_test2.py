"""Validation of b1_exact.py outside -1/2 < s < 1/2: functions with vanishing moments (P2 on [0,2],
the m = 2 walls competitor f0'' , the m = 3 walls competitor g''') at s < -1/2, and a jump-free
function at s > 1/2, against vectorised quadrature of (1/pi) int_0^T |uhat|^2 tau^{2s}."""
import numpy as np
from fractions import Fraction as Fr
import b1_exact as E
import b1_cert_m as M
import b1_cert as C


def uhat_abs2(f, t):
    tot = np.zeros_like(t, dtype=complex)
    xs, ws = np.polynomial.legendre.leggauss(400)
    for i, (a, b) in enumerate(E.PIECES):
        if i not in f:
            continue
        p = [float(c) for c in f[i]]
        x = (float(b) - float(a)) / 2 * xs + (float(a) + float(b)) / 2
        vals = sum(c * x ** k for k, c in enumerate(p))
        for j0 in range(0, len(t), 20000):
            tt = t[j0:j0 + 20000]
            tot[j0:j0 + 20000] += (float(b) - float(a)) / 2 * (np.exp(-1j * np.outer(tt, x)) @ (ws * vals))
    return np.abs(tot) ** 2


tt = np.concatenate([np.geomspace(1e-8, 1, 4000), np.linspace(1, 300, 300000)[1:]])
cases = [("P2 on [0,2]", E.leg_half(2, 'R'), 2, [-0.52, -1.2, -1.52]),
         ("f0'' walls (m=2)", E.F0, 1, [-0.52, -1.2, -1.52]),
         ("g''' walls (m=3)", M.Cap(3).F0, 2, [-0.52, -1.52, -2.4]),
         ("F0C (jump-free)", C.F0C, 12, [0.52, 0.8])]
for name, f, K, ss in cases:
    A = uhat_abs2(f, tt)
    for s in ss:
        kern = float(E.bilinear(f, f, Fr(s).limit_denominator(1000), K).mid())
        I = np.trapezoid(A * tt ** (2 * s), tt) / np.pi
        print(f"{name:18s} s={s:+.2f}: kernel {kern:.8f}   quadrature on [0,300] {I:.8f}", flush=True)
