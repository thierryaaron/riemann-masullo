"""s = 3 (beta = 2): symmetric triple {-h/2, 0, h/2} inside L geometric levels of symmetric screens
+-d_k*{1, mu_k, nu} (nu fixed), d_k = d_1 * R0^(k-1), d_1 = R0 * h.  At s = 3 the first-moment lemma
(report.md section 2) allows only a bounded ratio per level, up to a logarithm, so geometric levels
are the extremal shape.  Tuning (one parameter per level): the odd lift of the triple
(data +1 at h/2, -1 at -h/2) has zero first moment over the cluster C_k = triple + levels 1..k,
i.e. no dipole far field beyond level k.  Solved jointly by mp.findroot.
Reports max_z Phi_z over all zeros (row factor of research_7406_mid/mpconf.analyse) for tuned and
untuned (mu_k = mu0) screens, against the isolated triple.
usage: python3 s3_screens.py R0 nu mu_untuned L1,L2,... mu_start"""
import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import numpy as np, mpmath as mp
from mpconf import analyse, K as Kc

s = 3.0
R0 = mp.mpf(sys.argv[1]); nu = mp.mpf(sys.argv[2]); mu0 = mp.mpf(sys.argv[3])
Ls = [int(x) for x in sys.argv[4].split(",")]
sig = mp.mpf(s) / 2

def config(h, L, mus):
    t = [-h / 2, mp.mpf(0), h / 2]; d = R0 * h; idx = [3]
    for k in range(L):
        for f in (1, mus[k], nu):
            t += [f * d, -f * d]
        idx.append(len(t)); d *= R0
    return t, idx

def moments(h, L, mus):
    t, idx = config(h, L, mus); n = len(t)
    G = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            G[i, j] = G[j, i] = Kc(t[i] - t[j], sig)
    e = mp.matrix(n, 1); e[2] = 1; e[0] = -1
    c = mp.lu_solve(G, e)
    # first moment over C_k, normalised by the moment over the triple alone
    m_tr = mp.fsum(c[j] * t[j] for j in range(3))
    return [mp.fsum(c[j] * t[j] for j in range(idx[k + 1])) / m_tr for k in range(L)]

for L in Ls:
    top = mp.mpf('0.05')
    h = top / (nu * R0 ** L)
    mp.mp.dps = int(6.6 * float(-mp.log10(h)) + 60)
    t0 = time.time()
    # level-by-level start: one level at a time from inside, then joint Newton
    mus = [mp.mpf(sys.argv[5])] * L if len(sys.argv) > 5 else [mu0] * L
    try:
        sol = mp.findroot(lambda *x: moments(h, L, list(x)), mus, tol=mp.mpf(10) ** (-mp.mp.dps // 3), maxsteps=50)
        mus = [sol[i] for i in range(L)] if isinstance(sol, mp.matrix) else [sol]
        ok = True
    except Exception as ex:
        ok = False; print("  findroot failed:", str(ex)[:100])
    t, idx = config(h, L, mus)
    a = analyse(t, s); ph = [float(x) for x in a["Phi"]]
    tu, _ = config(h, L, [mu0] * L)
    au = analyse(tu, s); phu = [float(x) for x in au["Phi"]]
    iso = max(float(x) for x in analyse([-h / 2, mp.mpf(0), h / 2], s)["Phi"])
    zmax = int(np.argmax(ph))
    print(f"s=3 R0={float(R0):.0e} L={L} h={float(h):.1e}: {len(t)} zeros; tuned mu={[mp.nstr(m, 8) for m in mus]} (ok={ok})\n"
          f"   max Phi tuned = {max(ph):.4g} at |t|={abs(float(t[zmax])):.1e}, Phi(triple) = {ph[0]:.3g},{ph[1]:.3g},{ph[2]:.3g}\n"
          f"   max Phi untuned (mu={float(mu0)}) = {max(phu):.4g}, Phi(triple) = {phu[0]:.3g}; isolated triple = {iso:.3g}  [{time.time()-t0:.0f}s, dps {mp.mp.dps}]", flush=True)
