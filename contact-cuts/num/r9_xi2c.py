# Round 9: the two rows of r9_xi2.py part (c) that the 20-minute limit cut off (delta = 1e-3, 0),
# with a coarser candidate grid (step 0.02) and a coarser envelope grid (8001 points).
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import r9_xi2 as X
from r9_xi import make_zeros, zeta, mu, alpha
def Phitilde_fast(t, Z, kappa=0.6, c=0.0):
    ys = np.concatenate([np.linspace(-25, 25, 8001), np.real(Z) + 1e-6, np.real(Z) - 1e-6])
    return float(np.max(X.Phi_S(ys, c, Z) - (kappa / alpha) * np.abs(ys - t)))
X.Phitilde = Phitilde_fast
eta0 = 0.3; a2 = alpha + eta0
print("Part (c), continued: cuts minimising Qhat (candidate step 0.02, envelope grid 8001)")
for dl in (1e-3, 0.0):
    g, b = make_zeros(dl); Z = zeta(g, b); best = []
    for lo, hi in ((-4.5, -2.0), (2.0, 4.5)):
        cand = [t for t in np.arange(lo, hi, 0.02) if np.min(np.abs(g - t)) > 0.02]
        qs = [Phitilde_fast(t, Z) + mu(t, Z, a2, nv=801) for t in cand]
        best.append(cand[int(np.argmin(qs))])
    X.report(Z, g, b, best[0], best[1], eta0, f"delta={dl:g}, best Qhat")
