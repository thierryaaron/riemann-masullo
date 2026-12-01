# Round 9, Gap B, part 2: the vertical-sides form of the wide-strip idempotent (the one used in Theorem B3),
#   Xi_v(z) = 1_R(z) - B''(z) (1/2 pi i) int_{V''(t1) down, V''(t2) up} k''(w - z)/B''(w) dw
#           = Xi_res(z) + B''(z) H_R(z),   H_R = (1/2 pi i)(int_bottom - int_top) over (t1, t2) on dS''.
# Tests: (a) decay |Xi_v - 1_R| <= C sum_i e^{mu(t_i)} e^{-sigma''|Re z - t_i|} (Lemma B3.2), while Xi_res - 1 does not
#        decay inside the cluster;
#        (b) on the line c = 0: sup_y |Xi_v(y) - 1_R(y)| vs e^{Qhat(t1)} + e^{Qhat(t2)}, Qhat = Phitilde - inf_v Phi'';
#        (c) cuts chosen to minimise Qhat (and mu): sup|Xi_v|, sup|Xi_v'|, the true ||Pi_K||_{W^2_max} and lambda_K.
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r9_xi import make_zeros, zeta, logb2, Xi, mu, alpha
import kls
from kl import Lam

xg, wg = np.polynomial.legendre.leggauss(400)

def logB2(z, Z, a2):
    z = np.atleast_1d(z).astype(complex); out = np.zeros_like(z)
    for zq in Z: out += logb2(z, zq, a2)
    return out

def H_R(z, Z, t1, t2, a2, nseg=24):
    z = np.atleast_1d(z).astype(complex); tot = np.zeros_like(z)
    edges = np.linspace(t1, t2, nseg + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = 0.5 * (hi - lo) * xg + 0.5 * (hi + lo); w = 0.5 * (hi - lo) * wg
        for sgn in (-1.0, 1.0):                       # bottom (left->right) minus top (left->right)
            wpt = x + 1j * sgn * a2
            invB = np.exp(-logB2(wpt, Z, a2))
            k = (np.pi / (4 * a2)) / np.sinh(np.pi * (wpt[None, :] - z[:, None]) / (4 * a2))
            tot += (-sgn) * (k * (invB * w)[None, :]).sum(axis=1)
    return tot / (2j * np.pi)

def Xi_v(z, Z, inK, t1, t2, a2):
    xr, _ = Xi(z, Z, inK, a2)
    return xr + np.exp(logB2(z, Z, a2)) * H_R(z, Z, t1, t2, a2)

def Phi_S(y, v, Z):           # S-potential: interior zeros only, at y + i v
    out = np.zeros(np.shape(y))
    for zq in Z:
        if abs(abs(zq.imag) - alpha) < 1e-14: continue
        out += np.real(logb2(y + 1j * v, zq, alpha))
    return out

def Phitilde(t, Z, kappa=0.6, c=0.0):
    ys = np.concatenate([np.linspace(-25, 25, 20001), np.real(Z) + 1e-6, np.real(Z) - 1e-6])
    return float(np.max(Phi_S(ys, c, Z) - (kappa / alpha) * np.abs(ys - t)))

def dXi_v(z0, Z, inK, t1, t2, a2, r):
    th = np.linspace(0, 2 * np.pi, 48, endpoint=False); w = z0 + r * np.exp(1j * th)
    return np.mean(Xi_v(w, Z, inK, t1, t2, a2) * np.exp(-1j * th)) / r

def report(Z, g, b, t1, t2, eta0, label, gram=True):
    a2 = alpha + eta0; s2 = np.pi / (4 * a2)
    inK = (g > t1) & (g < t2)
    m1, m2 = mu(t1, Z, a2), mu(t2, Z, a2)
    Q1, Q2 = Phitilde(t1, Z) + m1, Phitilde(t2, Z) + m2
    ys = np.arange(-16.0, 16.0, 0.0437) + 0.0011
    supv = 0.0; dec = 0.0; dec_res = 0.0
    for v in np.linspace(-(alpha + eta0 / 2), alpha + eta0 / 2, 9):
        z = ys + 1j * v
        fv = Xi_v(z, Z, inK, t1, t2, a2); fr, _ = Xi(z, Z, inK, a2)
        ind = ((ys > t1) & (ys < t2)).astype(float)
        env = np.exp(m1 - s2 * np.abs(ys - t1)) + np.exp(m2 - s2 * np.abs(ys - t2))
        far = (np.abs(ys - t1) > eta0) & (np.abs(ys - t2) > eta0)
        supv = max(supv, np.max(np.abs(fv)))
        dec = max(dec, np.max(np.abs(fv - ind)[far] / env[far]))
        mid = np.abs(ys - 0.5 * (t1 + t2)) < 0.5
        dec_res = max(dec_res, np.max(np.abs(fr - ind)[mid]))
    supd1 = max(abs(dXi_v(y + 1j * v, Z, inK, t1, t2, a2, eta0 / 4)) for v in (-alpha, alpha) for y in ys[::4])
    yl = ys; fl = Xi_v(yl + 0j, Z, inK, t1, t2, a2); ind = ((yl > t1) & (yl < t2)).astype(float)
    line = float(np.max(np.abs(fl - ind)))
    nrm = lam = np.nan
    if gram:
        L = Lam(alpha, g, b, weight='maxs2', prec=200).prepare(np.arange(len(g)))
        K = np.where(inK)[0]; nrm = L.lamK(K, which='P'); lam = L.lamK(K, which='lam')
    print(f" {label:28s} cuts ({t1:7.3f},{t2:7.3f}) | mu {m1:6.2f} {m2:6.2f} | Qhat {Q1:6.2f} {Q2:6.2f} | sup|Xi_v| {supv:8.3f}"
          f" | decay ratio {dec:6.3f} | mid|Xi_res-1| {dec_res:6.3f} | line0 sup|Xi_v-1_R| {line:7.3f} vs e^Q1+e^Q2 {np.exp(Q1)+np.exp(Q2):9.2f}"
          f" | sup|Xi_v'| {supd1:8.3f} | ||Pi_K|| {nrm:8.4f} lam {lam:7.4f} | bound sqrt2(sup|Xi|+sup|Xi'|) on dS {np.sqrt(2)*(supv+supd1):8.3f}", flush=True)

if __name__ == '__main__':
    eta0 = 0.3
    print("Part (a,b): the fixed cuts of r9_xi.py")
    for dl in (0.2, 1e-3, 0.0):
        g, b = make_zeros(dl); Z = zeta(g, b)
        report(Z, g, b, -3.05, 3.0, eta0, f"delta={dl:g}")
    print("\nPart (c): cuts minimising Qhat over a grid (heights kept 0.02 away from zero heights)")
    for dl in (0.2, 1e-3, 0.0):
        g, b = make_zeros(dl); Z = zeta(g, b); a2 = alpha + eta0
        best = []
        for lo, hi in ((-4.5, -2.0), (2.0, 4.5)):
            cand = [t for t in np.arange(lo, hi, 0.01) if np.min(np.abs(g - t)) > 0.02]
            qs = [Phitilde(t, Z) + mu(t, Z, a2, nv=801) for t in cand]
            best.append(cand[int(np.argmin(qs))])
        report(Z, g, b, best[0], best[1], eta0, f"delta={dl:g}, best Qhat")
