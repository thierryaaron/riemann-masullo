"""Round 5: constants of the cut estimate (writeup Theorem 3.4) on the evaluation line Im z = c (c = a - 1/2).
A0(c) = sqrt(2 M(|c|/alpha)) +, M(r) = ((1+r)/(1-r))^{(1+r)/2} (1-r)/2 (Plancherel: ||U(.+ic)||^2 <= 2 pi M ||U||^2), max_{+-} c1(sin(pi(alpha -+ c)/4alpha))/pi,  c1(s) = int_R da/sqrt(sinh^2 a + s^2)
A1(c,k) = (2 pi^{3/2})^{-1} (pi/4)^{1/2} int_{-1}^{1} sec(pi th/2)^{1/2} J_k(th - c/alpha) dth,
J_k(th)^2 = (pi/4) int_R e^{(8k/pi)|a|}/(sinh^2 a + sin^2(pi th/4)) da.   (alpha = 1; the constants are scale-free.)"""
import numpy as np
from scipy.integrate import quad
def c1(s):
    f = lambda a: 2*np.exp(-a)/np.sqrt((-np.expm1(-2*a))**2 + 4*s*s*np.exp(-2*a))
    pts = [p for p in (0.1*s, s, 10*s) if p < 1]
    return 2*(quad(f, 0, 1, points=pts or None, limit=400)[0] + quad(f, 1, np.inf, limit=200)[0])
def J(k, th):
    s = abs(np.sin(np.pi*th/4)); s = max(s, 1e-14); kk = 8*k/np.pi
    f = lambda a: 4*np.exp((kk-2)*a)/((-np.expm1(-2*a))**2 + 4*s*s*np.exp(-2*a))
    pts = [p for p in (0.1*s, s, 10*s) if p < 1]
    return np.sqrt(np.pi/4*2*(quad(f, 0, 1, points=pts or None, limit=800)[0] + quad(f, 1, np.inf, limit=400)[0]))
def A1(c, k):
    g = lambda th: np.cos(np.pi*th/2)**-0.5*J(k, th - c)
    # singularities: th = c (J ~ |th-c|^{-1/2}) and th = +-1 (sec^{1/2}); integrate piecewise with sqrt substitutions
    def piece(a, b, sing_left, sing_right):
        m = 0.5*(a + b); v = 0
        if sing_left: v += quad(lambda u: 2*u*g(a + u*u), 0, np.sqrt(m - a), limit=400)[0]
        else: v += quad(g, a, m, limit=400)[0]
        if sing_right: v += quad(lambda u: 2*u*g(b - u*u), 0, np.sqrt(b - m), limit=400)[0]
        else: v += quad(g, m, b, limit=400)[0]
        return v
    v = piece(-1, c, True, True) + piece(c, 1, True, True)
    return np.sqrt(np.pi/4)*v/(2*np.pi**1.5)
print("  c/alpha |   A0(c)  | A1(c, 0.6) | A0 + 2 A1")
for c in [0.0, 0.3, 0.6, 0.9, 0.99]:
    M = ((1+c)/(1-c))**((1+c)/2)*(1-c)/2
    a0 = np.sqrt(2*M) + max(c1(np.sin(np.pi*(1 - c)/4)), c1(np.sin(np.pi*(1 + c)/4)))/np.pi
    a1 = A1(c, 0.6)
    print(f"  {c:5.2f}   | {a0:8.4f} | {a1:9.4f}  | {a0 + 2*a1:8.4f}")
