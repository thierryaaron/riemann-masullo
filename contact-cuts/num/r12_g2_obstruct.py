"""2-D check of the obstructions of round12_gapO_offhalf.md sections 3 and 4 (exact strip potential, curved crossings).

For each configuration (periodic, (Z1), (Z2) about Im = c, upper count) it prints
  pi*        min over crossings Gamma (anywhere) of max_Gamma U                       [grid bottleneck]
  hbar       max_v min_x U(x + i v): the best straight horizontal barrier; every crossing has level >= hbar
  Q(c)       curved drop on the critical line c = a - 1/2: min over crossings of max_Gamma [env_c + U]
  Q(best)    min over the evaluation lines c' of the scan of the curved drop, and the minimising line
  and the same divided by the density n = L/2pi (zeros per unit height, partners of lone zeros counted).
Configurations:
  pairs  : pairs c +- w, one population (line-c tilt)
  lone   : one lone row at vL (partners above al, outside the strip)
  holes  : all zeros on the line c (RH-type at a != 1/2) with periodic holes of length H
  three  : regions A B C B of length ell: A pairs c +- w; B flat-topped bridge (on-line fraction c/al
           plus pairs c +- w); C on-line, density chosen so that the three height-averaged peaks agree
  three_lone : A = lone row at vL, B = bridge (lone + on-line), C = on-line
Usage: nice -n 10 python3 -I r12_g2_obstruct.py CONFIG L [kap]
"""
import sys, time, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from r12_gpot import scan, rows

def G1(v, vp, al):
    return (al - np.maximum(v, vp)) * (al + np.minimum(v, vp)) / (2 * al)

def build(name, n):
    if name == 'pairs':
        al, c, w, P = 1.0, 0.3, 0.5, 4.0
        g1, v1 = rows(0, P, n / 2, c + w); g2, v2 = rows(0, P, n / 2, c - w)
        return al, c, P, np.r_[g1, g2], np.r_[v1, v2], dict(pred=np.pi * c * w / al, what='pi c w/al')
    if name == 'lone':
        al, c, vL, P = 0.6, 0.3, -0.15, 4.0
        g1, v1 = rows(0, P, n / 2, vL)          # lone density n/2: the partners (above al) use the other n/2
        return al, c, P, g1, v1, dict(pred=0.5 * np.pi * (al + vL) * (c - vL) / al, what='(pi/2)(al+v)(c-v)/al')
    if name.startswith('holes'):
        al = 1.0; c = float(name.split('_')[1]) if '_' in name else 0.3
        H, P = 0.5, 2.0
        g1, v1 = rows(H / 2, P - H / 2, n, c)   # row with a hole of length H around 0 mod P
        return al, c, P, g1, v1, dict(pred=np.nan, what='(no 1-D prediction)')
    if name.startswith('three_eq'):
        # Equal zero density n in every region, regular spacing: compatible with (S) and with any input that
        # constrains only the heights.  A: pairs c +- wA.  B: bridge, on-line fraction c/al + pairs c +- wA
        # (flat on [c - wA, c]).  C: on-line fraction lamC + pairs c +- wC with (1 - lamC) wC = wA (al - c)/al,
        # so that C peaks at c with the same height P_wA as A and B.
        parts = name.split('_'); al = 1.0; c = float(parts[2]) if len(parts) > 2 else 0.3
        wC = min(0.5, al - c); wA = 0.6 * wC; ell = 2.5; P = 4 * ell
        lam0 = c / al; lamC = 1 - wA * (al - c) / (al * wC)
        assert lamC > c / al
        V = np.linspace(-al, al, 20001)
        uA = np.pi * (G1(V, c + wA, al) + G1(V, c - wA, al))
        uB = 2 * np.pi * (lam0 * G1(V, c, al) + 0.5 * (1 - lam0) * (G1(V, c + wA, al) + G1(V, c - wA, al)))
        uC = 2 * np.pi * (lamC * G1(V, c, al) + 0.5 * (1 - lamC) * (G1(V, c + wC, al) + G1(V, c - wC, al)))
        print(f"   [three_eq] peaks per unit density A,B,C = {uA.max():.5f} {uB.max():.5f} {uC.max():.5f}; argmax "
              f"{V[uA.argmax()]:+.3f} {V[uB.argmax()]:+.3f} {V[uC.argmax()]:+.3f}; lamC = {lamC:.3f}")
        gs, vs = [], []
        def add(gv):
            gs.append(gv[0]); vs.append(gv[1])
        add(rows(0, ell, n / 2, c + wA)); add(rows(0, ell, n / 2, c - wA))
        for x0 in (ell, 3 * ell):
            add(rows(x0, x0 + ell, n * lam0, c))
            add(rows(x0, x0 + ell, n * (1 - lam0) / 2, c + wA)); add(rows(x0, x0 + ell, n * (1 - lam0) / 2, c - wA))
        add(rows(2 * ell, 3 * ell, n * lamC, c))
        add(rows(2 * ell, 3 * ell, n * (1 - lamC) / 2, c + wC)); add(rows(2 * ell, 3 * ell, n * (1 - lamC) / 2, c - wC))
        M = uA.max() * n; MAC = np.max(np.minimum(uA, uC)) * n
        return al, c, P, np.concatenate(gs), np.concatenate(vs), dict(pred=(M - MAC) / n, what='continuum D_AC / n')
    if name.startswith('three_holes'):
        # RH-type: every zero on the critical line c.  Regions A B C B of length ell; A and B are rows with
        # periodic holes (length HA, HB, period Ph), C a full row.  Densities equalise the height maxima of the
        # continuum hole-centre profiles (A, B) and of the full row (C).
        al = 1.0; c = float(name.split('_')[2]) if name.count('_') >= 2 else 0.5
        ell, Ph, HA, HB = 2.5, 1.25, 1.0, 0.5
        P = 4 * ell
        Vq = np.linspace(-al * 0.999, al * 0.999, 801)
        def centre_profile(H):
            t = np.linspace(-6 * P, 6 * P, 240001); dt = t[1] - t[0]
            occ = (np.mod(t, Ph) >= H / 2) & (np.mod(t, Ph) <= Ph - H / 2) if H > 0 else np.ones_like(t, bool)   # hole centred at t = 0
            prof = []
            for v in Vq:
                X = np.pi * t / (4 * al)
                s2 = np.sinh(np.clip(X, -300, 300)) ** 2
                G = -0.5 * (np.log(s2 + np.sin(np.pi * (v - c) / (4 * al)) ** 2 + 1e-300) - np.log(s2 + np.cos(np.pi * (v + c) / (4 * al)) ** 2))
                prof.append(np.sum(G * occ) * dt)
            return np.array(prof)
        pA, pB = centre_profile(HA), centre_profile(HB)
        pC = 2 * np.pi * G1(Vq, c, al)
        mA, mB, mC = pA.max(), pB.max(), pC.max()
        nA, nB, nC = 1 / mA, 1 / mB, 1 / mC
        s = n / max(nA, nB, nC); nA, nB, nC = nA * s, nB * s, nC * s
        gs, vs = [], []
        def add(gv):
            gs.append(gv[0]); vs.append(gv[1])
        def holed(x0, dens, H):
            for k in range(int(round(ell / Ph))):
                a0 = x0 + k * Ph
                add(rows(a0 + H / 2, a0 + Ph - H / 2, dens, c))
        holed(0, nA, HA); holed(ell, nB, HB); add(rows(2 * ell, 3 * ell, nC, c)); holed(3 * ell, nB, HB)
        MAC = np.max(np.minimum(pA * nA, pC * nC)); M = 1.0 * n * 0 + pA.max() * nA
        print(f"   [three_holes] argmax lines A,B,C = {Vq[pA.argmax()]:+.3f} {Vq[pB.argmax()]:+.3f} {Vq[pC.argmax()]:+.3f};"
              f" row densities A,B,C / n = {nA/n:.3f} {nB/n:.3f} {nC/n:.3f}")
        return al, c, P, np.concatenate(gs), np.concatenate(vs), dict(pred=(M - MAC) / n, what='continuum D_AC / n (holes)')
    if name.startswith('three_lone'):
        al, c, vL, ell = 0.6, 0.3, -0.2, 2.5
        P = 4 * ell
        r = (al + vL) / (al - c)                 # on-line / lone density in B for zero slope on (vL, c)
        V = np.linspace(-al, al, 20001)
        uA = 2 * np.pi * G1(V, vL, al)
        uB = 2 * np.pi * (G1(V, vL, al) + r * G1(V, c, al)) / (1 + r)
        uC = 2 * np.pi * G1(V, c, al)
        nA, nB, nC = 1 / uA.max(), 1 / uB.max(), 1 / uC.max()
        # densities in units of the largest total density (lone zeros count twice)
        tot = np.array([2 * nA, nB * (2 / (1 + r) + r / (1 + r)), nC]); s = n / tot.max()
        nA, nB, nC = nA * s, nB * s, nC * s
        gs, vs = [], []
        def add(gv):
            gs.append(gv[0]); vs.append(gv[1])
        add(rows(0, ell, nA, vL))
        add(rows(ell, 2 * ell, nB / (1 + r), vL)); add(rows(ell, 2 * ell, nB * r / (1 + r), c))
        add(rows(2 * ell, 3 * ell, nC, c))
        add(rows(3 * ell, 4 * ell, nB / (1 + r), vL)); add(rows(3 * ell, 4 * ell, nB * r / (1 + r), c))
        MAC = np.max(np.minimum(uA * nA, uC * nC)); M = uA.max() * nA
        return al, c, P, np.concatenate(gs), np.concatenate(vs), dict(pred=(M - MAC) / n, what='continuum D_AC / n')
    if name.startswith('three'):
        parts = name.split('_')
        al = float(parts[2]) if len(parts) > 2 else 1.0; c = float(parts[1]) if len(parts) > 1 else 0.3
        w = min(0.5, al - c); ell = 2.5 * al; P = 4 * ell
        lam0 = c / al
        V = np.linspace(-al, al, 20001)
        uA = np.pi * (G1(V, c + w, al) + G1(V, c - w, al))
        uB = 2 * np.pi * (lam0 * G1(V, c, al) + 0.5 * (1 - lam0) * (G1(V, c + w, al) + G1(V, c - w, al)))
        uC = 2 * np.pi * G1(V, c, al)
        nA, nB, nC = 1 / uA.max(), 1 / uB.max(), 1 / uC.max()
        s = n / max(nA, nB, nC); nA, nB, nC = nA * s, nB * s, nC * s
        gs, vs = [], []
        def add(gv):
            gs.append(gv[0]); vs.append(gv[1])
        add(rows(0, ell, nA / 2, c + w)); add(rows(0, ell, nA / 2, c - w))
        for x0 in (ell, 3 * ell):
            add(rows(x0, x0 + ell, nB * lam0, c))
            add(rows(x0, x0 + ell, nB * (1 - lam0) / 2, c + w)); add(rows(x0, x0 + ell, nB * (1 - lam0) / 2, c - w))
        add(rows(2 * ell, 3 * ell, nC, c))
        MAC = np.max(np.minimum(uA * nA, uC * nC)); M = uA.max() * nA
        return al, c, P, np.concatenate(gs), np.concatenate(vs), dict(pred=(M - MAC) / n, what='continuum D_AC / n')
    raise SystemExit('unknown config ' + name)

if __name__ == '__main__':
    name = sys.argv[1]; L = float(sys.argv[2]); kap = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith('-') else 0.15
    n = L / (2 * np.pi)
    jit = name.endswith('_jit')
    al, c, P, gam, vz, info = build(name[:-4] if jit else name, n)
    if jit:
        # jitter every height by U(-0.4/n, 0.4/n), the same shift for all zeros sharing a height, so (Z2) holds
        rng = np.random.default_rng(5)
        ug, inv = np.unique(np.round(gam, 9), return_inverse=True)
        sh = rng.uniform(-0.4 / n, 0.4 / n, len(ug))
        gam = gam + sh[inv]
        info['what'] += ', heights jittered'
    # (Z1), (Z2) checks
    assert np.all(np.abs(vz) <= al + 1e-12) and np.all(np.abs(vz - c) <= 0.5 + 1e-12)
    key = lambda g, v: (round(g, 9), round(v, 9))
    S = {}
    for g, v in zip(gam, vz): S[key(g, v)] = S.get(key(g, v), 0) + 1
    lone = 0
    for g, v in zip(gam, vz):
        vp = 2 * c - v
        if abs(vp) <= al + 1e-12:
            assert S.get(key(g, vp), 0) == S[key(g, v)], ('(Z2) fails', g, v)
        else:
            lone += 1
    dens_max = max(np.histogram(gam % P, bins=int(P), range=(0, P))[0]) + lone * 0
    lines = np.unique(np.r_[np.linspace(-0.9 * al, 0.9 * al, 37), np.linspace(c - 0.6, c + 0.1, 15), c, vz[:1]])
    lines = lines[np.abs(lines) < 0.95 * al]
    nx = int(np.ceil(6 * n * P))
    t0 = time.time()
    r = scan(gam, vz, P, al, lines, kap=kap, nx=nx, nv=160, nper=3, ntile=3, c=c)
    if '--fine' in sys.argv:
        bl = r['best_line']
        fl = np.unique(np.r_[np.arange(bl - 0.05, bl + 0.0501, 0.005)])
        fl = fl[np.abs(fl) < 0.95 * al]
        r2 = scan(gam, vz, P, al, fl, kap=kap, nx=nx, nv=160, nper=3, ntile=3, c=c)
        if r2['best_Q'] < r['best_Q']:
            r['best_Q'], r['best_line'] = r2['best_Q'], r2['best_line']
        r['maxmin'] = max(r['maxmin'], r2['maxmin'])
    dt = time.time() - t0
    print(f"{name:12s} L={L:5.0f} n={n:6.2f} al={al} c={c} P={P} zeros/period={len(gam)} (lone {lone}) kap={kap} nx={nx} | {dt:6.1f}s")
    print(f"   pi* = {r['pi_star']:9.4f}   max_v min_x U (straight barrier) = {r['maxmin']:9.4f}")
    print(f"   Q(c)     = {r['Q_c']:8.4f}   Q(c)/n    = {r['Q_c']/n:7.4f}   (1-D prediction {info['pred']:.4f}, {info['what']})")
    print(f"   Q(best)  = {r['best_Q']:8.4f}   Q(best)/n = {r['best_Q']/n:7.4f}   at line c' = {r['best_line']:+.3f}")
    print(f"   pi* - max_c' min_x U(.+ic') = {r['pi_star'] - r['maxmin']:8.4f}  (/n {((r['pi_star'] - r['maxmin'])/n):7.4f})")
    sel = r['lines']
    print("   line scan (c', min_x U, Q):", "  ".join(f"{a:+.2f}:{q:.2f}" for a, m, q in sel[::4]))
    sys.stdout.flush()
