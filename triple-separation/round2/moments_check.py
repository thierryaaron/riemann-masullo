"""Round 2, moment lemma (round2.md section 1.2): for the lift l_z of a zero z,
   Phi_j := ||(x - z)^j l_z||_{H^{s/2}} <= C_{s,j} Phi_1,  Phi_1 = Phi_z (row factor),
and the identity (orthogonality <l, (x-z)^4 l> = 0)
   ||(x - z)^2 l||^2 = 2 int W'' |d u^|^2 - (1/2) int W'''' |u^|^2 ,  W = (1 + tau^2)^sigma.
tau-side brute force in double precision: u^(tau) = sum_j c_j e^{-i s_j tau} (1+tau^2)^-sigma,
s_j = t_j - z, c = G^-1 e_z, ||x^k u||^2 = int |d^k u^|^2 W dtau (kernel normalisation,
<k_v, k_w> = k(v - w)).  Phi_1 is cross-checked against research_7406_mid/mpconf.analyse (mpmath)."""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from math import comb
from scipy.special import kv, gamma as Gam
from mpconf import analyse

def kern(x, sig):
    x = np.abs(x); nu = sig - 0.5
    out = np.full(x.shape, np.sqrt(np.pi) * Gam(sig - 0.5) / Gam(sig))
    m = x > 0
    out[m] = 2 * np.sqrt(np.pi) / Gam(sig) * (x[m] / 2) ** nu * kv(nu, x[m])
    return out

def pow_derivs(p, n):
    """d^a/dtau^a (1+tau^2)^p, a = 0..n, as term lists {(e, q): coef} meaning coef tau^e (1+tau^2)^q."""
    terms = [{(0, p): 1.0}]
    for _ in range(n):
        new = {}
        for (e, q), cf in terms[-1].items():
            if e > 0:
                new[(e - 1, q)] = new.get((e - 1, q), 0) + cf * e
            new[(e + 1, q - 1)] = new.get((e + 1, q - 1), 0) + cf * 2 * q
        terms.append(new)
    return terms

def evalterms(tm, tau):
    return sum(cf * tau ** e * (1 + tau ** 2) ** q for (e, q), cf in tm.items())

def derivs(sig, n):
    return [lambda x, tm=tm: evalterms(tm, x) for tm in pow_derivs(-sig, n)]

def run(s, nodes, z, X=3000.0, dt=0.004, label=""):
    sig = s / 2
    t = np.asarray(nodes, float); n = len(t)
    G = kern(t[:, None] - t[None, :], sig)
    e = np.zeros(n); e[z] = 1
    c = np.linalg.solve(G, e)
    sj = t - t[z]
    tau = np.arange(-X, X, dt)
    wd = [f(tau) for f in derivs(sig, 4)]
    W = (1 + tau ** 2) ** sig
    Wd = pow_derivs(sig, 4)
    W2 = evalterms(Wd[2], tau); W4 = evalterms(Wd[4], tau)
    E = np.exp(-1j * np.outer(tau, sj))           # (len tau) x n
    def dk(k):  # d^k u^ = sum_j c_j sum_a C(k,a) (-i s_j)^(k-a) e^{-i s_j tau} w^(a)
        out = np.zeros(len(tau), complex)
        for a in range(k + 1):
            coef = comb(k, a)
            out += float(coef) * wd[a] * (E @ (c * (-1j * sj) ** (k - a)))
        return out
    D = [dk(k) for k in range(4)]
    nrm = [np.sqrt(np.sum(np.abs(D[k]) ** 2 * W) * dt) for k in range(4)]
    ident = 2 * np.sum(W2 * np.abs(D[1]) ** 2) * dt - 0.5 * np.sum(W4 * np.abs(D[0]) ** 2) * dt
    mp.mp.dps = 40
    phi_mp = float(analyse([mp.mpf(x) for x in nodes], s)["Phi"][z])
    print(f"s={s} {label:34s}: Phi1 quad {nrm[1]:.5g} (mpconf {phi_mp:.5g});  Phi2/Phi1 = {nrm[2]/nrm[1]:.3f}, "
          f"Phi3/Phi1 = {nrm[3]/nrm[1]:.3f};  identity: ||x^2 u||^2 = {nrm[2]**2:.5g} vs 2W''-W''''/2 form {ident:.5g}", flush=True)
    return nrm[2] / nrm[1], nrm[3] / nrm[1]

if __name__ == "__main__":
    lat = [x for x in np.arange(-6, 6.01, 0.7) if abs(x) > 1.5]
    hp = {2.5: (1.9128361476769089, 12.637818244562664), 2.25: (2.5781483127707537, 26.294110211204527),
          2.75: (1.6254592685532639, 8.644514444672818)}
    worst = 0
    for s in (2.25, 2.5, 2.75, 3.0):
        cfgs = [("pair h=1e-2", [0, 0.01]), ("sym triple h=1e-2", [-0.005, 0, 0.005]),
                ("asym triple h=1e-2", [-0.005, -0.002, 0.005]), ("lattice only zero", [0.0])]
        if s in hp:
            mu, nu = hp[s]; d = 0.02
            cfgs.append(("triple 1e-3 + perfect screen 0.02", [-5e-4, -2e-4, 5e-4] + [f * d * g for f in (1, mu, nu) for g in (1, -1)]))
            cfgs.append(("triple 1e-3 + untuned screen 0.02", [-5e-4, -2e-4, 5e-4] + [f * d * g for f in (1, 2, 3) for g in (1, -1)]))
        rng = np.random.default_rng(1)
        cfgs.append(("random 5-cluster in 0.05", list(np.sort(rng.uniform(-0.025, 0.025, 5)))))
        for lab, cl in cfgs:
            nodes = list(cl) + lat
            for z in ([0, len(cl) - 1] if len(cl) > 1 else [0]):
                r2, r3 = run(s, nodes, z, label=f"{lab}, z={z}")
                worst = max(worst, r2, r3)
    print("max over all cases of Phi2/Phi1, Phi3/Phi1:", round(worst, 3))
