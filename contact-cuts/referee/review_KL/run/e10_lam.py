"""Exact lambda for door configurations: cluster between two best vertical cuts vs between two region (maximin) cuts."""
import sys, time, numpy as np
import e10_region as E, e10_doors as Dr
from kl import Lam
alpha = 1.0
def run(L, k, M):
    t0 = time.time(); Dd = 2.5*M
    g, b, Delta = Dr.config(L, k, M, Dd)
    n = L/(2*np.pi); vs = np.linspace(-0.97, 0.97, 195)
    cuts = {}
    for side, (lo, hi) in (('L', (-1.5*M - 1, Dd + 1.5*M + 1)), ('R', (Dd + 1.5*M + 1 + 2.0, Dd + 1.5*M + 1 + 2.0 + (Dd + 3*M + 2)))):
        if side == 'R':   # second door pair shifted: reuse geometry by mirroring the window to the right lattice-free region
            pass
    # left cut: door window; right cut: plain window far right inside the column region
    xsL = np.linspace(-1.5*M - 1, Dd + 1.5*M + 1, int((Dd + 3*M + 2)*n*20) + 1)
    xsR = np.linspace(5.0, 7.0, int(2*n*20) + 1)
    out = {}
    for side, xs in (('L', xsL), ('R', xsR)):
        P = E.phi_grid(g, b, xs, vs); mv = P.min(axis=0); j = int(np.argmax(mv)); thr, mask = E.widest_path(P)
        out[side] = dict(tv=xs[j], mv=mv[j], thr=thr, mask=mask, xs=xs)
    Kv = np.where((g > out['L']['tv']) & (g < out['R']['tv']))[0]
    lL = E.left_of(out['L']['mask'], out['L']['xs'], vs, g, b); lR = E.left_of(out['R']['mask'], out['R']['xs'], vs, g, b)
    Kr = np.where((~lL) & lR)[0]
    J = np.where((g > xsL[0] - 1.0) & (g < xsR[-1] + 1.0))[0]
    m = Lam(alpha, g, b, weight='max').prepare(J)
    return (f"L={L} k={k} M={M}: vertical cuts at ({out['L']['tv']:.3f},{out['R']['tv']:.3f}) m=({out['L']['mv']:.2f},{out['R']['mv']:.2f}) |K|={len(Kv)} lam={m.lamK(Kv):.4g}"
            f" || region m*=({out['L']['thr']:.2f},{out['R']['thr']:.2f}) |K|={len(Kr)} lam={m.lamK(Kr):.4g}  |K diff|={len(set(Kv)^set(Kr))}  t={time.time()-t0:.0f}s")
if __name__ == "__main__":
    for L in [float(x) for x in sys.argv[1].split(",")]:
        for k in [int(x) for x in sys.argv[2].split(",")]:
            print(run(L, k, float(sys.argv[3])), flush=True)
