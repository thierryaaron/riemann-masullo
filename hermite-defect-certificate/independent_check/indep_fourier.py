"""Independent check of Lemma C.1 (b1_exact.bilinear) by direct Fourier-side integration.

   Q(u, s) := (2 pi)^{-1} int |tau|^{2s} |uhat(tau)|^2 dtau = (1/pi) int_0^inf tau^{2s} |uhat|^2 dtau

uhat is computed here from the pieces of u (own code): Taylor series with exact moments on
[0, T0]; the exact finite integration-by-parts sum on [T0, inf). The integral is
  [0, T0]   : mpmath tanh-sinh quadrature (handles the algebraic singularity at 0),
  [T0, T]   : fixed 30-point Gauss-Legendre on subintervals of length 1/2,
  [T, inf)  : exact, term by term, with incomplete gamma functions.
Nothing here uses Gamma(b) cos(pi b / 2) or |x|^{b-1}.  Only the piece list E.PIECES is shared.
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 90
T0 = mp.mpf(1) / 2
T = mp.mpf(40)
NTAYLOR = 140


def _peval(p, x):
    return sum((c * x ** i for i, c in enumerate(p)), Fr(0))


def _pder(p):
    return [i * p[i] for i in range(1, len(p))] or [Fr(0)]


class FT:
    """Fourier data of a piecewise polynomial f (dict piece -> coefficients) on the given pieces."""

    def __init__(self, f, pieces):
        self.f, self.pieces = f, pieces
        # endpoint terms: coefficient A[x][n] of e^{-i tau x} (i tau)^{-n-1}
        A = {}
        for i, p in f.items():
            a, b = Fr(pieces[i][0]), Fr(pieces[i][1])
            q, n = list(p), 0
            while any(c != 0 for c in q):
                A.setdefault(a, {}); A.setdefault(b, {})
                A[a][n] = A[a].get(n, Fr(0)) + _peval(q, a)
                A[b][n] = A[b].get(n, Fr(0)) - _peval(q, b)
                q = _pder(q); n += 1
        self.A = {x: {n: c for n, c in d.items() if c != 0} for x, d in A.items()}
        self.A = {x: d for x, d in self.A.items() if d}
        # moments M_k = int x^k f
        self.M = []
        for k in range(NTAYLOR):
            s = Fr(0)
            for i, p in f.items():
                a, b = Fr(pieces[i][0]), Fr(pieces[i][1])
                for j, c in enumerate(p):
                    e = j + k + 1
                    s += c * (b ** e - a ** e) / e
            self.M.append(mp.mpf(s.numerator) / s.denominator)
        self.Amp = [(mp.mpf(x.numerator) / x.denominator, n, mp.mpf(c.numerator) / c.denominator)
                    for x, d in self.A.items() for n, c in d.items()]

    def hat_taylor(self, t):
        return mp.fsum((-1j * t) ** k / mp.factorial(k) * self.M[k] for k in range(NTAYLOR))

    def hat_exact(self, t):
        it = 1j * t
        return mp.fsum(c * mp.expjpi(-t * x / mp.pi) / it ** (n + 1) for x, n, c in self.Amp)


_GL = None


def gl_nodes():
    global _GL
    if _GL is None:
        xs, ws = [], []
        g = mp.calculus.quadrature.GaussLegendre(mp.mp)
        nodes = g.calc_nodes(5, mp.mp.prec)   # degree 5 -> 3*2^4 = 48 points
        a = T0
        while a < T:
            b = min(a + mp.mpf(1) / 2, T)
            for x, w in nodes:
                xs.append((b - a) / 2 * x + (a + b) / 2); ws.append((b - a) / 2 * w)
            a = b
        _GL = (xs, ws)
    return _GL


_cache = {}


def hat_on_nodes(F):
    key = id(F)
    if key not in _cache:
        xs, _ = gl_nodes()
        _cache[key] = [F.hat_exact(t) for t in xs]
    return _cache[key]


def tail(F, G, s):
    """(1/pi) Re int_T^inf tau^{2s} Fhat conj(Ghat) dtau, exactly."""
    tot = mp.mpc(0)
    groups = {}
    for x, n, c in F.Amp:
        for y, n2, c2 in G.Amp:
            # (i tau)^{-n-1} conj((i tau)^{-n2-1}) = i^{-n-1} (-i)^{-n2-1} tau^{-n-n2-2}
            coef = c * c2 * (1j) ** (-n - 1) * (-1j) ** (-n2 - 1)
            d = x - y
            k = n + n2 + 2
            groups[(d, k)] = groups.get((d, k), 0) + coef
    for (d, k), coef in groups.items():
        a = 2 * s - k
        if d == 0:
            assert a < -1, ("divergent diagonal tail", s, k)
            I = -T ** (a + 1) / (a + 1)
        else:
            dd = abs(d)
            I = (1j * dd) ** (-(a + 1)) * mp.gammainc(a + 1, 1j * dd * T)
            if d < 0:
                I = mp.conj(I)
        tot += coef * I
    return mp.re(tot) / mp.pi


def Q(F, G, s):
    s = mp.mpf(s)
    head = mp.quad(lambda t: t ** (2 * s) * mp.re(F.hat_taylor(t) * mp.conj(G.hat_taylor(t))), [0, T0 / 4, T0])
    xs, ws = gl_nodes()
    hf, hg = hat_on_nodes(F), hat_on_nodes(G)
    mid = mp.fsum(w * t ** (2 * s) * mp.re(a * mp.conj(b)) for t, w, a, b in zip(xs, ws, hf, hg))
    return (head + mid) / mp.pi + tail(F, G, s)


if __name__ == "__main__":
    # self-test 1: indicator of [0,1] against the closed form 1/(Gamma(2-2s) cos(pi s)) derived by hand
    ind = FT({0: [Fr(1)]}, [(0, 1)])
    for s in [Fr(1, 4), Fr(-1, 3), Fr(2, 5)]:
        v = Q(ind, ind, s)
        ex = 1 / (mp.gamma(2 - 2 * s) * mp.cospi(s))
        print("indicator s=%s  quad %s  closed %s  diff %.2e" % (s, mp.nstr(v, 20), mp.nstr(ex, 20), float(v - ex)))
    # self-test 2: integer orders against exact derivative / primitive integrals
    #   u = hat function on [-1,1]: |u'|^2 integral = 2 (s = 1); s = -1 needs mean zero -> use u = P2 on [0,2]
    hat = FT({0: [Fr(1), Fr(1)], 1: [Fr(1), Fr(-1)]}, [(-1, 0), (0, 1)])
    print("hat s=1:", mp.nstr(Q(hat, hat, 1), 20), " exact 2")
    print("hat s=0:", mp.nstr(Q(hat, hat, 0), 20), " exact 2/3")
    # P2(t-1) on [0,2] = (3(t-1)^2-1)/2 ; primitive U(t) = ((t-1)^3 - (t-1))/2 vanishes at 0 and 2
    P2 = FT({0: [Fr(1), Fr(-3), Fr(3, 2)]}, [(0, 2)])
    # int_0^2 U^2 = int_{-1}^1 ((x^3-x)/2)^2 dx = (1/4)(2/7 - 4/5 + 2/3) = 16/105 * 1/4 ...
    ex = Fr(1, 4) * (Fr(2, 7) - 2 * Fr(2, 5) + Fr(2, 3))
    print("P2 s=-1:", mp.nstr(Q(P2, P2, -1), 20), " exact", float(ex))
