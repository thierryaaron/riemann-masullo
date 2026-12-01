"""Full rows (Gaussian test, tau-side FFT) vs the linearised sqrt(k0)|M'(gamma)| Phi on a screened cluster:
pair {+-h/2} with the perfect screen at scale d, inside the integers with |t| >= 1."""
import numpy as np
from lib import Conf, rows_gaussian_test, k0, dMgauss
s = 2.5; mu, nu = 1.912836, 12.637818
for h, d in ((1e-3, 1e-2), (3e-4, 4e-3)):
    for shape in ("perfect", "none"):
        cl = [-h / 2, h / 2] + ([f * d for f in (1, -1, mu, -mu, nu, -nu)] if shape == "perfect" else [])
        lat = [x for x in range(-10, 11) if abs(x) >= 1]
        t = np.sort(np.array(cl + lat, float))
        idx = [int(np.argmin(np.abs(t - c))) for c in cl]
        cf = Conf(t, s)
        ph = np.array([cf.phi(i)[0] for i in idx])
        b, tl = rows_gaussian_test(t, s, idx, y0=1.0, sg=0.2, X=60.0 / h)
        lin = np.sqrt(k0(s / 2)) * np.abs(dMgauss(t[idx], 1.0, 0.2)) * ph
        print(f"h={h:.0e} d={d:.0e} screen={shape:7s}: max row {b.max():8.4f}, max linearised {lin.max():8.4f}, "
              f"row/lin range {np.min(b/lin):.3f}-{np.max(b/lin):.3f}, pair rows {b[0]:.4f} {b[1]:.4f}, tail {tl.max():.1e}", flush=True)
