"""Exact pieces shared by make_cert_high.py and verify_high.py (rational arithmetic only).

- the midpoint identity constants const(d) = sum_i d_i / i! - L(q, d), q = Psi - k_m on (0, 2)
- the form records: Q(u, s) = c(b) sum_d R_d d^q, written as A * g^e with g = Gamma(b0*) for the
  primary point b0* in {2^-i} (e = -1 when b0 = 2^-i, e = +1 when b0 = 1 - 2^-i through the
  reflection formula, e = 0 when b0 in {1/2, 1}); A is an interval built from elementary constants
- the correlated bound on D2(x) = Q(Psi, -x) - 2 B + Q(chi, x): both forms carry the same g with
  opposite exponents, so A_P g^e_P + A_R g^e_R is convex in g and is bounded by its values at the
  two ends of the interval of g
"""
import math
from fractions import Fraction as Fr
import lfcore_high as H
import lfcore as L
from lfcore import I


def kfun(m):
    """k_m = (1 - t)^(m-1) / (m-1)! on (0, 1), as a polynomial in t."""
    p = [Fr(1)]
    for _ in range(m - 1):
        p = L.pmul(p, [Fr(1), Fr(-1)])
    return [c / math.factorial(m - 1) for c in p]


def shift_poly(Psi, m):
    """q = Psi - k_m 1_(0,1) on (0, 2); returns q (one polynomial) or raises if the pieces differ."""
    k = kfun(m)
    q1 = L.ptrim(L.padd(Psi.get(1, [Fr(0)]), L.pscale(k, Fr(-1))))
    q2 = L.ptrim(Psi.get(2, [Fr(0)]))
    if q1 != q2:
        raise ValueError("Psi - k_m is not one polynomial on (0, 2)")
    if len(q1) > m:
        raise ValueError("Psi - k_m has degree >= m")
    if 0 in Psi and any(c != 0 for c in Psi[0]):
        raise ValueError("Psi is not supported in [0, 2]")
    return q1


def Lfun(q, d, m):
    """<q, G^(m)>_(0,2) for deg q < m, G with jets d at 0 and zero (m-1)-jet at 2."""
    return -sum((-1) ** i * L.peval(L.pderiv(q, i), 0) * d[m - 1 - i] for i in range(m))


def const_of(Psi, d, m):
    q = shift_poly(Psi, m)
    return sum(Fr(d[i]) / math.factorial(i) for i in range(m)) - Lfun(q, d, m)


def data_vectors(m):
    dat = [Fr(1), Fr(-1)] + [Fr(0)] * (m - 2)
    dat0 = [Fr(1)] + [Fr(0)] * (m - 1)
    datk = {k: [Fr(1) if i == k else Fr(0) for i in range(m)] for k in range(2, m)}
    return dat, dat0, datk


def solve_exact(A, b):
    """Gauss-Jordan over Q for a square nonsingular system."""
    n = len(A)
    M = [list(map(Fr, row)) + [Fr(bi)] for row, bi in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def proj_km(m):
    """L2(0, 2) projection of k_m 1_(0,1) onto the polynomials of degree < m (coefficients of t^i)."""
    km = kfun(m)
    Gm = [[L.pint([Fr(0)] * (i + j) + [Fr(1)], 0, 2) for j in range(m)] for i in range(m)]
    rhs = [L.pint(L.pmul(km, [Fr(0)] * i + [Fr(1)]), 0, 1) for i in range(m)]
    return solve_exact(Gm, rhs)


def hermite(m, d):
    """Polynomial of degree 2m-1 with jets d at 0 and zero jets at 2 (exact)."""
    n = 2 * m
    rows, rhs = [], []
    for x, dat in ((Fr(0), d), (Fr(2), [Fr(0)] * m)):
        for i in range(m):
            rows.append([Fr(0) if k < i else Fr(math.factorial(k), math.factorial(k - i)) * x ** (k - i) for k in range(n)])
            rhs.append(Fr(dat[i]))
    A = [r + [b] for r, b in zip(rows, rhs)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


def midpoint_identity_check(Psi, m, rng, trials=8):
    """G(1) = const(d) + int_0^2 Psi G^(m) for random polynomials G with jets d at 0, zero jets at 2,
    for d = the defect data, e_0 and e_k (exact)."""
    dat, dat0, datk = data_vectors(m)
    bump = [Fr(1)]
    for _ in range(m):
        bump = L.pmul(bump, [Fr(0), Fr(1)])
        bump = L.pmul(bump, [Fr(-2), Fr(1)])                      # t^m (t - 2)^m
    for d in [dat, dat0] + [datk[k] for k in sorted(datk)]:
        base = hermite(m, d)
        C = const_of(Psi, d, m)
        for _ in range(trials):
            r = [Fr(rng.randint(-40, 40), rng.randint(1, 13)) for _ in range(rng.randint(1, 6))]
            g = L.padd(base, L.pmul(bump, r))
            gm = L.pderiv(g, m)
            rhs = C + sum(L.pint(L.pmul(Psi.get(i, [Fr(0)]), gm), a, b) for i, (a, b) in enumerate(L.PIECES) if a >= 0)
            if L.peval(g, 1) != rhs:
                return False
    return True


def split_form(b, q, R, K):
    """Q = A * g^e (see module docstring).  Returns (A, e, primary b0 or None, S)."""
    b0, n, poly = H.gamma_split(b)
    cosI = H.cos_interval(b, K)
    S = I(0)
    for d, r in R.items():
        S = S + H.pow_interval(d, q, K) * r
    den = 2 * poly * cosI
    if b0 in (Fr(1), Fr(1, 2)):
        return S / (den * K['Gamma'][b0]), 0, None, S
    x = b0 if b0 < Fr(1, 2) else 1 - b0
    i = int(math.log2(x.denominator))
    assert x == Fr(1, 2 ** i), "Gamma(%s) is not at a reciprocal power of 2" % b0
    if b0 == x:
        return S / den, -1, x, S
    return S * K['sin_pi_2pow'][i] / (den * K['pi']), 1, x, S


def form_value(A, e, x, K):
    if e == 0:
        return A
    g = K['Gamma'][x]
    return A * g if e == 1 else A / g


def d2_upper(P, R, B, K):
    """Upper bound of P - 2B + R with the common Gamma value treated as one variable.  P, R are
    (A, e, x) triples."""
    (AP, eP, xP), (AR, eR, xR) = P, R
    if eP != 0 and eR != 0 and xP == xR and eP == -eR:
        assert AP.lo > 0 and AR.lo > 0
        g = K['Gamma'][xP]
        vals = []
        for gv in (g.lo, g.hi):
            vals.append(AP.hi * gv ** eP + AR.hi * gv ** eR)
        return max(vals) - 2 * B
    return form_value(AP, eP, xP, K).hi + form_value(AR, eR, xR, K).hi - 2 * B


def primitive_norms(u, m):
    """A2 = |U_2|^2, L2 = |u|^2, Am = |U_m|^2 for the primitives from -2; checks compact support."""
    U, ends, prims = u, [], []
    for j in range(m):
        U, e = L.primitive(U)
        ends.append(e)
        prims.append(U)
    ok = all(e == 0 for e in ends)
    return ok, L.l2(prims[1], prims[1]), L.l2(u, u), L.l2(prims[m - 1], prims[m - 1]), prims


def gap_weight(A1, A2, L2, Am, Qbar, db):
    """Two valid bounds for E(u) / (Ec eta^2), 0 < eta <= 1, delta <= db, delta in [-1, 1]:
      'Q': |U_2|^2 + Q(u, delta) + |U_m|^2,            from |tau|^(2 delta - 2) <= tau^-4 + |tau|^(2 delta);
      'H': |U_2|^2 + |U_1|^2 + db+ |u|^2 + |U_m|^2,      from |tau|^(2 delta - 2) <= tau^-4 + tau^-2 + max(delta, 0).
    Q(u, delta) <= Qbar (its larger endpoint claim).  Returns (mode, weight) with the smaller weight."""
    wQ = A2 + Qbar + Am
    wH = A2 + A1 + max(Fr(db), Fr(0)) * L2 + Am
    return ('H', wH) if wH <= wQ else ('Q', wQ)


def half_moments(u, m):
    left = {0: u[0]} if 0 in u else {}
    right = {i: u[i] for i in (1, 2) if i in u}
    return [L.moment(left, k) for k in range(m)] + [L.moment(right, k) for k in range(m)]
