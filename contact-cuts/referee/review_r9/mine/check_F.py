# Check the residue-series formula for F(z) = int e^{izx} / (2 cosh(2 a x)(1 + x^2)) dx against direct quadrature.
import mpmath as mp
mp.mp.dps = 30
a = mp.mpf(1)
def F_series(z, n=0, K=4000):
    if mp.re(z) < 0:
        return (-1)**n * F_series(-z, n, K)
    s = mp.pi * (-1)**n * mp.exp(-z) / (2*mp.cos(2*a))
    tot = 0
    for k in range(K):
        c = (2*k+1)*mp.pi/(4*a)
        t = (-1)**k * (-c)**n * mp.exp(-z*c) / (1 - c**2)
        tot += t
        if k > 20 and abs(t) < mp.mpf(10)**(-mp.mp.dps-5): break
    return s + mp.pi/(2*a)*tot
def F_quad(z, n=0):
    f = lambda x: (1j*x)**n * mp.exp(1j*z*x) / (2*mp.cosh(2*a*x)*(1+x**2))
    return mp.quadosc(f, [-mp.inf, 0], omega=abs(mp.re(z)) if mp.re(z)!=0 else 1) + mp.quadosc(f, [0, mp.inf], omega=abs(mp.re(z)) if mp.re(z)!=0 else 1)
for z in [mp.mpc(0.7, -0.3), mp.mpc(2.1, 1.5), mp.mpc(-1.3, -1.9), mp.mpc(0.4, 0.0), mp.mpc(3.0, -1.99)]:
    for n in (0, 1, 2):
        fs = F_series(z, n); fq = F_quad(z, n)
        print(z, n, mp.nstr(fs, 15), mp.nstr(fq, 15), mp.nstr(abs(fs-fq), 3))
