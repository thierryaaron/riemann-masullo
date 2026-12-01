# Round 9, Gap B: the wide-strip idempotent Xi (Theorem B3).
#
# Zeros zeta_p = gamma_p - i b_p in the closed strip |Im| <= alpha (b_p = offset, |b_p| <= alpha).
# Wide strip S'' = {|Im| < alpha'' = alpha + eta0}.  b''_q(z) = sinh(pi(z - z_q)/4a'')/cosh(pi(z - conj z_q)/4a'').
# Xi(z) = sum_{p in K} c_p(z) B''_{!=p}(z)/B''_{!=p}(z_p),  c_p(z) = cos(pi Im z_p/2a'')/cosh(pi(z - conj z_p)/4a'')
#      = -B''(z) sum_{p in K} Res_{w=z_p}[ k''(w - z)/B''(w) ]   (simple zeros; k''(u) = (pi/4a'')/sinh(pi u/4a'')).
# Claims tested:
#  (i)   Xi(z_p) = 1 (p in K), 0 (p not in K)  [and Xi' at a double zero, see part C];
#  (ii)  sup_{|Im| <= alpha + eta0/2} |Xi| <= C log * (1 + e^{mu(t1)} + e^{mu(t2)}),  mu(t) = -min_v Phi''(t + i v);
#  (iii) sup_{dS}|Xi|, |Xi'| stay bounded as the depth delta of zeros next to the cut -> 0 (boundary zeros included);
#  (iv)  the true order-2 projection norm ||Pi_K||_{W^2_max} (Gram matrices, arb) is <= sqrt2 (sup|Xi| + sup|Xi'|);
#  (v)   contour formula cross-check of the residue sum at a few points.
import sys, numpy as np, mpmath as mp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import kls  # patches kl.kernel with the 'maxs2' closed forms (boundary zeros allowed)
from kl import Lam

alpha = 1.0

def make_zeros(delta, d_in=0.2, d_out=0.25, t2=3.0, pair_side='opp'):
    rng = np.random.default_rng(7)
    g = np.arange(-12.0, 12.01, 0.5) + rng.uniform(-0.12, 0.12, 49)
    b = rng.uniform(-0.6, 0.6, 49) * alpha
    b[::3] = 0.0                        # some centre-line zeros
    keep = np.abs(g - t2) > 0.4         # clear a window around the right cut
    g, b = g[keep], b[keep]
    bb = alpha - delta
    # two shallow zeros next to the right cut: one inside K, one outside
    g = np.concatenate([g, [t2 - d_in, t2 + d_out]])
    b = np.concatenate([b, [bb, (-bb if pair_side == 'opp' else bb)]])
    # two more shallow zeros near the left cut t1 = -3.05 and one deep in the cluster
    g = np.concatenate([g, [-3.05 + 0.3, -3.05 - 0.35, 0.77]])
    b = np.concatenate([b, [-bb, bb, bb]])
    o = np.argsort(g); return g[o], b[o]

def zeta(g, b): return g - 1j * b

def logb2(z, zq, a2):
    return np.log(np.sinh(np.pi * (z - zq) / (4 * a2))) - np.log(np.cosh(np.pi * (z - np.conj(zq)) / (4 * a2)))

def Xi(z, Z, inK, a2):
    """residue form, double precision; returns value and the largest |term| (cancellation scale)."""
    z = np.atleast_1d(z).astype(complex)
    out = np.zeros_like(z); big = np.zeros(z.shape)
    for p in np.where(inK)[0]:
        others = np.delete(Z, p)
        lnum = np.zeros_like(z)
        for zq in others: lnum += logb2(z, zq, a2)
        lden = sum(logb2(Z[p], zq, a2) for zq in others)
        cp = np.cos(np.pi * Z[p].imag / (2 * a2)) / np.cosh(np.pi * (z - np.conj(Z[p])) / (4 * a2))
        term = cp * np.exp(lnum - lden)
        out += term; big = np.maximum(big, np.abs(term))
    return out, big

def Phi2(t, v, Z, a2):
    z = t + 1j * v
    return sum(np.real(logb2(z, zq, a2)) for zq in Z)

def mu(t, Z, a2, nv=4001):
    v = np.linspace(-a2 * 0.999, a2 * 0.999, nv)
    return float(-np.min(Phi2(t, v, Z, a2)))

def dXi(z0, Z, inK, a2, r):
    th = np.linspace(0, 2 * np.pi, 64, endpoint=False); w = z0 + r * np.exp(1j * th)
    f, _ = Xi(w, Z, inK, a2)
    return np.mean(f * np.exp(-1j * th)) / r        # Cauchy: f'(z0) = (1/2pi i) oint f/(w-z0)^2

def contour_Xi(z0, Z, inK, t1, t2, a2):
    """Xi(z0) = 1_R(z0) - B''(z0) (1/2 pi i) oint_{dR''} k''(w - z0)/B''(w) dw  (mpmath quadrature)."""
    mp.mp.dps = 30
    kk = lambda u: (mp.pi / (4 * a2)) / mp.sinh(mp.pi * u / (4 * a2))
    def Bpp(w):
        r = mp.mpc(1)
        for zq in Z:
            zq = mp.mpc(zq.real, zq.imag)
            r *= mp.sinh(mp.pi * (w - zq) / (4 * a2)) / mp.cosh(mp.pi * (w - mp.conj(zq)) / (4 * a2))
        return r
    z0 = mp.mpc(z0.real, z0.imag)
    f = lambda w: kk(w - z0) / Bpp(w)
    I = 0
    I += mp.quad(lambda x: f(mp.mpc(x, -a2)), [t1, t2])                       # bottom, left->right
    I += mp.quad(lambda v: f(mp.mpc(t2, v)) * 1j, [-a2, -1, 0, 1, a2])           # right side, up
    I += mp.quad(lambda x: f(mp.mpc(x, a2)), [t2, t1])                         # top, right->left
    I += mp.quad(lambda v: f(mp.mpc(t1, v)) * 1j, [a2, 1, 0, -1, -a2])           # left side, down
    ind = 1 if (t1 < z0.real < t2) else 0
    return complex(ind - Bpp(z0) * I / (2j * mp.pi))

def run(eta0, deltas, t1=-3.05, t2=3.0, pair_side='opp', do_gram=True, d_in=0.2, d_out=0.25):
    a2 = alpha + eta0
    print(f"\n=== eta0 = {eta0}, alpha'' = {a2}, cuts ({t1}, {t2}), shallow pair at t2-{d_in}, t2+{d_out} ({pair_side} boundary lines) ===")
    print(" delta  | max|Xi(z_p)-1_K| | sup_{S'''}|Xi| | sup_dS|Xi| | sup_dS|Xi'| | mu(t1)  mu(t2) | ratio sup/(1+e^mu1+e^mu2) | max term | ||Pi_K||_max2 | sqrt2(sup|Xi|+sup|Xi'|)")
    rows = []
    for dl in deltas:
        g, b = make_zeros(dl, d_in=d_in, d_out=d_out, t2=t2, pair_side=pair_side); Z = zeta(g, b)
        inK = (g > t1) & (g < t2)
        vz, _ = Xi(Z, Z, inK, a2)
        err = float(np.max(np.abs(vz - inK.astype(float))))
        ys = np.arange(-16.0, 16.0, 0.0371) + 0.0013
        supS3 = 0.0; supbig = 0.0
        for v in np.linspace(-(alpha + eta0 / 2), alpha + eta0 / 2, 13):
            f, big = Xi(ys + 1j * v, Z, inK, a2); supS3 = max(supS3, np.max(np.abs(f))); supbig = max(supbig, np.max(big))
        supdS = 0.0; supd1 = 0.0
        for v in (-alpha, alpha):
            f, _ = Xi(ys + 1j * v, Z, inK, a2); supdS = max(supdS, np.max(np.abs(f)))
            for y in ys[::3]:
                supd1 = max(supd1, abs(dXi(y + 1j * v, Z, inK, a2, eta0 / 4)))
        m1, m2 = mu(t1, Z, a2), mu(t2, Z, a2)
        ratio = supS3 / (1 + np.exp(m1) + np.exp(m2))
        nrm = np.nan
        if do_gram:
            J = np.arange(len(g)); K = np.where(inK)[0]
            L = Lam(alpha, g, b, weight='maxs2', prec=200).prepare(J)
            nrm = L.lamK(K, which='P')
        bound = np.sqrt(2) * (supdS + supd1)
        print(f" {dl:7.1e} | {err:9.2e} | {supS3:8.3f} | {supdS:8.3f} | {supd1:8.3f} | {m1:6.3f} {m2:6.3f} | {ratio:6.3f} | {supbig:9.3e} | {nrm:8.4f} | {bound:8.3f}", flush=True)
        rows.append((dl, err, supS3, supdS, supd1, m1, m2, nrm, bound))
    return rows, (g, b, Z, inK, a2)

if __name__ == '__main__':
    deltas = [0.5, 0.2, 0.05, 1e-2, 1e-4, 1e-8, 0.0]
    rowsA, last = run(0.3, deltas)
    # contour cross-check on the last configuration (delta = 0: boundary zeros)
    g, b, Z, inK, a2 = last
    print("\ncontour-formula cross-check (delta = 0, eta0 = 0.3):")
    for z0 in (0.31 + 0.2j, 2.71 - 0.95j, 3.62 + 1.0j, -5.03 + 0.1j, 10.2 - 1.1j):
        xr, _ = Xi(np.array([z0]), Z, inK, a2); xc = contour_Xi(z0, Z, inK, -3.05, 3.0, a2)
        print(f"  z = {z0}: residue form {xr[0]:.10f}, contour form {xc:.10f}, |diff| = {abs(xr[0]-xc):.2e}")
    run(0.15, [0.2, 1e-3, 0.0])
    # same-side pair (both shallow zeros on the same boundary line, straddling the cut): bound must track the true blow-up
    print("\n--- straddling boundary pair on the SAME line, distance 2d across the cut, delta = 0 ---")
    for d in (0.25, 0.1, 0.04, 0.016):
        run(0.3, [0.0], pair_side='same', d_in=d, d_out=d)
