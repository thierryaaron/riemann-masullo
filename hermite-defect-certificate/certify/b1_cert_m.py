"""Certified B1 lower bound for general cap size m (s in (2m-1, 2m+1], reference order 2m),
homogeneous model and finite eta, in ball arithmetic.  m = 2 reproduces b1_cert.py.

Rescaled cap pair: full m-jets at 0 and 2, data jets (1, -1, 0, ..., 0) at 0 (orders 0..m-1), zero
m-jets at every other node (all outside (-2, 2)).  G = minimiser of |g^{(m)}|^2_{Hdot^delta},
delta = s/2 - m in (-1/2, 1/2].  Delta/eta = G(1).
Exact identity (Taylor at 0, constraints at 2), for every polynomial p of degree < m on (0,2):
   G(1) = C_m - L(p) + < psi_m + p, G^{(m)} >_{L2},
   psi_m = k_m - Proj_{deg<m} k_m on (0,2),  k_m = (1-t)_+^{m-1}/(m-1)!,  L(p) = <p, G^{(m)}> (data only).
Orthogonality to chi in N_c (pieces on [-2,0] or [0,2] orthogonal to polynomials of degree < m) and
the walls bound give  G(1) >= C_m - L(p) - D N, with D, N as in b1_cert.py (no factor 1/2 here).
"""
import sys, math
import numpy as np
from fractions import Fraction as Fr
from flint import arb, arb_mat
import b1_exact as E


def solve_exact(A, b):
    n = len(A)
    M = [list(map(Fr, row)) + [Fr(bi)] for row, bi in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fct = M[r][c] / M[c][c]
                M[r] = [x - fct * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def hermite(m, a, b, da, dbv):
    """Polynomial of degree 2m-1 with jets da at a and dbv at b (orders 0..m-1)."""
    rows, rhs = [], []
    for x, dat in ((a, da), (b, dbv)):
        for i in range(m):
            row = []
            for k in range(2 * m):
                row.append(Fr(0) if k < i else Fr(math.factorial(k), math.factorial(k - i)) * Fr(x) ** (k - i))
            rows.append(row); rhs.append(dat[i])
    return solve_exact(rows, rhs)


class Cap:
    def __init__(self, m, K=12, eps=None, Kloc=6, ks=()):
        self.m, self.K = m, K
        self.ks = list(ks)
        assert all(2 <= k < m for k in self.ks)
        if eps is not None:
            E.set_mesh(eps)
        dat = [Fr(1), Fr(-1)] + [Fr(0)] * (m - 2)
        dat0 = [Fr(1)] + [Fr(0)] * (m - 1)
        self.dat, self.dat0 = dat, dat0
        z = [Fr(0)] * m
        # walls competitors: g^{(m)} of the order-2m walls minimisers (Hermite on each half)
        def comp(d):
            HR = hermite(m, 0, 2, d, z); HL = hermite(m, -2, 0, z, d)
            out = {i: E.pderiv(HL, m) for i in E.IL}
            out.update({i: E.pderiv(HR, m) for i in E.IR1 + E.IR2})
            return out
        self.F0 = comp(dat); self.F00 = comp(dat0)
        # k_m and its projection on polynomials of degree < m over (0,2)
        km = E.pscale(E.pshift([Fr(0)] * (m - 1) + [Fr(1)], 1), Fr((-1) ** (m - 1), math.factorial(m - 1)))  # (1-t)^{m-1}/(m-1)!
        Gm = [[E.pint([Fr(0)] * (i + j) + [Fr(1)], 0, 2) for j in range(m)] for i in range(m)]
        rhs = [E.pint(E.pmul(km, [Fr(0)] * i + [Fr(1)]), 0, 1) for i in range(m)]
        P = solve_exact(Gm, rhs)
        self.psi = {i: E.padd(km, E.pscale(P, Fr(-1))) for i in E.IR1}
        self.psi.update({i: E.pscale(P, Fr(-1)) for i in E.IR2})
        self.C = sum(dat[i] / math.factorial(i) for i in range(m)) + self.L(P, dat)
        self.C0 = sum(dat0[i] / math.factorial(i) for i in range(m)) + self.L(P, dat0)
        # data e_k (k-th t-derivative 1 at 0, all other jets 0): lift of the order-k jet, rescaled
        self.datk = {k: [Fr(1) if i == k else Fr(0) for i in range(m)] for k in self.ks}
        self.Ck = {k: Fr(1, math.factorial(k)) + self.L(P, self.datk[k]) for k in self.ks}
        self.Fk = {k: comp(self.datk[k]) for k in self.ks}
        # jump-free shift p_jf (degree 1): psi + p_jf vanishes at 0+ and 2-
        v0 = E.peval(self.psi[E.IR1[0]], 0); v2 = E.peval(self.psi[E.IR2[-1]], 2)
        self.pjf = [-v0, (v0 - v2) / 2]
        mean = E.pint(self.pjf, 0, 2) / 2
        self.pzm = [self.pjf[0] - mean, self.pjf[1]]     # zero mean on (0,2)
        self.shift = self.pjf
        self.ONE = E.half([Fr(1)], 'R')
        self.q = [Fr(0), Fr(-2), Fr(1)] if m >= 3 else None
        # bases
        L = lambda k, side: E.leg_half(k, side)
        sg = Fr((-1) ** m)
        self.FULL = [L(k, side) for k in range(m, K + 1) for side in 'LR'] + [self.psi]
        if eps is not None:
            self.FULL += [E.loc_leg(k, side, eps) for k in range(m, Kloc + 1) for side in 'LR']
        h0 = E.fcomb([(Fr(1, 2), L(m, 'L')), (Fr(1, 2), L(m + 1, 'L')),
                      (sg / 2, L(m, 'R')), (-sg / 2, L(m + 1, 'R'))])
        a0, a2 = -v0, -v2                         # values to add at t = 0+ (x=-1) and t = 2- (x=1) on R
        A = (a2 + sg * a0) / 2; Bc = (a2 - sg * a0) / 2
        psit = E.fcomb([(1, self.psi), (A, L(m, 'R')), (Bc, L(m + 1, 'R'))])
        self.JFREE = [E.fadd(L(k, side), L(k + 2, side), Fr(-1)) for k in range(m, K - 1) for side in 'LR'] + [h0, psit]
        self.F0C = self.jumpfix(self.F0); self.F00C = self.jumpfix(self.F00)
        self.FkC = {k: self.jumpfix(self.Fk[k]) for k in self.ks}
        self._KM = {}

    def L(self, p, dat):
        """<p, g^{(m)}>_{L2(0,2)} for deg p < m, from the jets: -sum_i (-1)^i p^{(i)}(0) dat_{m-1-i}."""
        m = self.m
        return -sum((-1) ** i * E.peval(E.pderiv(p, i), 0) * dat[m - 1 - i] for i in range(m))

    def jumpfix(self, f):
        m, sg = self.m, Fr((-1) ** self.m)
        L = lambda k, side: E.leg_half(k, side)
        fL0 = E.peval(f[E.IL[-1]], 0); fLm2 = E.peval(f[E.IL[0]], -2); fR0 = E.peval(f[E.IR1[0]], 0); fR2 = E.peval(f[E.IR2[-1]], 2)
        # R: add v(x=-1)=0, v(x=1)=-fR2 ;  L: add v(x=-1) = -fLm2, v(x=1) = fR0 - fL0
        AR = BR = -fR2 / 2
        vm, vp = -fLm2, fR0 - fL0
        AL = (vp + sg * vm) / 2; BL = (vp - sg * vm) / 2
        return E.fcomb([(1, f), (AR, L(m, 'R')), (BR, L(m + 1, 'R')), (AL, L(m, 'L')), (BL, L(m + 1, 'L'))])

    def KM(self, s, Kk):
        if (s, Kk) not in self._KM:
            self._KM[(s, Kk)] = E.kernel_matrix(s, Kk)
        return self._KM[(s, Kk)]

    def Q(self, f, s, Kk=None):
        Kk = self.K if Kk is None else Kk
        return E.bilinear(f, f, s, Kk, self.KM(s, Kk))

    def B(self, f, g, s):
        return E.bilinear(f, g, s, self.K, self.KM(s, self.K))

    def gram(self, basis, s):
        M, q = self.KM(s, self.K)
        vs = [E.jvec(f, self.K) for f in basis]
        for f_, (v, J) in zip(basis, vs):
            assert E.degree(f_) <= self.K, 'degree exceeds K'
            E.check_space(f_, J, self.K, q, s)
        Jm = arb_mat(len(E.BP) * (self.K + 1), len(basis))
        for c, (v, _) in enumerate(vs):
            for r in range(v.nrows()):
                Jm[r, c] = v[r, 0]
        G = Jm.transpose() * M * Jm
        return np.array([[float(G[i, j].mid()) for j in range(len(basis))] for i in range(len(basis))])

    def Psi(self, lam, mu=Fr(0)):
        P = E.fadd(self.psi, E.half(self.shift, 'R'), lam)
        return P if self.q is None or mu == 0 else E.fadd(P, E.half(self.q, 'R'), mu)

    def certify(self, da, db, basis, fb, f0b, lamfix=None, eta_target=None):
        m = self.m
        dm = (da + db) / 2
        G = self.gram(basis, dm)
        w, V = np.linalg.eigh(G); keep = w > w.max() * 1e-13
        solve = lambda b: V[:, keep] @ ((V[:, keep].T @ b) / w[keep])
        KPsi = 2                                     # psi_m + p is piecewise polynomial of degree <= m-1 <= 2? use m
        KPsi = max(E.degree(self.psi), 1)
        def D2_of(lam, mu=Fr(0)):
            Psi = self.Psi(lam, mu)
            b = np.array([float(E.l2(Psi, u)) for u in basis])
            c = solve(b)
            return float(self.Q(Psi, -dm, KPsi).mid()) - b @ c, c
        upper_end = db > Fr(1, 2)
        def best_mu(lam):
            # mu (t^2 - 2t) is optional; it is switched off at upper-end intervals (delta_b > 1/2),
            # where Psi must have mean zero and q = t^2 - 2t has mean -2/3 on (0, 2)
            if self.q is None or upper_end or (lamfix is not None and lamfix == 0):
                return Fr(0)
            y = [D2_of(lam, Fr(mu))[0] for mu in (-1, 0, 1)]
            a2 = (y[0] + y[2] - 2 * y[1]) / 2; a1 = (y[2] - y[0]) / 2
            return Fr(-a1 / (2 * a2)).limit_denominator(10 ** 6) if a2 > 0 else Fr(0)
        def Nopt(f):
            g = np.array([float(self.B(f, u, dm).mid()) for u in basis])
            d = -solve(g)
            return math.sqrt(max(float(self.Q(f, dm).mid()) + g @ d, 0)), d
        N, d = Nopt(fb); N0, e = Nopt(f0b)
        kbase = {k: (self.FkC if basis is self.JFREE else self.Fk)[k] for k in self.ks}
        kd = {k: Nopt(kbase[k])[1] for k in self.ks}
        Ljf = self.L(self.shift, self.dat)
        if lamfix is None:
            fobj = lambda lam: -(float(self.C) - lam * float(Ljf) - math.sqrt(max(D2_of(Fr(lam), best_mu(Fr(lam)))[0], 0)) * N)  # L(q, dat) = 0 for m = 3
            lo, hi = -0.3, 1.3; gr = (math.sqrt(5) - 1) / 2
            a1, a2 = hi - gr * (hi - lo), lo + gr * (hi - lo); f1, f2 = fobj(a1), fobj(a2)
            for _ in range(40):
                if f1 < f2: hi, a2, f2 = a2, a1, f1; a1 = hi - gr * (hi - lo); f1 = fobj(a1)
                else: lo, a1, f1 = a1, a2, f2; a2 = lo + gr * (hi - lo); f2 = fobj(a2)
            lam = Fr((lo + hi) / 2).limit_denominator(10 ** 6)
        else:
            lam = Fr(lamfix)
        mu = best_mu(lam)
        _, c = D2_of(lam, mu)
        tofr = lambda v: [Fr(float(x)) for x in v]
        Psi = self.Psi(lam, mu)
        chi = E.fcomb(list(zip(tofr(c), basis)))
        f = E.fcomb([(1, fb)] + list(zip(tofr(d), basis)))
        f00 = E.fcomb([(1, f0b)] + list(zip(tofr(e), basis)))
        fks = {k: E.fcomb([(1, kbase[k])] + list(zip(tofr(kd[k]), basis))) for k in self.ks}
        cross = E.to_arb(E.l2(Psi, chi))
        D2s, N2s, N02s, Hc, Hf, Hf0 = [], [], [], [], [], []
        for dl in (da, db):
            D2s.append(self.Q(Psi, -dl, KPsi) - 2 * cross + self.Q(chi, dl))
            N2s.append(self.Q(f, dl)); N02s.append(self.Q(f00, dl))
            Hc.append(self.Q(chi, dl - 1)); Hf.append(self.Q(f, dl - 1)); Hf0.append(self.Q(f00, dl - 1))
        Nk2 = {k: [self.Q(fks[k], dl) for dl in (da, db)] for k in self.ks}
        Hk = {k: [self.Q(fks[k], dl - 1) for dl in (da, db)] for k in self.ks}
        l2k = {k: E.to_arb(E.l2(fks[k], fks[k])) for k in self.ks}
        up = lambda xs: max(x.upper() for x in xs)
        D2u, N2u, N02u = up(D2s), up(N2s), up(N02s)
        Lq = (lambda d_: self.L(self.q, d_) if self.q is not None else Fr(0))
        const = E.to_arb(self.C - lam * Ljf - mu * Lq(self.dat))
        LB = const - arb(D2u).sqrt() * arb(N2u).sqrt()
        F0c = E.to_arb(self.C0 - lam * self.L(self.shift, self.dat0) - mu * Lq(self.dat0))
        F0abs = abs(F0c) + arb(D2u).sqrt() * arb(N02u).sqrt()
        Gkc = {k: E.to_arb(self.Ck[k] - lam * self.L(self.shift, self.datk[k]) - mu * Lq(self.datk[k])) for k in self.ks}
        Gk = {k: abs(Gkc[k]) + arb(D2u).sqrt() * arb(up(Nk2[k])).sqrt() for k in self.ks}
        l2c, l2f, l2f0 = E.to_arb(E.l2(chi, chi)), E.to_arb(E.l2(f, f)), E.to_arb(E.l2(f00, f00))
        dbA, daA = E.to_arb(db), E.to_arb(da)
        def LB_eta(eta):
            eta = arb(eta)
            c1 = (m + dbA) * arb(2) ** (m - 1 + dbA) * eta ** 2
            # |uhat| <= mu_m |tau|^m / m!,  mu_m <= 2^m * 2 |u|_{L2}
            c2 = arb(2) ** (2 * m + 2) / arb(math.factorial(m)) ** 2 * arb(2) ** (m + dbA) * eta ** (2 * m + 1 + 2 * daA) / arb.pi()
            Ec = c1 * up(Hc) + c2 * l2c; Ef = c1 * up(Hf) + c2 * l2f
            return const - (arb(D2u) + Ec).sqrt() * (arb(N2u) + Ef).sqrt()
        def F0abs_eta(eta):
            # |F0(1)| <= |C0 - L0(p)| + sqrt(D^2 + E(chi)) sqrt(N0^2 + E(f00))
            eta = arb(eta)
            c1 = (m + dbA) * arb(2) ** (m - 1 + dbA) * eta ** 2
            c2 = arb(2) ** (2 * m + 2) / arb(math.factorial(m)) ** 2 * arb(2) ** (m + dbA) * eta ** (2 * m + 1 + 2 * daA) / arb.pi()
            Ec = c1 * up(Hc) + c2 * l2c; Ef0 = c1 * up(Hf0) + c2 * l2f0
            return abs(F0c) + (arb(D2u) + Ec).sqrt() * (arb(N02u) + Ef0).sqrt()
        def Gk_eta(eta, k):
            # |g_k(1)| <= |C_k - L_k(p)| + sqrt(D^2 + E(chi)) sqrt(N_k^2 + E(f_k))
            eta = arb(eta)
            c1 = (m + dbA) * arb(2) ** (m - 1 + dbA) * eta ** 2
            c2 = arb(2) ** (2 * m + 2) / arb(math.factorial(m)) ** 2 * arb(2) ** (m + dbA) * eta ** (2 * m + 1 + 2 * daA) / arb.pi()
            Ec = c1 * up(Hc) + c2 * l2c; Ek = c1 * up(Hk[k]) + c2 * l2k[k]
            return abs(Gkc[k]) + (arb(D2u) + Ec).sqrt() * (arb(up(Nk2[k])) + Ek).sqrt()
        eta0 = LBeta = F0eta = None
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
                eta0 *= Fr(99, 100)
            LBeta = LB_eta(float(eta0)); F0eta = F0abs_eta(float(eta0))
        Gketa = {k: (Gk_eta(float(eta0), k) if eta0 is not None else None) for k in self.ks}
        return dict(lam=lam, mu=mu, LB=LB, F0abs=F0abs, D2u=D2u, N2u=N2u, eta0=eta0, LBeta=LBeta, F0eta=F0eta, Gk=Gk, Gketa=Gketa)


def fmt_row(r, da, db, m):
    """One output row, every number rounded toward safety (LB, eta0, LB_eta down; F0 bounds up)."""
    lb = r['LB'].lower()
    sa, sb = 2 * m + 2 * da, 2 * m + 2 * db
    es = (f"eta0={E.floor_dec(r['eta0'], 4)} (exact {r['eta0']}) LB_eta >= {E.floor_dec(r['LBeta'], 5)} "
          f"|F0(1)|_eta <= {E.ceil_dec(r['F0eta'], 4)}" if r['eta0'] is not None else "eta0 n/a")
    return (f"[{float(da):+.3f},{float(db):+.3f}] s in [{float(sa):.3f},{float(sb):.3f}] lam={float(r['lam']):+.5f} "
            f"mu={r['mu']} LB >= {E.floor_dec(lb, 5)}  |F0(1)| <= {E.ceil_dec(r['F0abs'], 4)}  {es}")


def run(m, w=Fr(1, 100), K=12, out=sys.stdout):
    cap = Cap(m, K)
    print(f"m = {m}: C_m = {cap.C} (= {float(cap.C):.6f}),  F0 midpoint constant at s = 2m: {cap.C0}", file=out, flush=True)
    ivals = [(Fr(-52, 100), Fr(-49, 100), cap.FULL, cap.F0, cap.F00, Fr(1))]
    x = Fr(-49, 100)
    while x < Fr(49, 100):
        ivals.append((x, min(x + w, Fr(49, 100)), cap.FULL, cap.F0, cap.F00, None)); x += w
    ivals.append((Fr(49, 100), Fr(52, 100), cap.JFREE, cap.F0C, cap.F00C, Fr(0)))
    print("All bounds rounded toward safety: LB, eta0, LB_eta down; F0 bounds up.", file=out, flush=True)
    worst = etamin = F0max = F0etamax = None
    for da, db, basis, fb, f0b, lf in ivals:
        r = cap.certify(da, db, basis, fb, f0b, lf)
        lb = r['LB'].lower()
        if lb > 0:
            r = cap.certify(da, db, basis, fb, f0b, lf, eta_target=float(lb) / 2)
        print(fmt_row(r, da, db, m), file=out, flush=True)
        worst = lb if worst is None or lb < worst else worst
        if r['eta0'] is not None:
            etamin = r['eta0'] if etamin is None or r['eta0'] < etamin else etamin
            F0etamax = r['F0eta'].upper() if F0etamax is None or r['F0eta'].upper() > F0etamax else F0etamax
        F0max = r['F0abs'].upper() if F0max is None or r['F0abs'].upper() > F0max else F0max
    print(f"m = {m}: minimum certified LB {E.floor_dec(worst, 5)}; minimum eta0 {E.floor_dec(etamin, 4) if etamin else None}; "
          f"max |F0(1)| bound {E.ceil_dec(F0max, 4)} (eta = 0), {E.ceil_dec(F0etamax, 4) if F0etamax else None} (eta <= eta0)",
          file=out, flush=True)


if __name__ == "__main__":
    m = int(sys.argv[1]); w = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(1, 100)
    run(m, w)
