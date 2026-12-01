"""Shared routines for the a != 1/2 numerics (round12_gapO_offhalf.md sections 3, 4, 7).  The potential formula, the
kappa-envelope and the label-based bottleneck follow num/r10_pot.py of the contact-cuts notes (round 10);
this copy adds full-height crossings for zeros symmetric about Im = c, a line scan, and configuration builders.

Strip S = {|v| < al} (the wide-strip margin eta0 is 0 here, as in round 10's numerics; Lemma P makes the
difference O(eta0 log T) on the evaluation line, and U'' >= U on the cut, so drops computed with U are
lower bounds for the drops with U'').
U(z) = sum_m G(z, zeta_m) = -sum_m log|b_m(z)| >= 0, zeros zeta_m = gamma_m + i v_m.
Curved drop on the line c':  Qc(c') = min over crossings Gamma of max_{w in Gamma} [env_{c'}(Re w) + U(w)],
env_{c'}(t) = sup_y [-U(y + i c') - kap |y - t|]   (kap = kappa/alpha of the notes).
"""
import numpy as np
from scipy import ndimage

def logb(x, v, gam, vz, al):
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

def grid_U(x, V, gam, vz, al, chunk=1500):
    out = np.empty((len(V), len(x)))
    for j, v in enumerate(V):
        out[j] = np.concatenate([-logb(x[i:i + chunk], v, gam, vz, al) for i in range(0, len(x), chunk)])
    return out

def vgrid_full(vz, al, nv=160, extra=()):
    base = np.linspace(-al * 0.998, al * 0.998, nv)
    pts = [base, np.asarray(extra, float)]
    for w in np.unique(np.round(vz, 9)):
        if -al < w < al:
            pts.append(w + np.array([-4e-3, -1e-3, -2e-4, 0, 2e-4, 1e-3, 4e-3]))
    V = np.unique(np.concatenate(pts))
    return V[np.abs(V) < al * 0.9995]

def envelope_periodic(Uline, x, kap):
    dx = x[1] - x[0]
    f = np.where(np.isfinite(Uline), -Uline, -1e12)
    n = len(f); f3 = np.concatenate([f, f, f]); e = f3.copy()
    for i in range(1, len(e)): e[i] = max(e[i], e[i - 1] - kap * dx)
    for i in range(len(e) - 2, -1, -1): e[i] = max(e[i], e[i + 1] - kap * dx)
    return e[n:2 * n]

def bottleneck(W, ntile=3, tol=2e-4):
    """min lambda such that {W <= lambda} (4-connected, ntile periodic copies side by side) joins the first
    row (bottom line) to the last row (top line)."""
    Wt = np.tile(W, (1, ntile))
    Wf = np.where(np.isfinite(Wt), Wt, 1e300)
    lo = np.max(np.min(Wf, axis=1)); hi = np.max(np.where(Wf < 1e299, Wf, -np.inf))
    def ok(lam):
        lab, nlab = ndimage.label(Wf <= lam)
        if nlab == 0: return False
        bot = set(np.unique(lab[0])) - {0}; top = set(np.unique(lab[-1])) - {0}
        return len(bot & top) > 0
    if not ok(hi): return np.inf
    for _ in range(80):
        if hi - lo < tol: break
        mid = 0.5 * (lo + hi)
        if ok(mid): hi = mid
        else: lo = mid
    return hi

def rows(x0, x1, dens, v, offset=0.5):
    """equally spaced heights in [x0, x1) with density dens, at level v"""
    k = int(round(dens * (x1 - x0)))
    if k <= 0: return np.zeros(0), np.zeros(0)
    g = x0 + (np.arange(k) + offset) * (x1 - x0) / k
    return g, np.full(k, v)

def scan(gam, vz, P, al, lines, kap=0.15, nx=1200, nv=160, nper=3, ntile=3, c=None):
    """Returns dict with pi_star (min over crossings of max U), per-line (min_x U, Qc), and the best line."""
    G, Wz = replicate(gam, vz, P, nper)
    x = np.linspace(0, P, nx, endpoint=False)
    V = vgrid_full(vz, al, nv, extra=lines)
    Ug = grid_U(x, V, G, Wz, al)
    pi_star = bottleneck(Ug, ntile)
    res = []
    for cl in lines:
        j = np.argmin(np.abs(V - cl))
        Ul = Ug[j]
        env = envelope_periodic(Ul, x, kap)
        Qc = bottleneck(Ug + env[None, :], ntile)
        res.append((V[j], np.min(Ul[np.isfinite(Ul)]), Qc))
    res = np.array(res)
    ib = np.argmin(res[:, 2])
    out = dict(pi_star=pi_star, lines=res, best_line=res[ib, 0], best_Q=res[ib, 2],
               maxmin=np.max(res[:, 1]), nzeros=len(gam))
    if c is not None:
        ic = np.argmin(np.abs(res[:, 0] - c)); out['Q_c'] = res[ic, 2]; out['minU_c'] = res[ic, 1]
    return out
