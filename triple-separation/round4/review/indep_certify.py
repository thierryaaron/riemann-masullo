"""Referee's independent re-certification of round4 (D1)-(D4) and (S1)-(S4).
Different library (mpmath.iv interval arithmetic, not python-flint), analytic Jacobian (not dual numbers),
Gaussian elimination (not Cramer), a different basis of X^perp, and centres truncated to 45 digits.
F(mu,nu) = (q - 1, e):  q = X^T Go^{-1} b0,  e = w^T G2e^{-1} 1,  X = (1, mu, nu), w = X^2.
usage: python3 indep_certify.py [wexp=30] [dps=90]"""
import sys
import mpmath as mp
iv = mp.iv
wexp = int(sys.argv[1]) if len(sys.argv) > 1 else 30
iv.dps = int(sys.argv[2]) if len(sys.argv) > 2 else 90
mp.mp.dps = iv.dps

def f(u):   # u^2 log|u|, f(0) = 0; u is an interval not containing 0, or exactly 0
    if u == 0:
        return iv.mpf(0)
    a = abs(u)
    assert a.a > 0
    return u * u * iv.log(a)
def fp(u):  # derivative of u^2 log|u|: 2u log|u| + u
    a = abs(u); assert a.a > 0
    return 2 * u * iv.log(a) + u

def mats(mu, nu):
    X = [iv.mpf(1), mu, nu]
    Go = [[None] * 3 for _ in range(3)]; Ge = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i == j:
                Go[i][j] = -f(2 * X[i])
                Ge[i][j] = 4 * f(X[i]) - f(2 * X[i])
            else:
                Go[i][j] = f(X[i] - X[j]) - f(X[i] + X[j])
                Ge[i][j] = 2 * f(X[i]) + 2 * f(X[j]) - f(X[i] - X[j]) - f(X[i] + X[j])
    return X, Go, Ge

def dmats(X, k):
    """derivatives of Go, Ge, b0, X, w with respect to X[k] (k = 1: mu, k = 2: nu)"""
    dGo = [[iv.mpf(0)] * 3 for _ in range(3)]; dGe = [[iv.mpf(0)] * 3 for _ in range(3)]
    x = X[k]
    for j in range(3):
        if j == k:
            dGo[k][k] = -2 * fp(2 * x)
            dGe[k][k] = 4 * fp(x) - 2 * fp(2 * x)
        else:
            v = fp(x - X[j]) - fp(x + X[j])
            dGo[k][j] = v; dGo[j][k] = v
            u = 2 * fp(x) - fp(x - X[j]) - fp(x + X[j])
            dGe[k][j] = u; dGe[j][k] = u
    db = [iv.mpf(0)] * 3; db[k] = -4 * iv.log(x) - 6
    dX = [iv.mpf(0)] * 3; dX[k] = iv.mpf(1)
    dw = [iv.mpf(0)] * 3; dw[k] = 2 * x
    return dGo, dGe, db, dX, dw

def gsolve(A, b):
    """Gaussian elimination without pivoting (diagonal pivots checked to exclude 0)."""
    A = [row[:] for row in A]; b = b[:]
    n = len(b)
    for c in range(n):
        p = A[c][c]
        assert not (0 in p), "pivot contains 0"
        for r in range(c + 1, n):
            m = A[r][c] / p
            for k in range(c, n):
                A[r][k] = A[r][k] - m * A[c][k]
            b[r] = b[r] - m * b[c]
    x = [None] * n
    for r in range(n - 1, -1, -1):
        s = b[r]
        for k in range(r + 1, n):
            s = s - A[r][k] * x[k]
        x[r] = s / A[r][r]
    return x

def dot(a, b):
    s = iv.mpf(0)
    for u, v in zip(a, b):
        s = s + u * v
    return s
def matvec(M, v):
    return [dot(row, v) for row in M]

def FJ(mu, nu):
    X, Go, Ge = mats(mu, nu)
    b0 = [-4 * x * iv.log(x) - 2 * x for x in X]
    w = [x * x for x in X]; one = [iv.mpf(1)] * 3
    z = gsolve(Go, b0); y = gsolve(Ge, one)
    q = dot(X, z); e = dot(w, y)
    p = dot(X, gsolve(Go, X))
    J = [[None, None], [None, None]]
    for col, k in ((0, 1), (1, 2)):
        dGo, dGe, db, dX, dw = dmats(X, k)
        # dq = dX.z + X^T Go^{-1}(db - dGo z)
        r = [u - v for u, v in zip(db, matvec(dGo, z))]
        J[0][col] = dot(dX, z) + dot(X, gsolve(Go, r))
        # de = dw.y - w^T Ge^{-1} dGe y
        J[1][col] = dot(dw, y) - dot(w, gsolve(Ge, matvec(dGe, y)))
    return (q - 1, e), J, Go, Ge, p, X

def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
def restrict(M, U):
    return [[dot(U[a], matvec(M, U[b])) for b in range(2)] for a in range(2)]

def mid(x):
    return (mp.mpf(x.a) + mp.mpf(x.b)) / 2 if hasattr(x, "a") else x
def lo(x, n=8):
    return mp.nstr(mp.mpf(x.a), n)
def hi(x, n=8):
    return mp.nstr(mp.mpf(x.b), n)

def run(name, cm, cn, mode):
    w = mp.mpf(10) ** (-wexp)
    c = (iv.mpf(cm[:47]), iv.mpf(cn[:47]))       # 45-digit centres (truncated, not the files' 60 digits)
    B = (iv.mpf([c[0].a - w, c[0].b + w]), iv.mpf([c[1].a - w, c[1].b + w]))
    if mode == 'dipole':     # 1-D problem in mu at fixed nu (exact rational nu)
        nu = c[1]
        (Fq, _), Jc, _, _, _, _ = FJ(c[0], nu); Fc0 = Fq
        (_, _), JB, Go, Ge, p, X = FJ(B[0], nu)
        s = mp.mpf(mid(Jc[0][0]))
        Kc = -Fq / s + (1 - JB[0][0] / s) * iv.mpf([-w, w])
        ok1 = (Kc.a > -w) and (Kc.b < w)
        Kmax = max(abs(Kc.a), abs(Kc.b))
    else:
        (F1, F2), Jc, _, _, _, _ = FJ(*c); Fc0 = F1
        (_, _), JB, Go, Ge, p, X = FJ(*B)
        Jm = mp.matrix([[mid(Jc[i][j]) for j in range(2)] for i in range(2)])
        Y = Jm ** -1
        Kc = []
        for i in range(2):
            PF = iv.mpf(Y[i, 0]) * F1 + iv.mpf(Y[i, 1]) * F2
            M0 = (1 if i == 0 else 0) - (iv.mpf(Y[i, 0]) * JB[0][0] + iv.mpf(Y[i, 1]) * JB[1][0])
            M1 = (1 if i == 1 else 0) - (iv.mpf(Y[i, 0]) * JB[0][1] + iv.mpf(Y[i, 1]) * JB[1][1])
            Kc.append(-PF + M0 * iv.mpf([-w, w]) + M1 * iv.mpf([-w, w]))
        ok1 = all((k.a > -w) and (k.b < w) for k in Kc)
        Kmax = max(max(abs(mp.mpf(k.a)), abs(mp.mpf(k.b))) for k in Kc)
    dGo = det3(Go); dGe = det3(Ge)
    ok2 = (0 not in dGo) and (0 not in dGe)
    mu, nu = X[1], X[2]
    Uo = [[mu, iv.mpf(-1), iv.mpf(0)], [iv.mpf(0), nu, -mu]]          # basis of X^perp (differs from round 4's)
    Ue = [[iv.mpf(1), iv.mpf(-1), iv.mpf(0)], [iv.mpf(0), iv.mpf(1), iv.mpf(-1)]]   # basis of 1^perp
    Ro = restrict(Go, Uo); Re = restrict([[-v for v in row] for row in Ge], Ue)
    mino = (Ro[0][0], Ro[0][0] * Ro[1][1] - Ro[0][1] * Ro[1][0])
    mine = (Re[0][0], Re[0][0] * Re[1][1] - Re[0][1] * Re[1][0])
    ok3 = all(m.a > 0 for m in mino + mine)
    ok4 = (B[0].a > 1) and (B[1].a > B[0].b)
    okp = p.b < 0
    print(f"{name}: centre ({cm[:22]}..., {cn[:22]}...), radius 1e-{wexp}, iv.dps {iv.dps}")
    print(f"  Krawczyk max|K-c| = {mp.nstr(mp.mpf(Kmax.b) if hasattr(Kmax,'b') else Kmax, 3)}  -> {'PASS' if ok1 else 'FAIL'}")
    print(f"  det Go = {mp.nstr(mid(dGo), 10)}, det G2e = {mp.nstr(mid(dGe), 10)} -> {'PASS' if ok2 else 'FAIL'};  p = X^T Go^-1 X in [{lo(p)}, {hi(p)}] (<0: {okp}); q-1 at c in [{lo(Fc0,3)}, {hi(Fc0,3)}]")
    print(f"  Go|X^perp minors {lo(mino[0],6)}, {lo(mino[1],6)};  -G2e|1^perp minors {lo(mine[0],6)}, {lo(mine[1],6)} -> {'PASS' if ok3 else 'FAIL'}")
    print(f"  1 < mu < nu -> {'PASS' if ok4 else 'FAIL'};  J(c) mid = {[[mp.nstr(mid(Jc[i][j]), 8) for j in range(2)] for i in range(2)]}")
    return ok1 and ok2 and ok3 and ok4

if __name__ == '__main__':
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    cs3 = open(os.path.join(here, 'centres_s3.txt')).read().split()
    star = [l.split() for l in open(os.path.join(here, 'centres_s3_star.txt'))]
    ok = True
    ok &= run('dipole nu=4', cs3[0], '4', 'dipole')
    ok &= run('dipole nu=667/100', cs3[1], '6.67', 'dipole')
    ok &= run('perfect, round-3 branch', star[0][0], star[0][1], 'full')
    ok &= run('perfect, second branch', star[1][0], star[1][1], 'full')
    print('ALL PASS' if ok else 'SOME FAIL')
