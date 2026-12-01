"""Referee check (independent of gpot.py except for the function under test, which is re-typed here).

1. The strip Green function used by gpot.logb / num/r10_pot.logb against the conformal-map formula
   G_S(z, w) = G_H(E(z), E(w)),  E(z) = exp(pi z / (2 al)) maps {|Im z| < al} onto the right half-plane H,
   G_H(W, W0) = log |(W + conj(W0)) / (W - W0)|.
2. Height average:  int G(x + iv, iv') dx = 2 pi G1(v, v').
3. Fourier transform:  int G(x + iv, iv') e^{-i xi x} dx = 2 pi sinh(xi(al - max)) sinh(xi(al + min)) / (xi sinh(2 al xi)).
4. Row on its own line (Prop 3.1 step 2): min_x [U_row(x + iv') - mean] >= -log 2 - sum_j |rho_j|/j, and the
   deviation at distance r (step 3).
5. Tilt identity G1(v,c+w) + G1(v,c-w) = al - w - c v/al on [c-w, c+w], and Lemma 5.1(c), in exact rationals.
Run: nice -n 10 python3 -I green_check.py
"""
import numpy as np
from fractions import Fraction as F
from scipy import integrate

def G_report(x, v, xm, vm, al):
    X = np.clip(np.pi * (x - xm) / (4 * al), -300, 300)
    s2 = np.sinh(X) ** 2
    num = s2 + np.sin(np.pi * (v - vm) / (4 * al)) ** 2
    den = s2 + np.cos(np.pi * (v + vm) / (4 * al)) ** 2
    return -0.5 * (np.log(num) - np.log(den))

def G_conf(x, v, xm, vm, al):
    z = x + 1j * v; w = xm + 1j * vm
    Ez = np.exp(np.pi * z / (2 * al)); Ew = np.exp(np.pi * w / (2 * al))
    return np.log(np.abs((Ez + np.conj(Ew)) / (Ez - Ew)))

def G1(v, vp, al):
    return (al - max(v, vp)) * (al + min(v, vp)) / (2 * al)

rng = np.random.default_rng(11)
worst = 0.0
for _ in range(20000):
    al = rng.uniform(0.2, 6)
    v, vm = rng.uniform(-al, al, 2) * 0.999
    x, xm = rng.uniform(-3, 3, 2) * al
    a, b = G_report(x, v, xm, vm, al), G_conf(x, v, xm, vm, al)
    worst = max(worst, abs(a - b) / (1 + abs(b)))
print(f"1. max relative |G_report - G_conformal| over 20000 random points: {worst:.2e}")
# boundary value and log singularity
al = 1.3
print(f"   boundary: G at v = +al: {G_report(0.7, al, 0.1, 0.4, al):.2e}, v = -al: {G_report(0.7, -al, 0.1, 0.4, al):.2e}")
d = 1e-6
print(f"   G + log|z - w| near w: {G_report(0.1 + d, 0.4, 0.1, 0.4, al) + np.log(d):.6f} (finite)")

worst = 0.0
for al, v, vp in [(1, 0.3, -0.2), (1, -0.9, 0.5), (0.6, 0.0, 0.3), (2, 1.5, 1.0), (5, -2, 4.7)]:
    f = lambda x: G_report(x, v, 0.0, vp, al)
    I = 2 * integrate.quad(f, 0, np.inf, limit=400)[0] if v != vp else None
    worst = max(worst, abs(I - 2 * np.pi * G1(v, vp, al)))
print(f"2. max |int G dx - 2 pi G1| over 5 cases: {worst:.2e}")

worst = 0.0
for al, v, vp, xi in [(1, 0.3, -0.2, 2.0), (1, -0.9, 0.5, 7.0), (0.6, 0.0, 0.3, 3.3), (2, 1.5, 1.0, 1.1)]:
    f = lambda x: G_report(x, v, 0.0, vp, al) * np.cos(xi * x)
    I = 2 * integrate.quad(f, 0, 60, limit=2000)[0]
    mx, mn = max(v, vp), min(v, vp)
    pred = 2 * np.pi * np.sinh(xi * (al - mx)) * np.sinh(xi * (al + mn)) / (xi * np.sinh(2 * al * xi))
    worst = max(worst, abs(I - pred))
print(f"3. max |FT - 2 pi sinh sinh/(xi sinh 2 al xi)| over 4 cases: {worst:.2e}")

print("4. a periodic row of spacing h at level vp (al = 1): its own line and distance r")
for al, vp, h in [(1.0, -0.2, 0.1), (1.0, 0.8, 0.1), (0.6, -0.15, 2 / 19.0986)]:
    k = np.arange(-4000, 4001)
    x = np.linspace(0, h, 401)
    U = np.array([G_report(xx, vp, k * h + h / 2, vp, al).sum() for xx in x])
    mean = 2 * np.pi / h * G1(vp, vp, al)
    js = np.arange(1, 200); xi = 2 * np.pi * js / h
    e4 = np.exp(-4 * al * xi)
    rho = np.abs(-2 * e4 / (1 - e4) + (np.exp(-2 * xi * (al - abs(vp))) + np.exp(-2 * xi * (al + abs(vp)))) / (1 - e4))
    tail = np.sum(rho / js)
    print(f"   al={al} v'={vp:+.2f} h={h:.4f}: min_x U - mean = {np.min(U) - mean:+.6f}  (bound -log2 - tail = {-np.log(2) - tail:+.6f};"
          f" claimed |rho_j| <= 2 e^(-4 pi j (al-|v'|)/h): {rho[0]:.2e} <= {2*np.exp(-4*np.pi*(al-abs(vp))/h):.2e})")
    for r in (0.05, 0.1, 0.3):
        if abs(vp + r) >= al: continue
        Ur = np.array([G_report(xx, vp + r, k * h + h / 2, vp, al).sum() for xx in x])
        mean_r = 2 * np.pi / h * G1(vp + r, vp, al)
        dev = np.max(np.abs(Ur - mean_r))
        bnd = -np.log(1 - np.exp(-2 * np.pi * r / h)) / (1 - np.exp(-8 * np.pi * al / h))
        print(f"      r={r}: max|U - mean| = {dev:.3e}  bound {bnd:.3e}  ok={dev <= bnd * (1 + 1e-6)}")

print("5. exact rational checks")
bad = 0
import random
random.seed(1)
for _ in range(3000):
    al = F(random.randint(1, 50), random.randint(1, 10))
    c = al * F(random.randint(1, 99), 100)
    w = (al - c) * F(random.randint(0, 100), 100)
    v = c - w + 2 * w * F(random.randint(0, 100), 100)
    lhs = G1(v, c + w, al) + G1(v, c - w, al)
    if lhs != al - w - c * v / al: bad += 1
print(f"   tilt identity on [c-w, c+w]: {bad} failures in 3000 exact trials")
bad = 0
for _ in range(3000):
    al = F(random.randint(1, 50), random.randint(1, 10))
    c = al * F(random.randint(1, 99), 100)
    w = (al - c) * F(random.randint(0, 100), 100)
    v = (2 * c - al) + (al - c) * F(random.randint(0, 100), 100)      # v in [2c - al, c]
    f = lambda u: G1(u, c + w, al) + G1(u, c - w, al)
    if f(v) - f(2 * c - v) != 2 * c * (c - v) / al: bad += 1
print(f"   Lemma 5.1(c) (pair c +- w, w <= al - c, v in [2c-al, c]): {bad} failures in 3000 exact trials")
