"""Constants for E11s.md, Theorems 1 and 2 (alpha = 1 unless stated).
1. sum_pm ||k~(. + i(pm alpha - c))||_2^2 against the closed form (pi^2/(2 alpha)) sec(pi c/(2 alpha))   [Thm 1, Step 2]
2. the tail integral int_{|u|>=W} |k~(u + i beta)|^2 du against (pi/alpha)(1 - e^-2)^-2 e^{-pi W/(2 alpha)}  [Thm 1, Step 5]
3. s0, C_V(kappa), C_h(alpha)                                                                                    [Thm 1]
4. I_l = int l(|x|)^2 e^{-(3/2) sigma'' |x|} dx, l(x) = 1 + log(1 + alpha/x), sigma'' = pi/(4(alpha + eta0))      [Thm 2, P_Xi]
5. the pointwise constant of Lemma B3.2: (1/2pi) int |k~''(x + i(v - y'))| dv <= C l(|x|) e^{-sigma''|x|}, worst C  [Thm 2, P_Xi]
"""
import numpy as np
from scipy.integrate import quad

def ktil2(u, beta, a):
    return (np.pi / (4 * a)) ** 2 / (np.sinh(np.pi * u / (4 * a)) ** 2 + np.sin(np.pi * beta / (4 * a)) ** 2)

print("1. horizontal-side kernel norms")
for a in (1.0, 0.5, 3.0):
    for cr in (0.0, 0.3, 0.6, 0.9):
        c = cr * a
        tot = sum(2 * quad(lambda u: ktil2(u, b, a), 0, np.inf, limit=400)[0] for b in (a - c, -a - c))
        cf = (np.pi ** 2 / (2 * a)) / np.cos(np.pi * c / (2 * a))
        print(f"   alpha={a}, c/alpha={cr}: quadrature {tot:.10f}  closed form {cf:.10f}  rel {abs(tot-cf)/cf:.1e}")

print("2. tail integral, W with pi W/(4 alpha) >= 1")
for a in (1.0, 0.5):
    for W in (4 * a / np.pi, 3.0 * a, 8.0 * a):
        for b in (0.0, a, 1.9 * a):
            tail = 2 * quad(lambda u: ktil2(u, b, a), W, np.inf, limit=400)[0]
            bd = (np.pi / a) * (1 - np.exp(-2)) ** -2 * np.exp(-np.pi * W / (2 * a))
            print(f"   alpha={a}, W={W:.3f}, beta={b:.2f}: tail {tail:.4e}  bound {bd:.4e}  ok={tail <= bd}")

print("3. s0, C_V, C_h")
s0 = quad(lambda t: 1 / np.sqrt(np.cos(np.pi * t / 2)), -1, 1, limit=400)[0]
print(f"   s0 = {s0:.4f}")
for kap in (0.3, 0.6):
    CV = s0 * (np.pi / 4) ** 0.5 * (np.pi / 2) / (2 * np.pi) * (np.pi / 4 - kap) ** -0.5 / (1 - np.exp(-2))
    print(f"   C_V({kap}) = {CV:.4f}")
print(f"   C_h(alpha) = alpha^(-1/2) (1 - e^-2)^-1 = {1/(1-np.exp(-2)):.4f} alpha^(-1/2)")

print("4. I_l and the window factor of P_Xi")
for a in (1.0,):
    for eta0 in (0.3, 0.1, 0.01):
        sg = np.pi / (4 * (a + eta0))
        Il = 2 * quad(lambda t: (1 + np.log(1 + a / t)) ** 2 * np.exp(-1.5 * sg * t), 0, np.inf, limit=400)[0]
        print(f"   alpha={a}, eta0={eta0}: sigma''={sg:.4f}, I_l={Il:.4f}, 1.9 I_l^1/2={1.9*np.sqrt(Il):.3f}")

print("5. constant of the pointwise bound of Lemma B3.2 (worst over x and the vertical position y' of zeta)")
for a in (1.0, 0.3, 3.0):
    for eta0 in (0.5 * a if a <= 2 else 1.0, 0.1 * a):
        a2 = a + eta0; sg = np.pi / (4 * a2); worst = 0
        for x in np.geomspace(1e-4 * a, 20 * a, 120):
            for yp in np.linspace(-(a + eta0 / 2), a + eta0 / 2, 9):
                f = lambda v: sg / np.sqrt(np.sinh(sg * x) ** 2 + np.sin(sg * (v - yp)) ** 2)
                val = quad(f, -a2, a2, points=[yp] if abs(yp) < a2 else None, limit=400)[0] / (2 * np.pi)
                worst = max(worst, val / ((1 + np.log(1 + a / x)) * np.exp(-sg * x)))
        print(f"   alpha={a}, eta0={eta0:.3g}: max of |I|/(e^mu l e^(-sigma''|x|)) = {worst:.4f}  (claimed <= 1.9)")
