"""Exact (closed-form) homogeneous Sobolev inner products of compactly supported piecewise
polynomials, in ball arithmetic (python-flint arb).  Used by b1_cert.py.

For u piecewise polynomial of degree <= K with compact support and breakpoints x_k,
u^{(K+1)} = sum_k sum_{j<=K} Delta_j(x_k) delta_{x_k}^{(K-j)}, with Delta_j(x) the jump of u^{(j)} at x.
With b = 2K + 2 - 2s and G(x) = c(b) |x|^{b-1}, c(b) = 1 / (2 Gamma(b) cos(pi b / 2))
(the inverse Fourier transform of |tau|^{-b}, (1/2pi) int |tau|^{-b} e^{i tau x} d tau, on
distributions with vanishing moments of order <= K):

   <u, v>_{Hdot^s} := (1/2pi) int |tau|^{2s} uhat conj(vhat) dtau
                    = sum_{k,l} sum_{j,j'} Delta^u_j(x_k) Delta^v_{j'}(x_l) (-1)^{K-j} G^{(2K-j-j')}(x_k - x_l),

where the diagonal terms (x_k = x_l) vanish whenever b - 1 - (2K - j - j') > 0, which is exactly the
condition for the pair of jumps to have finite Hdot^s energy (checked, else an error is raised).
"""
from fractions import Fraction as Fr
from flint import arb, arb_mat, fmpq, ctx

ctx.prec = 400
BP = [-2, 0, 1, 2]
PIECES = [(-2, 0), (0, 1), (1, 2)]
IL, IR1, IR2 = [0], [1], [2]          # pieces covering [-2,0], [0,1], [1,2]


def set_mesh(eps):
    """Refine the mesh with breakpoints -eps and eps (for basis functions localised near 0).
    Functions built with half()/leg_half()/loc_leg() after this call live on the new pieces."""
    global BP, PIECES, IL, IR1, IR2
    e = Fr(eps)
    PIECES = [(-2, -e), (-e, 0), (0, e), (e, 1), (1, 2)]
    BP = [-2, -e, 0, e, 1, 2]
    IL, IR1, IR2 = [0, 1], [2, 3], [4]


# ---------- exact polynomials (lists of Fractions, coefficient of t^i) ----------
def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pscale(p, c):
    return [c * a for a in p]


def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def pderiv(p, j=1):
    for _ in range(j):
        p = [i * p[i] for i in range(1, len(p))] or [Fr(0)]
    return p


def peval(p, x):
    x = Fr(x)
    return sum((a * x ** i for i, a in enumerate(p)), Fr(0))


def pint(p, a, b):
    a, b = Fr(a), Fr(b)
    return sum((c * (b ** (i + 1) - a ** (i + 1)) / (i + 1) for i, c in enumerate(p)), Fr(0))


def legendre(k):
    P = [[Fr(1)], [Fr(0), Fr(1)]]
    for n in range(1, k):
        P.append(padd(pscale(pmul([Fr(0), Fr(1)], P[n]), Fr(2 * n + 1, n + 1)), pscale(P[n - 1], Fr(-n, n + 1))))
    return P[k]


def pshift(p, c):
    """p(t - c) as a polynomial in t."""
    out = [Fr(0)]
    lin = [Fr(-c), Fr(1)]
    powr = [Fr(1)]
    for a in p:
        out = padd(out, pscale(powr, a))
        powr = pmul(powr, lin)
    return out


# ---------- piecewise functions: dict piece_index -> poly ----------
def half(poly_in_t, side):
    """A polynomial on [-2,0] (side='L') or on [0,2] (side='R'), zero elsewhere."""
    return {i: list(poly_in_t) for i in (IL if side == 'L' else IR1 + IR2)}


def leg_half(k, side):
    return half(pshift(legendre(k), -1 if side == 'L' else 1), side)


def loc_leg(k, side, eps):
    """Legendre P_k on [0, eps] (side 'R') or [-eps, 0] (side 'L'), zero elsewhere; needs set_mesh(eps)."""
    e = Fr(eps)
    # x = 2t/e - 1 on [0,e];  x = 2t/e + 1 on [-e,0]
    lin = [Fr(-1), 2 / e] if side == 'R' else [Fr(1), 2 / e]
    out = [Fr(0)]; powr = [Fr(1)]
    for a in legendre(k):
        out = padd(out, pscale(powr, a)); powr = pmul(powr, lin)
    idx = [i for i, (a, b) in enumerate(PIECES) if (a, b) == ((0, e) if side == 'R' else (-e, 0))]
    return {idx[0]: out}


def fadd(f, g, c=Fr(1)):
    h = {i: list(p) for i, p in f.items()}
    for i, p in g.items():
        h[i] = padd(h.get(i, [Fr(0)]), pscale(p, c))
    return h


def fcomb(terms):
    out = {}
    for c, f in terms:
        out = fadd(out, f, Fr(c))
    return out


PSI = {1: [Fr(1, 2), Fr(-1)], 2: [Fr(-3, 2), Fr(1)]}          # (|t-1| - 1/2) on (0,2)
ONE_R = half([Fr(1)], 'R')                                      # 1 on (0,2)
F0 = {0: [Fr(-7, 2), Fr(-3)], 1: [Fr(1, 2)], 2: [Fr(1, 2)]}     # s = 4 walls minimiser'' , data (1,-1)
F00 = {0: [Fr(-3, 2), Fr(-3, 2)], 1: [Fr(-3, 2), Fr(3, 2)], 2: [Fr(-3, 2), Fr(3, 2)]}  # data (1, 0)


def jumps(f, K):
    """J[i][j] = jump of f^{(j)} at BP[i], j = 0..K (Fractions)."""
    J = []
    for x in BP:
        row = []
        left = [i for i, (a, b) in enumerate(PIECES) if b == x]
        right = [i for i, (a, b) in enumerate(PIECES) if a == x]
        for j in range(K + 1):
            r = peval(pderiv(f[right[0]], j), x) if right and right[0] in f else Fr(0)
            l = peval(pderiv(f[left[0]], j), x) if left and left[0] in f else Fr(0)
            row.append(r - l)
        J.append(row)
    return J


def l2(f, g):
    s = Fr(0)
    for i, (a, b) in enumerate(PIECES):
        if i in f and i in g:
            s += pint(pmul(f[i], g[i]), a, b)
    return s


def degree(f):
    return max(len(p) - 1 for p in f.values())


# ---------- kernel matrix ----------
def to_arb(q):
    q = Fr(q)
    return arb(fmpq(q.numerator, q.denominator))


def kernel_matrix(s, K):
    """M[(k,j),(l,j')] = (-1)^{K-j} G^{(2K-j-j')}(x_k - x_l); s an arb or a Fraction."""
    s = s if isinstance(s, arb) else to_arb(s)
    b = 2 * K + 2 - 2 * s
    q = b - 1
    cb = 1 / (2 * b.gamma() * arb.cos_pi(b / 2))
    n = len(BP) * (K + 1)
    M = arb_mat(n, n)
    ff = [arb(1)]
    for i in range(2 * K + 1):
        ff.append(ff[-1] * (q - i))           # falling factorial [q]_i
    for k, xk in enumerate(BP):
        for l, xl in enumerate(BP):
            d = xk - xl
            for j in range(K + 1):
                for jp in range(K + 1):
                    nn = 2 * K - j - jp
                    if d == 0:
                        val = arb(0)          # valid only if q - nn > 0 (checked in quad)
                    else:
                        val = cb * ff[nn] * to_arb(abs(d)) ** (q - nn) * (1 if d > 0 or nn % 2 == 0 else -1)
                    M[k * (K + 1) + j, l * (K + 1) + jp] = val * (1 if (K - j) % 2 == 0 else -1)
    return M, q


def jvec(f, K):
    J = jumps(f, K)
    v = arb_mat(len(BP) * (K + 1), 1)
    for k in range(len(BP)):
        for j in range(K + 1):
            v[k * (K + 1) + j, 0] = to_arb(J[k][j])
    return v, J


def check_diag(J, K, q):
    """The diagonal terms were set to 0; this is legitimate iff q - (2K-j-j') > 0 for every pair of
    nonzero jumps at one breakpoint (otherwise the function is not in the space)."""
    for row in J:
        nz = [j for j in range(K + 1) if row[j] != 0]
        for j in nz:
            for jp in nz:
                if not (q - (2 * K - j - jp) > 0):
                    raise ValueError("function not in Hdot^s: jump orders %d,%d" % (j, jp))


def moment(f, k):
    """Exact moment int t^k f(t) dt (Fraction)."""
    s = Fr(0)
    for i, (a, b) in enumerate(PIECES):
        if i in f:
            s += pint(pmul(f[i], [Fr(0)] * k + [Fr(1)]), a, b)
    return s


def required_moments(s):
    """Low-frequency condition: int_0 |uhat|^2 |tau|^{2s} < oo with uhat = O(tau^r) iff 2r + 2s > -1.
    Returns the least r >= 0 with 2r + 2s > -1 (number of moments that must vanish).  For an arb s
    the lower end of the ball is used (more moments are required for smaller s)."""
    sv = Fr(float(s.lower())) if isinstance(s, arb) else Fr(s)
    r = 0
    while not (2 * r + 2 * sv > -1):
        r += 1
    return r


def moment_guard(f, s):
    """Refuse a function whose Hdot^s energy is +oo at low frequency (vanishing moments missing).
    Exact rational check of int t^k f = 0 for k < required_moments(s)."""
    for k in range(required_moments(s)):
        if moment(f, k) != 0:
            raise ValueError("function not in Hdot^s (s = %s): moment of order %d is %s, must vanish"
                             % (s, k, moment(f, k)))


def check_space(f, J, K, q, s):
    """Both membership conditions of Lemma C.1: high frequency (jumps, check_diag) and
    low frequency (vanishing moments, moment_guard)."""
    check_diag(J, K, q)
    moment_guard(f, s)


def bilinear(f, g, s, K, M=None):
    if M is None:
        M, q = kernel_matrix(s, K)
    else:
        M, q = M
    # Lemma C.1 needs degree <= K: jumps of order > K would be silently dropped by jumps(f, K)
    assert degree(f) <= K and degree(g) <= K, "degree exceeds K"
    vf, Jf = jvec(f, K)
    vg, Jg = jvec(g, K)
    check_space(f, Jf, K, q, s); check_space(g, Jg, K, q, s)
    return (vf.transpose() * M * vg)[0, 0]


def floor_dec(x, nd):
    """Decimal string of a number <= x (x an arb: its lower end), rounded DOWN to nd places."""
    import math
    v = float(x.lower()) if isinstance(x, arb) else float(x)
    return f"{math.floor((v - 1e-12) * 10 ** nd) / 10 ** nd:.{nd}f}"


def ceil_dec(x, nd):
    """Decimal string of a number >= x (x an arb: its upper end), rounded UP to nd places."""
    import math
    v = float(x.upper()) if isinstance(x, arb) else float(x)
    return f"{math.ceil((v + 1e-12) * 10 ** nd) / 10 ** nd:.{nd}f}"
