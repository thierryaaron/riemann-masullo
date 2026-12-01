import numpy as np
from kl import Pot, Lam
from flint import acb_mat
alpha=1.0; L=20; h=2*np.pi/L
g = np.arange(-60, 61)*h; rng=np.random.default_rng(3); b = rng.uniform(-0.5,0.5,len(g))
idx = np.arange(-60,61)
m = Lam(alpha, g, b, weight='cosh', idx=idx, h=h)
j = 60
E = acb_mat(len(g),1); E[j,0]=1
Bv = m.G.solve(E, algorithm='approx')
ginv = float(Bv[j,0].real.mid())
P = Pot(g, alpha, b)
# |B_j(zeta_j)|: zeta_j = g_j - i b_j  -> evaluate sum over m != j of log|b_m| at y=g_j, v=-b_j
gm = np.delete(g, j); bm = np.delete(b, j)
from kl import logabs_b
lB = logabs_b([g[j]], -b[j], gm, bm, alpha)[0]
kww = (np.pi/(4*alpha))/np.cos(np.pi*(-b[j])/(2*alpha))
print("Gram (G^-1)_jj =", ginv, " explicit 1/(|B_j|^2 k(w,w)) =", np.exp(-2*lB)/kww)
