# Referee checks for attack_triple/report.md:
# (1) Bessel kernel kern_mp against direct quadrature;
# (2) precision: Phi of a hidden-triple configuration at the script's dps and at 1.5x dps;
# (3) tuning accuracy: perturb the 60-digit screen (mu, nu) by relative eps and watch max Phi (report: the
#     innermost screen must be accurate to ~ h^{(beta-1) - rho^2 beta/2} = h^0.078 at s = 2.5, rho = 0.75).
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from lib import kern_mp
import mpconf
from mpconf import analyse
which = sys.argv[1]
if which == "kernel":
    mp.mp.dps = 30
    for sig in (1.125, 1.25, 1.375):
        for d in (mp.mpf('0.3'), mp.mpf('1e-3'), mp.mpf(2)):
            q = mp.quadosc(lambda x: (1 + x**2) ** (-sig) * mp.cos(d * x), [0, mp.inf], omega=d) * 2
            print(f"sigma={sig} d={mp.nstr(d,3)}: kern_mp={mp.nstr(kern_mp(d, sig),15)} quad={mp.nstr(q,15)} rel.diff={mp.nstr(abs(kern_mp(d,sig)-q)/q,3)}", flush=True)
    sys.exit()
s = 2.5; rho = mp.mpf('0.75'); top = 0.05; beta = s - 1
hp = {float(l.split()[0]): (l.split()[1], l.split()[2]) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
def config(H, mu, nu):
    t = [-H / 2, -H / 5, H / 2]; d = H
    while True:
        d = d ** rho
        if nu * d > top: break
        for f in (1, mu, nu):
            t += [f * d, -f * d]
    return t
if which == "precision":
    hstr = sys.argv[2]; h = float(hstr)
    base = int(max(40, (3 * beta + 0.6) * abs(np.log10(h)) + 40))
    for dps in (base, int(1.5 * base)):
        mp.mp.dps = dps; mpconf._cache.clear()
        mu, nu = mp.mpf(hp[s][0]), mp.mpf(hp[s][1]); H = mp.mpf(hstr)
        t = config(H, mu, nu); t0 = time.time()
        ph = [v for v in analyse(t, s)["Phi"]]
        print(f"h={hstr} dps={dps}: n={len(t)} max Phi={mp.nstr(max(ph),12)} Phi(triple)={mp.nstr(ph[0],10)},{mp.nstr(ph[1],10)},{mp.nstr(ph[2],10)}  [{time.time()-t0:.0f}s]", flush=True)
if which == "perturb":
    hstr = sys.argv[2]; h = float(hstr)
    mp.mp.dps = int(max(40, (3 * beta + 0.6) * abs(np.log10(h)) + 40))
    H = mp.mpf(hstr)
    for e in [mp.mpf(x) for x in sys.argv[3].split(",")]:
        mpconf._cache.clear()
        mu, nu = mp.mpf(hp[s][0]) * (1 + e), mp.mpf(hp[s][1])
        t = config(H, mu, nu)
        ph = [float(v) for v in analyse(t, s)["Phi"]]
        print(f"h={hstr} mu relative perturbation {mp.nstr(e,2)}: max Phi={max(ph):.4g}  Phi(triple)={ph[0]:.3g}  (needed accuracy ~ h^0.078 = {h**0.078:.1e})", flush=True)
