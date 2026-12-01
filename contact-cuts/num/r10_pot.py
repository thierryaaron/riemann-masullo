"""BS22 numerics: shared potential and cut-value routines (strip |Im| < al, Green function of the strip).
Zeros zeta = gamma + i v (strip coordinate). U(z) = sum_m G(z, zeta_m) = -sum log|b_m(z)|  (>= 0).
Periodic configurations: zeros given on one period [0,P), replicated over m = -nper..nper.

Quantities (a = 1/2, evaluation line v = 0):
  A(x)   = U(x, 0)                         axis potential (= -Phi_0)
  ubar(x)= sup_v U(x, v)                   vertical maximum (= mu for the vertical cut at x)
  env(t) = sup_y [ -A(y) - kap |y - t| ]   kappa-envelope of Phi_0 = -A
  q(t)   = env(t) + ubar(t)                drop of the straight cut at t (round 9's Q-hat with S'' = S)
  curved minimax  pi* = min over crossings Gamma of max_Gamma U           (bottleneck on a grid)
  curved drop     Qc  = min over crossings Gamma of max_{w in Gamma} [env(Re w) + U(w)]
"""
import numpy as np
from scipy import ndimage

def logb(x, v, gam, vz, al):
    """sum_m log|b_m(x + i v)| for 1-D arrays x (len nx) and a scalar v."""
    X = np.pi * (x[:, None] - gam[None, :]) / (4 * al)
    s2 = np.sinh(np.clip(X, -300, 300)) ** 2
    num = s2 + np.sin(np.pi * (v - vz[None, :]) / (4 * al)) ** 2
    den = s2 + np.cos(np.pi * (v + vz[None, :]) / (4 * al)) ** 2
    with np.errstate(divide='ignore'):
        return 0.5 * (np.log(num) - np.log(den)).sum(1)

def replicate(gam, vz, P, nper):
    m = np.arange(-nper, nper + 1)
    g = (gam[None, :] + P * m[:, None]).ravel(); w = np.tile(vz, len(m))
    return g, w

def grid_U(x, V, gam, vz, al, chunk=4000):
    out = np.empty((len(V), len(x)))
    for j, v in enumerate(V):
        out[j] = np.concatenate([-logb(x[i:i + chunk], v, gam, vz, al) for i in range(0, len(x), chunk)])
    return out

def vgrid(vz, al, nv=120, extra=None):
    base = np.linspace(0, al * 0.998, nv)
    pts = [base]
    for w in np.unique(np.round(np.abs(vz), 9)):
        if 0 < w < al:
            pts.append(np.clip(w + np.array([-4e-3, -1e-3, -2e-4, 0, 2e-4, 1e-3, 4e-3]), 0, al * 0.998))
    if extra is not None: pts.append(extra)
    return np.unique(np.concatenate(pts))

def envelope(A, x, kap, periodic_P=None):
    """env(t) = sup_y [-A(y) - kap|y-t|] on the grid x (uniform), periodic if periodic_P given."""
    dx = x[1] - x[0]
    f = np.where(np.isfinite(A), -A, -1e12)
    if periodic_P is not None:
        f3 = np.concatenate([f, f, f]); n = len(f)
    else:
        f3 = f.copy(); n = 0
    e = f3.copy()
    for i in range(1, len(e)): e[i] = max(e[i], e[i - 1] - kap * dx)
    for i in range(len(e) - 2, -1, -1): e[i] = max(e[i], e[i + 1] - kap * dx)
    return e[n:n + len(f)] if periodic_P is not None else e

def bottleneck(W, ntile=3, tol=1e-4):
    """W: (nv, nx) node weights on the upper half grid, row 0 = axis, last row = top.
    Returns min lambda such that {W <= lambda} has a 4-connected path from row 0 to the last row,
    in the domain made of ntile periodic copies (sufficient for a crossing)."""
    Wt = np.tile(W, (1, ntile))
    Wf = np.where(np.isfinite(Wt), Wt, 1e300)
    lo = np.nanmin(Wf[0]); hi = np.max(np.where(Wf < 1e299, Wf, -np.inf))
    if not np.isfinite(hi): return np.inf
    def ok(lam):
        lab, nlab = ndimage.label(Wf <= lam)
        if nlab == 0: return False
        bot = set(np.unique(lab[0])) - {0}; top = set(np.unique(lab[-1])) - {0}
        return len(bot & top) > 0
    if not ok(hi): return np.inf
    for _ in range(60):
        if hi - lo < tol: break
        mid = 0.5 * (lo + hi)
        if ok(mid): hi = mid
        else: lo = mid
    return hi

def analyse_periodic(gam, vz, P, al=1.0, kap=0.15, nx=1500, nv=120, nper=40, curved=True):
    """gam, vz: zeros of ONE period (both signs of v included). Returns dict of cut values."""
    G, Wz = replicate(gam, vz, P, nper)
    x = np.linspace(0, P, nx, endpoint=False)
    V = vgrid(vz, al, nv)
    Ug = grid_U(x, V, G, Wz, al)
    A = Ug[0]
    ubar = Ug.max(0)
    env = envelope(A, x, kap, periodic_P=P)
    q = env + ubar
    out = dict(Amin=np.nanmin(np.where(np.isfinite(A), A, np.inf)), ubar_min=np.min(ubar),
               q_straight=np.min(q), t_straight=x[np.argmin(q)], q_at_argmin_ubar=q[np.argmin(ubar)],
               q_mean=np.mean(q[np.isfinite(q)]))
    if curved:
        out['pi_curved'] = bottleneck(Ug)
        out['q_curved'] = bottleneck(Ug + env[None, :])
    return out
