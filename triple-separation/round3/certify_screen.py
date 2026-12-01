"""COMPUTER-ASSISTED PART OF THE PROOF (round3.md Sec. 3.4).  Ball arithmetic only (python-flint arb).
For s in {9/4, 5/2, 11/4}, beta = s - 1, P = (1, -1, mu, -mu, nu, -nu):
  Gamma(X,Y) = |X|^b + |Y|^b - |X-Y|^b      (diagonal 2|X|^b)   -- round3.md (3.3)
  Y00 = r0^T Gamma^{-1} 1,  r0_X = |X|^b;     Y11 = x^T Gamma^{-1} q1,  x_X = X,  q1_X = b|X|^(b-1) sgn X
  F(mu,nu) = (1 - Y00, 1 - Y11)               (the perfect-screen equations, round3.md Lemma 3.3)
(C1) Krawczyk test on the box B = c + [-w,w]^2, c = 65-digit centre from ../attack_triple/screens_hp.txt:
      K = c - Pre F(c) + (I - Pre J(B)) (B - c),  J(B) = ball enclosure of the Jacobian of F on B (exact
      derivative formulas below), Pre = a fixed 2x2 matrix (midpoint inverse of J(c)).
      K strictly inside B  =>  F has exactly one zero (mu*, nu*) in B.   [Krawczyk's theorem, M]
(C2) Gamma(mu,nu) positive definite for all (mu,nu) in B: its leading principal minors on the box are > 0.
(C3) 1 < mu < nu on B.
usage: python3 certify_screen.py [w_exp=45] [prec=800]"""
import sys, time
from flint import arb, arb_mat, ctx
from fractions import Fraction
wexp = int(sys.argv[1]) if (__name__ == '__main__' and len(sys.argv) > 1) else 45
if __name__ == '__main__':
    ctx.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 800
hp = {l.split()[0]: (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}

def setup(b, mu, nu):
    X = [arb(1), arb(-1), mu, -mu, nu, -nu]
    sg = [1, -1, 1, -1, 1, -1]
    n = 6
    G = arb_mat([[(2 * abs(X[i]) ** b) if i == j else (abs(X[i]) ** b + abs(X[j]) ** b - abs(X[i] - X[j]) ** b)
                  for j in range(n)] for i in range(n)])
    return X, sg, G

def FJ(b, mu, nu, want_J=True):
    X, sg, G = setup(b, mu, nu); n = 6
    col = lambda v: arb_mat([[t] for t in v])
    r0 = [abs(x) ** b for x in X]; one = [arb(1)] * n; xx = list(X)
    q1 = [b * abs(x) ** (b - 1) * s for x, s in zip(X, sg)]
    u = G.solve(col(one)); v0 = G.solve(col(r0)); z = G.solve(col(q1)); vx = G.solve(col(xx))
    y00 = sum((r0[i] * u[i, 0] for i in range(n)), arb(0)); y11 = sum((xx[i] * z[i, 0] for i in range(n)), arb(0))
    Fv = (1 - y00, 1 - y11)
    if not want_J: return Fv, G
    J = [[None, None], [None, None]]
    for p, dX in enumerate(([0, 0, 1, -1, 0, 0], [0, 0, 0, 0, 1, -1])):     # d/dmu, d/dnu
        dG = arb_mat(n, n)
        for i in range(n):
            for j in range(n):
                if i == j:
                    dG[i, i] = 2 * b * abs(X[i]) ** (b - 1) * sg[i] * dX[i]
                else:
                    dij = X[i] - X[j]; sij = 1 if (dij > 0) else -1
                    assert (dij > 0) or (dij < 0)
                    dG[i, j] = (b * abs(X[i]) ** (b - 1) * sg[i] * dX[i] + b * abs(X[j]) ** (b - 1) * sg[j] * dX[j]
                                - b * abs(dij) ** (b - 1) * sij * (dX[i] - dX[j]))
        dr0 = [b * abs(X[i]) ** (b - 1) * sg[i] * dX[i] for i in range(n)]
        dq1 = [b * (b - 1) * abs(X[i]) ** (b - 2) * dX[i] for i in range(n)]
        dGu = dG * u; dGz = dG * z
        dY00 = sum((dr0[i] * u[i, 0] - v0[i, 0] * dGu[i, 0] for i in range(n)), arb(0))
        dY11 = sum((dX[i] * z[i, 0] + vx[i, 0] * dq1[i] - vx[i, 0] * dGz[i, 0] for i in range(n)), arb(0))
        J[0][p] = -dY00; J[1][p] = -dY11
    return Fv, J, G

if __name__ != '__main__':
    pass
allok = True
for key, sfrac in ([] if __name__ != '__main__' else (("2.25", Fraction(9, 4)), ("2.5", Fraction(5, 2)), ("2.75", Fraction(11, 4)))):
    t0 = time.time()
    b = arb(sfrac.numerator) / sfrac.denominator - 1
    c = (arb(hp[key][0]), arb(hp[key][1]))
    w = arb(10) ** (-wexp)
    Fc, Jc, _ = FJ(b, c[0], c[1])
    # Pre: exact rational approximation of the inverse of mid(J(c))
    a11, a12, a21, a22 = [Fraction(Jc[i][j].mid().str(60, radius=False)) for i, j in ((0, 0), (0, 1), (1, 0), (1, 1))]
    det = a11 * a22 - a12 * a21
    Pre = [[arb(str(a22 / det)), arb(str(-a12 / det))], [arb(str(-a21 / det)), arb(str(a11 / det))]]
    Bm, Bn = arb(c[0], w), arb(c[1], w)            # the box as balls
    _, JB, GB = FJ(b, Bm, Bn)
    dlt = arb(0, w)                                  # [-w, w]
    K = []
    for i in range(2):
        PF = Pre[i][0] * Fc[0] + Pre[i][1] * Fc[1]
        M0 = (1 if i == 0 else 0) - (Pre[i][0] * JB[0][0] + Pre[i][1] * JB[1][0])
        M1 = (1 if i == 1 else 0) - (Pre[i][0] * JB[0][1] + Pre[i][1] * JB[1][1])
        K.append(-PF + M0 * dlt + M1 * dlt)        # K - c
    inside = all(bool(abs(k).upper() < w * (1 - arb(10) ** -6)) for k in K)
    minors = [arb_mat([[GB[i, j] for j in range(n)] for i in range(n)]).det() for n in range(1, 7)]
    pd = all(bool(m > 0) for m in minors)
    sep = bool(c[0] - w > 1) and bool(c[0] + w < c[1] - w)
    print(f"s={key}: Krawczyk box c + [-1e-{wexp}, 1e-{wexp}]^2, prec {ctx.prec} bits")
    print(f"   |F(c)| <= {abs(Fc[0]).upper().str(3)}, {abs(Fc[1]).upper().str(3)};  J(c) ~ [[{Jc[0][0].str(8)}, {Jc[0][1].str(8)}], [{Jc[1][0].str(8)}, {Jc[1][1].str(8)}]]")
    print(f"   (C1) K - c = ({K[0].str(5)}, {K[1].str(5)}) inside (-w, w)^2: {'PASS' if inside else 'FAIL'}")
    print(f"   (C2) leading principal minors of Gamma on B: {'PASS' if pd else 'FAIL'}: " + ", ".join(m.str(6) for m in minors))
    print(f"   (C3) 1 < mu < nu on B: {'PASS' if sep else 'FAIL'}   [{time.time()-t0:.1f}s]", flush=True)
    allok = allok and inside and pd and sep
if __name__ == "__main__":
    print("ALL CHECKS PASS" if allok else "SOME CHECK FAILED")
