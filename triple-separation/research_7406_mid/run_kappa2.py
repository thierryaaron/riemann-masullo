"""Homogeneous limit, two source types at 0 and screening nodes P:
  V (value) source: W(0)=1;  D (dipole) source: W = phi' + ..., W(0)=0.  W(p)=0 on P, total charge 0.
Far field of W: lam (plateau) + kappa phi'(t) + O(|t|^(s-3)).  Perfect screening = lam_V = kappa_V = lam_D = kappa_D = 0.
For symmetric P = -P only lam_V and kappa_D survive.  Scan P = {+-1, +-mu} and {+-1, +-mu, +-nu}."""
import numpy as np
from scipy.optimize import fsolve

def far(P, s, src):
    P = np.asarray(P, float); nodes = np.concatenate([[0.0], P]); n = len(nodes)
    phi = lambda t: -np.abs(t) ** (s - 1); dphi = lambda t: -(s - 1) * np.abs(t) ** (s - 2) * np.sign(t)
    A = np.zeros((n + 1, n + 1)); b = np.zeros(n + 1)
    for i, x in enumerate(nodes):
        A[i, :n] = phi(x - nodes); A[i, n] = 1.0
        b[i] = (1.0 if i == 0 else 0.0) if src == "V" else -dphi(x)
    A[n, :n] = 1.0
    q = np.linalg.solve(A, b)
    lam = q[n]; kap = -np.sum(q[1:n] * P) + (1.0 if src == "D" else 0.0)
    return lam, kap

for s in (2.25, 2.5, 2.75):
    print(f"# s={s}")
    print("  P={+-1}:        lam_V=%+.4f kap_D=%+.4f" % (far([1, -1], s, "V")[0], far([1, -1], s, "D")[1]))
    for mu in (1.5, 2, 3, 5, 10):
        print("  P={+-1,+-%g}: lam_V=%+.4f kap_D=%+.5f" % (mu, far([1, -1, mu, -mu], s, "V")[0], far([1, -1, mu, -mu], s, "D")[1]))
    # common zero of (lam_V, kap_D) for P = {+-1, +-mu, +-nu}
    best = None
    for mu0 in (1.3, 1.7, 2.5, 4.0):
        for nu0 in (2.0, 3.0, 6.0, 12.0):
            if nu0 <= mu0: continue
            f = lambda x: [far([1, -1, x[0], -x[0], x[1], -x[1]], s, "V")[0], 1e2 * far([1, -1, x[0], -x[0], x[1], -x[1]], s, "D")[1]]
            sol, info, ier, msg = fsolve(f, [mu0, nu0], full_output=True)
            if ier == 1 and 1 < sol[0] < sol[1] and sol[1] < 1e3:
                r = f(sol)
                if best is None or abs(r[0]) + abs(r[1]) < best[1]:
                    best = (sol, abs(r[0]) + abs(r[1]))
    if best:
        mu, nu = best[0]
        lv = far([1, -1, mu, -mu, nu, -nu], s, "V"); ld = far([1, -1, mu, -mu, nu, -nu], s, "D")
        print(f"  perfect symmetric screen P={{+-1,+-{mu:.6f},+-{nu:.6f}}}: lam_V={lv[0]:+.1e} kap_V={lv[1]:+.1e} lam_D={ld[0]:+.1e} kap_D={ld[1]:+.1e}")
    else:
        print("  no common zero found for {+-1,+-mu,+-nu}")
