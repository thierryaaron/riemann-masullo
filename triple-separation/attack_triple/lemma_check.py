"""Check of the first-moment lemma (report.md section 2), every link of the chain:
  (a) Phi_z >= sqrt(sigma) ||l_z||_{sigma-1}                       (commutator identity)
  (b) |D_z| <= ||l_z||_{sigma-1} ||f||_{sigma+1},  D_z = sum_{w in C} (w - tbar) (G^-1)_{zw},
      f = (x - tbar) chi((x - tbar)/r), r >= d, no zero of Z \\ C within 2r of tbar
  (c) max_z |D_z| >= ||u||_2^4 / (C_sigma d^beta ||u||_1^3),  u = (w - tbar)_{w in C}
  (d) final: max_z Phi_z / (r^{beta/2} d^{1-beta}) >= sqrt(sigma)/(sqrt2 C_sigma K_chi n^{3/2})
Norm convention: <k_w, k_w'> = k(w - w'), so ||sum c_w k_w||_mu^2 = c^T [besselKernel(mu + ... )] c with
||.||_{sigma-1}^2 = c^T K_{sigma+1} c.  mpmath, 60 digits."""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from scipy.special import kv, gamma as Gam
from mpconf import analyse, K as Kc

mp.mp.dps = 60
rng = np.random.default_rng(3)
screens = {2.25: (2.578148, 26.294110), 2.5: (1.912836, 12.637818), 2.75: (1.625459, 8.644514)}

def kern(x, sig):
    x = np.abs(x); nu = sig - 0.5
    out = np.full(x.shape, np.sqrt(np.pi) * Gam(sig - 0.5) / Gam(sig))
    m = x > 0
    out[m] = 2 * np.sqrt(np.pi) / Gam(sig) * (x[m] / 2) ** nu * kv(nu, x[m])
    return out

def C_sigma(s):
    sig = s / 2; beta = s - 1
    x = np.logspace(-8, 3, 20000)
    return np.max((kern(np.array([0.0]), sig)[0] - kern(x, sig)) / x ** beta)

def K_chi(s):
    """||y chi(y)||_{sigma+1} in the convention ||g||^2 = (4 pi^2)^-1 int |g^|^2 (1+eta^2)^{sigma+1}."""
    sig = s / 2
    psi = lambda x: np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
    step = lambda x: psi(x) / (psi(x) + psi(1 - x))
    y = np.linspace(-2.5, 2.5, 2 ** 16, endpoint=False); dy = y[1] - y[0]
    g = y * step(2 - np.abs(y))
    G = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(g))) * dy
    eta = np.fft.fftshift(np.fft.fftfreq(len(y), d=dy)) * 2 * np.pi
    deta = eta[1] - eta[0]
    return np.sqrt(np.sum(np.abs(G) ** 2 * (1 + eta ** 2) ** (sig + 1)) * deta / (4 * np.pi ** 2))

def check(s, cl, outer, r, label):
    sig = mp.mpf(s) / 2; beta = s - 1
    t = [mp.mpf(x) for x in cl] + [mp.mpf(x) for x in outer]
    n = len(cl); tbar = mp.fsum(t[:n]) / n
    d = float(max(cl) - min(cl))
    assert all(abs(float(x - tbar)) >= 2 * r for x in t[n:]) and r >= d
    a = analyse(t, s)
    N = len(t)
    G = mp.matrix(N, N); K1 = mp.matrix(N, N)
    for i in range(N):
        for j in range(i, N):
            G[i, j] = G[j, i] = Kc(t[i] - t[j], sig)
            K1[i, j] = K1[j, i] = Kc(t[i] - t[j], sig + 1)
    Gi = mp.inverse(G)
    u = [t[w] - tbar for w in range(n)]
    D = [mp.fsum(u[w] * Gi[z, w] for w in range(n)) for z in range(n)]
    nm1 = [mp.sqrt((Gi[:, z].T * K1 * Gi[:, z])[0]) for z in range(n)]
    Phi = [a["Phi"][z] for z in range(n)]
    Cs = C_sigma(s); Kx = K_chi(s)
    fnorm = Kx * r ** (-beta / 2)          # ||f||_{sigma+1} <= K_chi r^{-beta/2}  (r <= 1)
    u2 = float(mp.sqrt(mp.fsum(x * x for x in u))); u1 = float(mp.fsum(abs(x) for x in u))
    okA = min(float(Phi[z] / (mp.sqrt(sig) * nm1[z])) for z in range(n))
    okB = min(float(nm1[z]) * fnorm / max(float(abs(D[z])), 1e-300) for z in range(n))
    maxD = max(float(abs(x)) for x in D)
    boundC = u2 ** 4 / (Cs * d ** beta * u1 ** 3)
    scale = r ** (beta / 2) * d ** (1 - beta)
    ratio = max(float(x) for x in Phi) / scale
    const = float(mp.sqrt(sig)) / (np.sqrt(2) * Cs * Kx * n ** 1.5)
    print(f"s={s} {label:28s} n={n} d={d:.0e} r={r:.0e}: (a) min Phi/(sqrt(sig)|l|_(s-1)) = {okA:.3f}  "
          f"(b) min |l||f|/|D| = {okB:.2f}  (c) maxD/bound = {maxD/boundC:.2f}  "
          f"(d) maxPhi/scale = {ratio:.3f} >= proved const {const:.4f}", flush=True)
    return okA >= 1 - 1e-9 and okB >= 1 and maxD >= boundC and ratio >= const

if __name__ == "__main__":
    allok = True
    for s in (2.25, 2.5, 2.75):
        print(f"# s={s}: C_sigma = {C_sigma(s):.4f}, K_chi = {K_chi(s):.3f}")
        mu, nu = screens[s]
        for d in (1e-2, 1e-4):
            for r in (max(d, 1e-3), 0.05):
                if r < d: continue
                shapes = {"sym triple": [-d/2, 0, d/2], "asym triple": [-d/2, -d/5, d/2],
                          "random 4": list(np.sort(np.r_[-d/2, d/2, rng.uniform(-d/2, d/2, 2)]))}
                for nm, cl in shapes.items():
                    cl = list(np.asarray(cl) - np.mean(cl))
                    lat = [x for x in np.arange(-6, 6.01, 0.7) if abs(x) >= 2 * r + 1e-12]
                    scr = [f * 2.0001 * r * sg for f in (1, mu, nu) for sg in (1, -1)]
                    scr2 = [x for x in scr] + [f * 2.0001 * r * (nu + 1) ** 2 * sg for f in (1, mu, nu) for sg in (1, -1)]
                    ran = list(2 * r * (1.0001 + rng.exponential(3, 6)) * rng.choice([-1, 1], 6))
                    for lab, outer in (("lattice", lat), ("tuned screen at 2r", scr), ("two screens", scr2), ("random", ran)):
                        allok &= check(s, cl, outer, r, f"{nm} | {lab}")
    print("ALL INEQUALITIES HOLD:", allok)
