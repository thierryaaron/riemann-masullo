"""E9: chain terms C2 (middle term G S' A_q Pi_K) and C3 (corner A(S'-S) Pi_K = -A G M_e S' Pi_K) of the transfer
identity  G A S Pi = G'A S'Pi + G S'A_q Pi - A(S'-S)Pi,  in the scope's grid model (model.py in this directory,
max weight, double precision => alpha*L <= ~28), at contact cuts vs cuts beside gaps.
Configuration: lattice of spacing h = 2pi/L on [T0-H, T0+H] with two gaps of k spacings (centres T0 -+ d/2), mirrored."""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from model import Model, Transfer
from kl import Pot
alpha = 1.0; cpar = 0.6
def run(L, k, d, T0, s, H=None):
    h = 2*np.pi/L; H = H or (0.64*L + 8)
    n = np.arange(int((T0 - H)/h), int((T0 + H)/h) + 1)
    c1 = int(round((T0 - d/2)/h)); c2 = int(round((T0 + d/2)/h))
    rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
    g = np.array([i for i in n if i not in rm])*h
    gam = np.concatenate([g, -g[::-1]]); rho = 1j*gam
    m = Model(alpha, s, rho, weight="max", dx=0.005, delta=1.0)
    tr = Transfer(m)
    P = Pot(gam, alpha); lo, hi = T0 - H + 2, T0 + H - 2; grid = P.phi_real_fine(lo, hi)
    gl = (c1-(k-1)//2-1 + c1-(k-1)//2+k-1)/2*h; gr = (c2-(k-1)//2-1 + c2-(k-1)//2+k-1)/2*h
    tl = P.contact(gl, cpar, lo, hi, grid); tr_ = P.contact(gr, cpar, lo, hi, grid)
    out = []
    for nm, (a_, b_) in [("contact", (tl, tr_)), ("beside", (gl + k*h/2 + 0.5 + h/2, gr - k*h/2 - 0.5 - h/2))]:
        idx = np.where((gam > a_) & (gam < b_))[0]
        geo, spec, op = m.block_norms(idx); t1, t2, t3 = tr.terms(idx); lam = m.local_norm(idx)
        out.append(f"{nm}: lam={lam:.3g} ||Pi||={op:.3g} T^2|GASPi|_1={T0**2*geo:.3g} T^2|cosh|={T0**2*t1:.3g} "
                   f"T^2|mid C2|={T0**2*t2:.3g} T^2|corner C3|={T0**2*t3:.3g} corner/lam*T^2={T0**2*t3/max(lam,1e-300):.3g}")
    return f"L={L} k={k} d={d} T0={T0} s={s} resid={tr.resid:.1e}\n   " + "\n   ".join(out)
if __name__ == "__main__":
    for L in [float(x) for x in sys.argv[1].split(",")]:
        for T0 in [float(x) for x in sys.argv[2].split(",")]:
            print(run(L, int(sys.argv[3]), float(sys.argv[4]), T0, float(sys.argv[5])), flush=True)
