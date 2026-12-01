"""Round-2 scout, BS-G1 at a != 1/2 (U6 territory): evaluation line c, zeros symmetric about Im zeta = c
(pairs c +- w, |c +- w| < alpha = 1). Heuristic: the 1D potential of a pair is tilted on (c-w, c+w) with
slope -n pi c/alpha, so off-line zeros cost ~ pi |c| w / alpha each even at the best cut."""
import numpy as np, sys, time
sys.path.insert(0, '.')
import gapO_bestcut as G
def cfg(name, Lf, c, H=70, seed=0, P=6.0):
    h = 2*np.pi/Lf; rng = np.random.default_rng(seed)
    g = (np.arange(-int(H/(2*h)), int(H/(2*h))+1) + 0.5)*2*h
    if name == 'online': w = np.zeros_like(g)
    elif name == 'rand': g = g + rng.uniform(-0.3, 0.3, len(g))*h; w = rng.uniform(0, 0.5, len(g))
    elif name == 'all-half': w = np.full_like(g, 0.5)
    elif name == 'steps': w = np.where(np.mod(g, P) < P/2, 0.5, 0.0)
    gam = np.concatenate([g, g]); vz = np.concatenate([c + w, c - w])
    keep = np.abs(vz) < 0.999
    o = np.argsort(gam[keep]); return gam[keep][o], vz[keep][o]
if __name__ == "__main__":
    Lf = float(sys.argv[1]) if len(sys.argv) > 1 else 40.
    for c in (0.3, 0.45):
        for name in ('online', 'rand', 'all-half', 'steps'):
            gam, vz = cfg(name, Lf, c); t0 = time.time()
            r = G.analyse(gam, vz, 0.15, W=8.0, c=c)
            pred = {'online': 0, 'rand': 0.25, 'all-half': 0.5, 'steps': 0.25}[name] * c / 1.0 / 2   # (1/2pi)*pi*c*avg w/alpha
            print(f"c={c:4.2f} {name:9s} L={Lf:4.0f} | mean q/L {r['mean']/Lf:6.3f} | min q/L {r['min']/Lf:6.3f} | "
                  f"q(t*)/L {r['qstar']/Lf:6.3f} | worst 8-win best {r['worstwin']/Lf:6.3f} | macroscopic tilt pred {pred:5.3f} | {time.time()-t0:4.1f}s", flush=True)
