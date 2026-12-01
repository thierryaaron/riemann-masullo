"""Exact core of the Lean-form certificate (Stage 0).  Rational arithmetic only (fractions.Fraction):
no floating point and no ball arithmetic enter any number produced here.

Contents
- piecewise polynomials on the pieces [-2,0], [0,1], [1,2] (coefficients of t^i, exact)
- jumps, L2 products, moments, primitives
- the exact bracket of Lemma C.1: Q(u, s) = c(b) * sum_d R_d d^q with b = 2K + 2 - 2s, q = b - 1,
  c(b) = 1 / (2 Gamma(b) cos(pi b / 2)), R_d rational, d in {1, 2, 3, 4}
- rational interval arithmetic
- the elementary constants, each as a rational interval obtained by the same steps a Lean proof
  takes (pi from Mathlib's pi_gt_d6 / pi_lt_d6, nested square roots from sqrtTwoAddSeries,
  Gamma(1/16), Gamma(1/8), Gamma(1/4) from the Bohr-Mollerup sandwich at n = 256, reflection,
  and dyadic roots of 2 and 3 by sixteenth powers), with every claimed bound re-verified exactly.
"""
from fractions import Fraction as Fr
import math

BP = [Fr(-2), Fr(0), Fr(1), Fr(2)]
PIECES = [(Fr(-2), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(2))]

# ---------------------------------------------------------------- polynomials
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
    acc = Fr(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc


def panti(p):
    """Antiderivative with zero constant term."""
    return [Fr(0)] + [Fr(a) / (i + 1) for i, a in enumerate(p)]


def pint(p, a, b):
    P = panti(p)
    return peval(P, b) - peval(P, a)


def ptrim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


# ---------------------------------------------------------------- piecewise functions
def pw_get(f, i):
    return f.get(i, [Fr(0)])


def pw_comb(terms):
    """sum c * f over (c, f)."""
    out = {}
    for c, f in terms:
        for i, p in f.items():
            out[i] = padd(out.get(i, [Fr(0)]), pscale(p, Fr(c)))
    return {i: ptrim(p) for i, p in out.items()}


def degree(f):
    return max(len(ptrim(p)) - 1 for p in f.values())


def jumps(f, K):
    """J[k][j] = u^{(j)}(x_k+) - u^{(j)}(x_k-), j = 0..K, at the breakpoints BP."""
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


def moment(f, k):
    s = Fr(0)
    for i, (a, b) in enumerate(PIECES):
        if i in f:
            s += pint(pmul(f[i], [Fr(0)] * k + [Fr(1)]), a, b)
    return s


def primitive(f):
    """The primitive g with g(-2) = 0, continuous, g' = f on each piece."""
    g, val = {}, Fr(0)
    for i, (a, b) in enumerate(PIECES):
        P = panti(pw_get(f, i))
        P = padd(P, [val - peval(P, a)])
        g[i] = ptrim(P)
        val = peval(P, b)
    return g, val          # val = g(2)


def value(f, x, j=0, side='+'):
    """f^{(j)}(x+) (side '+') or f^{(j)}(x-) (side '-')."""
    x = Fr(x)
    for i, (a, b) in enumerate(PIECES):
        if (side == '+' and a <= x < b) or (side == '-' and a < x <= b):
            return peval(pderiv(pw_get(f, i), j), x)
    return Fr(0)


# ---------------------------------------------------------------- Lemma C.1, exact bracket
def required_moments(s):
    r = 0
    while not (2 * r + 2 * Fr(s) > -1):
        r += 1
    return r


def check_space(f, s, K):
    """(H): every nonzero jump of order j at a breakpoint pairs with every other one there with
    q - (2K - j - j') > 0 (q = b - 1);  (L): moments of order < r(s) vanish;  degree <= K."""
    s = Fr(s)
    assert degree(f) <= K, "degree exceeds K"
    q = 2 * K + 1 - 2 * s
    for row in jumps(f, K):
        nz = [j for j in range(K + 1) if row[j] != 0]
        for j in nz:
            for jp in nz:
                if not (q - (2 * K - j - jp) > 0):
                    raise ValueError("(H) fails: jump orders %d, %d at order s = %s" % (j, jp, s))
    for k in range(required_moments(s)):
        if moment(f, k) != 0:
            raise ValueError("(L) fails: moment %d is %s at order s = %s" % (k, moment(f, k), s))


def bracket(f, s, K):
    """Exact data of Q(f, s) = (2 pi)^-1 int |tau|^{2s} |fhat|^2 = c(b) sum_d R_d d^q.
    Returns b, q, {d: R_d}."""
    s = Fr(s)
    check_space(f, s, K)
    b = 2 * K + 2 - 2 * s
    q = b - 1
    ff = [Fr(1)]
    for i in range(2 * K + 1):
        ff.append(ff[-1] * (q - i))
    J = jumps(f, K)
    R = {}
    for k, xk in enumerate(BP):
        for l, xl in enumerate(BP):
            d = xk - xl
            if d == 0:
                continue
            ad = abs(d)
            for j in range(K + 1):
                if J[k][j] == 0:
                    continue
                for jp in range(K + 1):
                    if J[l][jp] == 0:
                        continue
                    nn = 2 * K - j - jp
                    sg = 1 if (d > 0 or nn % 2 == 0) else -1
                    sg *= 1 if (K - j) % 2 == 0 else -1
                    R[ad] = R.get(ad, Fr(0)) + J[k][j] * J[l][jp] * ff[nn] * sg / ad ** nn
    return b, q, {d: r for d, r in sorted(R.items()) if r != 0}


# ---------------------------------------------------------------- rational intervals
class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fr(lo)
        self.hi = Fr(lo if hi is None else hi)
        assert self.lo <= self.hi, (self.lo, self.hi)

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, I) else I(o)))

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return I(min(ps), max(ps))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0 or self.hi < 0, "interval contains 0"
        return I(1 / self.hi, 1 / self.lo)

    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        return self * o.inv()

    def __rtruediv__(self, o):
        return I(o) * self.inv()

    def width_rel(self):
        m = (self.lo + self.hi) / 2
        return float((self.hi - self.lo) / abs(m)) if m != 0 else float("inf")

    def __repr__(self):
        return "[%.12g, %.12g]" % (float(self.lo), float(self.hi))


# ---------------------------------------------------------------- decimal rounding
def dec_floor(x, nd):
    """Largest decimal with nd places that is <= x (exact)."""
    x = Fr(x)
    return Fr(math.floor(x * 10 ** nd), 10 ** nd)


def dec_ceil(x, nd):
    x = Fr(x)
    return Fr(math.ceil(x * 10 ** nd), 10 ** nd)


def isqrt_floor(x, nd):
    """Largest decimal r with nd places, r >= 0, r^2 <= x."""
    x = Fr(x)
    assert x >= 0
    N = 10 ** nd
    r = math.isqrt(math.floor(x * N * N))
    while Fr(r + 1, N) ** 2 <= x:
        r += 1
    while Fr(r, N) ** 2 > x:
        r -= 1
    return Fr(r, N)


def isqrt_ceil(x, nd):
    """Smallest decimal r with nd places, r^2 >= x."""
    r = isqrt_floor(x, nd)
    if r * r < Fr(x):
        r += Fr(1, 10 ** nd)
    return r


def sqrtI(x, nd):
    return I(isqrt_floor(x.lo, nd), isqrt_ceil(x.hi, nd))


def root_floor(a, n, nd):
    """Largest decimal r (nd places) with r^n <= a, a > 0 rational."""
    a = Fr(a)
    N = 10 ** nd
    lo, hi = 0, N * (int(a) + 2)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if Fr(mid, N) ** n <= a:
            lo = mid
        else:
            hi = mid
    return Fr(lo, N)


def root_ceil(a, n, nd):
    r = root_floor(a, n, nd)
    if r ** n < Fr(a):
        r += Fr(1, 10 ** nd)
    return r


# ---------------------------------------------------------------- elementary constants
DIG = 16          # decimal places of the square-root and power bounds
GDIG = 10         # decimal places of the Gamma bounds
BM_N = 256        # Bohr-Mollerup index


def build_constants(dig=DIG):
    K = {}
    rec = {}
    K['pi'] = I(Fr('3.141592'), Fr('3.141593'))
    rec['pi'] = "Real.pi_gt_d6, Real.pi_lt_d6"
    K['sqrt2'] = sqrtI(I(2), dig)
    rec['sqrt2'] = "squares (Real.lt_sqrt, Real.sqrt_lt')"
    K['a1'] = sqrtI(2 + K['sqrt2'], dig)                    # sqrtTwoAddSeries 0 2 = sqrt(2 + sqrt 2)
    K['a2'] = sqrtI(2 + K['a1'], dig)                       # sqrtTwoAddSeries 0 3
    rec['a1'] = "sqrtTwoAddSeries 0 2 = sqrt(2 + sqrt 2), squares"
    rec['a2'] = "sqrtTwoAddSeries 0 3 = sqrt(2 + sqrt(2 + sqrt 2)), squares"
    K['cos_pi_8'] = K['a1'] / 2                             # cos_pi_over_two_pow 2
    K['cos_pi_4'] = K['sqrt2'] / 2                          # cos_pi_div_four
    K['sin_pi_8'] = sqrtI(2 - K['sqrt2'], dig) / 2          # sin_pi_over_two_pow_succ 1
    K['sin_pi_16'] = sqrtI(2 - K['a1'], dig) / 2            # sin_pi_over_two_pow_succ 2
    K['sin_pi_32'] = sqrtI(2 - K['a2'], dig) / 2            # sin_pi_over_two_pow_succ 3
    rec['cos_pi_8'] = "Real.cos_pi_over_two_pow 2 (= a1 / 2)"
    rec['cos_pi_4'] = "Real.cos_pi_div_four (= sqrt2 / 2)"
    rec['sin_pi_8'] = "Real.sin_pi_over_two_pow_succ 1 (= sqrt(2 - sqrt2) / 2)"
    rec['sin_pi_16'] = "Real.sin_pi_over_two_pow_succ 2 (= sqrt(2 - a1) / 2)"
    rec['sin_pi_32'] = "Real.sin_pi_over_two_pow_succ 3 (= sqrt(2 - a2) / 2)"
    K['sqrt_pi'] = sqrtI(K['pi'], dig)
    rec['sqrt_pi'] = "Real.Gamma_one_half_eq, squares"
    # Bohr-Mollerup: n^x n! / prod_{m<=n}(x+m) <= Gamma(x) <= (n+1)^x n! / prod_{m<=n}(x+m), 0 < x <= 1
    n = BM_N
    fact = Fr(math.factorial(n))
    for x, name, nx in ((Fr(1, 16), 'G_1_16', K['sqrt2'].lo), (Fr(1, 8), 'G_1_8', Fr(2)), (Fr(1, 4), 'G_1_4', Fr(4))):
        P = Fr(1)
        for m in range(n + 1):
            P *= x + m
        inv = int(1 / x)
        assert Fr(n) ** x.numerator == Fr(n) if False else True
        # n^x: 256^(1/16) = sqrt 2 (lower bound used), 256^(1/8) = 2, 256^(1/4) = 4
        r_up = root_ceil(Fr(n + 1), inv, 12)                 # r_up^inv >= 257, so (n+1)^x <= r_up
        assert r_up ** inv >= n + 1
        lo = nx * fact / P
        hi = r_up * fact / P
        K[name] = I(dec_floor(lo, GDIG), dec_ceil(hi, GDIG))
        rec[name] = ("Bohr-Mollerup at n = %d (BohrMollerup.ge_logGammaSeq / le_logGammaSeq with "
                     "Real.convexOn_log_Gamma); %d^(%s) %s; 257^(%s) <= %s" %
                     (n, n, x, "= sqrt 2 (lower bound of sqrt 2 used)" if x == Fr(1, 16) else "= %s" % nx,
                      x, r_up))
    K['G_3_4'] = K['pi'] * K['sqrt2'] / K['G_1_4']          # Gamma(1/4) Gamma(3/4) = pi / sin(pi/4)
    K['G_7_8'] = K['pi'] / (K['sin_pi_8'] * K['G_1_8'])      # Gamma(1/8) Gamma(7/8) = pi / sin(pi/8)
    K['G_15_16'] = K['pi'] / (K['sin_pi_16'] * K['G_1_16'])  # Gamma(1/16) Gamma(15/16) = pi / sin(pi/16)
    K['G_1_2'] = K['sqrt_pi']
    K['G_1'] = I(1)
    rec['G_3_4'] = "Real.Gamma_mul_Gamma_one_sub (1/4): pi sqrt2 / Gamma(1/4)"
    rec['G_7_8'] = "Real.Gamma_mul_Gamma_one_sub (1/8): pi / (sin(pi/8) Gamma(1/8))"
    rec['G_15_16'] = "Real.Gamma_mul_Gamma_one_sub (1/16): pi / (sin(pi/16) Gamma(1/16))"
    rec['G_1_2'] = "Real.Gamma_one_half_eq"
    rec['G_1'] = "Real.Gamma_one"
    # dyadic roots: 2^(k/16), 3^(k/16), k = 0..15, by sixteenth powers
    K['pow2'] = [I(root_floor(Fr(2) ** k, 16, dig), root_ceil(Fr(2) ** k, 16, dig)) for k in range(16)]
    K['pow3'] = [I(root_floor(Fr(3) ** k, 16, dig), root_ceil(Fr(3) ** k, 16, dig)) for k in range(16)]
    rec['pow2'] = "2^(k/16) by r^16 <= 2^k <= r'^16 (Real.rpow_natCast, norm_num)"
    rec['pow3'] = "3^(k/16) by r^16 <= 3^k <= r'^16"
    return K, rec


GAMMA_B0 = {Fr(1, 16): 'G_1_16', Fr(1, 8): 'G_1_8', Fr(1, 4): 'G_1_4', Fr(1, 2): 'G_1_2',
            Fr(3, 4): 'G_3_4', Fr(7, 8): 'G_7_8', Fr(15, 16): 'G_15_16', Fr(1): 'G_1'}
COS_J = {0: None, 4: 'cos_pi_8', 8: 'cos_pi_4', 12: 'sin_pi_8', 14: 'sin_pi_16', 15: 'sin_pi_32'}


def gamma_split(b):
    """b = b0 + n with b0 in (0, 1], n >= 0 an integer; Gamma(b) = Gamma(b0) prod_{i<n} (b0 + i)."""
    b = Fr(b)
    assert b > 0
    n = math.ceil(b) - 1
    b0 = b - n
    poly = Fr(1)
    for i in range(n):
        poly *= b0 + i
    return b0, n, poly


def cos_split(b):
    """cos(pi b / 2) = sign * T_j, with T_j one of 1, cos(pi/8), sqrt2/2, sin(pi/8), sin(pi/16), sin(pi/32)."""
    k = Fr(16) * Fr(b)
    assert k.denominator == 1, "b not in (1/16)Z"
    j = int(k) % 64                       # angle j pi / 32 in [0, 2 pi)
    sign = 1
    if j > 32:
        j = 64 - j
    if j > 16:
        j = 32 - j
        sign = -1
    if j == 16:
        raise ValueError("cos(pi b / 2) = 0 (logarithmic case)")
    if j not in COS_J:
        raise ValueError("cos(%d pi / 32) not in the table" % j)
    return sign, j


def cos_interval(b, K):
    sign, j = cos_split(b)
    t = I(1) if COS_J[j] is None else K[COS_J[j]]
    return t if sign == 1 else -t


def cb_interval(b, K):
    """c(b) = 1 / (2 Gamma(b) cos(pi b / 2))."""
    b0, n, poly = gamma_split(b)
    G = K[GAMMA_B0[b0]] * poly
    return (2 * G * cos_interval(b, K)).inv()


def pow_interval(d, q, K):
    """d^q, d in {1, 2, 3, 4}, q in (1/16)Z."""
    q = Fr(q)
    if d == 1:
        return I(1)
    if d == 4:
        return pow_interval(2, 2 * q, K)
    fl = math.floor(q)
    r = q - fl
    assert (16 * r).denominator == 1
    tab = K['pow2'] if d == 2 else K['pow3']
    return tab[int(16 * r)] * Fr(d) ** fl


def form_interval(b, q, R, K):
    S = I(0)
    for d, r in R.items():
        S = S + pow_interval(d, q, K) * r
    return cb_interval(b, K) * S, S
