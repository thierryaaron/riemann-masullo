"""[N] Numerical checks for k_sector.md (the expansion (K) on a sector-disc, proved from the subordination integral).

All checks are numerical [N]. They are not part of the proof. mpmath's besselk is used only here, as an
independent reference, never in the proof.

Notation (as in k_sector.md):
  F(w) = int_0^oo exp(-r - w/r) dr,   G(w) = int_0^oo r^-1 exp(-r - w/r) dr,
  H(w) = int_0^oo r^-2 exp(-r - w/r) dr,   L(w) = int_0^oo log(r) exp(-r - w/r) dr,
  k(z) = 2 F(z^2/4),   kappa = gamma - 1/2 - log 2,
  rho(z) = k(z) - 2 - z^2 (log z + kappa),
  S(w) = F'(w) - log w - 2 gamma = -G(w) - log w - 2 gamma,
  R(w) = F(w) - 1 - w log w - (2 gamma - 1) w,  so rho(z) = 2 R(z^2/4).
Constants:
  c1 = 1 + 1/e + log 2,   c2 = 5/4 + 1/(2e) + (3/2) log 2,   C_rho = c2/8,   r0 = 2 sqrt 2.
Bounds proved in k_sector.md, for Re w >= 0, 0 < |w| <= 2, i.e. |arg z| <= pi/4, 0 < |z| <= r0:
  (B1) |F(w) - 1| <= |w| (c1 + log(1/|w|))
  (B2) |S(w)|     <= |w| (c1 + 1 + log(1/|w|))
  (B3) |R(w)|     <= (|w|^2/2) (c1 + 3/2 + log(1/|w|))
  (B4) |rho(z)|   <= (|z|^4/8) (c2 + log(1/|z|))  <=  C_rho |z|^4 (1 + |log|z||)
  (B5) for 0 < t <= 2 r0/3 and j >= 0: |rho^(j)(t)| / j! <= (81/128) t^4 (c2 + log(2/t)) (2/t)^j
Run as: nice -n 10 timeout 600 python3 -I k_sector_check.py > k_sector_check.out
"""
import time
import mpmath as mp

mp.mp.dps = 60
T0 = time.time()
gam = mp.euler
kap = gam - mp.mpf(1) / 2 - mp.log(2)
c1 = 1 + 1 / mp.e + mp.log(2)
c2 = mp.mpf(5) / 4 + 1 / (2 * mp.e) + mp.mpf(3) / 2 * mp.log(2)
Crho = c2 / 8
r0 = 2 * mp.sqrt(2)
PI = mp.pi


def hdr(s):
    print()
    print("=" * 100)
    print(s)
    print("=" * 100)


# ---------------------------------------------------------------- quadrature of the subordination integrals
def _quad_w(fr, w):
    """int_0^oo fr(r) dr where fr carries the factor exp(-r - w/r), Re w >= 0, w != 0.
    [r1, oo): plain tanh-sinh with geometric breakpoints.
    (0, r1]: substitute r = 1/v; the integrand has modulus <= e^{-v Re w} v^-2 (times log v for L), and
    oscillates like e^{-i v Im w}; quadosc is used when Im w is not small."""
    a = abs(w)
    r1 = a / 4
    pts = [r1]
    x = r1
    while x < 4:
        x *= mp.sqrt(2)
        pts.append(x)
    pts += [16, 64, mp.inf]
    right = mp.quad(fr, pts)
    g = lambda v: fr(1 / v) / v ** 2
    if abs(mp.im(w)) < mp.mpf('0.2') * a:
        vpts = [1 / r1]
        y = 1 / r1
        for _ in range(12):
            y *= 2
            vpts.append(y)
        vpts.append(mp.inf)
        left = mp.quad(g, vpts)
    else:
        left = mp.quadosc(g, [1 / r1, mp.inf], omega=abs(mp.im(w)))
    return left + right


def F_int(w):
    return _quad_w(lambda r: mp.exp(-r - w / r), w)


def G_int(w):
    return _quad_w(lambda r: mp.exp(-r - w / r) / r, w)


def H_int(w):
    return _quad_w(lambda r: mp.exp(-r - w / r) / r ** 2, w)


def L_int(w):
    return _quad_w(lambda r: mp.log(r) * mp.exp(-r - w / r), w)


def k_int(z):
    return 2 * F_int(z * z / 4)


# ---------------------------------------------------------------- independent reference (mpmath besselk)
def k_bes(z):
    return 2 * z * mp.besselk(1, z)


def rho_bes(z):
    return k_bes(z) - 2 - z * z * (mp.log(z) + kap)


def F_bes(w):
    return k_bes(2 * mp.sqrt(w)) / 2


def G_bes(w):
    return 2 * mp.besselk(0, 2 * mp.sqrt(w))


# ================================================================ 0. the representation
hdr("0. The subordination formula at sigma = 3/2 and the normalisation")
print("Gamma(3/2)^-1 * sqrt(pi) =", mp.nstr(mp.sqrt(PI) / mp.gamma(mp.mpf(3) / 2), 30))
mp.mp.dps = 30
k0_def = mp.quad(lambda t: (1 + t * t) ** mp.mpf(-1.5), [-mp.inf, 0, mp.inf])
print("k(0) from the definition  int (1+tau^2)^(-3/2) dtau =", mp.nstr(k0_def, 25))
print("Definition (Fourier, quadosc) vs 2*int_0^oo exp(-r - x^2/(4r)) dr, real x:")
worst = mp.mpf(0)
for xs in ['0.01', '0.3', '1', '2.5']:
    x = mp.mpf(xs)
    fdef = lambda t: (1 + t * t) ** mp.mpf(-1.5) * mp.cos(x * t)
    a_split = PI / (2 * x)   # plain quadrature up to the first zero of cos(x t), quadosc on the tail
    head_pts = [mp.mpf(0)] + [p for p in [1, 4, 16, 64] if p < a_split] + [a_split]
    kdef = 2 * (mp.quad(fdef, head_pts) + mp.quadosc(fdef, [a_split, mp.inf], omega=x))
    ksub = k_int(mp.mpf(x))
    rel = abs(kdef - ksub) / abs(ksub)
    worst = max(worst, rel)
    print(f"  x={xs:>5}: definition {mp.nstr(kdef, 22)}  subordination {mp.nstr(ksub, 22)}  rel.diff {mp.nstr(rel, 3)}")
print("  max rel.diff:", mp.nstr(worst, 3))
mp.mp.dps = 60

# ================================================================ 1. gamma lemma
hdr("1. Lemma G: int_0^oo e^-r log r dr = -gamma, via int_0^1 (1-s)^n log s ds = -H_{n+1}/(n+1)")
v = mp.quad(lambda r: mp.exp(-r) * mp.log(r), [0, 1, mp.inf])
print("int_0^oo e^-r log r dr =", mp.nstr(v, 40))
print("-gamma               =", mp.nstr(-gam, 40), "  diff", mp.nstr(v + gam, 3))
for n in [0, 1, 5, 20]:
    lhs = mp.quad(lambda s: (1 - s) ** n * mp.log(s), [0, 1])
    rhs = -mp.harmonic(n + 1) / (n + 1)
    print(f"  n={n:>3}: int_0^1 (1-s)^n log s ds = {mp.nstr(lhs, 25)}  -H_(n+1)/(n+1) = {mp.nstr(rhs, 25)}  diff {mp.nstr(lhs - rhs, 3)}")
for n in [10 ** 3, 10 ** 6, 10 ** 9]:
    a_n = mp.mpf(n) / (n + 1) * (mp.log(n) - mp.harmonic(n + 1))
    print(f"  n=1e{len(str(n))-1}: (n/(n+1))(log n - H_(n+1)) = {mp.nstr(a_n, 20)}   + gamma = {mp.nstr(a_n + gam, 5)}")

# ================================================================ 2. the integral vs besselk in the sector
hdr("2. k(z) = 2 int_0^oo exp(-r - z^2/(4r)) dr against 2 z K_1(z) (mpmath besselk) at complex z, |arg z| <= pi/4")
mp.mp.dps = 40
worst = mp.mpf(0)
for rs in ['1e-4', '1e-2', '0.1', '0.5', '1', '2', 'r0']:
    rad = r0 if rs == 'r0' else mp.mpf(rs)
    for th_name, th in [('0', 0), ('pi/12', PI / 12), ('pi/6', PI / 6), ('-pi/6', -PI / 6), ('0.2pi', PI / 5), ('pi/4', PI / 4), ('-pi/4', -PI / 4)]:
        z = rad * mp.expjpi(mp.mpf(th) / PI) if th != 0 else mp.mpc(rad, 0)
        ki = k_int(z)
        kb = k_bes(z)
        rel = abs(ki - kb) / abs(kb)
        worst = max(worst, rel)
        print(f"  |z|={rs:>5} arg={th_name:>6}: integral {mp.nstr(ki, 18):>48}  rel.diff vs besselk {mp.nstr(rel, 3)}")
print("  max rel.diff over the table:", mp.nstr(worst, 3))
mp.mp.dps = 60

# ================================================================ 3. identities used in the proof
hdr("3. Identities of the proof at complex w (Re w > 0): F' = -G, G' = -H, H = F/w, G = 2L - F log w, L(0) = -gamma")
mp.mp.dps = 30
for w in [mp.mpf('0.01') * mp.expj(mp.mpf('0.3')), mp.mpf('0.3') * mp.expj(mp.mpf('-1.0')), mp.mpf('1.5') * mp.expj(mp.mpf('1.2')), mp.mpf('2') * mp.expj(mp.mpf('1.5'))]:
    Fw, Gw, Hw, Lw = F_int(w), G_int(w), H_int(w), L_int(w)
    dF = mp.diff(F_int, w)
    dG = mp.diff(G_int, w)
    print(f"  w={mp.nstr(w, 8)}:")
    print(f"     |F' + G| = {mp.nstr(abs(dF + Gw), 3)}   |G' + H| = {mp.nstr(abs(dG + Hw), 3)}   |H - F/w| = {mp.nstr(abs(Hw - Fw / w), 3)}"
          f"   |G - (2L - F log w)| = {mp.nstr(abs(Gw - (2 * Lw - Fw * mp.log(w))), 3)}")
L0 = mp.quad(lambda r: mp.log(r) * mp.exp(-r), [0, 1, mp.inf])
print("  L(0) + gamma =", mp.nstr(L0 + gam, 3))
for a in ['1e-2', '1e-4', '1e-6']:
    w = mp.mpf(a) * mp.expj(mp.mpf('1.3'))
    print(f"  w={mp.nstr(w,5)}: |L(w) - L(0)| = {mp.nstr(abs(L_int(w) - L0), 5)}   S(w) = -G - log w - 2 gamma, |S| = {mp.nstr(abs(-G_int(w) - mp.log(w) - 2 * gam), 5)}")
mp.mp.dps = 60

# ================================================================ 4. the bounds (B1)-(B4) on a grid of the closed sector-disc
hdr("4. Bounds (B1)-(B4) on a grid: |arg z| <= pi/4, 1e-6 <= |z| <= r0 = 2 sqrt 2 (reference values from besselk)")
nrad, nang = 160, 41
radii = [mp.mpf(10) ** (-6 + (mp.log10(r0) + 6) * i / (nrad - 1)) for i in range(nrad)]
angles = [-PI / 4 + (PI / 2) * j / (nang - 1) for j in range(nang)]
mx = {'B1': (0, None), 'B2': (0, None), 'B3': (0, None), 'B4': (0, None), 'B4K': (0, None), 'lead': (0, None)}


def upd(key, val, where):
    if val > mx[key][0]:
        mx[key] = (val, where)


for rad in radii:
    for th in angles:
        z = rad * mp.expj(th)
        w = z * z / 4
        aw = abs(w)
        Fw = F_bes(w)
        Sw = -G_bes(w) - mp.log(w) - 2 * gam
        Rw = Fw - 1 - w * mp.log(w) - (2 * gam - 1) * w
        rz = rho_bes(z)
        where = (mp.nstr(rad, 6), mp.nstr(th / PI, 4) + 'pi')
        upd('B1', abs(Fw - 1) / (aw * (c1 + mp.log(1 / aw))), where)
        upd('B2', abs(Sw) / (aw * (c1 + 1 + mp.log(1 / aw))), where)
        upd('B3', abs(Rw) / (aw ** 2 / 2 * (c1 + mp.mpf(3) / 2 + mp.log(1 / aw))), where)
        upd('B4', abs(rz) / (rad ** 4 / 8 * (c2 + mp.log(1 / rad))), where)
        upd('B4K', abs(rz) / (rad ** 4 * (1 + abs(mp.log(rad)))), where)
        upd('lead', abs(rz - 2 * Rw), where)
print(f"  grid: {nrad} radii (log-spaced) x {nang} angles (equally spaced in [-pi/4, pi/4]) = {nrad*nang} points")
print(f"  constants: c1 = {mp.nstr(c1, 12)}, c2 = {mp.nstr(c2, 12)}, C_rho = c2/8 = {mp.nstr(Crho, 12)}, r0 = {mp.nstr(r0, 12)}, kappa = {mp.nstr(kap, 15)}")
print(f"  consistency rho(z) = 2R(z^2/4): max |rho - 2R| = {mp.nstr(mx['lead'][0], 3)}")
print(f"  (B1) max |F(w)-1| / (|w|(c1+log(1/|w|)))            = {mp.nstr(mx['B1'][0], 6)}  at |z|,arg z = {mx['B1'][1]}   (must be <= 1)")
print(f"  (B2) max |S(w)| / (|w|(c1+1+log(1/|w|)))             = {mp.nstr(mx['B2'][0], 6)}  at {mx['B2'][1]}   (must be <= 1)")
print(f"  (B3) max |R(w)| / ((|w|^2/2)(c1+3/2+log(1/|w|)))     = {mp.nstr(mx['B3'][0], 6)}  at {mx['B3'][1]}   (must be <= 1)")
print(f"  (B4) max |rho(z)| / ((|z|^4/8)(c2+log(1/|z|)))       = {mp.nstr(mx['B4'][0], 6)}  at {mx['B4'][1]}   (must be <= 1)")
print(f"  (K)  max |rho(z)| / (|z|^4 (1+|log|z||))             = {mp.nstr(mx['B4K'][0], 6)}  at {mx['B4K'][1]}   (must be <= C_rho = {mp.nstr(Crho, 6)})")

hdr("4b. Profile of rho along rays (reference besselk): rho/(z^4/8 (log z + kappa - 3/4)) -> 1 and |rho|/bound")
for th_name, th in [('0', mp.mpf(0)), ('pi/6', PI / 6), ('pi/4', PI / 4)]:
    for rs in ['1e-6', '1e-4', '1e-2', '0.1', '0.5', '1', '2', 'r0']:
        rad = r0 if rs == 'r0' else mp.mpf(rs)
        z = rad * mp.expj(th)
        rz = rho_bes(z)
        lead = z ** 4 / 8 * (mp.log(z) + kap - mp.mpf(3) / 4)
        ratio_b = abs(rz) / (rad ** 4 / 8 * (c2 + mp.log(1 / rad)))
        ratio_k = abs(rz) / (rad ** 4 * (1 + abs(mp.log(rad))))
        print(f"  arg={th_name:>5} |z|={rs:>5}: |rho| = {mp.nstr(abs(rz), 8):>14}  rho/leading = {mp.nstr(rz / lead, 8):>32}  |rho|/(B4) = {mp.nstr(ratio_b, 5):>8}  |rho|/(|z|^4(1+|log|z||)) = {mp.nstr(ratio_k, 5)}")

# ================================================================ 5. Cauchy estimates on the discs of Lemma C
hdr("5. (B5) Cauchy estimates on |z - t| <= t/2 (inside |arg z| <= pi/6): |rho^(j)(t)/j!| vs (81/128) t^4 (c2 + log(2/t)) (2/t)^j")
N = 128


def taylor_coeffs(t, rad, jmax):
    vals = [rho_bes(t + rad * mp.expjpi(mp.mpf(2 * m) / N)) for m in range(N)]
    out = []
    for j in range(jmax + 1):
        s = mp.fsum(vals[m] * mp.expjpi(-mp.mpf(2 * j * m) / N) for m in range(N)) / N
        out.append(s / rad ** j)
    return out


jmax = 16
worst = (0, None)
for ts in ['1e-4', '1e-3', '1e-2', '0.05', '0.1', '0.3', '0.6', '1', '1.5', '1.8856']:
    t = mp.mpf(ts)
    a = taylor_coeffs(t, t / 4, jmax)
    b = taylor_coeffs(t, t / 3, jmax)
    agree = max(abs(a[j] - b[j]) / (abs(a[j]) + mp.mpf(10) ** -50) for j in range(jmax + 1))
    ratios = [abs(a[j]) / (mp.mpf(81) / 128 * t ** 4 * (c2 + mp.log(2 / t)) * (2 / t) ** j) for j in range(jmax + 1)]
    rmax = max(ratios)
    jarg = ratios.index(rmax)
    if rmax > worst[0]:
        worst = (rmax, (ts, jarg))
    print(f"  t={ts:>7}: max_j<= {jmax} ratio = {mp.nstr(rmax, 5)} (at j={jarg});  ratios j=0..4: {[mp.nstr(r, 3) for r in ratios[:5]]};  two-circle agreement {mp.nstr(agree, 3)}")
print(f"  worst ratio over the table: {mp.nstr(worst[0], 5)} at (t, j) = {worst[1]}   (must be <= 1)")
print(f"  check: 3t/2 <= r0 needs t <= 2 r0/3 = {mp.nstr(2 * r0 / 3, 8)}")

print()
print(f"total time {time.time() - T0:.1f} s")
