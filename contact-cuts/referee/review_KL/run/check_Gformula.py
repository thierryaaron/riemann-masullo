"""Check  G_max = G' (1 + M_e P')^{-1}  =  G' - G' M_e (1 + P' M_e P')^{-1} P'   (explicit matrices, small grid; s = 0 and 2).
G, G': orthogonal projections onto Theta in the max / cosh weighted L^2; P' = 1 - G'; M_e = mult. by w_cosh/w_max - 1."""
import numpy as np
alpha, dx, X = 0.7, 0.02, 20.0
x = np.arange(-int(X/dx), int(X/dx)+1)*dx; n = len(x)
rng = np.random.default_rng(0)
rho = 1j*np.sort(rng.uniform(-8, 8, 25)) + rng.uniform(-0.3, 0.3, 25)*(rng.uniform(size=25) < 0.3)
for s in [0.0, 2.0]:
    wmax = np.exp(2*alpha*np.abs(x))*(1+x**2)**(s/2); wcosh = 2*np.cosh(2*alpha*x)*(1+x**2)**(s/2)
    me = wcosh/wmax - 1                                     # = e^{-4 alpha |x|}
    def projV(w):
        R = np.conj(np.exp(rho[None,:]*x[:,None]))/w[:,None]; W = w*dx
        Gm = R.conj().T @ (W[:,None]*R)
        return R @ np.linalg.solve(Gm, R.conj().T*W[None,:])   # orthogonal projection onto V in L^2(w)
    P = projV(wmax); Pp = projV(wcosh); I = np.eye(n)
    G = I - P; Gp = I - Pp; Me = np.diag(me)
    rhs = Gp - Gp @ Me @ np.linalg.solve(I + Pp @ Me @ Pp, Pp)
    rhs2 = Gp @ np.linalg.inv(I + Me @ Pp)
    print(f"s={s}: |G - [G' - G'M_e(1+P'M_eP')^-1 P']| / |G| = {np.linalg.norm(G - rhs)/np.linalg.norm(G):.2e};  "
          f"|G - G'(1+M_eP')^-1|/|G| = {np.linalg.norm(G - rhs2)/np.linalg.norm(G):.2e}")
