"""Theorem SP check [N]: in (Z2)-symmetric configurations the minimax crossing level pi* (grid bottleneck over
crossings from the axis to the top line, in 3 periodic copies) equals min_axis U; without the symmetry
(a != 1/2: zeros symmetric about Im = c, strip symmetric about 0) pi* exceeds min over the line c of U.
Also reports the best straight value min_x sup_v U(x, v)."""
import numpy as np, sys, time
sys.path.insert(0, '.')
from r10_pot import grid_U, replicate, vgrid, bottleneck
al = 1.0
def run(name, gam, vz, P, c=0.0, nx=900, nper=8):
    G, W = replicate(gam, vz, P, nper)
    x = np.linspace(0, P, nx, endpoint=False)
    Vfull = np.unique(np.concatenate([-vgrid(vz, al, 70)[::-1], vgrid(vz, al, 70), [c]]))
    Vfull = Vfull[np.abs(Vfull) < al]
    Ug = grid_U(x, Vfull, G, W, al)
    ic = np.argmin(np.abs(Vfull - c))
    Ac = Ug[ic]; Acmin = np.min(Ac[np.isfinite(Ac)])
    # full crossings bottom -> top (no symmetry assumed): rows ordered by v
    pi_full = bottleneck(Ug)
    straight = np.min(Ug.max(0))
    print(f"{name:28s} c={c:4.2f} | min_line_c U {Acmin:9.3f} | pi* (crossing) {pi_full:9.3f} | pi* - min {pi_full-Acmin:8.4f} "
          f"| best straight {straight:9.3f} (excess {straight-Acmin:8.4f})", flush=True)
rng = np.random.default_rng(11)
L = 60.; n = L / (2 * np.pi); P = 4.0
k = int(round(n * P / 2))
g = np.sort(rng.uniform(0, P, k)); w = rng.uniform(0, 0.5, k)
run("sym random pairs", np.r_[g, g], np.r_[w, -w], P)
gs = (np.arange(k) + 0.5) * P / k; ws = np.where(gs < P / 2, 0.5, 0.0)
run("sym step (pairs | on-line)", np.r_[gs, gs], np.r_[ws, -ws], P)
from r10_dip_refine import config
gd, vd, m, rem = config(L, 0.4, 0.5, 3.2, P=3.0)
run("sym well+guard (f=3.2)", gd + 1.5, vd, 3.0)
for c in (0.3,):
    run("a!=1/2 random pairs c+-w", np.r_[g, g], np.r_[c + w, c - w] * 0.999 / max(1, (c + 0.5) / 0.999), P, c=c)
    run("a!=1/2 step c+-w", np.r_[gs, gs], np.r_[c + ws, c - ws] * 0.999 / max(1, (c + 0.5) / 0.999), P, c=c)
gA = np.sort(rng.uniform(0, P, 2 * k)); vA = rng.uniform(-0.6, 0.6, 2 * k)
run("no symmetry (random)", gA, vA, P)
