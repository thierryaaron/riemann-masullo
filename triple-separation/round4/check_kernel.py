"""[N] The s = 3 kernel series of kser.py (DLMF 10.31.1 [M]) against the Lean subordination formula
`besselKernel_eq_integral_heatKernel`: k_sigma(x) = Gamma(sigma)^-1 int_0^inf r^{sigma-1} e^{-r} sqrt(pi/r) e^{-x^2/(4r)} dr,
for sigma = 3/2, 5/2, 7/2 (mpmath quadrature, 40 digits), and the small-x expansion
k(x) = 2 + x^2 log|x| + kappa x^2 + rho(x), kappa = gamma_E - 1/2 - log 2, with rho(x)/(x^4 log(1/x)) printed."""
import mpmath as mp
from flint import arb, ctx
import kser
mp.mp.dps = 40; ctx.prec = 200
def lean(x, sig):
    f = lambda r: r ** (sig - 1) * mp.exp(-r) * mp.sqrt(mp.pi / r) * mp.exp(-x * x / (4 * r))
    return mp.quad(f, [0, x * x / 8 + mp.mpf('1e-30'), 1, 10, mp.inf]) / mp.gamma(sig)
worst = 0
for x in ['1e-4', '0.01', '0.1', '0.5', '1', '2.5']:
    for w, sig in enumerate([mp.mpf(3) / 2, mp.mpf(5) / 2, mp.mpf(7) / 2]):
        a = mp.mpf(kser.kern(arb(x), w).mid().str(35, radius=False)); b = lean(mp.mpf(x), sig)
        worst = max(worst, abs(a - b) / abs(b))
        print(f"x={x:>5} sigma={mp.nstr(sig,2)}: series {mp.nstr(a, 25)}  Lean integral {mp.nstr(b, 25)}  rel.diff {mp.nstr(abs(a-b)/abs(b), 3)}")
print("max relative difference:", mp.nstr(worst, 3))
kap = mp.euler - mp.mpf(1) / 2 - mp.log(2)
for x in ['1e-6', '1e-4', '1e-2', '0.1', '0.3']:
    xx = mp.mpf(x); k = mp.mpf(kser.kern(arb(x), 0).mid().str(35, radius=False))
    rho = k - 2 - xx * xx * mp.log(xx) - kap * xx * xx
    print(f"x={x}: rho/(x^4 log(1/x)) = {mp.nstr(rho / (xx ** 4 * mp.log(1 / xx)), 6)}")
