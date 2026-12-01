"""Independent check of round2 sec 1.2 step 7: C2^2 <= 4 sigma (2 sigma - 1) + sup|W''''|(1+t^2)^(2-sigma)/(2 sigma),
and of the j = 2 identity ||x^2 u||^2 = 2 int W''|f'|^2 - 1/2 int W''''|f|^2 for a generic smooth f with
int W f'''' conj f = 0 imposed (symbolic integration by parts check on a test function)."""
import mpmath as mp
mp.mp.dps = 30
for s in (2.25, 2.5, 2.75, 3.0):
    sig = mp.mpf(s) / 2
    W = lambda t: (1 + t * t) ** sig
    f4 = lambda t: abs(mp.diff(W, t, 4)) * (1 + t * t) ** (2 - sig)
    # W'''' (1+t^2)^(2-sig) is bounded; scan
    m = max(f4(mp.mpf(t) / 100) for t in range(0, 3001))
    m = max(m, max(f4(mp.mpf(10) ** k) for k in range(1, 8)))
    C2 = mp.sqrt(4 * sig * (2 * sig - 1) + m / (2 * sig))
    print(f"s={s}: sup|W4|(1+t^2)^(2-sig) ~ {mp.nstr(m, 6)}  C2 <= {mp.nstr(C2, 5)}")
# integration-by-parts identity on a concrete f: f(t) = (a + b t + c t^2) e^{-t^2/2} complex; check
# int W |f''|^2 = int conj(f) (W f'')''  and  Re int conj f (2W' f''' + W'' f'') = 2 int W''|f'|^2 - 1/2 int W''''|f|^2
sig = mp.mpf('1.25')
W = lambda t: (1 + t * t) ** sig
f = lambda t: (mp.mpc(1, 2) + mp.mpc(-0.5, 1) * t + mp.mpc(0.3, -0.7) * t * t) * mp.exp(-t * t / 2)
d = lambda g, n: (lambda t: mp.diff(g, t, n))
lhs = mp.quad(lambda t: mp.re(mp.conj(d(f, 1)(t)) * d(f, 1)(t) * 0) + 0, [-mp.inf, mp.inf])
A = mp.quad(lambda t: mp.re(mp.conj(f(t)) * (2 * d(W, 1)(t) * d(f, 3)(t) + d(W, 2)(t) * d(f, 2)(t))), [-12, 12])
B = 2 * mp.quad(lambda t: d(W, 2)(t) * abs(d(f, 1)(t)) ** 2, [-12, 12]) - mp.quad(lambda t: d(W, 4)(t) * abs(f(t)) ** 2, [-12, 12]) / 2
C = mp.quad(lambda t: W(t) * abs(d(f, 2)(t)) ** 2, [-12, 12]) - mp.quad(lambda t: mp.re(mp.conj(f(t)) * W(t) * d(f, 4)(t)), [-12, 12])
print("IBP check: Re int conj f (2W'f''' + W''f'') =", mp.nstr(A, 12), "; 2 int W''|f'|^2 - 1/2 int W''''|f|^2 =", mp.nstr(B, 12),
      "; int W|f''|^2 - Re int conj f W f'''' =", mp.nstr(C, 12))
