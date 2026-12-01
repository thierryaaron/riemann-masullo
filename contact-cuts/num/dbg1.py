import numpy as np, time
from kl import Pot, Lam
alpha=1.0; cpar=0.6; L=40; k=4; d=3.0
h = 2*np.pi/L; H = 0.64*L + 10 + d/2; N = int(H/h); n = np.arange(-N, N+1)
c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
g = np.array([i for i in n if i not in rm])*h
P = Pot(g, alpha); lo, hi = g[0]+2, g[-1]-2; grid = P.phi_real_fine(lo, hi)
gl = (c1-(k-1)//2-1 + c1-(k-1)//2+k-1)/2*h; gr = (c2-(k-1)//2-1 + c2-(k-1)//2+k-1)/2*h
tl = P.contact(gl, cpar, lo, hi, grid); tr = P.contact(gr, cpar, lo, hi, grid)
print("gap centres", gl, gr, "contacts", tl, tr, "Phi", P.phi([tl, tr, 0.0, h/2]))
K = np.where((g > tl) & (g < tr))[0]; print("K size", len(K))
for prec in [200, 300, 450]:
    t=time.time()
    J = np.where((g > tl - 1.5) & (g < tr + 1.5))[0]
    m = Lam(alpha, g, weight='max', prec=prec).prepare(J)
    print(prec, m.lamK(K), m.lamK(K,'pi'), f"{time.time()-t:.0f}s")
