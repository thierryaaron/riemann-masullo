"""Round 5: explicit constants for the write-up (writeup.md, sections 3 and 5).

(1) Theorem 2 (cut estimate):  c1 = int_R da / sqrt(sinh^2 a + 1/2),  A0 = 1 + c1/pi,
    A1(kappa) = (2 pi^{3/2})^{-1} int_{-1}^{1} sqrt(pi/4 sec(pi th/2)) J_kappa(th) dth,
    J_kappa(th)^2 = (pi/4) int_R e^{(8 kappa/pi)|a|} / (sinh^2 a + sin^2(pi th/4)) da.
(2) Key Lemma (two-centred weight rho = <eps(y-tau)>/<eps y>):
    delta_P(c) = (1/2pi) int_R (e^{c|a|}-1) (1/sinh|a| + sech a) da,   c = 4 alpha eps/pi  (Schur bound of [rho,P+]rho^-1)
    delta_M(eps) = (4 alpha/pi) eps [ (e-1) ln(1 + 1/(16 alpha^2 eps^2)) + 2 + K2 ],  K2 = 8 + 25 pi
    delta_X = (1 + 2 delta_P)^2 (1 + delta_M) - 1  must be <= 1/4.
"""
import numpy as np
from scipy.integrate import quad
from mpmath import mp, gamma, sqrt, pi as mpi

# ---------------- (1) Theorem 2
c1 = 2*quad(lambda a: 2*np.exp(-a)/np.sqrt((1-np.exp(-2*a))**2 + 2*np.exp(-2*a)), 0, np.inf, limit=200)[0]
A0 = 1 + c1/np.pi
print(f"c1 = {c1:.6f}   A0 = 1 + c1/pi = {A0:.6f}")

def J(kappa, th):
    s2 = np.sin(np.pi*th/4)**2
    k = 8*kappa/np.pi
    f = lambda a: 4*np.exp((k-2)*a)/((-np.expm1(-2*a))**2 + 4*s2*np.exp(-2*a))
    sc = max(abs(np.sin(np.pi*th/4)), 1e-12)
    pts = [p for p in (0.1*sc, sc, 10*sc) if p < 1]
    v = 2*(quad(f, 0, 1, points=pts or None, limit=800)[0] + quad(f, 1, np.inf, limit=400)[0])
    return np.sqrt(np.pi/4*v)

def A1(kappa):
    g = lambda th: np.sqrt(np.pi/4/np.cos(np.pi*th/2))*J(kappa, th)
    # integrable singularities at th = 0 (J ~ |th|^{-1/2}) and th = +-1 (sec^{1/2})
    # substitute th = u^2 near 0 (J ~ th^{-1/2}) and th = 1 - w^2 near 1 (sec^{1/2} ~ (1-th)^{-1/2})
    v1 = quad(lambda u: 2*u*g(u*u), 0, np.sqrt(0.5), limit=400)[0]
    v2 = quad(lambda w: 2*w*g(1 - w*w), 0, np.sqrt(0.5), limit=400)[0]
    v = 2*(v1 + v2)
    return v/(2*np.pi**1.5)

for kappa in [0.3, 0.5, 0.6, 0.7]:
    a1 = A1(kappa)
    print(f"kappa = {kappa}:  A1 = {a1:.4f}   A0 + 2 A1 = {A0 + 2*a1:.4f}")

# ---------------- (2) Key Lemma constants
def deltaP(c):
    def f(a):
        if a < 1e-8:
            return c*(1.0 + a)          # (e^{ca}-1)/sinh a -> c,  (e^{ca}-1) sech a -> 0
        return 2*(np.exp((c-1)*a) - np.exp(-a))*(1/(-np.expm1(-2*a)) + 1/(1+np.exp(-2*a)))
    return 2*quad(f, 0, np.inf, limit=400)[0]/(2*np.pi)

mp.dps = 20
def cp(p):   # || <.>^{-p} ||_{L^2(R)}
    return float(sqrt(sqrt(mpi)*gamma(p - 0.5)/gamma(p)))
K2 = 2**3 + 5*2*cp(1)*cp(1) + 5*2*cp(1)*cp(1) + 5*cp(1)*cp(1)
print(f"\nc_1 = ||<.>^-1||_2 = {cp(1):.6f} (sqrt(pi) = {np.sqrt(np.pi):.6f});  two-centred kernel bound K2 = {K2:.4f} (8 + 25 pi = {8+25*np.pi:.4f})")

def deltaM(eps, alpha):
    return (4*alpha/np.pi)*eps*((np.e - 1)*np.log(1 + 1/(16*alpha**2*eps**2)) + 2 + K2)

for alpha in [0.25, 0.5, 1.0, 2.0]:
    # largest eps on a log grid with delta_X <= 1/4
    best = None
    for eps in np.logspace(-6, 0, 600):
        c = 4*alpha*eps/np.pi
        if c >= 0.9:
            break
        dX = (1 + 2*deltaP(c))**2*(1 + deltaM(eps, alpha)) - 1
        if dX <= 0.25:
            best = (eps, deltaP(c), deltaM(eps, alpha), dX)
    eps, dP, dM, dX = best
    print(f"alpha = {alpha}: eps0 = {eps:.3e}  delta_P = {dP:.2e}  delta_M = {dM:.3f}  delta_X = {dX:.3f}")

# cosh-bump weight sigma = <eps' y>^2 with eps' = pi/(16 alpha), i.e. c = 4 alpha eps'/pi = 1/4 (writeup Thm 5.5, Step 2)
print(f"\ndelta_P(1/4) = {deltaP(0.25):.4f}  (sigma = <eps' y>^2, eps' = pi/(16 alpha))")
# threshold of delta_X = 1/4 (alpha = 1; alpha*eps is scale-free)
from scipy.optimize import brentq
dXf = lambda e: (1 + 2*deltaP(4*e/np.pi))**2*(1 + deltaM(e, 1.0)) - 1 - 0.25
print(f"delta_X = 1/4 at alpha*eps = {brentq(dXf, 1e-4, 1e-2):.4e}; eps0 = min(1, 1.72e-3/alpha) is used")
# line-c tail (writeup Thm 5.7): s0 = int_{-1}^1 sec(pi th/2)^{1/2} dth,  C_V(kappa) = s0 (pi/4)^{1/2} (pi/2)(1/2pi) (pi/4 - kappa)^{-1/2} / (1 - e^{-2})
s0 = 2*quad(lambda w: 2*w*np.cos(np.pi*(1 - w*w)/2)**-0.5, 0, 1, limit=200)[0]
for kappa in [0.3, 0.6]:
    CV = s0*np.sqrt(np.pi/4)*(np.pi/2)/(2*np.pi)/np.sqrt(np.pi/4 - kappa)/(1 - np.exp(-2))
    print(f"s0 = {s0:.4f};  C_V(kappa={kappa}) = {CV:.4f}  (uses W >= 4 alpha/pi)")
print(f"Poisson factor c_P(eps) = int (1/4a) sech(pi D/2a) e^{{eps|D|}} dD at 2 alpha eps/pi = 1e-3: "
      f"{quad(lambda a: 2*np.exp((1e-3-1)*a)/(1+np.exp(-2*a)), 0, np.inf)[0]/np.pi:.6f} (=1/2 at eps = 0)")
