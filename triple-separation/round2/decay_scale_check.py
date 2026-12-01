"""Round 2, assembly inputs (round2.md section 2):
 (a) decay lemma: for a finite configuration Z0 with hull H, |l_z(t)| <= ||l_z||_{s/2-1} ||f_t||_{s/2+1}
     <= C Phi_z e^{-dist(t,H)}; here |l_z(t)| for the hidden triple (h = 1e-64, s = 2.5, rho = 0.75,
     60-digit screens), t from 0.1 to 16, with Phi_z and the ratio |l_z(t)| e^{dist} / Phi_z;
 (b) scaling: max Phi of the same hidden triple with the top scale 0.05, 0.005, 5e-4
     (the cluster must sit below the mean spacing 2 pi/log T of real zeros);
 (c) the cluster alone at top 0.02 (compare background_check.out: 0.2156 with the background)."""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse, K as Kc
s = 2.5; sig = mp.mpf(s) / 2; beta = s - 1
hp = {float(l.split()[0]): (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
mu, nu = hp[s]

def cluster(hstr, top, rho='0.75'):
    H = mp.mpf(hstr); t = [-H / 2, -H / 5, H / 2]; d = H
    while True:
        d = d ** mp.mpf(rho)
        if mp.mpf(nu) * d > top: break
        for f in (1, mu, nu):
            t += [mp.mpf(f) * d, -mp.mpf(f) * d]
    return t

h = 1e-64
mp.mp.dps = int((3 * beta + 0.6) * 64 + 40)
for top in ('0.05', '0.005', '0.0005'):
    t = cluster('1e-64', mp.mpf(top))
    a = analyse(t, s); ph = [float(x) for x in a["Phi"]]
    print(f"(b) top={top}: {len(t)} zeros, max Phi = {max(ph):.4g}, Phi(triple) = {ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}", flush=True)
t = cluster('1e-64', mp.mpf('0.02'))
a = analyse(t, s); ph = [float(x) for x in a["Phi"]]
print(f"(c) top=0.02 cluster alone: {len(t)} zeros, max Phi = {max(ph):.4g}  (with background: 0.2156, background_check.out)", flush=True)
# (a) decay outside the hull, top = 0.05
t = cluster('1e-64', mp.mpf('0.05')); n = len(t)
G = mp.matrix(n, n)
for i in range(n):
    for j in range(i, n):
        G[i, j] = G[j, i] = Kc(t[i] - t[j], sig)
hull = max(abs(x) for x in t)
a = analyse(t, s)
for z, name in ((0, "triple end -h/2"), (3, "level-1 zero"), (n - 1, "outermost zero")):
    e = mp.matrix(n, 1); e[z] = 1
    c = mp.lu_solve(G, e)
    Phi = float(a["Phi"][z])
    row = []
    for tt in ('0.1', '0.25', '0.5', '1', '2', '4', '8', '16'):
        x = mp.mpf(tt)
        val = abs(mp.fsum(c[l] * Kc(x - t[l], sig) for l in range(n)))
        dist = float(x - hull)
        row.append(f"t={tt}: |l|={mp.nstr(val, 3)} (x e^dist/Phi = {float(val) * np.exp(dist) / Phi:.2g})")
    print(f"(a) {name}, Phi = {Phi:.3g}, hull = {float(hull):.3f}:\n    " + "; ".join(row), flush=True)
