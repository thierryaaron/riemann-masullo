"""Line-c bumps p^(c)_tau in the E12 Fourier model: tau^2 ||A G p^(c)_tau||_cosh should be flat and O(1) uniformly in c."""
import numpy as np, sys
import r5_keylemma as K
al = K.alpha
def Ptau_c(tau, c):
    z1 = K.y + 1j*al - tau; z2 = K.y - 1j*al - tau
    f = lambda z: (1/(4*al - c - 1j*z) + 1/(4*al + c + 1j*z))/(2*np.pi)
    return f(z1), f(z2)
def run(name, cfg, c, taus=(10, 40, 160, 640)):
    out = []
    for tau in taus:
        P = Ptau_c(tau, c)
        Gp = cfg.Gp(P); rhs = cfg.Pp(P); yt, its = cfg.solve(rhs)
        corr = cfg.Gp(K.Me(*yt)); GP = (Gp[0] - corr[0], Gp[1] - corr[1])
        out.append(f"{tau}:{tau**2*K.nrm(K.Aphi(GP)):.4f}")
    print(f"{name:22s} c={c:+.2f}  tau^2|AGp^(c)|: " + "  ".join(out), flush=True)
h = 2*np.pi/20; g = np.arange(5, 6000.0, h); g = np.concatenate([-g[::-1], g])
lat = K.Config(g, np.zeros(len(g)))
for c in [0.0, 0.6, -0.9, 0.99]:
    run("lattice (centre)", lat, c)
for cl in [0.6, -0.9]:
    cfg = K.Config(g, -cl*np.ones(len(g)))      # zeros on Im zeta = cl  (b = -cl)
    run(f"lattice on line {cl:+.1f}", cfg, cl)
