"""Explicit (N)-constants for the a != 1/2 cut prices (round12_gapO_offhalf.md section 5.4).

Under (N) (at most A log T zeros, with multiplicity, in each unit window of heights near T) a potential
sum_m F(x - gamma_m, v_m) with F >= 0 is at most A log T * K_F + O(1), where
    K_F := sum_{k in Z} sup_{y in [k, k+1]} sup_{v'} F(y, v')        (sup over the admissible levels v').
Prices compared (c > 0, deep range al >= c + 1/2, so no lone zeros, zeros at v' in [c - 1/2, c + 1/2]):
  K_beta  : F = G''(y + i(2c - al''), i v')   [crude TSP price: t <= sup beta]
  K_92    : F = (G_c - G)(y + ic, i v') + G_c(y + ic, i(2c - v')) - G_c(y+ic, i(2c-v'))*0
            i.e. the S_c-potential minus the S-potential on the line c (round 10, Prop 9.2), per zero
  laminar means per unit density: TSP crude  pi c (al'' - c)/al'' ;  Prop 9.2  pi (eta0 + c (1 + c/al)).
Gap O holds (exponent < 2) when A * K < 2 for the pointwise bound.  A ~ 0.38 for zeta from Trudgian's count
(README: |N(T) - main| <= 0.111 log T + ...; a unit window holds <= (1/2pi + 0.222) log T zeros).
Usage: nice -n 10 python3 -I r12_g3_constants.py
"""
import numpy as np

def G(xx, v, vp, a):
    """Green function of {|Im| < a}: -log|b|, b the Blaschke factor (writeup F3)"""
    X = np.pi * xx / (4 * a)
    s2 = np.sinh(np.clip(X, -300, 300)) ** 2
    num = s2 + np.sin(np.pi * (v - vp) / (4 * a)) ** 2
    den = s2 + np.cos(np.pi * (v + vp) / (4 * a)) ** 2
    with np.errstate(divide='ignore'):
        return -0.5 * (np.log(num) - np.log(den))

def supsum(F, K=60, ny=401):
    tot = 0.0
    for k in range(-K, K):
        y = np.linspace(k, k + 1, ny) + 1.3e-4   # shifted grid: the log singularities of G_c and G cancel, avoid inf - inf
        tot += np.nanmax(F(y))
    return tot

if __name__ == '__main__':
    eta0 = 0.05
    print(f"eta0 = {eta0}.  Columns: K_beta, K_92 (pointwise sup-sums);  A_max = 2/K;  laminar per-unit-density prices")
    print(f"{'al':>5} {'c':>5} | {'K_beta':>8} {'A_max':>6} | {'K_92':>8} {'A_max':>6} | {'lam TSPcr':>9} {'lam P9.2':>9} {'tilt(w=1/2)':>11}")
    for al in (1.0, 2.0, 5.0, 10.0):
        a2 = al + eta0
        for c in sorted(set([0.1, 0.25, 0.5, round(al / 2, 2), round(al - 0.6, 2)])):
            if not (0 < c <= al - 0.5): continue
            vps = np.linspace(c - 0.5, c + 0.5, 41)
            vb = 2 * c - a2
            Fb = lambda y: np.max(G(y[:, None], vb, vps[None, :], a2), axis=1)
            ac = a2 + c
            # Prop 9.2: (G_c - G)(y + ic, w) for the zero w plus G_c(y + ic, sigma w) for reflected lone zeros (none here)
            F92 = lambda y: np.max(G(y[:, None], 0.0, (vps - c)[None, :], ac) - G(y[:, None], c, vps[None, :], al), axis=1)
            Kb = supsum(Fb); K92 = supsum(F92)
            lamT = np.pi * c * (a2 - c) / a2; lam92 = np.pi * (eta0 + c * (1 + c / al)); tilt = np.pi * c * 0.5 / al
            print(f"{al:5.1f} {c:5.2f} | {Kb:8.3f} {2/Kb:6.3f} | {K92:8.3f} {2/K92:6.3f} | {lamT:9.3f} {lam92:9.3f} {tilt:11.3f}")
