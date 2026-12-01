import numpy as np, time, sys
sys.path.insert(0, '.')
from r10_pot import *
rng = np.random.default_rng(0)
L = 80.; n = L/(2*np.pi); P = 4.0
k = int(round(n*P/2))           # pairs per period (2 zeros each)
g = np.sort(rng.uniform(0, P, k)); w = rng.uniform(0, 0.5, k)
gam = np.concatenate([g, g]); vz = np.concatenate([w, -w])
t0 = time.time()
r = analyse_periodic(gam, vz, P, nx=1200, nv=100)
print({k_: round(float(v_), 4) for k_, v_ in r.items()}, f"{time.time()-t0:.1f}s")
