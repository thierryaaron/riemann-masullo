"""BS22 check at L = 160 (finer vertical grid): best cut vs averaged cut, a = 1/2."""
import sys, time
sys.path.insert(0, '.')
import gapO_bestcut as G
Lf = 160.
for name, kw in [('sym-rand', {}), ('holes+off', dict(P=3.0, ell=0.6)), ('sym-steps', dict(P=4.0)), ('clumped-short', dict(P=2.0, ell=0.3))]:
    gam, vz = G.config(name, Lf, **kw); t0 = time.time()
    r = G.analyse(gam, vz, 0.15, W=8.0, nv=121, twin=(-12, 12), ywin=(-18, 18))
    print(f"{name:14s} {str(kw):24s} L={Lf:4.0f} | mean q/L {r['mean']/Lf:6.3f} | min q/L {r['min']/Lf:6.4f} | "
          f"q(t*)/L {r['qstar']/Lf:6.4f} | worst 8-win best q/L {r['worstwin']/Lf:6.4f} | {time.time()-t0:4.1f}s", flush=True)
