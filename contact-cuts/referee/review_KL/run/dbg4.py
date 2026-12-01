import numpy as np, time
from kl import Pot, Lam
from flint import arb_mat, ctx
alpha=1.0; L=40; k=4; d=3.0
h = 2*np.pi/L; H = 0.64*L + 10 + d/2; N = int(H/h); n = np.arange(-N, N+1)
c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
g = np.array([i for i in n if i not in rm])*h
K = np.where((g > -np.pi/2) & (g < np.pi/2))[0]
for weight in ['cosh','max']:
    for prec in [260, 500]:
        t=time.time()
        m = Lam(alpha, g, weight=weight, prec=prec).prepare(K)
        print(weight, prec, "C_jj:", [f"{m.CJ[i,i]:.4g}" for i in range(0,17,4)], "lam", m.lamK(K), "pi", m.lamK(K,'pi'), f"{time.time()-t:.0f}s")
