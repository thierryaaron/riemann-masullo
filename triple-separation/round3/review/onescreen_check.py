"""Referee [N]: the residual dipole of the triple's end zero after ONE screen level (round3.md Sec. 4.3 Remark).
Direct Gram inversion (mpmath), no use of the round's identities.  Triple h*{-1/2,0,1/2}, screen d*{+-1,+-mu,+-nu}.
Part 1: reproduce the Remark's numbers (h = 1e-6, d = 1e-3) and redo s = 2.75 with the s = 2.75 screen
        (check_identities.py hard-codes the s = 2.5 screen for every s).
Part 2: scaling in r = d/h at fixed d (s = 2.75 > 5/2): hat dipole x1' = A d^(beta-1) M1' of the end zero
        (its value before screening is 1/2).  Identity's prediction: x1' ~ (1-Yh11(d)) r^(beta-1)/2
        - Yh13 r^(beta-3)/8 + O(r^(2beta-5));  'naive count' would be ~ r^(2beta-3)."""
import mpmath as mp


def k_closed(sig, x):
    x = abs(x)
    if x == 0:
        return mp.sqrt(mp.pi) * mp.gamma(sig - mp.mpf(1) / 2) / mp.gamma(sig)
    return 2 * mp.sqrt(mp.pi) / mp.gamma(sig) * (x / 2) ** (sig - mp.mpf(1) / 2) * mp.besselk(sig - mp.mpf(1) / 2, x)


def screen(b, m, n):
    """own Newton on F = (1 - Yh00, 1 - Yh11) (homogeneous point model), finite-difference Jacobian."""
    def F(m, n):
        P = [mp.mpf(1), -1, m, -m, n, -n]
        G = mp.matrix([[abs(x) ** b + abs(y) ** b - abs(x - y) ** b for y in P] for x in P])
        r0 = mp.matrix([abs(x) ** b for x in P]); q = mp.matrix([b * abs(x) ** (b - 1) * mp.sign(x) for x in P])
        return [1 - (r0.T * mp.lu_solve(G, mp.matrix([1] * 6)))[0], 1 - (mp.matrix(P).T * mp.lu_solve(G, q))[0]]
    return mp.findroot(lambda a, c: F(a, c), (m, n))


def M1_end(s, h, d, mu, nu):
    sig = s / 2
    t = [-h / 2, mp.mpf(0), h / 2] + [d, -d, mu * d, -mu * d, nu * d, -nu * d]
    G = mp.matrix([[k_closed(sig, x - y) for y in t] for x in t])
    e = mp.matrix([0, 0, 1] + [0] * 6)
    c = mp.lu_solve(G, e)
    return mp.fsum(c[i] * t[i] for i in range(len(t))), mp.fsum(c[i] * t[i] for i in range(3))


mp.mp.dps = 60
scr = {}
for key, guess in (('2.5', (1.9128, 12.638)), ('2.75', (1.6255, 8.6445))):
    b = mp.mpf(key) - 1
    sol = screen(b, mp.mpf(guess[0]), mp.mpf(guess[1]))
    scr[key] = (sol[0], sol[1])
mp.mp.dps = 120
print("Part 1: h = 1e-6, d = 1e-3; raw M1 of the end zero h/2 (all zeros) after one screen; unscreened triple M1 for scale")
for s_key, scr_key in (('2.5', '2.5'), ('2.75', '2.5'), ('2.75', '2.75')):
    s = mp.mpf(s_key)
    mu, nu = scr[scr_key]
    M1, _ = M1_end(s, mp.mpf('1e-6'), mp.mpf('1e-3'), mu, nu)
    # triple alone
    sig = s / 2; h = mp.mpf('1e-6'); t = [-h / 2, 0, h / 2]
    G = mp.matrix([[k_closed(sig, x - y) for y in t] for x in t]); c = mp.lu_solve(G, mp.matrix([0, 0, 1]))
    M1_0 = mp.fsum(c[i] * t[i] for i in range(3))
    print(f"  s={s_key}, screen of s={scr_key} (mu={mp.nstr(mu, 8)}, nu={mp.nstr(nu, 8)}): M1' = {mp.nstr(M1, 5)}   (triple alone: M1 = {mp.nstr(M1_0, 5)})")

print("Part 2: s = 2.75, correct screen, d = 1e-6 fixed, r = d/h varies; hat dipole x1' = A d^(beta-1) M1'")
s = mp.mpf('2.75'); b = s - 1; sig = s / 2; al = sig - mp.mpf(1) / 2
A = -mp.sqrt(mp.pi) * mp.gamma(-al) / (2 ** b * mp.gamma(sig))
mu, nu = scr['2.75']
d = mp.mpf('1e-6')
prev = None
for e in (2, 3, 4, 5, 6):
    r = mp.mpf(10) ** e
    h = d / r
    M1, _ = M1_end(s, h, d, mu, nu)
    x1 = A * d ** (b - 1) * M1
    slope = '' if prev is None else f"  log-slope vs previous r: {mp.nstr(mp.log10(abs(x1) / abs(prev)), 4)}"
    print(f"  r=1e{e}: x1' = {mp.nstr(x1, 6)}   x1'*r^(3-beta) = {mp.nstr(x1 * r ** (3 - b), 6)}{slope}")
    prev = x1
print(f"  exponents: beta-3 = {mp.nstr(b-3, 3)} (identity), 2beta-3 = {mp.nstr(2*b-3, 3)} (naive), beta-1 = {mp.nstr(b-1,3)} (unscreened)")
