"""Hierarchy of perfect symmetric screens around a pair {-h/2, h/2}:
level k: zeros at +-d_k * {1, mu, nu} (mu, nu from run_kappa2.py), d_k = h^(beta^k), while nu*d_k <= top.
Control: the same zeros with an untuned shape {1, 2, 3}.  Reports max_z Phi_z over all zeros (true Bessel kernel),
the pair's Phi, the number of zeros, and the isolated pair's Phi for comparison."""
import sys, numpy as np, mpmath as mp
from mpconf import analyse

s = float(sys.argv[1]); beta = float(sys.argv[2]); top = float(sys.argv[3]); shape = sys.argv[4]
hs = [float(x) for x in sys.argv[5].split(",")]
screens = {2.25: (2.578148, 26.294110), 2.5: (1.912836, 12.637818), 2.75: (1.625459, 8.644514)}
mu, nu = screens[s] if shape == "perfect" else (2.0, 3.0)
for h in hs:
    mp.mp.dps = int(max(40, (3 * (s - 1) + 0.6) * abs(np.log10(h)) + 40))
    t = [-mp.mpf(h) / 2, mp.mpf(h) / 2]
    d = mp.mpf(h); K = 0
    while True:
        d = d ** mp.mpf(beta)
        if nu * d > top: break
        for f in (1, mu, nu):
            t += [mp.mpf(f) * d, -mp.mpf(f) * d]
        K += 1
    a = analyse(t, s)
    ph = [float(x) for x in a["Phi"]]
    zmax = int(np.argmax(ph))
    iso = (0.124 if s == 2.5 else float('nan')) * h ** (2 - s)
    print(f"s={s} {shape:7s} beta={beta} h={h:.0e}: {len(t):3d} zeros ({K} levels), max Phi = {max(ph):10.4g} at |t|={abs(float(t[zmax])):.1e}; "
          f"Phi(pair) = {ph[0]:.3g}; isolated pair ~ {iso:.2g}", flush=True)
