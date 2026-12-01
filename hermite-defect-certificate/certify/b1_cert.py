"""Certified B1 lower bound (homogeneous model, 3 < s <= 5, and finite eta), ball arithmetic.

For each delta-interval [da, db] (delta = s/2 - 2) fixed coefficients (m, c, d, e) are chosen by a
floating-point optimisation at the midpoint and converted EXACTLY to rationals.  Then, with
  Psi = psi + m 1_(0,2),  chi = sum c_j chi_j,  f = F0' + sum d_j chi_j,  f00 = F00' + sum e_j chi_j,
  D2(delta) = |Psi|^2_{Hdot^-delta} - 2 <Psi, chi>_{L2} + |chi|^2_{Hdot^delta}   (convex in delta)
  N2(delta) = |f|^2_{Hdot^delta},  N02(delta) = |f00|^2_{Hdot^delta}               (log-convex)
the sup over [da, db] of D2, N2, N02 is at most the max of the two endpoint values, and
  Delta/eta >= 1/4 - m/2 - (1/2) sqrt(max D2) sqrt(max N2)       for every delta in [da, db],
  |F0(m) - 1/2| <= (1/2) sqrt(max D2) sqrt(max N02).
All endpoint values are closed-form finite sums (b1_exact.py) evaluated in arb.
Finite eta (rescaled weight (eta^2 + tau^2)^sigma): the same bound with D2 + E(chi), N2 + E(f), where
  E(u) = (2+db) 2^(1+db) eta^2 max_endpoints |u|^2_{Hdot^{delta-1}} + (8|u|_{L2})^2 2^(2+db) eta^(5+2da) / (4 pi).
Usage: python3 b1_cert.py [width]   (default width 1/100 in delta)
"""
import sys, math
import numpy as np
from fractions import Fraction as Fr
from flint import arb, arb_mat
import b1_exact as E

K = 12


def build(Kk):
    """Bases for degree Kk: FULL (Legendre P_2..P_Kk on each half, plus psi) and JFREE (jump-free:
    P_k - P_{k+2} on each half, the continuous 'hat' h0, and psi with its jumps removed)."""
    full = [E.leg_half(k, side) for k in range(2, Kk + 1) for side in 'LR'] + [E.PSI]
    h0 = E.fcomb([(Fr(1, 2), E.leg_half(2, 'L')), (Fr(1, 2), E.leg_half(3, 'L')),
                  (Fr(1, 2), E.leg_half(2, 'R')), (Fr(-1, 2), E.leg_half(3, 'R'))])
    psit = E.fadd(E.PSI, E.leg_half(2, 'R'), Fr(-1, 2))
    jfree = [E.fadd(E.leg_half(k, side), E.leg_half(k + 2, side), Fr(-1))
             for k in range(2, Kk - 1) for side in 'LR'] + [h0, psit]
    return full, jfree


FULL, JFREE = build(K)


def set_degree(Kk):
    global K, FULL, JFREE
    K = Kk
    FULL, JFREE = build(Kk)


# exact jump corrections (P2, P3 on each half) making F0'' and F00'' continuous (needed for delta >= 1/2)
F0C = E.fcomb([(1, E.F0), (Fr(3, 4), E.leg_half(2, 'L')), (Fr(13, 4), E.leg_half(3, 'L')),
               (Fr(-1, 4), E.leg_half(2, 'R')), (Fr(-1, 4), E.leg_half(3, 'R'))])
F00C = E.fcomb([(1, E.F00), (Fr(-3, 4), E.leg_half(2, 'L')), (Fr(3, 4), E.leg_half(3, 'L')),
                (Fr(-3, 4), E.leg_half(2, 'R')), (Fr(-3, 4), E.leg_half(3, 'R'))])

_KM = {}


def KM(s, Kk):
    key = (s, Kk)
    if key not in _KM:
        _KM[key] = E.kernel_matrix(s, Kk)
    return _KM[key]


def Q(f, s, Kk=None):
    Kk = K if Kk is None else Kk
    return E.bilinear(f, f, s, Kk, KM(s, Kk))


def B(f, g, s, Kk=None):
    Kk = K if Kk is None else Kk
    return E.bilinear(f, g, s, Kk, KM(s, Kk))


def flt(x):
    return float(x.mid())


def gram(basis, s):
    M, q = KM(s, K)
    vs = [E.jvec(f, K) for f in basis]
    for f_, (v, J) in zip(basis, vs):
        assert E.degree(f_) <= K, 'degree exceeds K'
        E.check_space(f_, J, K, q, s)
    Jm = arb_mat(len(E.BP) * (K + 1), len(basis))
    for c, (v, _) in enumerate(vs):
        for r in range(v.nrows()):
            Jm[r, c] = v[r, 0]
    G = Jm.transpose() * M * Jm
    return np.array([[flt(G[i, j]) for j in range(len(basis))] for i in range(len(basis))]), Jm


def solve(G, b):
    w, V = np.linalg.eigh(G)
    keep = w > w.max() * 1e-13
    return V[:, keep] @ ((V[:, keep].T @ b) / w[keep])


def optimise(delta, basis, fbase, f0base, mfix=None):
    """Float optimisation at delta (Fraction)."""
    G, Jm = gram(basis, delta)
    l2b_psi = np.array([float(E.l2(E.PSI, u)) for u in basis])
    l2b_one = np.array([float(E.l2(E.ONE_R, u)) for u in basis])
    def D2_of(m):
        Psi = E.fadd(E.PSI, E.ONE_R, Fr(m))
        qp = flt(Q(Psi, -delta, 1))
        b = l2b_psi + float(m) * l2b_one
        c = solve(G, b)
        return qp - b @ c, c
    def Nopt(fb):
        g = np.array([flt(B(fb, u, delta)) for u in basis])
        d = -solve(G, g)
        return math.sqrt(max(flt(Q(fb, delta)) + g @ d, 0)), d
    N, d = Nopt(fbase)
    N0, e = Nopt(f0base)
    if mfix is not None:
        m = Fr(mfix)
    else:
        # golden-section on m in [-0.6, 0.2] (LB is concave-ish in m); D2 is quadratic in m
        lo, hi = -0.6, 0.2
        f = lambda m: -(0.25 - m / 2 - 0.5 * math.sqrt(max(D2_of(Fr(m))[0], 0)) * N)
        gr = (math.sqrt(5) - 1) / 2
        a1, a2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
        f1, f2 = f(a1), f(a2)
        for _ in range(40):
            if f1 < f2:
                hi, a2, f2 = a2, a1, f1; a1 = hi - gr * (hi - lo); f1 = f(a1)
            else:
                lo, a1, f1 = a1, a2, f2; a2 = lo + gr * (hi - lo); f2 = f(a2)
        m = Fr(round((lo + hi) / 2, 6)).limit_denominator(10 ** 6)
    D2, c = D2_of(m)
    return m, c, d, e


def certify(da, db, basis, fbase, f0base, mfix=None, eta_target=None):
    dm = (da + db) / 2
    m, c, d, e = optimise(dm, basis, fbase, f0base, mfix)
    tofr = lambda v: [Fr(float(x)) for x in v]          # exact dyadic rationals
    Psi = E.fadd(E.PSI, E.ONE_R, m)
    chi = E.fcomb(list(zip(tofr(c), basis)))
    f = E.fcomb([(1, fbase)] + list(zip(tofr(d), basis)))
    f00 = E.fcomb([(1, f0base)] + list(zip(tofr(e), basis)))
    cross = E.to_arb(E.l2(Psi, chi))
    D2s, N2s, N02s, Hc, Hf, Hf0 = [], [], [], [], [], []
    for dl in (da, db):
        D2s.append(Q(Psi, -dl, 1) - 2 * cross + Q(chi, dl))
        N2s.append(Q(f, dl)); N02s.append(Q(f00, dl))
        Hc.append(Q(chi, dl - 1)); Hf.append(Q(f, dl - 1)); Hf0.append(Q(f00, dl - 1))
    up = lambda xs: max(x.upper() for x in xs)
    D2u, N2u, N02u = up(D2s), up(N2s), up(N02s)
    LB = arb(1) / 4 - E.to_arb(m) / 2 - arb(D2u).sqrt() * arb(N2u).sqrt() / 2
    F0dev = arb(D2u).sqrt() * arb(N02u).sqrt() / 2
    # finite eta
    l2c, l2f, l2f0 = E.to_arb(E.l2(chi, chi)), E.to_arb(E.l2(f, f)), E.to_arb(E.l2(f00, f00))
    dbA, daA = E.to_arb(db), E.to_arb(da)
    def LB_eta(eta):
        eta = arb(eta)
        c1 = (2 + dbA) * arb(2) ** (1 + dbA) * eta ** 2
        c2 = 64 * arb(2) ** (2 + dbA) * eta ** (5 + 2 * daA) / (4 * arb.pi())
        Ec = c1 * up(Hc) + c2 * l2c
        Ef = c1 * up(Hf) + c2 * l2f
        return arb(1) / 4 - E.to_arb(m) / 2 - (arb(D2u) + Ec).sqrt() * (arb(N2u) + Ef).sqrt() / 2
    def F0dev_eta(eta):
        # F0(1) = 1/2 + (1/2) <Psi, F0''>  (the shift pairs to 0 with F0'');  same Cauchy-Schwarz
        eta = arb(eta)
        c1 = (2 + dbA) * arb(2) ** (1 + dbA) * eta ** 2
        c2 = 64 * arb(2) ** (2 + dbA) * eta ** (5 + 2 * daA) / (4 * arb.pi())
        Ec = c1 * up(Hc) + c2 * l2c
        Ef0 = c1 * up(Hf0) + c2 * l2f0
        return (arb(D2u) + Ec).sqrt() * (arb(N02u) + Ef0).sqrt() / 2
    eta0 = None
    if eta_target is not None:
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if LB_eta(mid).lower() >= eta_target: lo = mid
            else: hi = mid
        eta0 = Fr(lo).limit_denominator(10 ** 4)
        if not (LB_eta(0.0).lower() >= eta_target):
            raise ValueError('eta_target exceeds the certified bound at eta = 0')
        while LB_eta(float(eta0)).lower() < eta_target:
            eta0 = eta0 * Fr(99, 100)
    LBeta = LB_eta(float(eta0)) if eta0 is not None else None
    F0eta = F0dev_eta(float(eta0)) if eta0 is not None else None
    return dict(m=m, LB=LB, F0dev=F0dev, D2u=D2u, N2u=N2u, eta0=eta0, LBeta=LBeta, F0eta=F0eta)


if __name__ == "__main__":
    w = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(1, 100)
    ivals = [(Fr(-52, 100), Fr(-49, 100), FULL, E.F0, E.F00, Fr(-1, 2))]
    x = Fr(-49, 100)
    while x < Fr(49, 100):
        ivals.append((x, min(x + w, Fr(49, 100)), FULL, E.F0, E.F00, None)); x += w
    ivals.append((Fr(49, 100), Fr(52, 100), JFREE, F0C, F00C, Fr(0)))
    print("All bounds rounded toward safety: LB, eta0, LB_eta down; F0 bounds up.", flush=True)
    print("delta interval   s interval   m   LB >=   |F0-1/2| <= (eta=0)   eta0 >=   LB_eta(eta0) >=   |F0-1/2| <= (eta<=eta0)", flush=True)
    worst = None; eta_min = None; F0max = None; F0etamax = None
    for da, db, basis, fb, f0b, mfix in ivals:
        r = certify(da, db, basis, fb, f0b, mfix, eta_target=None)
        lb = r['LB'].lower()
        if lb > 0:
            r = certify(da, db, basis, fb, f0b, mfix, eta_target=float(lb) / 2)
        sa, sb = 4 + 2 * da, 4 + 2 * db
        etas = (f"eta0={E.floor_dec(r['eta0'], 4)} (exact {r['eta0']}) LB_eta >= {E.floor_dec(r['LBeta'], 5)}  "
                f"|F0-1/2|_eta <= {E.ceil_dec(r['F0eta'], 4)}" if r['eta0'] is not None else "eta0: n/a")
        print(f"[{float(da):+.3f},{float(db):+.3f}]  s in [{float(sa):.3f},{float(sb):.3f}]  m={float(r['m']):+.6f}  "
              f"LB >= {E.floor_dec(lb, 5)}   |F0-1/2| <= {E.ceil_dec(r['F0dev'], 4)}   " + etas, flush=True)
        worst = lb if worst is None or lb < worst else worst
        if r['eta0'] is not None:
            eta_min = r['eta0'] if eta_min is None or r['eta0'] < eta_min else eta_min
            F0etamax = r['F0eta'].upper() if F0etamax is None or r['F0eta'].upper() > F0etamax else F0etamax
        F0max = r['F0dev'].upper() if F0max is None or r['F0dev'].upper() > F0max else F0max
    print("minimum certified LB over all intervals:", E.floor_dec(worst, 5), "; minimum eta0:", E.floor_dec(eta_min, 4),
          "; max |F0(m) - 1/2| bound (eta = 0):", E.ceil_dec(F0max, 4), "; at eta <= eta0:", E.ceil_dec(F0etamax, 4))
