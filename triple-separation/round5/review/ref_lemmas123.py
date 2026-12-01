"""Referee check [N, exact algebra in high precision]: Lemmas 1, 2, 3 of round5/round5.md, written
independently from the report's formulas (no import of the report's libraries).
For random coefficient vectors c on Z(R0, L, D) with the homogeneous kernel k_hom(x) = 2 + x^2(log|x| + kappa):
  (1) c^T G_hom c  vs  Lemma 1's right side (tails summed to j = JMAX);
  (2) odd c: Lemma 1 right side minus tails  vs  Lemma 2's dressed form;
  (3) even c: Lemma 1 right side minus tails vs  Lemma 3's form, and vs the normalised form of Sec. 3.2 in y.
usage: python3 ref_lemmas123.py screen R0 L D   (screen = star | nu4)"""
import sys, random
import mpmath as mp
mp.mp.dps = 120
SC = {'star': ('1.44777129516704947243179155886993675485252819730340427817576577790324574307339113862260066747359004421251625094402475708730189118172883321439065997544',
               '6.71109741781024871623979042860451191975405474907874992789716071247552679036873262820861561218014629250039140485356853447825729768061124379305153145135'),
      'nu4': ('2.98935876073925765298593490351269164403219383778511494385083949010952017188019857719398649603832295570996189766433078814873607177674413243725683380329', '4')}
scr, R0s, L, Ds = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
mu, nu = mp.mpf(SC[scr][0]), mp.mpf(SC[scr][1]); R0 = mp.mpf(R0s); D = mp.mpf(Ds)
kap = mp.euler - mp.mpf(1) / 2 - mp.log(2)
ell = mp.log(R0)
X = [mp.mpf(1), mu, nu]
h = D / (nu * R0 ** L)
d = [h * R0 ** n for n in range(L + 1)]
lam = mp.log(d[L]) + kap
# points: (t, level, kind) kind: ('tri', idx) or ('lev', i, sign)
pts = [(-h / 2, 0), (mp.mpf(0), 0), (h / 2, 0)]
for n in range(1, L + 1):
    for i in range(3):
        pts += [(d[n] * X[i], n), (-d[n] * X[i], n)]
N = len(pts)
t = [p[0] for p in pts]; lv = [p[1] for p in pts]


def khom(x):
    x = abs(x)
    return mp.mpf(2) if x == 0 else 2 + x * x * (mp.log(x) + kap)


def quad_hom(c):
    return mp.fsum(c[i] * c[j] * khom(t[i] - t[j]) for i in range(N) for j in range(N))


def cum(c, n, a):
    return mp.fsum(c[i] * t[i] ** a for i in range(N) if lv[i] <= n)


def lemma1(c, JMAX=60, tails=True):
    V = lambda n: cum(c, n, 0); M = lambda n: cum(c, n, 1); Q = lambda n: cum(c, n, 2)
    s = 2 * V(L) ** 2 + lam * (2 * V(L) * Q(L) - 2 * M(L) ** 2)
    s += 2 * ell * mp.fsum(M(n) ** 2 - V(n) * Q(n) for n in range(L))
    for n in range(L + 1):   # B_n
        idx = [i for i in range(N) if lv[i] == n]
        for i in idx:
            for j in idx:
                if i != j:
                    s += c[i] * c[j] * (t[i] - t[j]) ** 2 * mp.log(abs(t[i] - t[j]) / d[n])
    for n in range(1, L + 1):  # C_n, T_n
        idx = [i for i in range(N) if lv[i] == n]
        for p in idx:
            Xp = abs(t[p]) / d[n]; lX = mp.log(Xp)
            s += 2 * c[p] * (t[p] ** 2 * lX * V(n - 1) - (2 * t[p] * lX + t[p]) * M(n - 1) + (lX + mp.mpf(3) / 2) * Q(n - 1))
            if tails:
                for j in range(3, JMAX):
                    phij = -2 * mp.factorial(j - 3) / (mp.factorial(j) * t[p] ** (j - 2))
                    s += 2 * c[p] * phij * cum(c, n - 1, j)
    return s


def mats():
    Go = mp.matrix(3, 3); Ge = mp.matrix(3, 3)
    xl = lambda z: z * z * mp.log(z) if z > 0 else mp.mpf(0)
    for i in range(3):
        for j in range(3):
            a, b = X[i], X[j]
            Go[i, j] = xl(abs(a - b)) - xl(a + b)
            Ge[i, j] = 2 * xl(a) + 2 * xl(b) - xl(abs(a - b)) - xl(a + b)
    return Go, Ge


Go, Ge = mats()
b0 = mp.matrix([-4 * x * mp.log(x) - 2 * x for x in X]); Xv = mp.matrix(X)
r = mp.lu_solve(Go, b0); q = (Xv.T * r)[0]; pb = (b0.T * r)[0]
one = mp.matrix([1, 1, 1]); w = mp.matrix([x * x for x in X]); psi = mp.matrix([x * x * mp.log(x) for x in X]); u = mp.matrix([mp.mpf(3) / 2 + mp.log(x) for x in X])
random.seed(7)


def rnd():
    return mp.mpf(random.uniform(-1, 1))


print(f"screen {scr} R0={R0s} L={L} D={Ds}  h={mp.nstr(h, 5)}  q-1={mp.nstr(q - 1, 3)}  p_b={mp.nstr(pb, 10)}")
# (1) full identity, random c with natural scaling (coefficient ~ 1/d^2 on each level)
for trial in range(2):
    c = [rnd() / d[lv[i]] ** 2 for i in range(N)]
    a = quad_hom(c); b = lemma1(c)
    print(f"  (1) Lemma 1, random c: lhs={mp.nstr(a, 20)}  rel.err={mp.nstr(abs(a - b) / abs(a), 3)}")
# (2) odd c in dressed coordinates: choose M0 and z'_n, build c, compare Lemma 1 (no tails) with Lemma 2
M0 = rnd(); zp = [None] + [mp.matrix([rnd(), rnd(), rnd()]) for n in range(1, L + 1)]
c = [mp.mpf(0)] * N
c[0] = -M0 / h; c[2] = M0 / h  # c(+-h/2) = +-beta0, M0 = h beta0
Mprev = M0
for n in range(1, L + 1):
    z = zp[n] - (Mprev / 2) * r
    base = 3 + 6 * (n - 1)
    for i in range(3):
        c[base + 2 * i] = z[i] / d[n]; c[base + 2 * i + 1] = -z[i] / d[n]
    Mprev = cum(c, n, 1)
lhs = lemma1(c, tails=False)
rhs = (2 * ell - pb / 2) * M0 ** 2
for n in range(1, L):
    rhs += 2 * (zp[n].T * (Go + (4 * ell - pb) * Xv * Xv.T) * zp[n])[0]
rhs += 2 * (zp[L].T * (Go + 4 * abs(lam) * Xv * Xv.T) * zp[L])[0]
print(f"  (2) Lemma 2 (odd, dressed, no tails): {mp.nstr(lhs, 20)} vs {mp.nstr(rhs, 20)}  rel.err={mp.nstr(abs(lhs - rhs) / abs(lhs), 3)}")
print(f"      cumulative dipoles M_n = 2X^T z'_n: " + ", ".join(mp.nstr(cum(c, n, 1) - 2 * (Xv.T * zp[n])[0], 3) for n in range(1, L + 1)))
# (3) even c: random g_n, compare Lemma 1 (no tails) with Lemma 3, and with the normalised form
g0 = [rnd() * h ** 2 * 0 + rnd(), rnd()]   # g0 = h^2 (alpha00, alpha01) (any values)
g = [None] + [mp.matrix([rnd(), rnd(), rnd()]) * d[n] for n in range(1, L + 1)]
c = [mp.mpf(0)] * N
c[1] = g0[0] / h ** 2; c[0] = g0[1] / h ** 2; c[2] = g0[1] / h ** 2
for n in range(1, L + 1):
    base = 3 + 6 * (n - 1)
    for i in range(3):
        c[base + 2 * i] = g[n][i] / d[n] ** 2; c[base + 2 * i + 1] = g[n][i] / d[n] ** 2
lhs = lemma1(c, tails=False)
V = lambda n: cum(c, n, 0); Qc = lambda n: cum(c, n, 2)
B0 = -mp.log(2) * g0[0] * g0[1] / h ** 2
rhs3 = B0 + 2 * V(L) ** 2 + 2 * lam * V(L) * Qc(L) - 2 * ell * mp.fsum(V(n) * Qc(n) for n in range(L))
for n in range(1, L + 1):
    rhs3 += -2 / d[n] ** 2 * (g[n].T * Ge * g[n])[0] + 4 * (psi.T * g[n])[0] * V(n) + 4 * (u.T * g[n])[0] * Qc(n - 1) / d[n] ** 2
print(f"  (3) Lemma 3 (even, no tails): {mp.nstr(lhs, 20)} vs {mp.nstr(rhs3, 20)}  rel.err={mp.nstr(abs(lhs - rhs3) / abs(lhs), 3)}")
# B0 in the coordinates
q0 = Qc(0); v0 = d[1] ** 2 * V(0)
print(f"      B0 = 8log2 q0^2/h^2 - 2log2 v0 q0/(R0^2 h^2): {mp.nstr(B0 - (8 * mp.log(2) * q0 ** 2 / h ** 2 - 2 * mp.log(2) * v0 * q0 / (R0 ** 2 * h ** 2)), 3)}")
# coordinates of Sec. 2.2 and the formula g_n = J(...) + W(...)
A2 = mp.matrix([[1, 1, 1], [w[0], w[1], w[2]]]).T
Wt = A2 * mp.inverse(A2.T * A2)          # columns: W(1,0), W(0,1)
f = mp.matrix([one[1] * w[2] - one[2] * w[1], one[2] * w[0] - one[0] * w[2], one[0] * w[1] - one[1] * w[0]]); f = f / mp.norm(f)
W = lambda s_, t_: Wt[:, 0] * s_ + Wt[:, 1] * t_
Jm = lambda v_, q_, om: W(-v_ / 2, q_ / 2) + f * om
vv = [d[n + 1] ** 2 * V(n) for n in range(L)]; qq = [Qc(n) for n in range(L + 1)]; om = [None] + [(f.T * g[n])[0] for n in range(1, L + 1)]
err = []
for n in range(1, L):
    err.append(mp.norm(g[n] - (Jm(vv[n - 1], qq[n], om[n]) + W(vv[n] / (2 * R0 ** 2), -qq[n - 1] / 2))) / mp.norm(g[n]))
err.append(mp.norm(g[L] - (Jm(vv[L - 1], qq[L], om[L]) + W(d[L] ** 2 * V(L) / 2, -qq[L - 1] / 2))) / mp.norm(g[L]))
err.append(abs(g0[0] - (vv[0] / R0 ** 2 - 4 * qq[0])) + abs(g0[1] - 2 * qq[0]))
print("      Sec. 2.2 formulas for g_n and g_0: rel. errors " + ", ".join(mp.nstr(e, 3) for e in err))
# normalised form of Sec. 3.2
y0 = qq[0] / h; yv = [None] + [vv[n - 1] / d[n] for n in range(1, L + 1)]; yq = [qq[0] / h] + [qq[n] / d[n] for n in range(1, L + 1)]
yV = V(L)
gd = [None] + [g[n] / d[n] for n in range(1, L + 1)]
norm = 8 * mp.log(2) * y0 ** 2 + mp.fsum(-2 * (gd[n].T * Ge * gd[n])[0] for n in range(1, L + 1)) + 2 * yV ** 2
norm += -(2 * ell / R0) * mp.fsum(yv[n + 1] * yq[n] for n in range(L))
norm += (4 / R0) * mp.fsum((psi.T * gd[n])[0] * yv[n + 1] for n in range(1, L))
norm += (4 / R0) * mp.fsum((u.T * gd[n])[0] * yq[n - 1] for n in range(1, L + 1))
norm += -(2 * mp.log(2) / R0) * yv[1] * y0
norm += 2 * lam * d[L] * yV * yq[L] + 4 * d[L] * (psi.T * gd[L])[0] * yV
print(f"      normalised even energy (Sec. 3.2): {mp.nstr(norm, 20)}  rel.err vs Lemma 1 = {mp.nstr(abs(norm - lhs) / abs(lhs), 3)}")
