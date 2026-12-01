"""COMPUTER-ASSISTED PART of report Sec. 3 and Sec. 4 (ball arithmetic only, python-flint arb, 500 bits).
On the boxes B = c +- 1e-30 of round 4 (centres_s3.txt / centres_s3_star.txt), which contain the certified roots
(mu_inf, 4) [round 4 (D1)] and (mu*, nu*) [round 4 (S1)], it checks, for every point of B:
 (B1) det Gamma_o < 0;
 (B2) Gamma_o positive definite on X^perp  (2x2 minors in the basis (mu,-1,0), (nu,0,-1));
 (B3) -Gamma_2e positive definite on R^3   (its three leading principal minors are > 0);
 (B4) p = X^T Gamma_o^{-1} X < 0, and enclosures of p_b = b0^T Gamma_o^{-1} b0 and q = X^T Gamma_o^{-1} b0;
 (B5) Gamma_o + c0 X X^T positive definite for c0 = 2/|p|_upper (leading minors);
 (B6) enclosures of e = w^T Gamma_2e^{-1} 1, a = 1 + 2 w^T Gamma_2e^{-1} u, b = 1 - 2 psi^T Gamma_2e^{-1} 1,
      sGu = psi^T Gamma_2e^{-1} u and det T = a b + 4 e sGu (the even transfer of Prop. 5);
      [corrected after review: this said "Prop. 4". The note numbers it Proposition 5 (review_round5 E8). Docstring only.]
      for nu = 4 also ell_crit = -[(a+1)(b+1) + 4 e sGu]/(2e), the leading-order R_crit = exp(ell_crit).
usage: python3 certify_blocks.py"""
import os, sys, time
from flint import arb, arb_mat, ctx
ctx.prec = 500
here = os.path.dirname(os.path.abspath(__file__))
R4 = os.path.join(here, '..', 'round4')
W = arb('1e-30')


def box(s):
    return arb(arb(s).mid(), W)


def xl(z):
    return z * z * z.log()


def mats(mu, nu):
    X = [arb(1), mu, nu]
    Go = arb_mat(3, 3); Ge = arb_mat(3, 3)
    for i in range(3):
        for j in range(3):
            a, b = X[i], X[j]
            Go[i, j] = -xl(a + b) if i == j else xl(abs(a - b)) - xl(a + b)
            Ge[i, j] = (2 * xl(a) + 2 * xl(b) - xl(a + b)) if i == j else (2 * xl(a) + 2 * xl(b) - xl(abs(a - b)) - xl(a + b))
    return X, Go, Ge


def col(v):
    return arb_mat([[x] for x in v])


def dot(u, v):
    return sum((u[i] * v[i] for i in range(3)), arb(0))


def minors(M, n):
    return [arb_mat([[M[i, j] for j in range(k)] for i in range(k)]).det() for k in range(1, n + 1)]


def run(name, mu_s, nu_s):
    t0 = time.time()
    mu = box(mu_s); nu = box(nu_s) if nu_s != '4' else arb(4)
    X, Go, Ge = mats(mu, nu)
    b0 = [-4 * x * x.log() - 2 * x for x in X]
    one = [arb(1)] * 3; w = [x * x for x in X]; psi = [x * x * x.log() for x in X]; u = [arb(3) / 2 + x.log() for x in X]
    ok = True
    dGo = Go.det(); dGe = Ge.det()
    B1 = dGo < 0; ok &= B1
    U = arb_mat([[mu, -1, 0], [nu, 0, -1]])
    R = U * Go * U.transpose()
    m2 = minors(R, 2); B2 = all(m > 0 for m in m2); ok &= B2
    mGe = -Ge
    m3 = minors(mGe, 3); B3 = all(m > 0 for m in m3); ok &= B3
    GoiX = Go.solve(col(X)); Goib = Go.solve(col(b0))
    p = dot(X, [GoiX[i, 0] for i in range(3)]); pb = dot(b0, [Goib[i, 0] for i in range(3)]); q = dot(X, [Goib[i, 0] for i in range(3)])
    B4 = p < 0; ok &= B4
    c0 = arb(2) / abs(p).lower() if B4 else arb(0)
    c0 = arb(c0.upper())
    M5 = arb_mat([[Go[i, j] + c0 * X[i] * X[j] for j in range(3)] for i in range(3)])
    m5 = minors(M5, 3); B5 = all(m > 0 for m in m5); ok &= B5
    Gi1 = Ge.solve(col(one)); Giu = Ge.solve(col(u))
    e = dot(w, [Gi1[i, 0] for i in range(3)])
    a = 1 + 2 * dot(w, [Giu[i, 0] for i in range(3)])
    b = 1 - 2 * dot(psi, [Gi1[i, 0] for i in range(3)])
    sGu = dot(psi, [Giu[i, 0] for i in range(3)])
    detT = a * b + 4 * e * sGu
    print(f"[{name}] mu in {mu.str(25)}  nu in {nu.str(25)}")
    print(f"  (B1) det Gamma_o in {dGo.str(10)}  {'PASS' if B1 else 'FAIL'}")
    print(f"  (B2) minors of Gamma_o on X^perp: {', '.join(m.str(8) for m in m2)}  {'PASS' if B2 else 'FAIL'}")
    print(f"  (B3) leading minors of -Gamma_2e: {', '.join(m.str(8) for m in m3)}  {'PASS' if B3 else 'FAIL'}   (det Gamma_2e in {dGe.str(10)})")
    print(f"  (B4) p in {p.str(12)}  {'PASS' if B4 else 'FAIL'};  p_b in {pb.str(12)};  q in {q.str(12)}")
    print(f"  (B5) c0 = {c0.str(8)}: leading minors of Gamma_o + c0 X X^T: {', '.join(m.str(8) for m in m5)}  {'PASS' if B5 else 'FAIL'}")
    print(f"       odd-block threshold: 4 ell - p_b >= c0  <=  ell >= {((c0 + pb) / 4).str(8)};  top: 4|lambda| >= c0  <=  |lambda| >= {(c0 / 4).str(8)}")
    print(f"  (B6) e in {e.str(12)};  a in {a.str(12)};  b in {b.str(12)};  psi^T G^-1 u in {sGu.str(12)};  det T in {detT.str(12)}")
    if nu_s == '4':
        lc = -((a + 1) * (b + 1) + 4 * e * sGu) / (2 * e)
        print(f"       ell_crit in {lc.str(12)};  R_crit = exp(ell_crit) in {lc.exp().str(8)}")
    print(f"  all checks {'PASS' if ok else 'FAIL'}  [{time.time() - t0:.2f}s]")
    return ok


c4 = open(os.path.join(R4, 'centres_s3.txt')).read().split()
cs = open(os.path.join(R4, 'centres_s3_star.txt')).read().split()
okA = run('nu = 4, mu_inf', c4[0], '4')
okB = run('perfect screen, round-3 branch', cs[0], cs[1])
print("ALL PASS" if okA and okB else "SOME CHECK FAILED")
