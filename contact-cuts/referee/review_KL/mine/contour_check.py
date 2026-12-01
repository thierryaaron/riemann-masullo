"""Independent check of Theorem 3.2 (contour formula) in H^2(S), S = {|Im z| < alpha}, alpha = 1.
Pi'_K U computed exactly in K_B = span{ d^r/dwbar^r K(., w)|_{w = zeta_j} } by jet interpolation;
compared with 1_R U - B (1/2 pi i) oint_{dR_eta} U(w) kt(w - zeta)/B(w) dw."""
import mpmath as mp
mp.mp.dps = 30
al = mp.mpf(1)
g = lambda z: (mp.pi/(4*al))*mp.sech(mp.pi*z/(4*al))          # K(z, w) = g(z - conj w)
kt = lambda u: (mp.pi/(4*al))/mp.sinh(mp.pi*u/(4*al))
def bfac(z, zm):
    return mp.sinh(mp.pi*(z - zm)/(4*al))/mp.cosh(mp.pi*(z - mp.conj(zm))/(4*al))
# zeros (zeta, multiplicity); K = those with t1 < Re < t2
Z = [(mp.mpc(0.3, 0.0), 1), (mp.mpc(-0.5, -0.6), 1), (mp.mpc(0.9, 0.4), 2), (mp.mpc(1.2, -0.97), 1),
     (mp.mpc(-2.0, 0.2), 1), (mp.mpc(2.5, -0.8), 1), (mp.mpc(1.8, 0.95), 2), (mp.mpc(-1.3, 0.0), 1)]
t1, t2 = mp.mpf(-1), mp.mpf(1.5)
inK = [t1 < z.real < t2 for z, m in Z]
B = lambda z: mp.fprod([bfac(z, zm)**m for zm, m in Z])
w0, w1 = mp.mpc(0.7, 0.2), mp.mpc(-3.1, -0.5)
U = lambda z: g(z - mp.conj(w0)) + (0.3 - 0.2j)*g(z - mp.conj(w1)) + 0.5*g(z - mp.conj(mp.mpc(3.0, 0.6)))
# basis k_{j,r}(z) = (-1)^r g^{(r)}(z - conj zeta_j); jets: d^s/dz^s at zeta_i
basis = [(zj, r) for zj, m in Z for r in range(m)]
rows = [(zi, s, k) for k, (zi, m) in enumerate(Z) for s in range(m)]
def dg(n, z): return mp.diff(g, z, n)
M = mp.matrix(len(rows), len(basis)); rhs = mp.matrix(len(rows), 1)
for a, (zi, s, k) in enumerate(rows):
    for b_, (zj, r) in enumerate(basis):
        M[a, b_] = (-1)**r*dg(r + s, zi - mp.conj(zj))
    rhs[a] = mp.diff(U, zi, s) if inK[k] else 0
c = mp.lu_solve(M, rhs)
PiU = lambda z: mp.fsum([c[b_]*(-1)**r*dg(r, z - mp.conj(zj)) for b_, (zj, r) in enumerate(basis)])
def contour(z, eta):
    lo, hi = -al + eta, al - eta
    f = lambda w: U(w)*kt(w - z)/B(w)
    I = mp.quad(lambda y: f(mp.mpc(y, lo)), [t1, 0.3, 0.9, 1.2, t2])                 # bottom, left to right
    I += mp.quad(lambda v: f(mp.mpc(t2, v)), [lo, 0, hi])*1j                          # right, upward
    I -= mp.quad(lambda y: f(mp.mpc(y, hi)), [t1, 0.3, 0.9, 1.2, t2])                 # top, right to left
    I -= mp.quad(lambda v: f(mp.mpc(t1, v)), [lo, 0, hi])*1j                          # left, downward
    return I/(2j*mp.pi)
pts = [mp.mpc(0.1, 0.2), mp.mpc(0.5, 0.0), mp.mpc(1.4, -0.9), mp.mpc(2.0, 0.1), mp.mpc(-1.5, -0.3), mp.mpc(4.0, 0.5)]
for eta in [mp.mpf(0), mp.mpf('0.02')]:
    for z in pts:
        inside = (t1 < z.real < t2) and abs(z.imag) < al - eta
        E = (U(z) if inside else 0) - B(z)*contour(z, eta)
        P = PiU(z)
        print(f"eta={float(eta):.2f} z={complex(z)}  formula={complex(E):.12g}  Pi'_K U={complex(P):.12g}  |diff|={float(abs(E-P)):.2e}")
# jets of Pi'_K U
for k, (zi, m) in enumerate(Z):
    for s in range(m):
        print(f"jet zeta={complex(zi)} s={s} inK={inK[k]}:  Pi={complex(mp.diff(PiU, zi, s)):.10g}  U={complex(mp.diff(U, zi, s)):.10g}")
