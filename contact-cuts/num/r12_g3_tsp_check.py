"""Numerical check of Theorem TSP (tilted symmetric pass, round12_gapO_offhalf.md section 5) and its constants.

Setting: al = 1, c = 0.3 > 0, zeros symmetric about Im = c, no lone zeros, S'' = S (eta0 = 0).
  sigma(x + iv) = x + i(2c - v);  B = (2c - al, al) is the widest sigma-symmetric band;  H- = (2c - al, c);
  L = (-al, 2c - al] the outer band (zero-free);  A = U - U o sigma on B (>= 0 on H-, = 0 on the line c).
For points p of the line c it compares
  lam*(p) - U(p+ic)   lam*(p) = least lambda for which the component of {U < lambda} containing p + ic meets
                      both boundary lines (grid, 3 periodic copies): the minimax crossing level from p
  t_ref(p)            least t with  A <= 2t  at every grid point of the closed lower half-band within |x-p| <= X
                      where U >= U(p+ic) + t  (a superset of the level points of the barrier condition (B)), and
                      U <= U(p+ic) + t on L within |x-p| <= X  (condition (B-L))
  t_crude(p)          max( sup_{H- , |x-p|<=X} A / 2 ,  sup_{L, |x-p|<=X} U - U(p+ic) )
TSP predicts  lam*(p) - U(p+ic) <= t_ref(p) <= t_crude(p)  (up to the eps of the barrier, here h = 0).
Also: the laminar tilt pi n c w / al for the lattice configuration.
Usage: nice -n 10 python3 -I r12_g3_tsp_check.py [L]
"""
import sys, os, time
import numpy as np
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from r12_gpot import grid_U, replicate, rows

al, c = 1.0, 0.3

def comp_level(Ug, i0, j0, ntile=3, tol=1e-3):
    """least lambda such that the component of {Ug < lambda} containing (row i0, column j0 of the middle copy)
    meets the first and the last row"""
    W = np.tile(Ug, (1, ntile)); W = np.where(np.isfinite(W), W, 1e300)
    nx = Ug.shape[1]; jj = j0 + nx
    lo = W[i0, jj]; hi = np.max(W[W < 1e299])
    def ok(lam):
        lab, _ = ndimage.label(W < lam)
        k = lab[i0, jj]
        return k != 0 and (k in lab[0]) and (k in lab[-1])
    if not ok(hi): return np.inf
    for _ in range(60):
        if hi - lo < tol: break
        mid = 0.5 * (lo + hi)
        if ok(mid): hi = mid
        else: lo = mid
    return hi

def run(name, gam, vz, P, L, npts=40, X=2.5):
    n = L / (2 * np.pi)
    G, Wz = replicate(gam, vz, P, 3)
    nx = int(np.ceil(6 * n * P)); x = np.linspace(0, P, nx, endpoint=False)
    sB = np.linspace(-(al - c) * 0.998, (al - c) * 0.998, 121)          # symmetric offsets about c inside B
    zl = np.unique(np.round(vz - c, 9))
    extra = np.concatenate([[z + d, -(z + d)] for z in zl for d in (-4e-3, -1e-3, 0, 1e-3, 4e-3)])
    sB = np.unique(np.r_[sB, extra]); sB = sB[np.abs(sB) < (al - c) * 0.999]
    vB = c + sB                                                        # rows of B, symmetric about c
    vL = np.linspace(-al * 0.998, 2 * c - al, 25)[:-1]                 # rows of L
    V = np.r_[vL, vB]
    Ug = grid_U(x, V, G, Wz, al)
    nL = len(vL)
    UB = Ug[nL:]
    A = UB - UB[::-1]                                                   # U(c+s) - U(c-s) ; rows with s<0 are H-
    lower = sB < 0
    ic = nL + np.argmin(np.abs(sB))
    Uc = Ug[ic]
    # points p: local minima of U on the line c (contact-like), at most npts of them, plus a coarse grid
    fin = np.isfinite(Uc)
    loc = [j for j in range(nx) if fin[j] and Uc[j] <= Uc[(j - 1) % nx] and Uc[j] <= Uc[(j + 1) % nx]]
    js = sorted(loc, key=lambda j: Uc[j])[:npts // 2] + list(range(0, nx, max(1, nx // (npts // 2))))
    js = [j for j in js if fin[j]]
    out = []
    for j in js:
        lam = comp_level(Ug, ic, j)
        dxs = np.minimum(np.abs(x - x[j]), P - np.abs(x - x[j]))
        win = dxs <= X
        Ap = A[lower][:, win]; Up = UB[lower][:, win]
        Ap = np.where(np.isfinite(Ap), Ap, -np.inf); Up = np.where(np.isfinite(Up), Up, np.inf)
        supL = np.max(np.where(np.isfinite(Ug[:nL][:, win]), Ug[:nL][:, win], -np.inf))
        t_crude = max(np.max(Ap) / 2, supL - Uc[j], 0.0)
        # t_ref: smallest t with max{A : U >= Uc + t} <= 2t and supL <= Uc + t; scan t on a grid
        ts = np.linspace(0, t_crude, 401)
        t_ref = t_crude
        for t in ts:
            m = Up >= Uc[j] + t
            amax = np.max(Ap[m]) if m.any() else -np.inf
            if amax <= 2 * t and supL <= Uc[j] + t:
                t_ref = t; break
        out.append((x[j], Uc[j], lam - Uc[j], t_ref, t_crude))
    out = np.array(out)
    ok_ref = np.all(out[:, 2] <= out[:, 3] + 2e-2); ok_cr = np.all(out[:, 3] <= out[:, 4] + 1e-9)
    print(f"{name:22s} L={L:4.0f} n={n:5.2f} points={len(out):3d} | max(lam*-U)={out[:,2].max():7.3f} "
          f"min(lam*-U)={out[:,2].min():7.3f} | max t_ref={out[:,3].max():7.3f} | max t_crude={out[:,4].max():7.3f} "
          f"| lam*-U <= t_ref everywhere: {ok_ref} | worst slack t_ref-(lam*-U) = {np.min(out[:,3]-out[:,2]):+.3f}")
    i = np.argmin(out[:, 1])
    print(f"   at the global minimum of U on the line c: U={out[i,1]:.3f}, lam*-U={out[i,2]:.3f}, t_ref={out[i,3]:.3f}, t_crude={out[i,4]:.3f}")
    sys.stdout.flush()
    return out

if __name__ == '__main__':
    L = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    n = L / (2 * np.pi)
    rng = np.random.default_rng(7)
    # (i) lattice pairs c +- 0.5
    w = 0.5; P = 4.0
    g1, v1 = rows(0, P, n / 2, c + w); g2, v2 = rows(0, P, n / 2, c - w)
    t0 = time.time()
    run("lattice pairs w=0.5", np.r_[g1, g2], np.r_[v1, v2], P, L)
    print(f"   laminar tilt pi n c w/al = {np.pi*n*c*w/al:.3f} (minus log 2 = {np.pi*n*c*w/al - np.log(2):.3f}); "
          f"crude laminar pi n c (al-c)/al = {np.pi*n*c*(al-c)/al:.3f}")
    # (ii) random symmetric pairs about c, depths uniform in [0, 1/2]
    P = 4.0; k = int(round(n * P / 2))
    g = np.sort(rng.uniform(0, P, k)); ww = rng.uniform(0, 0.5, k)
    run("random pairs", np.r_[g, g], np.r_[c + ww, c - ww], P, L)
    # (iii) step: pairs at c +- 1/2 on half the period, on-line on the other half
    gs = (np.arange(2 * k) + 0.5) * P / (2 * k); wst = np.where(gs < P / 2, 0.5, 0.0)
    keep = np.r_[np.ones(2 * k, bool)]
    gS = np.r_[gs[wst > 0], gs[wst > 0], gs[wst == 0][::1]]
    vS = np.r_[c + wst[wst > 0], c - wst[wst > 0], np.full((wst == 0).sum(), c)]
    run("step pairs|on-line", gS, vS, P, L)
    print(f"   total time {time.time()-t0:.1f}s")
