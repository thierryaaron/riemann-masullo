import numpy as np, time
from scipy.integrate import quad
from kl import Pot, Lam
from flint import arb_mat
alpha=1.0; cpar=0.6; L=40; k=4; d=3.0
h = 2*np.pi/L; H = 0.64*L + 10 + d/2; N = int(H/h); n = np.arange(-N, N+1)
c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
g = np.array([i for i in n if i not in rm])*h
P = Pot(g, alpha)
tl, tr = -np.pi/2, np.pi/2
K = np.where((g > tl) & (g < tr))[0]
m = Lam(alpha, g, weight='cosh', prec=260)
J = list(range(len(g)))
# diag of G^{-1} for a few j in K
from flint import arb
E = arb_mat(len(g), len(K))
for c_, i in enumerate(K): E[i, c_] = 1
Bm = m.G.solve(E, algorithm='approx')
def logBj(j):   # log |B_j(gamma_j)|
    X = np.pi*(g[j]-np.delete(g, j))/(4*alpha)
    return np.sum(np.log(np.abs(np.tanh(X))))
I0 = quad(lambda a: 1/(np.sinh(a)**2+0.5), -40, 40, limit=200)[0]
for c_, j in enumerate(K[:4]):
    ginv = float(Bm[j, c_].mid())
    expl = (1/np.pi)*(4*alpha/np.pi)*I0*np.exp(-2*logBj(j))
    print(j, g[j], ginv, expl, ginv/expl)
