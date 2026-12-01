"""Tight triple inside nested symmetric screens (Bessel kernel, true lifts).

Triple of diameter h centred near 0:  sym = {-h/2, 0, h/2},  asym = {-h/2, -h/5, h/2}.
Level k: zeros at +-d_k*{1, mu, nu}, d_1 = h^rho, d_k = d_{k-1}^rho, while nu*d_k <= top
(the layout of research_7406_mid/run_perfect.py, with the pair replaced by a triple).
Screens: 'perfect' = (mu, nu) of run_kappa2.py to 7 digits (homogeneous model, far fields of value and
dipole sources cancelled); 'perfectHP' = the same screens to 60 digits (screen_hp.py); 'untuned' = (2, 3).
Row factor Phi_z = ||(t - gamma_z) l_z||_{H^{s/2}} (research_7406_mid/mpconf.analyse; the row of the
gliding-hump test is sqrt(k(0)) |M'(gamma_z)| Phi_z, checked there to 1%).
Reported: max_z Phi over all zeros, Phi on the triple, Phi of the same triple isolated (3 nodes),
and the 'bump' prediction B = max_k d_k^{beta/2} d_{k-1}^{1-beta} (d_0 = h), beta = s - 1, which is the
scale of the first-moment lower bound of report.md section 2.
usage: python3 triple_screens.py s rho top shape triple h1,h2,..."""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse

s = float(sys.argv[1]); rho = mp.mpf(sys.argv[2]); top = float(sys.argv[3]); shape = sys.argv[4]
tri = sys.argv[5]; hs = sys.argv[6].split(",")
screens = {2.25: (2.578148, 26.294110), 2.5: (1.912836, 12.637818), 2.75: (1.625459, 8.644514)}
hp = {float(l.split()[0]): (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'attack_triple', 'screens_hp.txt'))}   # 60-digit (screen_hp.py)
mu, nu = {"perfect": screens.get(s), "perfectHP": hp.get(s), "untuned": ("2", "3")}[shape]
mu, nu = str(mu), str(nu)
beta = s - 1
for hstr in hs:
    h = float(hstr)
    mp.mp.dps = int(max(40, (3 * (s - 1) + 0.6) * abs(float(mp.log10(mp.mpf(hstr)))) + 40))
    H = mp.mpf(hstr)
    trip = [-H / 2, mp.mpf(0), H / 2] if tri == "sym" else [-H / 2, -H / 5, H / 2]
    t = list(trip); ds = [H]; d = H
    while True:
        d = d ** rho
        if mp.mpf(nu) * d > top: break
        for f in (1, mu, nu):
            t += [mp.mpf(f) * d, -mp.mpf(f) * d]
        ds.append(d)
    t0 = time.time()
    a = analyse(t, s)
    ph = [float(x) for x in a["Phi"]]
    iso = analyse(trip, s)
    phi_iso = max(float(x) for x in iso["Phi"])
    B = max(float(ds[k] ** (beta / 2) * ds[k - 1] ** (1 - beta)) for k in range(1, len(ds))) if len(ds) > 1 else float('nan')
    zmax = int(np.argmax(ph))
    print(f"s={s} rho={float(rho)} {shape:7s} {tri:4s} h={hstr}: {len(t):3d} zeros ({len(ds)-1} levels, d1={float(ds[1]) if len(ds)>1 else 0:.1e}), "
          f"max Phi={max(ph):9.4g} at |t|={abs(float(t[zmax])):.1e}; Phi(triple)={ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}; "
          f"isolated triple max Phi={phi_iso:.3g}; bump B={B:.3g}  [{time.time()-t0:.0f}s, dps {mp.mp.dps}]", flush=True)
