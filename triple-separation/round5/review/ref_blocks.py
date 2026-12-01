"""Referee check [N]: the normalised Gram A = Lambda^T G Lambda in the report's own coordinates (Sec. 2.2), built
independently of hier.py, with the exact s = 3 kernel k(x) = 2|x|K_1(|x|) (arb bessel_k).  Prints, per sector, the
max |E| = |A - A_lead| over each pair of blocks (A_lead from Lemmas 2-4), lam_min(A), and the norm of the lift
pieces used in Theorem 1 (y = A^{-1} Lambda^T e_zeta) for the triple's end zero and for a zero on level L-1.
usage: python3 ref_blocks.py screen L R0 D"""
import sys, math
from flint import arb, arb_mat, ctx
import mpmath as mp
SC = {'star': ('1.44777129516704947243179155886993675485252819730340427817576577790324574307339113862260066747359004421251625094402475708730189118172883321439065997544',
               '6.71109741781024871623979042860451191975405474907874992789716071247552679036873262820861561218014629250039140485356853447825729768061124379305153145135'),
      'nu4': ('2.98935876073925765298593490351269164403219383778511494385083949010952017188019857719398649603832295570996189766433078814873607177674413243725683380329', '4')}
scr, L, R0s, Ds = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
hf = float(Ds) / (7 * float(R0s) ** L)
ctx.prec = int(3.33 * (4.5 * (-math.log10(hf)) + 120))
mu, nu = arb(SC[scr][0]), arb(SC[scr][1]); R0 = arb(R0s); D = arb(Ds)
kap = arb.const_euler() - arb(1) / 2 - arb(2).log()
ell = R0.log(); X = [arb(1), mu, nu]
h = D / (nu * R0 ** L); d = [h * R0 ** n for n in range(L + 1)]
lam = d[L].log() + kap
t = [-h / 2, arb(0), h / 2]; lv = [0, 0, 0]
for n in range(1, L + 1):
    for i in range(3):
        t += [d[n] * X[i], -d[n] * X[i]]; lv += [n, n]
N = len(t)


def k(x):
    x = abs(x)
    return arb(2) if x == 0 else 2 * x * x.bessel_k(1)


G = arb_mat(N, N)
for i in range(N):
    for j in range(i, N):
        G[i, j] = G[j, i] = (arb(2) if i == j else k(t[i] - t[j]))
xl = lambda z: z * z * z.log()
Go = arb_mat(3, 3); Ge = arb_mat(3, 3)
for i in range(3):
    for j in range(3):
        a, b = X[i], X[j]
        Go[i, j] = -xl(a + b) if i == j else xl(abs(a - b)) - xl(a + b)
        Ge[i, j] = (2 * xl(a) + 2 * xl(b) - xl(a + b)) if i == j else (2 * xl(a) + 2 * xl(b) - xl(abs(a - b)) - xl(a + b))
b0 = arb_mat([[-4 * x * x.log() - 2 * x] for x in X]); Xc = arb_mat([[x] for x in X])
r = Go.solve(b0); pb = (b0.transpose() * r)[0, 0]
w = [x * x for x in X]
A2 = arb_mat([[1, w[i]] for i in range(3)]); Wt = A2 * (A2.transpose() * A2).inv()
f = [w[2] - w[1], w[0] - w[2], w[1] - w[0]]; nf = sum((v * v for v in f), arb(0)).sqrt(); f = [v / nf for v in f]


def Wv(s, tt):
    return [Wt[i, 0] * s + Wt[i, 1] * tt for i in range(3)]


# ---- even sector: coordinates y0; y_n = (yv, yq, yw) n=1..L; yV.  index map
ev_lab = ['y0'] + sum([[f'v{n}', f'q{n}', f'w{n}'] for n in range(1, L + 1)], []) + ['yV']
ev_blk = [0] + sum([[n, n, n] for n in range(1, L + 1)], []) + [L]
nE = len(ev_lab)


def even_c(y):
    """y: dict label -> value; returns c (length N) from Sec. 2.2."""
    get = lambda s: y.get(s, arb(0))
    vv = {n - 1: get(f'v{n}') * d[n] for n in range(1, L + 1)}       # v_{n-1} = d_n y_{n,v}
    qq = {0: get('y0') * h}; qq.update({n: get(f'q{n}') * d[n] for n in range(1, L + 1)})
    om = {n: get(f'w{n}') * d[n] for n in range(1, L + 1)}
    VL = get('yV')
    c = [arb(0)] * N
    g00 = vv[0] / R0 ** 2 - 4 * qq[0]; g01 = 2 * qq[0]
    c[1] = g00 / h ** 2; c[0] = c[2] = g01 / h ** 2
    for n in range(1, L + 1):
        s = -vv[n - 1] / 2 + (vv[n] / (2 * R0 ** 2) if n < L else d[L] ** 2 * VL / 2)
        tt = qq[n] / 2 - qq[n - 1] / 2
        gn = Wv(s, tt); gn = [gn[i] + f[i] * om[n] for i in range(3)]
        base = 3 + 6 * (n - 1)
        for i in range(3):
            c[base + 2 * i] = c[base + 2 * i + 1] = gn[i] / d[n] ** 2
    return c


od_lab = ['M0'] + sum([[f'z{n}a', f'z{n}b', f'z{n}c'] for n in range(1, L + 1)], [])
od_blk = [0] + sum([[n, n, n] for n in range(1, L + 1)], [])
nO = len(od_lab)


def odd_c(y):
    get = lambda s: y.get(s, arb(0))
    c = [arb(0)] * N
    M0 = get('M0'); c[0] = -M0 / h; c[2] = M0 / h
    Mprev = M0
    for n in range(1, L + 1):
        zp = [get(f'z{n}a'), get(f'z{n}b'), get(f'z{n}c')]
        z = [zp[i] - Mprev / 2 * r[i, 0] for i in range(3)]
        base = 3 + 6 * (n - 1)
        for i in range(3):
            c[base + 2 * i] = z[i] / d[n]; c[base + 2 * i + 1] = -z[i] / d[n]
        Mprev = 2 * sum((X[i] * zp[i] for i in range(3)), arb(0))
    return c


def Lam(labs, fn):
    Lm = arb_mat(N, len(labs))
    for j, lab in enumerate(labs):
        c = fn({lab: arb(1)})
        for i in range(N):
            Lm[i, j] = c[i]
    return Lm


LE = Lam(ev_lab, even_c); LO = Lam(od_lab, odd_c)
AE = LE.transpose() * G * LE; AO = LO.transpose() * G * LO
# cross check: even-odd orthogonality
X1 = LE.transpose() * G * LO
print(f"screen {scr} L={L} R0={R0s} D={Ds} prec={ctx.prec}  max|A_eo|={max(abs(float(X1[i, j].mid())) for i in range(nE) for j in range(nO)):.2e}")
# A_lead
Jm = arb_mat(3, 3)
for j, (s, tt, om) in enumerate([(-arb(1) / 2, arb(0), arb(0)), (arb(0), arb(1) / 2, arb(0)), (arb(0), arb(0), arb(1))]):
    vec = Wv(s, tt)
    for i in range(3):
        Jm[i, j] = vec[i] + f[i] * om
KE = Jm.transpose() * (-2 * Ge) * Jm
ALE = arb_mat(nE, nE); ALE[0, 0] = 8 * arb(2).log()
for n in range(1, L + 1):
    o = 1 + 3 * (n - 1)
    for i in range(3):
        for j in range(3):
            ALE[o + i, o + j] = KE[i, j]
ALE[nE - 1, nE - 1] = 2
ALO = arb_mat(nO, nO); ALO[0, 0] = 2 * ell - pb / 2
for n in range(1, L + 1):
    o = 1 + 3 * (n - 1); cc = (4 * ell - pb) if n < L else 4 * abs(lam)
    for i in range(3):
        for j in range(3):
            ALO[o + i, o + j] = 2 * (Go[i, j] + cc * X[i] * X[j])


def blockmax(A, AL, blk, nb):
    E = [[0.0] * nb for _ in range(nb)]
    n = len(blk)
    for i in range(n):
        for j in range(n):
            e = abs(float((A[i, j] - AL[i, j]).mid()))
            E[blk[i]][blk[j]] = max(E[blk[i]][blk[j]], e)
    return E


for name, A, AL, blk in [('even', AE, ALE, ev_blk), ('odd', AO, ALO, od_blk)]:
    E = blockmax(A, AL, blk, L + 1)
    print(f"  {name}: log10 max|E| by block pair (rows k, cols k')")
    for a in range(L + 1):
        print("    " + " ".join(f"{(math.log10(E[a][b]) if E[a][b] > 0 else -999):8.2f}" for b in range(L + 1)))
    import numpy as np
    An = np.array([[float(A[i, j].mid()) for j in range(len(blk))] for i in range(len(blk))])
    print(f"    lam_min(A_{name}) = {np.linalg.eigvalsh(An)[0]:.5f},  lam_min(A_lead) = {np.linalg.eigvalsh(np.array([[float(AL[i, j].mid()) for j in range(len(blk))] for i in range(len(blk))]))[0]:.5f}")
# within-block-L even entry for yV x q_L and the T3 size D log(1/D)
iV = nE - 1; iq = ev_lab.index(f'q{L}')
print(f"  even (yV, q_L) entry: {float(AE[iV, iq].mid()):.4e};  lam*d_L = {float((lam * d[L]).mid()):.4e};  D^2 log(1/D) = {float((D * D * (1 / D).log()).mid()):.3e}")
# lifts: y = A^{-1} Lambda^T e_zeta; zeta = triple end (index 2) and a zero on level L-1 (first point)
for zi, nm in [(2, 'triple end'), (3 + 6 * (L - 2), f'level {L-1} zero') if L >= 2 else (2, '-')]:
    eo = arb_mat(N, 1); eo[zi, 0] = 1
    yo = AO.solve(LO.transpose() * eo)
    ML = 2 * sum((X[i] * yo[nO - 3 + i, 0] for i in range(3)), arb(0))
    c = G.solve(eo)
    Mtrue = sum((c[i, 0] * t[i] for i in range(N)), arb(0)); Vtrue = sum((c[i, 0] for i in range(N)), arb(0))
    print(f"  {nm}: odd part of 2X^T z'_L = {float(ML.mid()):.4e} (= M_L of the odd part);  true M_L = {float(Mtrue.mid()):.4e}, V_L = {float(Vtrue.mid()):.4e};  R0/d_L = {float((R0 / d[L]).mid()):.3e}, 1/d_L = {float((1 / d[L]).mid()):.3e}")
# inverse decay in the report's own coordinates: log10(max|(A^{-1})_{kk'}| R0^{|k-k'|})
lr = math.log10(float(R0s))
for name, A, blk in [('even', AE, ev_blk), ('odd', AO, od_blk)]:
    Ai = A.inv()
    print(f"  {name}: log10(max|A^-1_(k,k')| * R0^|k-k'|)")
    for a in range(L + 1):
        row = []
        for b in range(L + 1):
            m = max(abs(float(Ai[i, j].mid())) for i in range(len(blk)) if blk[i] == a for j in range(len(blk)) if blk[j] == b)
            row.append(f"{math.log10(m) + abs(a - b) * lr:8.2f}")
        print("    " + " ".join(row))
