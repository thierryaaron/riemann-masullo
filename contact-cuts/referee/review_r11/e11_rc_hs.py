"""E11 referee, test A: the line-c restriction R_c of the cosh cluster projection, in M0 = H^2(S).

Finite zero sets in S = {|Im z| < alpha}, alpha = 1.  For a cluster K = zeros with t1 < Re < t2:
  Pi'_K U = sum_{p in Lambda} a_p K(., z_p),  Gram a = (U(z_q) 1_{q in K})_q   (K_B = span of kernels)
  R_c U (y) = (Pi'_K U)(y + ic).
Computed exactly (finite rank): operator, Hilbert-Schmidt and trace norms of R_c, and its HS density h(y).
Compared with
  * Thm 5.7's route: ||1_N R_c||_HS <= |K|^{1/2} ||R_c||;
  * E11's route:     ||R_c||_HS <= HSB0 + nu_1 + nu_2, where
      HSB0 = E11's HS bound for identity + horizontal sides (no zeros enter),
      nu_i = int ||f_v|| ||ev_{t_i+iv}|| dv, the Minkowski (nuclear-norm) bound of the vertical side at t_i,
      and nu_i <= sqrt(pi) A_1(c,kappa) Q_c(t_i) (Thm 3.4's step 3), also printed.
Also checks the contour decomposition R_c = R_0 + R_v1 + R_v2 pointwise for a test function U = K(., w0).
usage: python3 e11_rc_hs.py
"""
import numpy as np, time
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

al = 1.0
kap = 0.6
sg = np.pi / (4 * al)
rng = np.random.default_rng(11)

def Kker(z, w):
    return sg / np.cosh(sg * (z - np.conj(w)))

def ktil(u):
    return sg / np.sinh(sg * u)

def logB(z, zs):
    z = np.asarray(z, complex)[..., None]
    a = sg * (z - zs)
    b = sg * (z - np.conj(zs))
    return np.sum(np.log(np.sinh(a)) - np.log(np.cosh(b)), axis=-1)

def logB_chunked(z, zs, ch=2000):
    out = np.empty(len(z), complex)
    for s in range(0, len(z), ch):
        out[s:s + ch] = logB(z[s:s + ch], zs)
    return out

def ktil_L2sq(beta):
    th = np.pi * abs(beta) / (4 * al)
    return sg * 2 * (np.pi - 2 * th) / np.sin(2 * th)

# ---- W_c weight of Thm 3.4: W_c(th) = sec(pi th/2)^{1/2} J_k(th - c/al)
def Jk(th):
    """J_k(th)^2 = (pi/4) int e^{(8k/pi)|a|}/(sinh^2 a + sin^2(pi th/4)) da, with the 1/(sinh^2+sigma^2) part in closed form"""
    sig = abs(np.sin(np.pi * th / 4)); cexp = 8 * kap / np.pi
    th0 = np.arcsin(sig)
    closed = 2 * (np.pi - 2 * th0) / np.sin(2 * th0)
    f = lambda a: np.expm1(cexp * a) / (np.sinh(a) ** 2 + sig ** 2)
    pts = [p for p in (sig, 10 * sig, 100 * sig) if p < 1]
    rest = quad(f, 0, 1, points=pts or None, limit=400)[0] + quad(f, 1, 60, limit=400)[0]
    return np.sqrt((np.pi / 4) * (closed + 2 * rest))

def vnodes(c, n=200):
    """nodes/weights on (-al, al) that tame |v - c|^{-1/2} and (al - |v|)^{-1/2}"""
    s, w = leggauss(n); s = 0.5 * (s + 1); w = 0.5 * w
    up = c + (al - c) * np.sin(np.pi * s / 2) ** 2
    wu = w * (al - c) * np.pi * np.sin(np.pi * s / 2) * np.cos(np.pi * s / 2)
    dn = c - (al + c) * np.sin(np.pi * s / 2) ** 2
    wd = w * (al + c) * np.pi * np.sin(np.pi * s / 2) * np.cos(np.pi * s / 2)
    return np.concatenate([dn, up]), np.concatenate([wd, wu])

_Wcache = {}
def Wc_nodes(c):
    if c not in _Wcache:
        v, wv = vnodes(c, 120)
        th = v / al
        W = np.array([np.sqrt(1 / np.cos(np.pi * t / 2)) * Jk(t - c / al) for t in th])
        _Wcache[c] = (v, wv, W)
    return _Wcache[c]

def analyse(name, zs, t1, t2, c, Wp=5.0, check_contour=False):
    T0 = time.time()
    zs = np.asarray(zs, complex)
    inK = (zs.real > t1) & (zs.real < t2)
    nK = int(inK.sum())
    # ---- R_c exactly
    G = Kker(zs[:, None], zs[None, :])           # G[q,p] = K(z_q, z_p)
    Ginv = np.linalg.inv(G)
    dy = 0.01
    y = np.arange(t1 - 40, t2 + 40, dy) + dy / 2
    Ky = Kker(y[:, None] + 1j * c, zs[None, :])   # K(y+ic, z_p)
    F = Ky @ Ginv[:, inK]                         # F[y,q]
    Ak = G[np.ix_(inK, inK)]
    L = np.linalg.cholesky(Ak)
    Rm = (F @ L) * np.sqrt(dy)
    sv = np.linalg.svd(Rm, compute_uv=False)
    op, hs, tr = sv[0], np.sqrt(np.sum(sv ** 2)), np.sum(sv)
    h = np.sum(np.abs(F @ L) ** 2, axis=1)        # HS density
    Kdiag = sg / np.cos(np.pi * c / (2 * al))
    def mass(lo, hi):
        sel = (y > lo) & (y < hi)
        return np.sum(h[sel]) * dy
    m_int = mass(t1 + Wp, t2 - Wp)
    m_c1 = mass(t1 - Wp, t1 + Wp); m_c2 = mass(t2 - Wp, t2 + Wp)
    m_out = mass(-1e9, t1 - Wp) + mass(t2 + Wp, 1e9)
    # ---- E11's HS bound for identity + horizontal sides
    HSB0 = np.sqrt((t2 - t1) * Kdiag) + np.sqrt((t2 - t1) / (2 * np.pi)) * np.sqrt(
        ktil_L2sq(al - c) + ktil_L2sq(al + c))
    # ---- nu_i (Minkowski integral) and sqrt(pi) A1 Q_c
    lBy = logB_chunked(y + 1j * c, zs)
    Phic = lBy.real
    res = {}
    for i, t in enumerate((t1, t2)):
        dlt = 1e-8; Smax = np.arcsinh(45 / dlt); s = np.linspace(-Smax, Smax, 12001)
        u = dlt * np.sinh(s); wu = dlt * np.cosh(s) * (s[1] - s[0])
        absB2 = np.exp(2 * logB_chunked(t + u + 1j * c, zs).real)
        v, wv = vnodes(c, 200)
        lBt = logB(t + 1j * v, zs).real
        nu = 0.0
        for vk, wk, lb in zip(v, wv, lBt):
            kk = np.abs(ktil(-u + 1j * (vk - c))) ** 2
            fn = np.sqrt(np.sum(absB2 * kk * wu)) / (2 * np.pi) * np.exp(-lb)
            ev = np.sqrt(sg / np.cos(np.pi * vk / (2 * al)))
            nu += wk * fn * ev
        # Q_c(t) and the bound sqrt(pi) A1 Q
        Phit = np.max(Phic - (kap / al) * np.abs(y - t))
        vW, wW, W = Wc_nodes(c)
        lBW = logB(t + 1j * vW, zs).real
        intW = np.sum(wW * W) / al
        Q = np.sum(wW * W * np.exp(Phit - lBW)) / al / intW
        A1 = (2 * np.pi ** 1.5) ** -1 * np.sqrt(np.pi / 4) * intW
        q = Phit - np.min(logB(t + 1j * np.linspace(-0.999, 0.999, 2001) * al, zs).real)
        res[i] = (nu, np.sqrt(np.pi) * A1 * Q, Q, np.exp(q))
    nu1, b1, Q1, eq1 = res[0]; nu2, b2, Q2, eq2 = res[1]
    print(f"--- {name}: |Lambda|={len(zs)}, |K|={nK}, c={c}, t1={t1:.3f}, t2={t2:.3f} ({time.time()-T0:.0f}s)")
    print(f"  ||R_c||={op:.4g}  ||R_c||_HS={hs:.4g}  ||R_c||_1={tr:.4g}  |K|^1/2||R_c||={np.sqrt(nK)*op:.4g}"
          f"  HS/op={hs/op:.3g}")
    print(f"  E11: HSB0={HSB0:.4g}  nu1={nu1:.4g} (<= sqrt(pi)A1Q1={b1:.4g}, Q1={Q1:.3g}, e^q1={eq1:.3g})"
          f"  nu2={nu2:.4g} (<= {b2:.4g}, Q2={Q2:.3g}, e^q2={eq2:.3g})")
    print(f"  check ||R_c||_HS <= HSB0+nu1+nu2 = {HSB0+nu1+nu2:.4g}: {hs <= HSB0+nu1+nu2};"
          f"  nu_i <= sqrt(pi)A1Q_i: {nu1 <= b1*(1+1e-6)}, {nu2 <= b2*(1+1e-6)}")
    print(f"  HS^2 mass: interior (t1+{Wp:g},t2-{Wp:g}) = {m_int:.4g} [identity part there: {(t2-t1-2*Wp)*Kdiag:.4g}],"
          f" near t1 = {m_c1:.4g}, near t2 = {m_c2:.4g}, outside = {m_out:.3g}, total = {hs**2:.4g}")
    if check_contour:
        w0 = 0.5 * (t1 + t2) + 0.37 + 0.21j
        a = Ginv[:, inK] @ Kker(zs[inK], w0)
        yy = np.array([t1 + 0.3, 0.5 * (t1 + t2) + 0.11, t2 - 0.7, t2 + 1.3, t1 - 2.2])
        exact = Kker(yy[:, None] + 1j * c, zs[None, :]) @ a
        U = lambda z: Kker(z, w0)
        lb = lambda z: logB(z, zs)
        out = []
        for yk in yy:
            zt = yk + 1j * c
            ind = 1.0 if t1 < yk < t2 else 0.0
            # horizontal sides: bottom (t1->t2 at -i al), top (t2->t1 at +i al)
            xg, xw = leggauss(400); xx = 0.5 * (t2 - t1) * (xg + 1) + t1; xw = 0.5 * (t2 - t1) * xw
            def side(zw):
                return U(zw) * ktil(zw - zt) * np.exp(-lb(zw))
            Hb = np.sum(xw * side(xx - 1j * al)); Ht = -np.sum(xw * side(xx + 1j * al))
            # vertical sides: right (t2, upward), left (t1, downward)
            def vert(t, sgn):
                f = lambda v, part: (sgn * 1j * U(t + 1j * v) * ktil(t + 1j * v - zt) * np.exp(-lb(t + 1j * v)))
                re = quad(lambda v: f(v, 0).real, -al, al, points=[c], limit=400)[0]
                im = quad(lambda v: f(v, 0).imag, -al, al, points=[c], limit=400)[0]
                return re + 1j * im
            Vr = vert(t2, +1); Vl = vert(t1, -1)
            Bz = np.exp(lb(zt))
            R0 = ind * U(zt) - Bz * (Hb + Ht) / (2j * np.pi)
            Rv = -Bz * (Vr + Vl) / (2j * np.pi)
            out.append((yk, exact[len(out)], R0 + Rv, abs(R0), abs(Rv)))
        err = max(abs(o[1] - o[2]) / max(abs(o[1]), 1e-300) for o in out)
        print(f"  contour check: max rel err |R_c U - (R_0 U + R_v U)| = {err:.1e}"
              f"  (|R_0U|,|R_vU| at the test points: " +
              ", ".join(f"{o[3]:.2g}/{o[4]:.2g}" for o in out) + ")")
    return dict(nK=nK, op=op, hs=hs, tr=tr, HSB0=HSB0, nu1=nu1, nu2=nu2, b1=b1, b2=b2)

def lattice(lo, hi, sp=0.5, jit=0.12, v=0.0, vjit=0.0):
    g = np.arange(lo, hi, sp)
    g = g + rng.uniform(-jit, jit, len(g))
    vv = v + (rng.uniform(-vjit, vjit, len(g)) if vjit else 0.0)
    return g + 1j * vv

def gapcut(zs, t):
    """midpoint of the gap of zero heights containing t"""
    h = np.sort(np.asarray(zs).real)
    k = np.searchsorted(h, t)
    return 0.5 * (h[k - 1] + h[k])

if __name__ == "__main__":
    import sys
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("all", "1"):
        print("=== Part 1: centre line, c = 0; straddling pairs at both cuts (the only way to make R_c large)")
        base = lattice(0, 100)
        base = base[(np.abs(base.real - 30) > 0.4) & (np.abs(base.real - 60) > 0.4)]
        analyse("lattice, no pair", base, 30.0, 60.0, 0.0, check_contour=True)
        for eps in (0.2, 0.05, 0.01):
            zs = np.concatenate([base, [30 - eps / 2, 30 + eps / 2, 60 - eps / 2, 60 + eps / 2]])
            analyse(f"pairs eps={eps}", zs, 30.0, 60.0, 0.0, check_contour=(eps == 0.05))
    if part in ("all", "2"):
        print("=== Part 2: |K| scaling at fixed pair size eps = 0.01 (c = 0)")
        for Lc in (15, 30, 60):
            base = lattice(0, 30 + Lc + 30)
            t1, t2 = 30.0, 30.0 + Lc
            base = base[(np.abs(base.real - t1) > 0.4) & (np.abs(base.real - t2) > 0.4)]
            zs = np.concatenate([base, [t1 - 0.005, t1 + 0.005, t2 - 0.005, t2 + 0.005]])
            analyse(f"width {Lc}, pairs eps=0.01", zs, t1, t2, 0.0)
    if part in ("all", "3"):
        print("=== Part 3: off-line zeros and a != 1/2 (c = 0.5): random offsets, straddling off-line pairs")
        base = lattice(0, 100, v=0.0, vjit=0.8)
        t1, t2 = gapcut(base, 30.0), gapcut(base, 60.0)
        analyse("random offsets |v|<0.8, c=0", base, t1, t2, 0.0)
        analyse("random offsets |v|<0.8, c=0.5", base, t1, t2, 0.5)
        base2 = lattice(0, 100, v=0.5)              # zeros on the line c = 0.5 (a != 1/2 picture)
        base2 = base2[(np.abs(base2.real - 30) > 0.4) & (np.abs(base2.real - 60) > 0.4)]
        analyse("on line c=0.5, no pair", base2, 30.0, 60.0, 0.5)
        zs = np.concatenate([base2, [30 - 0.01 + 0.9j, 30 + 0.01 - 0.3j, 60 - 0.01 - 0.6j, 60 + 0.01 + 0.2j]])
        analyse("on line c=0.5, off-line pairs eps=0.02", zs, 30.0, 60.0, 0.5, check_contour=True)
    if part in ("all", "4"):
        print("=== Part 4: large drops without a pair: dense near-boundary zeros next to the cuts (c = 0)")
        base = lattice(0, 100)
        base = base[(np.abs(base.real - 30) > 0.4) & (np.abs(base.real - 60) > 0.4)]
        extra = []
        for t in (30.0, 60.0):
            g = t + np.linspace(-3, 3, 25)
            g = g[np.abs(g - t) > 0.05]
            extra += list(g + 0.95j) + list(g - 0.93j)
        zs = np.concatenate([base, extra])
        analyse("near-boundary blocks at both cuts", zs, 30.0, 60.0, 0.0)
        analyse("near-boundary blocks at both cuts, c=0.6", zs, 30.0, 60.0, 0.6)
