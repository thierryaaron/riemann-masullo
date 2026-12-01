"""Independent check of the well+guard family with the SCOUT's pipeline (gapO_bestcut.analyse, unchanged):
non-periodic configuration on [-35, 35], period 3, hole H, m-fold guard pair at +-w over each hole centre."""
import numpy as np, sys, time
sys.path.insert(0, '.')
import gapO_bestcut as G
def wellguard(Lf, H=0.4, w=0.5, f=3.2, P=3.0, Hspan=70):
    n = Lf / (2 * np.pi)
    xs = (np.arange(int(round(n * Hspan))) + 0.5) / n - Hspan / 2
    centres = np.arange(-Hspan / 2 + P / 2, Hspan / 2, P)
    d = np.min(np.abs(xs[:, None] - centres[None, :]), axis=1)
    keep = d > H / 2
    rem = int(round(np.sum(~keep) / len(centres)))
    m = max(1, int(round(f * rem / 2)))
    g = np.concatenate([xs[keep], np.repeat(centres, m)])
    v = np.concatenate([np.zeros(keep.sum()), np.full(len(centres) * m, w)])
    return G.pairs(g[v > 0], v[v > 0]), (xs[keep], m, rem)
for Lf in [float(a) for a in sys.argv[1:]] or [240.]:
    (gp, vp), (onl, m, rem) = wellguard(Lf)
    gam = np.concatenate([gp, onl]); vz = np.concatenate([vp, np.zeros(len(onl))]); o = np.argsort(gam)
    t0 = time.time()
    r = G.analyse(gam[o], vz[o], 0.15, W=8.0, twin=(-12, 12), ywin=(-20, 20))
    print(f"well+guard (scout pipeline) L={Lf:4.0f} m={m} removed/hole={rem} | mean q/L {r['mean']/Lf:6.3f} | min q/L {r['min']/Lf:7.5f} "
          f"(min q = {r['min']:.4f}) | q(t*)/L {r['qstar']/Lf:7.5f} | worst 8-win best q/L {r['worstwin']/Lf:7.5f} | {time.time()-t0:4.1f}s", flush=True)
