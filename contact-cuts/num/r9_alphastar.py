# Round 9 erratum check: alpha* for zeta at a = 1/2 (Prop O10), beta(alpha) = 1/4 + (1/pi) int_0^{2 pi C_S} G(x, i/2) dx,
# G(x + i0, i w) = -log|b(x; iw)|, |b|^2 = (sinh^2 X + sin^2(pi(0 - w)/4a)) / (sinh^2 X + cos^2(pi(0 + w)/4a)), X = pi x/4a.
import mpmath as mp
mp.mp.dps = 30
def G(x, a, w=mp.mpf(1)/2):
    X = mp.pi*x/(4*a); s2 = mp.sinh(X)**2
    return -mp.log((s2 + mp.sin(mp.pi*w/(4*a))**2)/(s2 + mp.cos(mp.pi*w/(4*a))**2))/2
def beta(a, CS):
    return mp.mpf(1)/4 + mp.quad(lambda x: G(x, a), [0, 1e-6, 0.01, 2*mp.pi*CS])/mp.pi
for CS in (mp.mpf('0.111'), mp.mpf('0.112')):
    a = mp.findroot(lambda a: beta(a, CS) - 1, 14)
    print(f"C_S = {CS}: alpha* = {mp.nstr(a, 8)}   (beta(14.35) = {mp.nstr(beta(14.35, CS), 8)}, beta(14.36) = {mp.nstr(beta(14.36, CS), 8)})")
