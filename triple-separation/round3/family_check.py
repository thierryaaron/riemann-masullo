"""[N] illustration (plain mpmath via research_7406_mid/mpconf.analyse; NOT part of the proof) of the family of
round3.md Theorem A: symmetric triple h*{-1/2,0,1/2}, levels d_k*{+-1,+-mu,+-nu}, top-down scales
d_L = D, d_{k-1} = d_k^(1/rho), h = d_0 = D^(rho^-L); (mu,nu) = 60-digit screens (../attack_triple/screens_hp.txt).
Prints max Phi, max Phi * D^(beta-1) (Theorem A: bounded uniformly in L and D <= D_0), per-level maxima.
usage: python3 family_check.py s rho D L1,L2,..."""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import mpmath as mp
from mpconf import analyse
s = float(sys.argv[1]); rho = mp.mpf(sys.argv[2]); Dstr = sys.argv[3]; Ls = [int(x) for x in sys.argv[4].split(",")]
beta = s - 1
hp = {float(l.split()[0]): (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
for L in Ls:
    mp.mp.dps = 30
    D = mp.mpf(Dstr)
    log10h = float(mp.log10(D)) * float((1 / rho) ** L)
    mp.mp.dps = int((3 * beta + 0.6) * abs(log10h) + 50)
    D = mp.mpf(Dstr); mu, nu = mp.mpf(hp[s][0]), mp.mpf(hp[s][1])
    ds = [D]
    for _ in range(L):
        ds.insert(0, ds[0] ** (1 / rho))
    h = ds[0]
    t = [-h / 2, mp.mpf(0), h / 2]
    for d in ds[1:]:
        t += [d, -d, mu * d, -mu * d, nu * d, -nu * d]
    t0 = time.time()
    ph = [float(x) for x in analyse(t, s)["Phi"]]
    lev = [max(ph[0:3])] + [max(ph[3 + 6 * k: 9 + 6 * k]) for k in range(L)]
    mx = max(ph)
    rmin = min(float(ds[k] / ds[k - 1]) for k in range(1, L + 1))
    print(f"s={s} rho={float(rho)} D={Dstr} L={L}: h=1e{log10h:.1f}, {len(t)} zeros, min ratio {rmin:.3g}; max Phi={mx:.5g}, "
          f"max Phi*D^(beta-1)={mx * float(D) ** beta / float(D):.5g}; per level (triple..top): "
          + " ".join(f"{v:.2g}" for v in lev) + f"  [{time.time()-t0:.0f}s, dps {mp.mp.dps}]", flush=True)
