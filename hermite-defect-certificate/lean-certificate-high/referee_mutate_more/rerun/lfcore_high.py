"""Exact core for the Lean-form certificates at cap size m = 3, 4 (5 < s <= 9).  Rational arithmetic
only (fractions.Fraction).  It imports lfcore.py (a verbatim copy of ../stage0/lfcore.py) for the polynomial calculus, the
jumps, the L2 products and the exact Lemma C.1 bracket (lfcore.bracket), and adds:

- orders in (1/2^J)Z for any J (lfcore stops at 1/16), so that the endpoints -1/2 + 2^-j can be used;
- constants built by steps a Lean proof can take, each with an exact defining inequality that
  verify_high.py re-checks:
    pi                       Mathlib's Real.pi_gt_d6 / Real.pi_lt_d6
    d^(2^-i), d = 2, 3, 257  nested square roots, checked by squaring
    sqrtTwoAddSeries 0 n     nested square roots sqrt(2 + ...), checked by squaring
    cos(pi/2^(n+1))          = sqrtTwoAddSeries 0 n / 2   (Real.cos_pi_over_two_pow)
    sin(pi/2^(n+2))          = sqrt(2 - sqrtTwoAddSeries 0 n) / 2   (Real.sin_pi_over_two_pow_succ)
    sqrt(pi) = Gamma(1/2)    Real.Gamma_one_half_eq, squares
    Gamma(2^-i), i = 2..I    Bohr-Mollerup sandwich at n = 256 (as ../ProbeGamma.lean):
                             n^x n!/prod_{k<=n}(x+k) <= Gamma(x) <= (n+1)^x n!/prod_{k<=n}(x+k),
                             with 256^x = 2^(8x) and 257^x from the square-root chain of 257
    Gamma(1 - 2^-i)          reflection, pi / (sin(pi 2^-i) Gamma(2^-i))  (Real.Gamma_mul_Gamma_one_sub)
- the closed form Q(u, s) = c(b) sum_d R_d d^q with c(b) = 1/(2 Gamma(b) cos(pi b/2)), evaluated in
  rational interval arithmetic from those constants.
"""
import os, sys, math
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore as L        # verbatim copy of ../stage0/lfcore.py (md5 a7e985c2...): I, bracket, polynomials
from lfcore import I

BM_N = 256


def isqrt_iter(N, k):
    for _ in range(k):
        N = math.isqrt(N)
    return N


def sqrt_interval(x, dig):
    """[lo, hi] with lo^2 <= x.lo, hi^2 >= x.hi, decimals with dig places (x an I, x.lo >= 0)."""
    return I(L.isqrt_floor(x.lo, dig), L.isqrt_ceil(x.hi, dig))


def build_constants(J, I_gamma, dig, gdig=12):
    """J: orders in (1/2^J)Z; I_gamma: Gamma(2^-i) for i = 2..I_gamma; dig: decimal places of the
    square-root chains; gdig: decimal places of the Gamma bounds."""
    K, rec = {}, {}
    K['pi'] = I(Fr('3.141592'), Fr('3.141593'))
    rec['pi'] = "Real.pi_gt_d6, Real.pi_lt_d6"
    # square-root chains d^(2^-i)
    for d in (2, 3, 257):
        ch = [I(d)]
        for i in range(1, J + 4):
            ch.append(sqrt_interval(ch[-1], dig))
        K['root_%d' % d] = ch
        rec['root_%d' % d] = "%d^(2^-i), i = 0..%d: nested square roots, lo_i^2 <= lo_(i-1), hi_i^2 >= hi_(i-1)" % (d, J + 3)
    # sqrtTwoAddSeries 0 n, n = 0..J+2 (n = 0 is 0)
    s2a = [I(0)]
    for n in range(1, J + 4):
        s2a.append(sqrt_interval(2 + s2a[-1], dig))
    K['s2a'] = s2a
    rec['s2a'] = "sqrtTwoAddSeries 0 n = sqrt(2 + sqrtTwoAddSeries 0 (n-1)), squares"
    # cos(pi/2^(n+1)) = s2a[n]/2 ; sin(pi/2^(n+2)) = sqrt(2 - s2a[n])/2
    K['cos_pi_2pow'] = {n + 1: s2a[n] / 2 for n in range(1, J + 3)}          # key i: cos(pi/2^i)
    K['sin_pi_2pow'] = {n + 2: sqrt_interval(2 - s2a[n], dig) / 2 for n in range(0, J + 3)}   # key i: sin(pi/2^i)
    rec['cos_pi_2pow'] = "Real.cos_pi_over_two_pow n: cos(pi/2^(n+1)) = sqrtTwoAddSeries 0 n / 2"
    rec['sin_pi_2pow'] = "Real.sin_pi_over_two_pow_succ n: sin(pi/2^(n+2)) = sqrt(2 - sqrtTwoAddSeries 0 n) / 2"
    K['sqrt_pi'] = sqrt_interval(K['pi'], dig)
    rec['sqrt_pi'] = "Real.Gamma_one_half_eq (Gamma(1/2) = sqrt pi), squares"
    # Gamma(2^-i) by Bohr-Mollerup at n = 256
    n = BM_N
    fact = Fr(math.factorial(n))
    G = {Fr(1): I(1), Fr(1, 2): K['sqrt_pi']}
    for i in range(2, I_gamma + 1):
        x = Fr(1, 2 ** i)
        P = Fr(1)
        for k in range(n + 1):
            P *= x + k
        e = 8 * x                                      # 256^x = 2^(8x)
        if e.denominator == 1:
            nx_lo = Fr(2) ** int(e)
        else:
            j = int(math.log2(e.denominator))          # 8x = 2^-j
            nx_lo = K['root_2'][j].lo
        up = K['root_257'][i].hi                       # 257^(2^-i) <= up
        lo, hi = nx_lo * fact / P, up * fact / P
        G[x] = I(L.dec_floor(lo, gdig), L.dec_ceil(hi, gdig))
        rec['G(1/%d)' % 2 ** i] = "Bohr-Mollerup at n = 256; 256^(1/%d) = 2^(%s); 257^(1/%d) <= root_257[%d]" % (2 ** i, e, 2 ** i, i)
    for i in range(2, I_gamma + 1):
        x = Fr(1, 2 ** i)
        G[1 - x] = K['pi'] / (K['sin_pi_2pow'][i] * G[x])
        rec['G(1-1/%d)' % 2 ** i] = "Real.Gamma_mul_Gamma_one_sub: pi / (sin(pi/%d) Gamma(1/%d))" % (2 ** i, 2 ** i)
    K['Gamma'] = G
    rec['Gamma(1)'] = "Real.Gamma_one"
    K['J'] = J
    return K, rec


def gamma_split(b):
    return L.gamma_split(b)


def cos_split(b, J):
    """cos(pi b / 2) = sign * T, T = 1, cos(pi/2^i) or sin(pi/2^i); returns (sign, kind, i)."""
    b = Fr(b)
    N = 2 ** (J + 1)                       # angle pi b / 2 = pi k / N with k = b 2^J
    k = b * 2 ** J
    assert k.denominator == 1, "b not in (1/2^J)Z"
    j = int(k) % (2 * N)                   # angle j pi / N in [0, 2 pi)
    sign = 1
    if j > N:
        j = 2 * N - j                      # cos even about pi
    if j > N // 2:
        j = N - j
        sign = -1
    if j == N // 2:
        raise ValueError("cos(pi b / 2) = 0 (logarithmic case)")
    if j == 0:
        return sign, 'one', 0
    # j pi / N = pi / 2^i  ->  cos(pi/2^i);   pi/2 - j pi / N = pi / 2^i  ->  sin(pi/2^i)
    fr = Fr(j, N)
    if fr.numerator == 1 and (fr.denominator & (fr.denominator - 1)) == 0:
        return sign, 'cos', int(math.log2(fr.denominator))
    g = Fr(1, 2) - fr
    if g.numerator == 1 and (g.denominator & (g.denominator - 1)) == 0:
        return sign, 'sin', int(math.log2(g.denominator))
    raise ValueError("cos(%s pi) not in the table" % fr)


def cos_interval(b, K):
    sign, kind, i = cos_split(b, K['J'])
    t = I(1) if kind == 'one' else (K['cos_pi_2pow'][i] if kind == 'cos' else K['sin_pi_2pow'][i])
    return t if sign == 1 else -t


def gamma_interval(b, K):
    b0, n, poly = gamma_split(b)
    if b0 not in K['Gamma']:
        raise ValueError("Gamma(%s) not available" % b0)
    return K['Gamma'][b0] * poly


def cb_interval(b, K):
    return (2 * gamma_interval(b, K) * cos_interval(b, K)).inv()


def pow_interval(d, q, K):
    """d^q for d in {1, 2, 3, 4}, q in (1/2^J)Z, from the square-root chains."""
    q = Fr(q)
    if d == 1:
        return I(1)
    if d == 4:
        return pow_interval(2, 2 * q, K)
    J = K['J']
    fl = math.floor(q)
    r = q - fl
    k = r * 2 ** J
    assert k.denominator == 1, "q not in (1/2^J)Z"
    k = int(k)
    ch = K['root_%d' % int(d)]
    out = I(Fr(d) ** fl)
    for i in range(1, J + 1):              # bit i of k (weight 2^(J-i)) <-> d^(2^-i)
        if (k >> (J - i)) & 1:
            out = out * ch[i]
    return out


def form_interval(b, q, R, K):
    S = I(0)
    for d, r in R.items():
        S = S + pow_interval(d, q, K) * r
    return cb_interval(b, K) * S, S


def cancellation(q, R):
    """sum |R_d| d^q / |sum R_d d^q| in floating point (diagnostic for the digits needed)."""
    tot = sum(abs(float(r)) * float(d) ** float(q) for d, r in R.items())
    val = sum(float(r) * float(d) ** float(q) for d, r in R.items())
    return tot / abs(val) if val != 0 else float('inf')


def constants_json(K):
    S = lambda x: "%d/%d" % (Fr(x).numerator, Fr(x).denominator)
    iv = lambda v: [S(v.lo), S(v.hi)]
    out = {'pi': iv(K['pi']), 'sqrt_pi': iv(K['sqrt_pi']), 'J': K['J'],
           's2a': [iv(v) for v in K['s2a']],
           'cos_pi_2pow': {str(i): iv(v) for i, v in K['cos_pi_2pow'].items()},
           'sin_pi_2pow': {str(i): iv(v) for i, v in K['sin_pi_2pow'].items()},
           'Gamma': {S(x): iv(v) for x, v in K['Gamma'].items()}}
    for d in (2, 3, 257):
        out['root_%d' % d] = [iv(v) for v in K['root_%d' % d]]
    return out


def constants_from_json(cj):
    """Rebuild the constant dictionary from json (used by the verifier, which re-checks every one)."""
    F = lambda v: I(Fr(v[0]), Fr(v[1]))
    K = {'pi': F(cj['pi']), 'sqrt_pi': F(cj['sqrt_pi']), 'J': cj['J'],
         's2a': [F(v) for v in cj['s2a']],
         'cos_pi_2pow': {int(i): F(v) for i, v in cj['cos_pi_2pow'].items()},
         'sin_pi_2pow': {int(i): F(v) for i, v in cj['sin_pi_2pow'].items()},
         'Gamma': {Fr(x): F(v) for x, v in cj['Gamma'].items()}}
    for d in (2, 3, 257):
        K['root_%d' % d] = [F(v) for v in cj['root_%d' % d]]
    return K
