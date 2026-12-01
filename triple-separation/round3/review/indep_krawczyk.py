"""Referee's independent re-implementation of checks (C1)-(C3) of round3.md Sec. 3.4.
Different library (mpmath interval arithmetic `iv`, not python-flint), own code for F and its Jacobian,
own positive-definiteness test (interval Gaussian elimination without pivoting: all pivots > 0 on the
box  <=>  all leading principal minors > 0 for every point of the box, by inclusion monotonicity).
Also: finite-difference check (plain mpmath, 200 digits) of the analytic Jacobian at the centre.

F(mu,nu) = (1 - Yh00, 1 - Yh11),  Yh00 = r0^T Gam^{-1} 1,  Yh11 = x^T Gam^{-1} q,
P = (1,-1,mu,-mu,nu,-nu), r0_X = |X|^b, x_X = X, q_X = b|X|^(b-1) sgn X,
Gam_XY = |X|^b + |Y|^b - |X-Y|^b   (round3.md Sec. 3.1 with Rhat/Qhat columns a = 0, 1).
usage: python3 indep_krawczyk.py [wexp=30] [prec_bits=400]"""
import sys
from fractions import Fraction
import mpmath as mp
from mpmath import iv

wexp = int(sys.argv[1]) if len(sys.argv) > 1 else 30
iv.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 400
mp.mp.dps = 200


def lo(x):
    return mp.mpf(x._mpi_[0]) if hasattr(x, '_mpi_') else x


def hi(x):
    return mp.mpf(x._mpi_[1]) if hasattr(x, '_mpi_') else x


def pts(ctx, m, n):
    one = ctx.mpf(1)
    return [one, -one, m, -m, n, -n], [1, -1, 1, -1, 1, -1]


def F_and_J(ctx, b, m, n, solve, want_J=True):
    X, sg = pts(ctx, m, n)
    N = 6
    ab = lambda z: abs(z)
    Gam = ctx.matrix(N, N)
    for i in range(N):
        for j in range(N):
            Gam[i, j] = ab(X[i]) ** b + ab(X[j]) ** b - (ab(X[i] - X[j]) ** b if i != j else 0)
    r0 = ctx.matrix([ab(z) ** b for z in X])
    xx = ctx.matrix(X)
    q = ctx.matrix([b * ab(z) ** (b - 1) * s for z, s in zip(X, sg)])
    ones = ctx.matrix([1] * N)
    g1 = solve(Gam, ones)      # Gam^{-1} 1
    gq = solve(Gam, q)         # Gam^{-1} q
    gr = solve(Gam, r0)        # Gam^{-1} r0   (Gam symmetric)
    gx = solve(Gam, xx)        # Gam^{-1} x
    Y00 = sum((r0[i] * g1[i] for i in range(N)), ctx.mpf(0))
    Y11 = sum((xx[i] * gq[i] for i in range(N)), ctx.mpf(0))
    Fv = [1 - Y00, 1 - Y11]
    if not want_J:
        return Fv, None, Gam
    J = [[None, None], [None, None]]
    for p, dX in enumerate(([0, 0, 1, -1, 0, 0], [0, 0, 0, 0, 1, -1])):
        # derivative of |X_i|^b along dX: b |X_i|^(b-1) sgn(X_i) dX_i ;  of |X_i - X_j|^b similarly
        dpow = [b * ab(X[i]) ** (b - 1) * sg[i] * dX[i] for i in range(N)]
        dGam = ctx.matrix(N, N)
        for i in range(N):
            for j in range(N):
                v = dpow[i] + dpow[j]
                if i != j:
                    diff = X[i] - X[j]
                    if lo(diff) > 0:
                        sgn = 1
                    elif hi(diff) < 0:
                        sgn = -1
                    else:
                        raise ValueError("sign of X_i - X_j not determined")
                    v = v - b * ab(diff) ** (b - 1) * sgn * (dX[i] - dX[j])
                dGam[i, j] = v
        dr0 = ctx.matrix(dpow)
        dq = ctx.matrix([b * (b - 1) * ab(X[i]) ** (b - 2) * dX[i] for i in range(N)])
        dx = ctx.matrix(dX)
        dG1 = dGam * g1
        dGq = dGam * gq
        dY00 = sum((dr0[i] * g1[i] - gr[i] * dG1[i] for i in range(N)), ctx.mpf(0))
        dY11 = sum((dx[i] * gq[i] + gx[i] * dq[i] - gx[i] * dGq[i] for i in range(N)), ctx.mpf(0))
        J[0][p] = -dY00
        J[1][p] = -dY11
    return Fv, J, Gam


def iv_solve(A, rhs):
    """Interval Gaussian elimination without pivoting (Gam is positive definite, pivots checked > 0)
    followed by back substitution; encloses Gam^{-1} rhs for every point matrix in the box."""
    N = A.rows
    M = [[A[i, j] for j in range(N)] + [rhs[i]] for i in range(N)]
    for k in range(N):
        p = M[k][k]
        if not (lo(p) > 0):
            raise ValueError("pivot not certainly positive")
        for i in range(k + 1, N):
            f = M[i][k] / p
            for j in range(k, N + 1):
                M[i][j] = M[i][j] - f * M[k][j]
    x = [None] * N
    for i in range(N - 1, -1, -1):
        acc = M[i][N]
        for j in range(i + 1, N):
            acc = acc - M[i][j] * x[j]
        x[i] = acc / M[i][i]
    return iv.matrix(x)


def mp_solve(A, rhs):
    return mp.lu_solve(A, rhs)


def iv_pivots(A):
    """Gaussian elimination without pivoting on an interval matrix; returns the pivots."""
    N = A.rows
    M = [[A[i, j] for j in range(N)] for i in range(N)]
    piv = []
    for k in range(N):
        p = M[k][k]
        piv.append(p)
        if not (lo(p) > 0):
            return piv, False
        for i in range(k + 1, N):
            f = M[i][k] / p
            for j in range(k, N):
                M[i][j] = M[i][j] - f * M[k][j]
    return piv, True


def newton_mp(b, m, n, it=60):
    for _ in range(it):
        Fv, J, _ = F_and_J(mp, b, m, n, mp_solve)
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        dm = (J[1][1] * Fv[0] - J[0][1] * Fv[1]) / det
        dn = (-J[1][0] * Fv[0] + J[0][0] * Fv[1]) / det
        m, n = m - dm, n - dn
        if abs(dm) + abs(dn) < mp.mpf(10) ** (-mp.mp.dps + 10):
            break
    return m, n


# starting guesses: rough values (6 digits) of the branch; refined by our own Newton
start = {Fraction(41, 20): (5.6559, 202.93), Fraction(21, 10): (3.9902, 80.376), Fraction(43, 20): (3.2734, 48.147),
         Fraction(11, 5): (2.8566, 34.036), Fraction(9, 4): (2.5781, 26.294), Fraction(23, 10): (2.3763, 21.461),
         Fraction(47, 20): (2.2218, 18.178), Fraction(12, 5): (2.0987, 15.811), Fraction(49, 20): (1.9977, 14.028),
         Fraction(5, 2): (1.9128, 12.638), Fraction(51, 20): (1.8401, 11.524), Fraction(13, 5): (1.7767, 10.610),
         Fraction(53, 20): (1.7207, 9.8479), Fraction(27, 10): (1.6707, 9.2010), Fraction(11, 4): (1.6255, 8.6445),
         Fraction(14, 5): (1.5842, 8.1602), Fraction(57, 20): (1.5463, 7.7341), Fraction(29, 10): (1.5112, 7.3557),
         Fraction(59, 20): (1.4785, 7.0169)}
allok = True
w = iv.mpf(10) ** (-wexp)
for sfr in sorted(start):
    b_mp = mp.mpf(sfr.numerator) / sfr.denominator - 1
    m, n = newton_mp(b_mp, mp.mpf(start[sfr][0]), mp.mpf(start[sfr][1]))
    # --- finite-difference check of the analytic Jacobian (plain mpmath, 200 digits) ---
    F0, J0, Gc = F_and_J(mp, b_mp, m, n, mp_solve)
    hstep = mp.mpf(10) ** -60
    Fm_, _, _ = F_and_J(mp, b_mp, m + hstep, n, mp_solve, want_J=False)
    Fn_, _, _ = F_and_J(mp, b_mp, m, n + hstep, mp_solve, want_J=False)
    Fm2, _, _ = F_and_J(mp, b_mp, m - hstep, n, mp_solve, want_J=False)
    Fn2, _, _ = F_and_J(mp, b_mp, m, n - hstep, mp_solve, want_J=False)
    Jfd = [[(Fm_[i] - Fm2[i]) / (2 * hstep), (Fn_[i] - Fn2[i]) / (2 * hstep)] for i in range(2)]
    jerr = max(abs(J0[i][j] - Jfd[i][j]) / abs(J0[i][j]) for i in range(2) for j in range(2))
    lam = min(mp.eigsy(Gc)[0])
    # --- interval Krawczyk on the box c +- w, c = 70-digit decimal rounding of our Newton root ---
    cm_s, cn_s = mp.nstr(m, 70), mp.nstr(n, 70)
    cm, cn = iv.mpf(cm_s), iv.mpf(cn_s)          # thin intervals containing the decimal centre
    b_iv = iv.mpf(sfr.numerator) / sfr.denominator - 1
    Fc, Jc_mid, _ = F_and_J(iv, b_iv, cm, cn, iv_solve)
    # preconditioner: inverse of the midpoint Jacobian (any real matrix is allowed)
    Jm = [[(lo(Jc_mid[i][j]) + hi(Jc_mid[i][j])) / 2 for j in range(2)] for i in range(2)]
    det = Jm[0][0] * Jm[1][1] - Jm[0][1] * Jm[1][0]
    R = [[Jm[1][1] / det, -Jm[0][1] / det], [-Jm[1][0] / det, Jm[0][0] / det]]
    R = [[iv.mpf(mp.nstr(x, 40)) for x in row] for row in R]
    Bm = iv.mpf([lo(cm) - hi(w), hi(cm) + hi(w)])
    Bn = iv.mpf([lo(cn) - hi(w), hi(cn) + hi(w)])
    _, JB, GB = F_and_J(iv, b_iv, Bm, Bn, iv_solve)
    dl = iv.mpf([-hi(w), hi(w)])
    ok_in = True
    Kc = []
    for i in range(2):
        RF = R[i][0] * Fc[0] + R[i][1] * Fc[1]
        M0 = (1 if i == 0 else 0) - (R[i][0] * JB[0][0] + R[i][1] * JB[1][0])
        M1 = (1 if i == 1 else 0) - (R[i][0] * JB[0][1] + R[i][1] * JB[1][1])
        Ki = -RF + M0 * dl + M1 * dl            # K - c
        Kc.append(Ki)
        ok_in = ok_in and (lo(Ki) > -lo(w)) and (hi(Ki) < lo(w))
    piv, ok_pd = iv_pivots(GB)
    ok_ord = (lo(Bm) > 1) and (hi(Bm) < lo(Bn))
    ok = ok_in and ok_pd and ok_ord
    allok = allok and ok
    kmax = max(max(abs(lo(K)), abs(hi(K))) for K in Kc)
    minpiv = min(lo(p) for p in piv)
    # leading minors from pivots (lower bounds of products, for comparison with certify_grid.out)
    lm, prod = [], iv.mpf(1)
    for p in piv:
        prod = prod * p
        lm.append(lo(prod))
    print(f"s={float(sfr):.2f}: {'PASS' if ok else 'FAIL'} mu*={mp.nstr(m, 12)} nu*={mp.nstr(n, 12)} |F(c)|<={mp.nstr(max(abs(lo(Fc[0])), abs(hi(Fc[0])), abs(lo(Fc[1])), abs(hi(Fc[1]))), 3)} "
          f"|K-c|<={mp.nstr(kmax, 3)} (box 1e-{wexp}) min pivot>={mp.nstr(minpiv, 4)} min lead.minor>={mp.nstr(min(lm), 4)} "
          f"lambda_min(Gam)={mp.nstr(lam, 4)} Jac FD rel.err={mp.nstr(jerr, 3)} detJ={mp.nstr(Jm[0][0]*Jm[1][1]-Jm[0][1]*Jm[1][0], 4)}", flush=True)
print("ALL PASS" if allok else "SOME FAIL")
