"""Stress test of Theorem 3.4: lambda'_K <= A0(c) + A1(c,kappa)(Q_c(t1) + Q_c(t2)) for finite zero sets in S (alpha = 1),
lambda'_K = ||M_e Pi'_K||_{M0} computed exactly from Gram matrices (own implementation, mpmath)."""
import numpy as np, mpmath as mp
from scipy.integrate import quad
mp.mp.dps = 60
al = 1.0; kap = 0.6
def beta(w): return (mp.digamma((w + 1)/2) - mp.digamma(w/2))/2
def Gk(z): return (mp.pi/(4*al))*mp.sec(mp.pi*z/(4*al))                  # int e^{zx}/(2cosh 2ax) dx
def Ek(z): return (beta((10*al - z)/(4*al)) + beta((10*al + z)/(4*al)))/(4*al)   # int e^{zx} e^{-8a|x|}/(2cosh 2ax) dx
def lam_prime(rho, K):
    n = len(rho); G = mp.matrix(n, n); E = mp.matrix(n, n)
    for i in range(n):
        for k in range(n):
            z = mp.mpc(rho[i]) + mp.conj(mp.mpc(rho[k])); G[i, k] = Gk(z); E[i, k] = Ek(z)
    Gi = mp.inverse(G); C = Gi*E*Gi                        # Gram of M_e u_j (u_j cardinal), up to conj convention
    Kk = list(K)
    CK = np.array([[complex(C[i, k]) for k in Kk] for i in Kk]); GK = np.array([[complex(G[i, k]) for k in Kk] for i in Kk])
    w, V = np.linalg.eigh(0.5*(GK + GK.conj().T)); S = V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ V.conj().T
    Mx = S @ CK @ S; Mx = 0.5*(Mx + Mx.conj().T)
    return float(np.sqrt(max(np.linalg.eigvalsh(Mx).max(), 0)))
def logb(y, v, g, vm):   # sum log|b_m(y + i v)|, zeros zeta_m = g + i vm
    X = np.pi*(np.atleast_1d(y)[:, None] - g[None, :])/(4*al)
    s2 = np.sinh(X)**2
    num = s2 + np.sin(np.pi*(v - vm[None, :])/(4*al))**2; den = s2 + np.cos(np.pi*(v + vm[None, :])/(4*al))**2
    return 0.5*np.sum(np.log(num) - np.log(den), axis=1)
_J = {}
def J(th):
    key = round(th, 12)
    if key not in _J:
        s = abs(np.sin(np.pi*th/4)); kk = 8*kap/np.pi
        f = lambda a: np.exp(kk*a)/(np.sinh(a)**2 + s*s)
        pts = [p for p in (0.1*s, s, 10*s) if 0 < p < 1]
        _J[key] = np.sqrt(np.pi/4*2*(quad(f, 0, 1, points=pts or None, limit=400)[0] + quad(f, 1, 60, limit=400)[0]))
    return _J[key]
def W(th, c): return np.cos(np.pi*th/2)**-0.5*J(th - c)
def Q(t, c, g, vm):
    y = np.concatenate([np.linspace(g.min() - 8, g.max() + 8, 40001), g + 1e-7, g - 1e-7])
    Phit = np.max(logb(y, c, g, vm) - (kap/al)*np.abs(y - t))
    f = lambda th: W(th, c)*np.exp(Phit - logb(t, th*al, g, vm)[0])
    brk = sorted(set([c] + [v for v in vm if -1 < v < 1]))
    edges = [-1.0] + brk + [1.0]
    num = sum(quad(f, a, b, limit=400)[0] for a, b in zip(edges[:-1], edges[1:]) if b > a)
    den = sum(quad(lambda th: W(th, c), a, b, limit=400)[0] for a, b in zip([-1.0, c], [c, 1.0]))
    return num/den, Phit - logb(t, c, g, vm)[0]
def c1(s):
    f = lambda a: 1/np.sqrt(np.sinh(a)**2 + s*s)
    return 2*(quad(f, 0, 1, points=[s] if s < 1 else None, limit=400)[0] + quad(f, 1, 60)[0])
def A0(c):
    r = abs(c)/al; M = ((1+r)/(1-r))**((1+r)/2)*(1-r)/2
    return np.sqrt(2*M) + max(c1(np.sin(np.pi*(al - c)/(4*al))), c1(np.sin(np.pi*(al + c)/(4*al))))/np.pi
def A1(c): return np.sqrt(np.pi/4)*sum(quad(lambda th: W(th, c), a, b, limit=400)[0] for a, b in [(-1, c), (c, 1)])/(2*np.pi**1.5)
rng = np.random.default_rng(11)
worst = 0
for trial in range(14):
    n = 34
    g = np.sort(rng.uniform(-8, 8, n))
    c = [0.0, 0.0, 0.5, -0.8][trial % 4]
    if trial % 2 == 0:
        vm = np.where(rng.uniform(size=n) < 0.5, rng.uniform(-0.97, 0.97, n), c)   # half on the line c, half anywhere
    else:
        vm = rng.uniform(-0.98, 0.98, n)
    rho = [complex(-vm[j], g[j]) for j in range(n)]       # rho = b + i gamma, zeta = gamma - i b  =>  b = -Im zeta
    # cuts: random, or 1e-3 next to a zero (adversarial)
    if trial % 3 == 0:
        j1, j2 = sorted(rng.choice(np.arange(3, n - 3), 2, replace=False)); t1 = g[j1] + 1e-3; t2 = g[j2] - 1e-3
    else:
        t1, t2 = sorted(rng.uniform(-6, 6, 2))
    K = [j for j in range(n) if t1 < g[j] < t2]
    if not K: continue
    lp = lam_prime(rho, K)
    Q1, q1 = Q(t1, c, g, vm); Q2, q2 = Q(t2, c, g, vm)
    bound = A0(c) + A1(c)*(Q1 + Q2)
    worst = max(worst, lp/bound)
    print(f"trial {trial:2d} c={c:+.1f} |K|={len(K):2d} t=({t1:+.3f},{t2:+.3f})  lambda'={lp:10.4g}  Q=({Q1:9.4g},{Q2:9.4g})  bound={bound:10.4g}  ratio={lp/bound:.3g}", flush=True)
print("max ratio lambda'/bound =", worst)
