"""Round-2 scout, BS-G1 adversary: 'dips'.
On-line double zeros at density L/(2 pi); every P units a hole of length m*h (h = 2pi/L, so 2m zeros
removed: m on-line double zeros), and in its centre m off-line pairs at +-w, all at ONE height
(a zero of multiplicity m at gamma +- i w).  The line potential U_0 dips at the hole centre while the
vertical maximum is infinite there.  Heuristic prediction: best cut q ~ m(log(n/m) + c(w)) - kap*P/2
with n = L/(2 pi) zeros per unit height (so q/L <= 1/(2 pi e) ~ 0.0585 at m = n/e)."""
import numpy as np, sys, time
sys.path.insert(0, '.')
import gapO_bestcut as G

def dip_config(Lf, m, w, P, H=70, jitter=0.0, seed=0):
    h = 2 * np.pi / Lf; rng = np.random.default_rng(seed)
    g = (np.arange(-int(H / (2 * h)), int(H / (2 * h)) + 1) + 0.5) * 2 * h     # double on-line zeros
    centres = np.arange(-H / 2, H / 2 + 1e-9, P) + P / 2 * 0.37
    keep = np.ones(len(g), bool)
    for c0 in centres:
        idx = np.argsort(np.abs(g - c0))[:m]           # remove the m double zeros nearest the centre
        keep[idx] = False
    g = g[keep]; v = np.zeros_like(g)
    cg = np.repeat(centres, m) + jitter * rng.standard_normal(len(centres) * m) * h
    cv = np.full(len(cg), w)
    return G.pairs(np.concatenate([g, cg]), np.concatenate([v, cv]))

if __name__ == "__main__":
    Lf = float(sys.argv[1]) if len(sys.argv) > 1 else 40.
    n = Lf / (2 * np.pi)
    cases = [(0.37, 0.5, 2.0, 0.0), (0.37, 0.5, 6.0, 0.0), (0.37, 0.25, 2.0, 0.0), (0.37, 0.5, 2.0, 1.0),
             (0.2, 0.5, 2.0, 0.0), (0.6, 0.5, 2.0, 0.0), (0.37, 0.5, 1.0, 0.0)]
    for (frac, w, P, jit) in cases:
                    m = max(1, int(round(frac * n)))     # m pairs = 2m zeros; m/n is the hole length
                    gam, vz = dip_config(Lf, m, w, P, jitter=jit)
                    t0 = time.time()
                    r = G.analyse(gam, vz, 0.15, W=8.0)
                    print(f"dip L={Lf:4.0f} m={m:3d} (m/n={m/n:4.2f}) w={w:4.2f} P={P:4.1f} jit={jit:3.1f} | mean q/L {r['mean']/Lf:6.3f} | "
                          f"min q/L {r['min']/Lf:6.3f} | q(t*)/L {r['qstar']/Lf:6.3f} | worst 8-win best q/L {r['worstwin']/Lf:6.3f} "
                          f"| {time.time()-t0:4.1f}s", flush=True)
