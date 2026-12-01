import sys, numpy as np, time
import kls
from kl import Pot, Lam
alpha=1.0; L=60.0; k=8; d=3.0; cpar=0.6
h = 2*np.pi/L; H = 0.64*L + 10 + d/2; N = int(H/h); n = np.arange(-N, N+1)
c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
keep = np.array([i for i in n if i not in rm]); g = keep*h
gl = (c1-(k-1)//2-1 + c1-(k-1)//2+k-1)/2*h; gr = (c2-(k-1)//2-1 + c2-(k-1)//2+k-1)/2*h
K = np.where((g > gl) & (g < gr))[0]; J = np.where((g > gl-1.5) & (g < gr+1.5))[0]
for w, prec in [(sys.argv[1], int(sys.argv[2]))]:
    t=time.time(); m = Lam(alpha, g, weight=w, idx=keep, h=h, prec=prec).prepare(J)
    print(w, prec, m.lamK(K), f"{time.time()-t:.0f}s", flush=True)
