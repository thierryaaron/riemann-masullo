"""Referee check of the bridge numerics (round12_gapO_offhalf.md section 4) at reduced size.

Uses the configuration builder of the author's g2_obstruct.py (copied to ../run) and the potential formula
(checked against the conformal-map Green function in green_check.py).  Everything else is re-implemented:
  - envelope by brute force (O(nx^2)) instead of the two-pass sweep;
  - bottleneck by bisection with 8-connectivity AND by a Dijkstra minimax (4-connectivity), on 3 or 5 tiles;
  - a dense line scan (step 0.01 on |c'| <= 0.95 al, then 0.002 around the best line);
  - grid refinement (nx x 2, nv 320) and more periodic copies (nper 5);
  - the Corollary 2.2 bound  pi* - max_c' min_x U(. + i c') - kappa P  (R = one period);
  - the counting deviation max_t |N(t) - N(0) - nbar t| over one period, in units of nbar (RvM check);
  - the mean/max density ratio.
Usage: nice -n 10 python3 -I bridge_check.py CONFIG L [fine]
"""
import sys, os, time, heapq
import numpy as np
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'run')); sys.dont_write_bytecode = True
from g2_obstruct import build

def G(x, v, gam, vz, al):
    X = np.clip(np.pi * (x[:, None] - gam[None, :]) / (4 * al), -300, 300)
    s2 = np.sinh(X) ** 2
    num = s2 + np.sin(np.pi * (v - vz[None, :]) / (4 * al)) ** 2
    den = s2 + np.cos(np.pi * (v + vz[None, :]) / (4 * al)) ** 2
    with np.errstate(divide='ignore'):
        return -0.5 * (np.log(num) - np.log(den)).sum(1)

def potential(x, V, gam, vz, P, al, nper):
    m = np.arange(-nper, nper + 1)
    g = (gam[None, :] + P * m[:, None]).ravel(); w = np.tile(vz, len(m))
    return np.array([np.concatenate([G(x[i:i + 2000], v, g, w, al) for i in range(0, len(x), 2000)]) for v in V])

def env_brute(Uline, x, P, kap):
    f = np.where(np.isfinite(Uline), -Uline, -1e12)
    d = np.abs(x[:, None] - x[None, :]); d = np.minimum(d, P - d)      # periodic distance (one period is enough:
    return np.max(f[None, :] - kap * d, axis=1)                          # kap * P/2 exceeds nothing here; see below

def env_brute3(Uline, x, P, kap):
    # three copies, as in the author's routine, to be safe when kap*P/2 is small
    f = np.where(np.isfinite(Uline), -Uline, -1e12)
    out = np.full(len(x), -np.inf)
    for s in (-P, 0.0, P):
        d = np.abs(x[:, None] - (x[None, :] + s))
        out = np.maximum(out, np.max(f[None, :] - kap * d, axis=1))
    return out

def bisect_label(W, ntile, conn8):
    Wt = np.tile(W, (1, ntile)); Wf = np.where(np.isfinite(Wt), Wt, 1e300)
    st = np.ones((3, 3), int) if conn8 else None
    def ok(lam):
        lab, k = ndimage.label(Wf <= lam, structure=st)
        if k == 0: return False
        return len((set(np.unique(lab[0])) - {0}) & (set(np.unique(lab[-1])) - {0})) > 0
    lo = np.max(np.min(Wf, axis=1)); hi = np.max(Wf[Wf < 1e299])
    for _ in range(100):
        if hi - lo < 1e-5: break
        mid = 0.5 * (lo + hi)
        if ok(mid): hi = mid
        else: lo = mid
    return hi

def dijkstra_minimax(W, ntile):
    Wt = np.tile(W, (1, ntile)); Wf = np.where(np.isfinite(Wt), Wt, 1e300)
    nv, nx = Wf.shape
    best = np.full((nv, nx), np.inf)
    h = [(Wf[0, j], 0, j) for j in range(nx)]
    for c, i, j in h: best[i, j] = c
    heapq.heapify(h)
    while h:
        c, i, j = heapq.heappop(h)
        if c > best[i, j]: continue
        if i == nv - 1: return c
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < nv and 0 <= b < nx:
                cc = max(c, Wf[a, b])
                if cc < best[a, b]:
                    best[a, b] = cc; heapq.heappush(h, (cc, a, b))
    return np.inf

def vgrid(vz, al, nv, extra):
    pts = [np.linspace(-al * 0.998, al * 0.998, nv), np.asarray(extra, float)]
    for w in np.unique(np.round(vz, 9)):
        if -al < w < al: pts.append(w + np.array([-4e-3, -1e-3, -2e-4, 0, 2e-4, 1e-3, 4e-3]))
    V = np.unique(np.concatenate(pts)); return V[np.abs(V) < al * 0.9995]

if __name__ == '__main__':
    name, L = sys.argv[1], float(sys.argv[2]); fine = len(sys.argv) > 3 and sys.argv[3] == 'fine'
    lrange = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else None
    kap = 0.15
    n = L / (2 * np.pi)
    al, c, P, gam, vz, info = build(name, n)
    t0 = time.time()
    # density bookkeeping (partners of lone zeros count once more)
    lone = np.abs(2 * c - vz) > al + 1e-12
    hs = np.sort(np.r_[gam % P, (gam % P)[lone]])           # all zeros of the L-function, one period
    nbar = len(hs) / P
    tt = np.linspace(0, P, 20001)
    Nt = np.searchsorted(hs, tt, side='right')
    dev = Nt - nbar * tt
    print(f"{name} L={L} n={n:.3f} al={al} c={c} P={P}: zeros/period {len(gam)} (+{lone.sum()} partners outside S)")
    print(f"   mean density / n = {nbar / n:.4f};  counting deviation (max - min)/2 of N(t) - nbar t = {(dev.max() - dev.min()) / 2:.3f}"
          f" = {(dev.max() - dev.min()) / 2 / nbar:.4f} nbar  -> needs per-sign C_S >= {(dev.max() - dev.min()) / 2 / nbar / (2 * np.pi):.4f} d")
    # unit-window maximum count (N)
    win = max(np.sum((hs >= a) & (hs < a + 1)) + np.sum((hs + P >= a) & (hs + P < a + 1)) for a in np.linspace(0, P, 401))
    print(f"   max zeros in a unit window = {win} = {win / nbar:.3f} nbar")
    for (nxf, nvb, nper, ntile, tag) in ([(1, 160, 3, 3, 'report grid')] + ([(2, 320, 5, 5, 'fine grid')] if fine else [])):
        nx = int(np.ceil(6 * n * P)) * nxf
        x = np.linspace(0, P, nx, endpoint=False)
        lines = np.round(np.arange(-0.95 * al, 0.95 * al + 1e-9, 0.01 * al), 6)
        if lrange: lines = lines[(lines >= lrange[0]) & (lines <= lrange[1])]
        V = vgrid(vz, al, nvb, lines)
        Ug = potential(x, V, gam, vz, P, al, nper)
        pi8 = bisect_label(Ug, ntile, True)
        res = []
        for cl in lines:
            j = np.argmin(np.abs(V - cl)); Ul = Ug[j]
            env = env_brute3(Ul, x, P, kap)
            res.append((V[j], np.min(Ul[np.isfinite(Ul)]), bisect_label(Ug + env[None, :], ntile, False)))
        res = np.array(res); ib = np.argmin(res[:, 2]); bl = res[ib, 0]
        # refine around the best line
        fl = np.round(np.arange(bl - 0.012 * al, bl + 0.0121 * al, 0.002 * al), 6)
        V2 = np.unique(np.r_[V, fl]); Ug2 = potential(x, V2, gam, vz, P, al, nper)
        res2 = []
        for cl in fl:
            if abs(cl) >= 0.95 * al: continue
            j = np.argmin(np.abs(V2 - cl)); Ul = Ug2[j]
            env = env_brute3(Ul, x, P, kap)
            W = Ug2 + env[None, :]
            res2.append((V2[j], np.min(Ul[np.isfinite(Ul)]), bisect_label(W, ntile, False), bisect_label(W, ntile, True)))
        res2 = np.array(res2); ib2 = np.argmin(res2[:, 2])
        jb = np.argmin(np.abs(V2 - res2[ib2, 0])); env = env_brute3(Ug2[jb], x, P, kap)
        dj = dijkstra_minimax(Ug2 + env[None, :], ntile) if nx * ntile * len(V2) < 2.5e6 else np.nan
        maxmin = max(res[:, 1].max(), res2[:, 1].max())
        print(f"   [{tag}: nx={nx}, nv={len(V2)}, nper={nper}, ntile={ntile}]  pi*(8-conn) = {pi8:.4f}")
        print(f"      coarse scan (step 0.01): best Q = {res[ib, 2]:.4f} ({res[ib, 2] / n:.4f} n) at c' = {bl:+.3f}")
        print(f"      refined (step 0.002):    best Q = {res2[ib2, 2]:.4f} ({res2[ib2, 2] / n:.4f} n) at c' = {res2[ib2, 0]:+.4f};"
              f" 8-conn {res2[ib2, 3]:.4f}; Dijkstra(4-conn) {dj:.4f}")
        print(f"      Cor 2.2 bound pi* - max_c' min_x U - kap P = {pi8 - maxmin - kap * P:.4f} ({(pi8 - maxmin - kap * P) / n:.4f} n);"
              f"  pi* - maxmin = {(pi8 - maxmin) / n:.4f} n")
        print(f"      Q(c') at c'=c: {res[np.argmin(np.abs(res[:, 0] - c)), 2] / n:.4f} n;  lines with Q < 1.1 Q_best: "
              + " ".join(f"{a:+.2f}" for a in res[res[:, 2] < 1.1 * res[ib, 2], 0]))
        sys.stdout.flush()
    print(f"   time {time.time() - t0:.1f}s")
