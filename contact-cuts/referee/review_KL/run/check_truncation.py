"""Check  Pi^{L'}_K = Pi^{L_T}_K - Pi^{L'}_{far} Pi^{L_T}_K  for L' = L_T u L_far, K in L_T (max weight, s = 2)."""
import numpy as np
alpha, dx, X, s = 0.7, 0.02, 20.0, 2.0
x = np.arange(-int(X/dx), int(X/dx)+1)*dx
w = np.exp(2*alpha*np.abs(x))*(1+x**2)**(s/2); W = w*dx
rng = np.random.default_rng(1)
gT = np.sort(rng.uniform(-3, 3, 14)); gF = np.concatenate([rng.uniform(-9, -5, 6), rng.uniform(5, 9, 6)])
def proj(rhos, sel):
    """Pi_sel = sum_{j in sel} u_j ev_j, cardinal functions u_j for the zero set rhos (max weight)."""
    R = np.conj(np.exp(rhos[None,:]*x[:,None]))/w[:,None]          # Riesz vectors
    Gm = R.conj().T @ (W[:,None]*R); U = R @ np.linalg.inv(Gm).T      # cardinal functions (columns)
    Ev = (np.exp(rhos[None,:]*x[:,None])*dx).T                          # ev_j(u) = sum u e^{rho x} dx
    return U[:, sel] @ Ev[sel, :]
rT = 1j*gT; rAll = 1j*np.concatenate([gT, gF]); K = list(range(4, 10)); far = list(range(len(gT), len(gT)+len(gF)))
PiT = proj(rT, K); PiAll = proj(rAll, K); PiFar = proj(rAll, far)
print("relative error:", np.linalg.norm(PiAll - (PiT - PiFar @ PiT))/np.linalg.norm(PiAll))
