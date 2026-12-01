"""Hidden triple inside a dense background, as for real zeros at height T (mean spacing 2 pi/log T):
triple {-h/2, -h/5, h/2} + nested perfect screens (60 digits, rho = 0.75, top) + a lattice of spacing
'sp' on 2*top <= |t| <= W.  Reports max Phi over the cluster zeros and over the background,
against the same background without the cluster's hidden structure (one zero at 0)."""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse
s = 2.5; rho = mp.mpf('0.75'); top = mp.mpf(sys.argv[1]); sp = mp.mpf(sys.argv[2]); W = mp.mpf(sys.argv[3])
hp = {float(l.split()[0]): (l.split()[1], l.split()[2]) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "screens_hp.txt"))}
mu, nu = hp[s]
for hstr in sys.argv[4].split(","):
    h = float(hstr); mp.mp.dps = int((3 * (s - 1) + 0.6) * abs(np.log10(h)) + 40)
    H = mp.mpf(hstr); t = [-H / 2, -H / 5, H / 2]; d = H
    while True:
        d = d ** rho
        if mp.mpf(nu) * d > top: break
        for f in (1, mu, nu):
            t += [mp.mpf(f) * d, -mp.mpf(f) * d]
    ncl = len(t)
    bg = []; x = 2 * top
    while x <= W:
        bg += [x, -x]; x += sp
    t0 = time.time()
    a = analyse(t + bg, s); ph = [float(v) for v in a["Phi"]]
    b = analyse([mp.mpf(0)] + bg, s); phb = [float(v) for v in b["Phi"]]
    print(f"h={h:.0e} top={float(top)} spacing={float(sp)} W={float(W)}: {ncl} cluster zeros + {len(bg)} background; "
          f"max Phi cluster = {max(ph[:ncl]):.4g}, Phi(triple) = {ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}; max Phi background = {max(ph[ncl:]):.4g} "
          f"| background with a single zero at 0: max Phi = {max(phb):.4g}  [{time.time()-t0:.0f}s]", flush=True)
