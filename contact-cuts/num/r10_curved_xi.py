"""B3' check [N]: the wide-strip idempotent Xi_K with a CURVED (polygonal) cut.
alpha = 1, eta0 = 0.2 (alpha'' = 1.2).  Xi_K(z) = 1_R(z) - B''(z)[I_2(z) - I_1(z)],
I_i(z) = (1/2 pi i) int_{Gamma_i} kt''(w - z)/B''(w) dw  (Gamma_i oriented upwards), kt''(u) = s''/sinh(s'' u).
Config (a = 1/2, (Z2)-symmetric): on-line zeros spaced 0.25 on [-8, 8] except the hole |x| < 0.45,
a triple off-line pair ('guard') at (0, +-0.5), and 20 random off-line pairs with |x| > 1.
Gamma_1: vertical at t1 = -4.0.  Gamma_2: polygon through the axis at x = 0 that goes round the guard
on its right: (0,-1.2)->(0,-0.72)->(0.22,-0.72)->(0.22,-0.28)->(0,-0.28)->(0,0.28)->(0.22,0.28)->(0.22,0.72)->(0,0.72)->(0,1.2).
Gamma_2': the same endpoints, round the guard on the right at distance 0.32 (same zero partition).
Checks: (1) interpolation at every zero; (2) continuity across Gamma_2 (holomorphy, B3.1(a')); (3) Gamma_2 and
Gamma_2' give the same Xi_K (homotopy invariance); (4) line-0 size |Xi_K - 1_R| against the curved bracket
e^{Qhat(Gamma)} vs the vertical cuts t = 0.22 (same K) whose bracket e^{Qhat(t)} is large."""
import numpy as np
al = 1.0; eta0 = 0.2; a2 = al + eta0; s2 = np.pi / (4 * a2)
rng = np.random.default_rng(7)
xs = np.arange(-8, 8.0001, 0.25) + 0.125
xs = xs[np.abs(xs) > 0.45]
zg = list(xs); zv = [0.0] * len(xs)
for _ in range(3): zg += [0.0, 0.0]; zv += [0.5, -0.5]
for _ in range(20):
    x = rng.uniform(1, 7) * rng.choice([-1, 1]); w = rng.uniform(0.05, 0.5)
    zg += [x, x]; zv += [w, -w]
zg = np.array(zg); zv = np.array(zv)
zeta = zg - 1j * 0 + 1j * zv            # strip coordinate gamma + i v  (we use v = Im zeta directly)

def logb2(z):
    """sum_m log b''_m(z) (complex, branch-consistent per factor), b''_m = sinh(s2(z - zm))/cosh(s2(z - conj zm))."""
    z = np.atleast_1d(z)[:, None]
    a = s2 * (z - zeta[None, :]); b = s2 * (z - np.conj(zeta)[None, :])
    out = np.where(a.real >= 0,
                   (a - b) + np.log(1 - np.exp(-2 * a)) - np.log(1 + np.exp(-2 * b)),
                   (b - a) + np.log(np.exp(2 * a) - 1) - np.log(1 + np.exp(2 * b)) + 0j)
    return out.sum(1)

def kt(u): return s2 / np.sinh(s2 * u)

def poly_nodes(P, nq=400):
    gx, gw = np.polynomial.legendre.leggauss(nq)
    W, D = [], []
    for p, q in zip(P[:-1], P[1:]):
        p = complex(*p); q = complex(*q)
        W.append((p + q) / 2 + (q - p) / 2 * gx); D.append((q - p) / 2 * gw)
    return np.concatenate(W), np.concatenate(D)

def I_gamma(z, P):
    """Cauchy-type integral with singularity subtraction: kt(u) = 1/u + r(u);
    int f(w)/(w-z) dw = int (f(w)-f(z))/(w-z) dw + f(z) * sum_seg Log((q-z)/(p-z)),  f = 1/B''."""
    W, D = poly_nodes(P)
    fW = np.exp(-logb2(W))
    z = np.atleast_1d(z); fz = np.exp(-logb2(z))
    out = []
    for zz, fzz in zip(z, fz):
        u = W - zz
        r = kt(u) - 1 / u
        val = np.sum((r * fW + (fW - fzz) / u) * D)
        lg = sum(np.log((complex(*q) - zz) / (complex(*p) - zz)) for p, q in zip(P[:-1], P[1:]))
        out.append((val + fzz * lg) / (2j * np.pi))
    return np.array(out), None

def left_of(z, P):
    """z left of the crossing polygon P: the rightward horizontal ray from z crosses P an odd number of times."""
    z = np.atleast_1d(z); cnt = np.zeros(len(z), int)
    for p, q in zip(P[:-1], P[1:]):
        (x1, y1), (x2, y2) = p, q
        if y1 == y2: continue
        lo, hi = min(y1, y2), max(y1, y2)
        t = (z.imag - y1) / (y2 - y1); xc = x1 + t * (x2 - x1)
        cnt += ((z.imag >= lo) & (z.imag < hi) & (xc > z.real)).astype(int)
    return cnt % 2 == 1

# choose t1 near -4 minimising the vertical max of U'' (a good vertical cut for Gamma_1)
_cand = np.arange(-7.0, -2.0, 0.005)
def _U2(z):
    z = np.atleast_1d(z)[:, None]; X = s2 * (z.real - zg[None, :])
    return -0.5 * np.sum(np.log((np.sinh(X)**2 + np.sin(s2*(z.imag - zv[None,:]))**2)/(np.sinh(X)**2 + np.cos(s2*(z.imag + zv[None,:]))**2)), 1)
_mu = [np.max(_U2(c + 1j*np.linspace(-a2*0.999, a2*0.999, 241))) for c in _cand]
t1 = float(_cand[int(np.argmin(_mu))])
print(f"t1 = {t1:.3f} (best vertical cut in [-7,-2]); nearest zero height {np.min(np.abs(zg - t1)):.3f}")
G1 = [(t1, -a2), (t1, a2)]
G2 = [(0, -a2), (0, -0.72), (0.22, -0.72), (0.22, -0.28), (0, -0.28), (0, 0.28), (0.22, 0.28), (0.22, 0.72), (0, 0.72), (0, a2)]
G2b = [(0, -a2), (0, -0.82), (0.32, -0.82), (0.32, -0.18), (0, -0.18), (0, 0.18), (0.32, 0.18), (0.32, 0.82), (0, 0.82), (0, a2)]
V2 = [(0.22, -a2), (0.22, a2)]          # vertical cut with the same zero partition (hole has no axis zeros in (0,0.22))

def Xi(z, P1, P2):
    I1, _ = I_gamma(z, P1); I2, _ = I_gamma(z, P2)
    ind = (np.atleast_1d(z).real > P1[0][0]) & left_of(z, P2)
    return ind.astype(float) - np.exp(logb2(z)) * (I2 - I1), ind

# (1) interpolation (evaluate a hair away from each zero along the real direction: Xi is continuous there)
zz = zeta + 1e-7
X, ind = Xi(zz, G1, G2)
err_in = np.max(np.abs(X[ind] - 1)); err_out = np.max(np.abs(X[~ind]))
print(f"(1) interpolation: max|Xi-1| on K ({ind.sum()} zeros) = {err_in:.2e};  max|Xi| off K = {err_out:.2e}")
# (2) continuity across Gamma_2 of the Gamma_2-part J(z) = 1_{left of Gamma_2}(z) - B''(z) I_2(z)
#     (the Gamma_1-part is smooth there); the one-sided difference must be O(offset).
for off in (1e-3, 1e-4):
    pts = []
    for p, q in zip(G2[1:-2], G2[2:-1]):
        p = complex(*p); q = complex(*q); m = (p + q) / 2; nrm = 1j * (q - p) / abs(q - p)
        pts += [m + off * nrm, m - off * nrm]
    pts = np.array(pts); I2p, _ = I_gamma(pts, G2)
    J = left_of(pts, G2).astype(float) - np.exp(logb2(pts)) * I2p
    jumps = np.abs(J[0::2] - J[1::2])
    print(f"(2) offset {off:.0e}: max |J(+) - J(-)| across the 7 inner segments of Gamma_2 = {jumps.max():.2e}"
          f"  (the indicator alone jumps by 1; |J| up to {np.abs(J).max():.2f})")
# (3) homotopy invariance: Gamma_2 vs Gamma_2'
test = np.array([-2 + 0.3j, -1 + 0j, -0.3 - 0.6j, 0.6 + 0.1j, 1.5 - 0.4j, 3 + 0.9j, 0.1 + 0.95j])
Xa, _ = Xi(test, G1, G2); Xb, _ = Xi(test, G1, G2b)
print(f"(3) Gamma_2 vs Gamma_2' (same endpoints, same K): max |difference| = {np.max(np.abs(Xa - Xb)):.2e} at 7 test points")
Xv, _ = Xi(test, G1, V2)
print(f"    Gamma_2 vs vertical cut at 0.22 (same K, other endpoints): max |difference| = {np.max(np.abs(Xa - Xv)):.2e}"
      f"  (|B''| at the points: {np.abs(np.exp(logb2(test))).max():.2e})")
# (4) sizes: mu(Gamma) = sup_Gamma U'', and Xi - 1_R on the axis
def U2(z): return -np.real(logb2(z))
Wc, _ = poly_nodes(G2, 200); Wv, _ = poly_nodes(V2, 200); W1, _ = poly_nodes(G1, 200)
mu_c, mu_v, mu_1 = U2(Wc).max(), U2(Wv).max(), U2(W1).max()
y = np.linspace(-3, 3, 601) + 1e-6
Xl, indl = Xi(y + 0j, G1, G2); Xvl, _ = Xi(y + 0j, G1, V2)
Ay = U2(y + 0j)
print(f"(4) mu(Gamma_2) = {mu_c:.3f};  mu(vertical 0.22) = {mu_v:.3f};  mu(Gamma_1) = {mu_1:.3f};  axis U'' min near 0: {Ay[np.abs(y)<0.45].min():.3f}")
near = np.abs(y) < 1.5
print(f"    sup_(|y|<1.5) |Xi - 1_R| on the axis: curved {np.max(np.abs(Xl - indl)[near]):.3e}; vertical-cut representation {np.max(np.abs(Xvl - (y > t1) * (y < 0.22))[near]):.3e}")
for d in (0.5, 1.0, 2.0):
    sel = np.abs(np.abs(y) - d) < 0.05
    print(f"    decay: |y| ~ {d}:  max|Xi - 1_R| = {np.max(np.abs(Xl - indl)[sel]):.3e}")
print(f"    B3-type brackets e^(mu - min_axis U''):  curved {np.exp(mu_c - Ay[np.abs(y)<0.45].min()):.3e}   vertical {np.exp(mu_v - Ay[np.abs(y)<0.45].min()):.3e}")
