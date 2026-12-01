"""E11: Key Lemma test.  p_s = (1/2pi) e^{-4a|x|} e^{-i s x} (the kernel of M_e = e^{-4a|x|} written through the real line:
M_e f = int_R F(s) p_s ds).  Corner = A G M_e S' Pi_K = J o R with J g = int g(s) A G p_s ds, R U = (Pi'_K U)|_R.
Key Lemma: ||A G p_s||_max <= C/s^2 (G = max-weight projection onto Theta).  Grid model (model.py in this directory)."""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from model import Model
alpha = 1.0
def run(L, s_w, k=8, T0=80.0):
    h = 2*np.pi/L; H = 0.64*L + 8
    n = np.arange(int((T0 - H)/h), int((T0 + H)/h) + 1)
    c1 = int(round((T0 - 3)/h)); c2 = int(round((T0 + 3)/h))
    rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
    g = np.array([i for i in n if i not in rm])*h
    gam = np.concatenate([g, -g[::-1]])
    m = Model(alpha, s_w, 1j*gam, weight="max", dx=0.004, delta=1.0)
    x = m.x; hw = 0.5*m.logw
    out = []
    for s in [5, 10, 20, 40, T0 - 30, T0 - 10, T0, T0 + 10]:
        p = np.exp(-4*alpha*np.abs(x) - 1j*s*x)/(2*np.pi)
        v = np.exp(hw)*p*np.sqrt(m.dx)              # scaled coordinates (Euclidean = W norm)
        Gv = v - m.Q @ (m.Q.conj().T @ v)
        AGv = m._apply_A_scaled(Gv[:, None])[:, 0]
        Av = m._apply_A_scaled(v[:, None])[:, 0]
        out.append((s, np.linalg.norm(AGv), np.linalg.norm(Av), np.linalg.norm(v)))
    print(f"L={L} s_weight={s_w} (zeros heights {T0-H:.0f}..{T0+H:.0f}, mirrored):")
    for s, ag, a_, nv in out:
        print(f"   s={s:6.1f}  ||A G p_s||={ag:.3e}  s^2*||AGp_s||={s*s*ag:8.4f}   ||A p_s||={a_:.3e} s^2*||Ap_s||={s*s*a_:8.4f}  ||p_s||={nv:.3f}", flush=True)
for L in [20.0, 28.0]:
    for sw in [0.0, 2.0]:
        run(L, sw)
