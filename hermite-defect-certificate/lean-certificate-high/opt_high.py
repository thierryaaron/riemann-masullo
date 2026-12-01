"""Floating-point choice of the certificate data at cap size m (used by make_cert_high.py only; nothing
here is trusted: every number that enters a check is recomputed exactly afterwards).

Bases and walls competitors come from the published certificate (b1_cert_m.Cap, unchanged):
- FULL: Legendre P_m..P_K on [-2,0] and on [0,2], plus psi_m (functions with jumps; profiles C^(m-1))
- CONT: the jump-free basis P_k - P_(k+2), the hat h0 and psi_m without jumps (continuous; profiles C^m)
- walls competitors: the order-2m Hermite pieces (F0, F00, Fk) and their continuous versions (F0C, ...)

Psi = psi_m + p, p a polynomial of degree < m on (0, 2), p = p0 + sum_j y_j Z_j where
  'cont'  : Psi(0+) = Psi(2-) = 0     (needed at an endpoint delta_a <= -1/2: Psi is paired at order >= 1/2)
  'mean0' : int_0^2 Psi = 0           (needed at an endpoint delta_b >= 1/2: Psi is paired at order <= -1/2)

The objective is the certified bound
  LB = C - L(p) - (1/2) max_{x in {delta_a, delta_b}} [ t D2(x) + N2(x) / t ],
D2(x) = Q(Psi, -x) - 2 <Psi, chi> + Q(chi, x), N2(x) = Q(f, x), which is concave in (p, chi, f).  The
coefficients of chi and of the competitors are taken from the minimax mix lambda G(delta_a) +
(1 - lambda) G(delta_b) of the endpoint Gram matrices (lambda on a grid), p and t by Nelder-Mead.
"""
import sys, os, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'certify'))
import b1_exact as E           # published: piecewise polynomials, arb closed form (cross-check only)
import b1_cert_m as M          # published: Cap (bases, walls competitors, psi_m, L, constants C)
from flint import arb

COEF_DEN = 2 ** 20             # chi and competitor coefficients: multiples of 2^-20
Y_DEN = 2 ** 16                # free shift parameters: multiples of 2^-16


def mono(i):
    return E.half([Fr(0)] * i + [Fr(1)], 'R')


def fl(x):
    return float(x.mid())


def affine_solution(rows, rhs, n):
    """Exact solution set {p0 + sum y_j Z_j} of rows . a = rhs (Gauss-Jordan over Q)."""
    A = [list(map(Fr, r)) + [Fr(b)] for r, b in zip(rows, rhs)]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    assert all(all(x == 0 for x in A[i]) for i in range(r, len(A))), "inconsistent constraints"
    free = [c for c in range(n) if c not in piv]
    p0 = [Fr(0)] * n
    for i, c in enumerate(piv):
        p0[c] = A[i][n]
    Z = []
    for f in free:
        z = [Fr(0)] * n
        z[f] = Fr(1)
        for i, c in enumerate(piv):
            z[c] = -A[i][f]
        Z.append(z)
    return p0, Z


class Setup:
    def __init__(self, m, K):
        self.m, self.K = m, K
        self.cap = M.Cap(m, K, ks=list(range(2, m)))
        self.KPsi = max(m - 1, 1)
        self.monos = [mono(i) for i in range(m)]

    def bases(self, kind):
        c = self.cap
        if kind == 'CONT':
            return c.JFREE, c.F0C, c.F00C, {k: c.FkC[k] for k in c.ks}
        return c.FULL, c.F0, c.F00, {k: c.Fk[k] for k in c.ks}

    def constraint_space(self, cons):
        m, psi = self.m, self.cap.psi
        rows, rhs = [], []
        if 'cont' in cons:
            v0 = E.peval(psi[E.IR1[0]], 0)
            v2 = E.peval(psi[E.IR2[-1]], 2)
            rows.append([Fr(1)] + [Fr(0)] * (m - 1)); rhs.append(-v0)
            rows.append([Fr(2) ** i for i in range(m)]); rhs.append(-v2)
        if 'mean0' in cons:
            mpsi = sum(E.pint(psi[i], *E.PIECES[i]) for i in psi)
            rows.append([Fr(2) ** (i + 1) / (i + 1) for i in range(m)]); rhs.append(-mpsi)
        return affine_solution(rows, rhs, m)

    def psi_of(self, a):
        P = {i: list(p) for i, p in self.cap.psi.items()}
        for i, ai in enumerate(a):
            if ai != 0:
                P = E.fadd(P, self.monos[i], Fr(ai))
        return P


class EndpointData:
    def __init__(self, S, kind, da, db, cons):
        cap = S.cap
        basis, fb, f0b, fkb = S.bases(kind)
        self.basis, self.fb, self.f0b, self.fkb = basis, fb, f0b, fkb
        self.G = [cap.gram(basis, x) for x in (da, db)]
        self.comps = [fb, f0b] + [fkb[k] for k in sorted(fkb)]
        self.g = [[np.array([fl(cap.B(f, u, x)) for u in basis]) for f in self.comps] for x in (da, db)]
        self.q = [[fl(cap.Q(f, x)) for f in self.comps] for x in (da, db)]
        self.p0, self.Z = S.constraint_space(cons)
        funcs = [S.psi_of(self.p0)] + [E.fcomb([(z[i], S.monos[i]) for i in range(S.m) if z[i] != 0]) for z in self.Z]
        self.nf = len(funcs)
        self.QP = []
        for x in (da, db):
            QP = np.zeros((self.nf, self.nf))
            for i in range(self.nf):
                for j in range(i, self.nf):
                    QP[i, j] = QP[j, i] = fl(E.bilinear(funcs[i], funcs[j], -x, S.KPsi, cap.KM(-x, S.KPsi)))
            self.QP.append(QP)
        self.Bm = np.array([[float(E.l2(fn, u)) for fn in funcs] for u in basis])


def lsolve(G, b, tol=1e-13):
    w, V = np.linalg.eigh(G)
    keep = w > w.max() * tol
    return V[:, keep] @ ((V[:, keep].T @ b) / w[keep])


def optimise(S, ed, lams):
    cap = S.cap
    p0, Z = ed.p0, ed.Z
    nz = len(Z)
    L0 = float(cap.L(list(p0), cap.dat)) if any(x != 0 for x in p0) else 0.0
    LZ = np.array([float(cap.L(list(z), cap.dat)) for z in Z])
    Cdef = float(cap.C)
    best = None
    for lam in lams:
        Gl = lam * ed.G[0] + (1 - lam) * ed.G[1]
        Mchi = np.column_stack([lsolve(Gl, ed.Bm[:, j]) for j in range(ed.nf)])
        dvec = [-lsolve(Gl, lam * ed.g[0][i] + (1 - lam) * ed.g[1][i]) for i in range(len(ed.comps))]
        H = []
        for x in range(2):
            Hx = ed.QP[x] - 2 * ed.Bm.T @ Mchi + Mchi.T @ ed.G[x] @ Mchi
            H.append((Hx + Hx.T) / 2)
        N2 = [ed.q[x][0] + 2 * ed.g[x][0] @ dvec[0] + dvec[0] @ ed.G[x] @ dvec[0] for x in range(2)]

        def obj(v):
            y, t = v[:-1], math.exp(v[-1])
            c = np.concatenate([[1.0], y])
            return -(Cdef - L0 - (LZ @ y if nz else 0) - 0.5 * max(t * (c @ H[x] @ c) + N2[x] / t for x in range(2)))
        c0 = np.concatenate([[1.0], np.zeros(nz)])
        Dg = math.sqrt(max(max(c0 @ H[x] @ c0 for x in range(2)), 1e-30))
        Ng = math.sqrt(max(N2))
        bl = None
        for y0 in [np.zeros(nz)] + [np.random.RandomState(i).randn(nz) * 0.01 for i in range(3 if nz else 0)]:
            r = minimize(obj, np.concatenate([y0, [math.log(Ng / Dg)]]), method='Nelder-Mead',
                         options=dict(xatol=1e-11, fatol=1e-13, maxiter=40000, maxfev=40000))
            if bl is None or r.fun < bl.fun:
                bl = r
        if best is None or bl.fun < best['obj']:
            y = bl.x[:-1]
            c = np.concatenate([[1.0], y])
            best = dict(obj=bl.fun, y=y, chi=Mchi @ c, dk=dvec, t=math.exp(bl.x[-1]), lam=lam, LBfloat=-bl.fun)
    return best


def rnd(v, den=COEF_DEN):
    return [Fr(round(float(x) * den), den) for x in v]


def exact_objects(S, ed, o):
    """Exact data: free shift parameters rounded to 2^-16, coefficients to 2^-20, t to 2^-10 relative."""
    y = [Fr(round(float(x) * Y_DEN), Y_DEN) for x in o['y']]
    a = list(ed.p0)
    for yi, z in zip(y, ed.Z):
        a = [ai + yi * zi for ai, zi in zip(a, z)]
    Psi = S.psi_of(a)
    chi = E.fcomb(list(zip(rnd(o['chi']), ed.basis)))
    comps = [E.fcomb([(1, base)] + list(zip(rnd(dv), ed.basis))) for base, dv in zip(ed.comps, o['dk'])]
    ks = sorted(ed.fkb)
    t = o['t']
    e = math.floor(math.log2(t))
    t = Fr(round(t / 2 ** e * 1024), 1024) * Fr(2) ** e
    return dict(a=a, y=y, Psi=Psi, chi=chi, f=comps[0], f00=comps[1], fk={k: comps[2 + i] for i, k in enumerate(ks)}, t=t)


def arb_check(S, X, da, db):
    """Ball-arithmetic value of the bound (published closed-form code at 400 bits; diagnostic)."""
    cap = S.cap
    t = E.to_arb(X['t'])
    Bc = E.to_arb(E.l2(X['Psi'], X['chi']))
    D2 = [cap.Q(X['Psi'], -x, S.KPsi) - 2 * Bc + cap.Q(X['chi'], x) for x in (da, db)]
    N2 = [cap.Q(X['f'], x) for x in (da, db)]
    const = E.to_arb(cap.C - (cap.L(list(X['a']), cap.dat) if any(v != 0 for v in X['a']) else 0))
    comb = max((t * D2[i] + N2[i] / t).upper() for i in range(2))
    return float((const - arb(comb) / 2).lower())


def choose(S, da, db, kind, cons, lams=None):
    lams = lams if lams is not None else [i / 20 for i in range(21)]
    ed = EndpointData(S, kind, da, db, cons)
    o = optimise(S, ed, lams)
    X = exact_objects(S, ed, o)
    X['lam'] = o['lam']
    X['LBfloat'] = o['LBfloat']
    X['LBarb'] = arb_check(S, X, da, db)
    X['basis'] = ed.basis
    X['coef_chi'] = rnd(o['chi'])
    return X
