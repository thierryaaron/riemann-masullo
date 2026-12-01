"""E11 at order s: the true order-s corner trace norm, and the structure of R^{(s)}_c, in an x-picture model.

Model (alpha = 1, line c = 0).  H_s = W^s_cosh = L^2(w_c dx), w_c(x) = 2cosh(2 alpha x)<x>^s, discretised on the grid
x in [-X, X], step dx.  Every object is defined in the discrete space with the discrete inner product, so the
algebra (projections, idempotents, adjoints) is exact there; the grid only approximates the continuum.
  ev_p(u)   = sum_j u(x_j) e^{rho_p x_j} dx,  rho_p = b_p + i gamma_p  (zeta_p = gamma_p - i b_p)
  k_p       = e^{conj(rho_p) x} / w_c        (H_s representer of ev_p);   r_p = e^{conj(rho_p) x} / w_m (max weight)
  Pi'_K u   = sum_{q in K} ev_q(u) v_q,  v_q dual to ev on span{k_p}       (writeup 1.2, cosh, order s)
  G_s       = max-weight projection onto Theta_s = {ev_p = 0 for all p}  (finite zero set: co-finite rank)
  M_e       = multiplication by e^{-4 alpha |x|};  A = convolution with phi (the r5 test function, supp [-1, 1])
  X_s       = A G_s M_e Pi'_K  (the order-s corner operator; writeup 5.1 with Prop 3.9 at order s)
  R_c       : u -> (Pi'_K U)(y + ic) in L^2(dy), U(z) = sum_j u(x_j) e^{i z x_j} dx
  Psi(tau)  = A G_s p_tau, p_tau = (1/2pi) e^{-4 alpha|x|} e^{-i tau x};  ||J 1_I||_HS^2 = int_I ||Psi(tau)||^2 dtau
Zeros on the centre line at heights on a 0.01-grid, so that K_p(y) = F(y - gamma_p) is read from one table
F(D) = sum_j e^{i D x_j}/w_c(x_j) dx on the y-grid (step 0.01).
usage: python3 e11s_corner.py s L1 [L2 ...] [eps=e1,e2]
"""
import sys, time
import numpy as np
from scipy.signal import fftconvolve
from scipy.integrate import quad

alpha = 1.0
Xmax, dx = 24.0, 0.01
x = np.round(np.arange(-Xmax, Xmax + dx / 2, dx), 10)
ax = np.abs(x)
dy = 0.01

def weights(s):
    wc = 2 * np.cosh(2 * alpha * x) * (1 + x ** 2) ** (s / 2)
    wm = np.exp(2 * alpha * ax) * (1 + x ** 2) ** (s / 2)
    return wc, wm

# test function phi as in r5_keylemma.py / e11_corner_tr.py, sampled on the x-step
xs = np.round(np.arange(-1, 1 + dx / 2, dx), 10)
phi = np.zeros_like(xs); inn = np.abs(xs) < 1
phi[inn] = np.exp(-1 / (1 - xs[inn] ** 2)) * (1 + 0.4 * xs[inn])
phi /= np.sum(phi) * dx
def Aop(F):
    """A f = phi * f (convolution in x), applied to the columns of F."""
    return fftconvolve(F, (phi * dx)[:, None], mode='same', axes=0)

me = np.exp(-4 * alpha * ax)

def Ftable(wc, Dmax):
    """F(D) = sum_j e^{iDx_j}/w_c dx for D on the 0.01-grid in [-Dmax, Dmax] (real, even)."""
    n = int(round(Dmax / dy)); D = np.arange(0, n + 1) * dy
    g = dx / wc; out = np.empty(n + 1)
    for s0 in range(0, n + 1, 2000):
        out[s0:s0 + 2000] = np.cos(np.outer(D[s0:s0 + 2000], x)) @ g
    return np.concatenate([out[:0:-1], out]), n   # index k <-> D = (k - n) dy

def run(s, L, eps, T=50.0, Wn=8.0, hsp=1.0, verbose=True):
    t0 = time.time()
    wc, wm = weights(s)
    t1, t2 = T, T + L
    g = np.arange(T - 15, T + L + 15, hsp) + hsp / 2
    gam = g if eps is None else np.concatenate([g, [t1 - eps / 2, t1 + eps / 2, t2 - eps / 2, t2 + eps / 2]])
    gam = np.round(np.sort(gam), 6)
    n = len(gam)
    inK = (gam > t1) & (gam < t2); K = np.where(inK)[0]; nK = len(K)
    # representers (centre-line zeros: b = 0, conj(rho) = -i gamma)
    E = np.exp(-1j * np.outer(x, gam))                  # e^{conj(rho_p) x}
    Kc = E / wc[:, None]; Rm = E / wm[:, None]
    Wc = wc * dx; Wm = wm * dx
    Gc = (Kc.conj().T * Wc) @ Kc                         # Gc[p,q] = ev_p(k_q)
    Gm = (Rm.conj().T * Wm) @ Rm
    condc = np.linalg.cond(Gc); condm = np.linalg.cond(Gm)
    Vc = np.linalg.solve(Gc.T, Kc.T).T                   # v_q = sum_p k_p (Gc^{-1})_{pq}
    # check duality ev_p(v_q) = delta
    dual_err = np.abs((Kc.conj().T * Wc) @ Vc - np.eye(n)).max()
    GcK = Gc[np.ix_(K, K)]; Lc = np.linalg.cholesky(GcK)
    def Gs(F):
        return F - Rm @ np.linalg.solve(Gm, (Rm.conj().T * Wm) @ F)
    # corner operator columns z_q = A G_s M_e v_q
    Z = Aop(Gs(me[:, None] * Vc[:, K]))
    sX = np.linalg.svd((np.sqrt(Wc)[:, None] * Z) @ Lc, compute_uv=False)
    Xtr, Xop = sX.sum(), sX[0]
    # R_c on the line c = 0, y in [t1 - 40, t2 + 40]
    Dmax = (t2 + 40) - (T - 15) + 1
    Ftab, n0 = Ftable(wc, Dmax)
    yk = np.round(np.arange(t1 - 40, t2 + 40 + dy / 2, dy), 6)
    iy = np.round(yk / dy).astype(np.int64); ig = np.round(gam / dy).astype(np.int64)
    Kmat = Ftab[(iy[:, None] - ig[None, :]) + n0]        # K_p(y) = F(y - gamma_p)
    Vy = np.linalg.solve(Gc.T, Kmat.T).T[:, K]          # V_q(y)
    Rmat = np.sqrt(dy) * (Vy @ Lc)
    sR = np.linalg.svd(Rmat, compute_uv=False)
    Rop, Rhs = sR[0], np.sqrt(np.sum(sR ** 2))
    h = np.sum(np.abs(Rmat) ** 2, axis=1) / dy           # HS density of R_c
    F0 = Ftab[n0]                                         # K_s(y, y) on the line (discrete)
    def mass(a, b):
        sel = (yk >= a) & (yk < b); return np.sum(h[sel]) * dy
    m_cut1, m_cut2 = mass(t1 - 5, t1 + 5), mass(t2 - 5, t2 + 5)
    m_int = mass(t1 + 5, t2 - 5); m_out = mass(-1e9, t1 - 5) + mass(t2 + 5, 1e9)
    exc = h - F0 * ((yk > t1) & (yk < t2))
    def excmass(d):   # HS^2 of the excess over the identity part at distance >= d from both cuts
        sel = (np.abs(yk - t1) >= d) & (np.abs(yk - t2) >= d); return np.sum(np.abs(exc[sel])) * dy
    # Psi(tau) and ||J 1_I||_HS, from one tau-sweep on the y-grid range (step 0.1)
    def psinorm2(taus):
        out = []
        for s0 in range(0, len(taus), 300):
            tt = taus[s0:s0 + 300]
            P = (me[:, None] * np.exp(-1j * np.outer(x, tt))) / (2 * np.pi)
            Q = Aop(Gs(P)); out.append(np.sum(np.abs(Q) ** 2 * Wc[:, None], axis=0))
        return np.concatenate(out)
    dtau = 0.1
    tg = np.round(np.arange(t1 - 40, t2 + 40 + dtau / 2, dtau), 6); pg = psinorm2(tg)
    def J2(sel):
        return np.sum(pg[sel]) * dtau
    JN2 = J2((tg >= t1 - Wn) & (tg <= t2 + Wn))
    cal = [tau ** 2 * np.sqrt(pg[np.argmin(np.abs(tg - tau))]) for tau in (t1, 0.5 * (t1 + t2), t2)]
    # measured split bound over a partition of the y-range: interior, the two cut windows (radius 5), the rest
    def parts(z):
        I = (z >= t1 + 15) & (z < t2 - 15)
        W1 = np.abs(z - t1) < 5; W2 = (np.abs(z - t2) < 5) & ~W1
        S1 = (np.abs(z - t1) < 15) & ~(W1 | W2 | I); S2 = (np.abs(z - t2) < 15) & ~(W1 | W2 | S1 | I)
        return [I, W1, W2, S1, S2, ~(I | W1 | W2 | S1 | S2)]
    Rn = [np.linalg.norm(Rmat[sel]) for sel in parts(yk)]
    Jn = [np.sqrt(J2(sel)) for sel in parts(tg)]
    split = sum(a * b for a, b in zip(Jn, Rn))
    edge = mass(-1e9, t1 - 30) + mass(t2 + 30, 1e9)
    shared = np.sqrt(JN2) * Rhs
    old = np.sqrt(JN2) * np.sqrt(nK) * Rop
    Jall2 = J2(np.ones_like(tg, bool))
    mu_w, eta0 = 0.01, 0.3; kap = alpha * mu_w / 2; a2 = alpha + eta0
    yb = np.arange(t1 - 200, t2 + 200, 0.01)
    Phi0 = np.zeros_like(yb)
    for gm in gam:
        Phi0 += np.log(np.abs(np.tanh(np.pi * (yb - gm) / (4 * alpha))) + 1e-300)
    drops = []
    for ti in (t1, t2):
        Phit = np.max(Phi0 - (kap / alpha) * np.abs(yb - ti))
        mu = -np.sum(np.log(np.abs(np.tanh(np.pi * (ti - gam) / (4 * a2)))))
        q0 = Phit - np.sum(np.log(np.abs(np.tanh(np.pi * (ti - gam) / (4 * alpha)))))
        drops.append((Phit, mu, Phit + mu, q0))
    res = dict(s=s, L=L, eps=eps, drops=drops, n=n, nK=nK, condc=condc, condm=condm, dual_err=dual_err, Xtr=Xtr, Xop=Xop,
               Rop=Rop, Rhs=Rhs, F0=F0, m_cut1=m_cut1, m_cut2=m_cut2, m_int=m_int, m_out=m_out,
               id_int=F0 * (L - 10), edge=edge, Rn=Rn, Jn=Jn, exc2=excmass(2), exc5=excmass(5), exc10=excmass(10), JN=np.sqrt(JN2),
               Jall=np.sqrt(Jall2), cal=cal, split=split, shared=shared, old=old, secs=time.time() - t0)
    if verbose:
        r = res
        print(f"--- s={s} L={L:g} {'no pair' if eps is None else 'pairs eps=%g' % eps}: |Lambda|={n} |K|={nK} "
              f"cond(Gc)={condc:.1e} cond(Gm)={condm:.1e} dual err={dual_err:.1e} ({r['secs']:.0f}s)", flush=True)
        print(f"   ||X_s||_1={Xtr:.4e} ||X_s||={Xop:.4e}   tau^2||Psi|| at t1,mid,t2 = {cal[0]:.3f},{cal[1]:.3f},{cal[2]:.3f}"
              f"   ||J1_N||_HS={r['JN']:.3e} ||J 1_[t1-40,t2+40]||_HS={r['Jall']:.3e}", flush=True)
        print(f"   ||R||={Rop:.4g} ||R||_HS={Rhs:.4g} |K|^1/2||R||={np.sqrt(nK)*Rop:.4g}  HS^2: cut1 {m_cut1:.4g} cut2 {m_cut2:.4g}"
              f" interior {m_int:.4g} (identity part {r['id_int']:.4g}) outside {m_out:.3g}   K_s(y,y)={F0:.5f}", flush=True)
        print("   drops (kappa = alpha mu_w/2, mu_w = 0.01, eta0 = 0.3): " + "; ".join(
              f"t{i+1}: Phi~ {d[0]:.3f}, mu {d[1]:.3f}, Qhat {d[2]:.3f}, e^Qhat {np.exp(d[2]):.3g}, q_0 {d[3]:.3f}" for i, d in enumerate(r['drops'])), flush=True)
        print(f"   excess HS^2 at distance >= 2, 5, 10 from both cuts: {r['exc2']:.3g}, {r['exc5']:.3g}, {r['exc10']:.3g}", flush=True)
        print(f"   pieces (interior beyond 15, cut windows r<5 at t1, t2, shells 5<=r<15 at t1, t2, rest): ||1R||_HS = " + ", ".join(f"{v:.4g}" for v in Rn)
              + "   ||J1||_HS = " + ", ".join(f"{v:.3e}" for v in Jn) + f"   HS^2 beyond 30 of the cuts {edge:.2e}", flush=True)
        print(f"   split bound {split:.3e}   shared step ||J1_N||_HS||R||_HS = {shared:.3e}   Thm 5.7 shape "
              f"||J1_N||_HS|K|^1/2||R|| = {old:.3e}", flush=True)
    return res

def disc_check(s):
    """Discrete F(D) against the continuum integral (quadrature), and K_s(0,0)."""
    wc, _ = weights(s)
    out = []
    for D in (0.0, 0.37, 5.0, 31.4):
        Fd = np.sum(np.cos(D * x) / wc) * dx
        Fc = 2 * (quad(lambda t: 1 / (2 * np.cosh(2 * alpha * t) * (1 + t * t) ** (s / 2)), 0, 40, weight='cos', wvar=D, limit=400)[0] if D > 0 else quad(lambda t: 1 / (2 * np.cosh(2 * alpha * t) * (1 + t * t) ** (s / 2)), 0, 40, limit=400)[0])
        out.append((D, Fd, Fc))
    return out

if __name__ == "__main__":
    s = float(sys.argv[1])
    epsarg = [a for a in sys.argv[2:] if a.startswith("eps=")]
    epss = [None] + ([float(e) for e in epsarg[0][4:].split(",")] if epsarg else [0.06, 0.02])
    Ls = [float(a) for a in sys.argv[2:] if not a.startswith("eps=")] or [8.0, 16.0]
    print(f"# lattice spacing 1.0 (+ pairs at t_i +- eps/2), s = {s}, alpha = {alpha}, x in [-{Xmax}, {Xmax}] step {dx}, y step {dy}, T = 50, windows N = [t1-8, t2+8]", flush=True)
    for D, Fd, Fc in disc_check(s):
        print(f"#   F({D}) discrete {Fd:.12e}  quadrature {Fc:.12e}  rel err {abs(Fd-Fc)/abs(Fc):.1e}", flush=True)
    for L in Ls:
        for eps in epss:
            run(s, L, eps)
