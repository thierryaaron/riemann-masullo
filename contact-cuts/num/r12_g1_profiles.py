"""Gap O at a != 1/2, continuum (height-averaged) profiles.  Paper companion of round12_gapO_offhalf.md sections 3 and 4.

Strip S = {|v| < al}.  A row of zeros at level v' with density n (zeros per unit height) has height-averaged
potential u(v) = 2 pi n G1(v, v'),  G1(v, v') = (al - max(v, v'))(al + min(v, v')) / (2 al).
(Z2) about c = a - 1/2: zeros come in pairs c +- w (w <= 1/2 by (Z1), both in S-bar), on-line zeros (w = 0),
or lone zeros at v < 2c - al whose partner 2c - v lies above al (outside S-bar).  A lone zero's partner is a
zero of the same L-function, so it counts in the upper count (N) and in RvM: a lone row of density n_L uses
2 n_L of the zero density.

Part 1.  Line c: worst uniform tilt E*(al, c) (as in E10), in units of the total density n_tot:
    pairs   (pi c w / al),  w <= min(1/2, al - c)
    lone    (pi (al + v)(c - v) / al) / 2,  v in [max(-al, c - 1/2), 2c - al)
  drop on line c >= E* n_tot - O(1) for every crossing (round12_gapO_offhalf.md section 3).  Exponent d E*/(2 pi).

Part 2.  Free lines: three populations A (argmax c1), B (flat top on [c1, c3]), C (argmax c3 = c),
  arranged A B C B.  Every crossing has level >= M, every line has min <= M_AC := max_v min(u_A, u_C).
  drop_LB = M - M_AC = D_AC.  Reported per max density (N) and per mean density (RvM).
Run:  nice -n 10 python3 -I r12_g1_profiles.py
"""
import numpy as np

def G1(v, vp, al):
    return (al - np.maximum(v, vp)) * (al + np.minimum(v, vp)) / (2 * al)

def prof(levels, weights, al, V):
    """height-averaged potential per unit total density in S (weights sum to the density of each level)"""
    return 2 * np.pi * sum(w * G1(V, l, al) for l, w in zip(levels, weights))

def line_c_tilt(al, c):
    wmax = min(0.5, al - c)
    pairs = np.pi * c * wmax / al
    lone = 0.0; vbest = None
    lo, hi = max(-al, c - 0.5), 2 * c - al
    if lo < hi:
        vs = np.linspace(lo, hi, 20001)[:-1]
        f = np.pi * (al + vs) * (c - vs) / al / 2.0      # per unit TOTAL density (partner counted)
        i = np.argmax(f); lone = f[i]; vbest = vs[i]
    return pairs, lone, vbest

def three_region(al, c, kindA, wA=None, vL=None, ngrid=40001):
    """A: pairs at c+-wA (argmax c-wA)  or lone row at vL (argmax vL).
       C: on-line row at c.  B: mixture of A's population and on-line zeros with zero slope on [c1, c].
       Densities scaled so that all three peaks equal M.  Returns drop_LB / n_max and / n_mean,
       where densities count partners of lone zeros (N and RvM count all zeros)."""
    V = np.linspace(-al, al, ngrid)
    if kindA == 'pairs':
        levA, wtA = [c + wA, c - wA], [0.5, 0.5]; c1 = c - wA
        # slope on (c-wA, c): pairs give -pi c/al per unit density, on-line row above gives +pi(al-c)/al
        lam0 = c / al                         # on-line fraction of B that makes B flat on (c-wA, c)
        levB, wtB = [c, c + wA, c - wA], [lam0, 0.5 * (1 - lam0), 0.5 * (1 - lam0)]
        partnersA = 0.0; partnersB = 0.0
    else:
        levA, wtA = [vL], [1.0]; c1 = vL
        # lone row slope on (vL, c): -pi (al + vL)/al per unit; on-line +pi (al - c)/al
        r = (al + vL) / (al - c)              # n_on / n_lone for flatness
        levB, wtB = [vL, c], [1.0 / (1 + r), r / (1 + r)]
        partnersA = 1.0; partnersB = 1.0 / (1 + r)
    uA = prof(levA, wtA, al, V); uB = prof(levB, wtB, al, V); uC = prof([c], [1.0], al, V)
    nA, nB, nC = 1 / uA.max(), 1 / uB.max(), 1 / uC.max()     # densities giving peak 1
    uA, uB, uC = uA * nA, uB * nB, uC * nC
    MAC = np.max(np.minimum(uA, uC)); MABC = np.max(np.minimum(np.minimum(uA, uB), uC))
    # check B is flat (>= 1 - 1e-9) on [c1, c]
    sel = (V >= c1) & (V <= c)
    flat = uB[sel].min()
    D = 1 - MABC
    totA, totB, totC = nA * (1 + partnersA), nB * (1 + partnersB), nC
    nmax = max(totA, totB, totC); nmean = (totA + 2 * totB + totC) / 4
    return dict(c1=c1, D=D, flatB=flat, per_nmax=D / nmax, per_nmean=D / nmean,
                dens=(totA / nmax, totB / nmax, totC / nmax), MAC=MAC)

if __name__ == '__main__':
    print("Part 1. Line c: worst uniform tilt per unit total density (drop / n_tot), and d at which the")
    print("        line-c exponent d*E*/(2 pi) reaches 2 (obstruction threshold d_c = 4 pi / E*)")
    print(f"{'al':>5} {'c':>5} | {'pairs':>8} {'lone':>8} {'v_lone':>7} | {'E*':>8} {'d_c':>7}")
    for al, c in [(1.0, 0.1), (1.0, 0.3), (1.0, 0.45), (1.0, 0.6), (1.0, 0.9), (0.6, 0.3), (0.6, 0.45),
                  (0.8, 0.45), (0.8, 0.6), (0.4, 0.15), (0.3, 0.2), (2.0, 1.0), (2.0, 1.6), (5.0, 2.5), (5.0, 4.7)]:
        p, l, vb = line_c_tilt(al, c)
        E = max(p, l)
        vs = f"{vb:7.3f}" if vb is not None else "    -  "
        print(f"{al:5.2f} {c:5.2f} | {p:8.4f} {l:8.4f} {vs} | {E:8.4f} {4*np.pi/E:7.1f}")
    print()
    print("Part 2. Free lines, three regions A B C B (C = on-line row; B flat-topped bridge).")
    print("        drop_LB per max density (N) and per mean density (RvM); d_free = 4 pi / (drop per mean density)")
    print(f"{'al':>5} {'c':>5} {'A':>14} | {'c1':>6} {'D_AC/M':>8} {'flatB':>7} | {'/n_max':>8} {'/n_mean':>8} {'d_free':>7} | dens A,B,C / n_max")
    best = {}
    rows = []
    for al, c in [(1.0, 0.1), (1.0, 0.3), (1.0, 0.45), (1.0, 0.6), (1.0, 0.9), (0.6, 0.3), (0.6, 0.45),
                  (0.8, 0.45), (0.8, 0.6), (2.0, 1.0), (2.0, 1.6), (5.0, 2.5), (5.0, 4.7)]:
        wmax = min(0.5, al - c)
        r = three_region(al, c, 'pairs', wA=wmax)
        rows.append((al, c, f"pairs w={wmax:.2f}", r))
        lo, hi = max(-al, c - 0.5), 2 * c - al
        if lo < hi:
            bestr = None
            for vL in np.linspace(lo, hi, 41)[:-1]:
                rr = three_region(al, c, 'lone', vL=vL)
                if bestr is None or rr['per_nmean'] > bestr[1]['per_nmean']:
                    bestr = (vL, rr)
            rows.append((al, c, f"lone v={bestr[0]:.3f}", bestr[1]))
    for al, c, nm, r in rows:
        print(f"{al:5.2f} {c:5.2f} {nm:>14} | {r['c1']:6.3f} {r['D']:8.4f} {r['flatB']:7.4f} | {r['per_nmax']:8.4f} "
              f"{r['per_nmean']:8.4f} {4*np.pi/r['per_nmean']:7.1f} | " + " ".join(f"{x:.3f}" for x in r['dens']))
