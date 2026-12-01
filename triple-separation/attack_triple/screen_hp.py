"""Perfect symmetric screens P = {+-1, +-mu, +-nu} of research_7406_mid/run_kappa2.py, re-solved to
60 digits (mpmath findroot, homogeneous model phi = -|t|^beta): lam_V = kap_D = 0
(the other two far-field coefficients vanish by symmetry).  Output: screens_hp.txt."""
import os
import mpmath as mp
mp.mp.dps = 80

def far(P, s, src):
    s = mp.mpf(s); nodes = [mp.mpf(0)] + list(P); n = len(nodes)
    phi = lambda t: -abs(t) ** (s - 1)
    dphi = lambda t: -(s - 1) * abs(t) ** (s - 2) * mp.sign(t)
    A = mp.matrix(n + 1, n + 1); b = mp.matrix(n + 1, 1)
    for i, x in enumerate(nodes):
        for j, y in enumerate(nodes):
            A[i, j] = phi(x - y)
        A[i, n] = 1
        b[i] = (1 if i == 0 else 0) if src == "V" else -dphi(x)
    for j in range(n):
        A[n, j] = 1
    q = mp.lu_solve(A, b)
    lam = q[n]
    kap = -mp.fsum(q[i] * nodes[i] for i in range(1, n)) + (1 if src == "D" else 0)
    return lam, kap

start = {2.25: (2.578148, 26.294110), 2.5: (1.912836, 12.637818), 2.75: (1.625459, 8.644514)}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "screens_hp.txt"), "w") as fo:
    for s, (m0, n0) in start.items():
        P = lambda m, n: [mp.mpf(1), -mp.mpf(1), m, -m, n, -n]
        F = lambda m, n: [far(P(m, n), s, "V")[0], far(P(m, n), s, "D")[1]]
        sol = mp.findroot(F, (mp.mpf(m0), mp.mpf(n0)), tol=mp.mpf(10) ** -70)
        m, n = sol[0], sol[1]
        res = F(m, n)
        lv, kv = far(P(m, n), s, "V"); ld, kd = far(P(m, n), s, "D")
        print(f"s={s}: mu={mp.nstr(m, 60)} nu={mp.nstr(n, 60)}  residuals lamV={mp.nstr(lv,3)} kapV={mp.nstr(kv,3)} lamD={mp.nstr(ld,3)} kapD={mp.nstr(kd,3)}")
        fo.write(f"{s} {mp.nstr(m, 65)} {mp.nstr(n, 65)}\n")
