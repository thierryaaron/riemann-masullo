"""Round-2 scout, idea BS-G1: cut selection by the shallowest vertical maximum, versus averaging.

Model (as attack_KL r6/r7): strip |Im zeta| < alpha, alpha = 1, zeros zeta = gamma + i v,
Phi(z) = sum log|b(z, zeta)| (Green potential, <= 0), U = -Phi >= 0.
Evaluation line c = 0 (a = 1/2).  (Z2): zeros come in pairs +-v at the same height.
Density: L/(2 pi) zeros per unit height, L = d log T.  Exponent of a cut = d * q / L.

For every candidate cut t (grid in the evaluation window):
   ubar(t) = sup_v U(t + iv)                     (vertical maximum = -inf_v Phi)
   q(t)    = sup_y [Phi_0(y) - kap |y - t|] + ubar(t)
Reported per configuration:
   mean q / L   (what the averaging propositions O2/O10/O12 bound)
   min  q / L   (best cut in the whole window)
   q(t*) / L    with t* = argmin ubar (the "shallowest" cut, no knowledge of q needed)
   worst over windows of length W of the best cut in that window (W ~ log T scale)
"""
import numpy as np, sys, time

al = 1.0

def logabs(y, v, gam, vz):
    # sum_m log|b_m(y+iv)| for the strip |Im| < al (modulus formula of r6_curves.py)
    X = np.pi * (y[:, None] - gam[None, :]) / (4 * al)
    s2 = np.sinh(np.clip(X, -300, 300)) ** 2
    vv = np.broadcast_to(np.asarray(v, float), y.shape)[:, None]
    num = s2 + np.sin(np.pi * (vv - vz[None, :]) / (4 * al)) ** 2
    den = s2 + np.cos(np.pi * (vv + vz[None, :]) / (4 * al)) ** 2
    with np.errstate(divide='ignore'):
        return 0.5 * (np.log(num) - np.log(den)).sum(1)

def pairs(g, v):
    gam = np.concatenate([g, g]); vz = np.concatenate([v, -v]); o = np.argsort(gam, kind='stable')
    return gam[o], vz[o]

def config(name, Lf, H=70, seed=0, P=4.0, ell=0.5, w=0.5, frac=0.5):
    """Each pair (or double on-line zero) carries 2 zeros; pair spacing 2h keeps density L/2pi."""
    h = 2 * np.pi / Lf; rng = np.random.default_rng(seed)
    g = (np.arange(-int(H / (2 * h)), int(H / (2 * h)) + 1) + 0.5) * 2 * h
    if name == 'online':
        v = np.zeros_like(g)
    elif name == 'sym-rand':
        g = g + rng.uniform(-0.3, 0.3, len(g)) * h; v = rng.uniform(0, 0.5, len(g))
    elif name == 'sym-steps':          # alternate blocks of length P*frac at +-w and P*(1-frac) on line
        v = np.where(np.mod(g, P) < P * frac, w, 0.0)
    elif name == 'short-clusters':     # on-line, except off-line clusters of length ell every P
        v = np.where(np.mod(g, P) < ell, w, 0.0)
    elif name == 'clumped-short':      # short off-line clusters that also carry a count excess (x2),
        # compensated by a deficit right next to them (keeps the count within O(1/h) per period)
        m = np.mod(g, P)
        v = np.where(m < ell, w, 0.0)
        extra = g[m < ell] + h * 0.5                      # double the density inside the cluster
        drop = (m >= ell) & (m < 2 * ell)                 # remove the same number right after it
        g2 = np.concatenate([g[~drop], extra]); v2 = np.concatenate([v[~drop], np.full(len(extra), w)])
        o = np.argsort(g2); g, v = g2[o], v2[o]
    elif name == 'holes':              # on-line zeros, holes of length ell every P, zeros piled at the edges
        m = np.mod(g, P)
        inside = m < ell
        g = np.where(inside, np.where(m < ell / 2, g - m, g - m + ell), g)
        v = np.zeros_like(g)
    elif name == 'holes+off':          # holes in the on-line zeros, off-line pairs elsewhere at random
        m = np.mod(g, P)
        inside = m < ell
        g = np.where(inside, np.where(m < ell / 2, g - m, g - m + ell), g)
        v = np.where(rng.random(len(g)) < 0.5, w, 0.0)
    else:
        raise ValueError(name)
    return pairs(g, v)

def analyse(gam, vz, kap, ywin=(-25, 25), twin=(-20, 20), dy=0.005, nv=61, W=None, c=0.0):
    y = np.arange(ywin[0], ywin[1], dy)
    sel = np.abs(gam) <= max(abs(ywin[0]), abs(ywin[1])) + 12
    gam, vz = gam[sel], vz[sel]
    # line potential on c = 0
    Ph0 = np.concatenate([logabs(y[i:i + 2000], c, gam, vz) for i in range(0, len(y), 2000)])
    tm = (y > twin[0]) & (y < twin[1]); ti = np.where(tm)[0][::2]          # cuts on a 0.01 grid
    V = np.linspace(-0.995, 0.995, nv)
    ubar = np.full(len(ti), -np.inf)
    for v in V:
        vals = np.concatenate([logabs(y[ti[i:i + 2000]], v, gam, vz) for i in range(0, len(ti), 2000)])
        ubar = np.maximum(ubar, -vals)
    # refine near the zero lines: the vertical sup sits at a zero depth or at v = 0
    uv = np.unique(np.round(vz, 6))
    for v in (uv if len(uv) <= 12 else []):
        if abs(v) < 0.999:
            vals = np.concatenate([logabs(y[ti[i:i + 2000]], v, gam, vz) for i in range(0, len(ti), 2000)])
            ubar = np.maximum(ubar, -vals)
    Ph0f = np.where(np.isfinite(Ph0), Ph0, -1e9)
    # envelope sup_y [Phi_0(y) - kap|y-t|] via two passes (Lipschitz upper envelope)
    env = Ph0f.copy()
    for i in range(1, len(y)):
        env[i] = max(env[i], env[i - 1] - kap * dy)
    for i in range(len(y) - 2, -1, -1):
        env[i] = max(env[i], env[i + 1] - kap * dy)
    q = env[ti] + ubar
    ok = np.isfinite(q)
    q, ub, tt = q[ok], ubar[ok], y[ti][ok]
    out = dict(mean=q.mean(), min=q.min(), tmin=tt[q.argmin()], qstar=q[ub.argmin()], tstar=tt[ub.argmin()])
    if W:
        worst = 0.0
        for a in np.arange(twin[0], twin[1] - W + 1e-9, W):
            m = (tt >= a) & (tt < a + W)
            if m.any():
                worst = max(worst, q[m].min())
        out['worstwin'] = worst
    return out

if __name__ == "__main__":
    kaps = [0.15]
    Ls = [float(a) for a in sys.argv[1:]] or [40., 80., 160.]
    for Lf in Ls:
        for (name, kw) in [('sym-rand', {}),
                           ('sym-steps', dict(P=4.0)), ('sym-steps', dict(P=12.0)), ('sym-steps', dict(P=1.0)),
                           ('short-clusters', dict(P=2.0, ell=0.5)), ('short-clusters', dict(P=1.0, ell=0.25)),
                           ('clumped-short', dict(P=2.0, ell=0.3)),
                           ('holes', dict(P=3.0, ell=0.6)), ('holes+off', dict(P=3.0, ell=0.6))]:
            gam, vz = config(name, Lf, **kw)
            for kap in kaps:
                t0 = time.time()
                r = analyse(gam, vz, kap, W=8.0)
                print(f"{name:15s} {str(kw):24s} L={Lf:5.0f} kap={kap:4.2f} | mean q/L {r['mean']/Lf:6.3f} | "
                      f"min q/L {r['min']/Lf:6.3f} | q(t*)/L {r['qstar']/Lf:6.3f} (t*={r['tstar']:+6.2f}) | "
                      f"worst 8-window best q/L {r['worstwin']/Lf:6.3f} | {time.time()-t0:4.1f}s", flush=True)
