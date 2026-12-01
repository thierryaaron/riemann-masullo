"""COMPUTER-ASSISTED PART (round4.md Sec. 4.3).  Ball arithmetic only (python-flint arb).
The s = 3 perfect screen for value and dipole: F(mu,nu) = (q - 1, e) = 0, where for X = (1, mu, nu)
  q = X^T Gam_o^{-1} b0      (odd/dipole: Gam_o(X,Y) = (X-Y)^2 log|X-Y| - (X+Y)^2 log(X+Y), b0 = -4X log X - 2X)
  e = w^T Gam_2e^{-1} 1      (even/value: Gam_2e(X,Y) = 2X^2 log X + 2Y^2 log Y - (X-Y)^2 log|X-Y| - (X+Y)^2 log(X+Y),
                              w = (X_i^2)),  0 log 0 := 0 on the diagonal.
Checks on B = c + [-w, w]^2 (c = 50-digit centre, w = 1e-30):
 (S1) Krawczyk: K = c - Pre F(c) + (I - Pre J(B))(B - c) strictly inside B  =>  unique zero (mu*, nu*) in B [M].
      J by forward-mode differentiation (dual numbers, two passes) with (mu,nu) = the box balls.
 (S2) det Gam_o != 0 and det Gam_2e != 0 on B.
 (S3) Gam_o positive definite on X^perp and -Gam_2e positive definite on 1^perp (leading minors), on B.
 (S4) 1 < mu < nu on B.
Run for both roots: round-3 branch (mu ~ 1.4478) and second branch (mu ~ 4.6355).
usage: python3 certify_s3_star.py [w_exp=30] [prec=500]"""
import sys, time
from flint import arb, ctx
from fractions import Fraction
wexp = int(sys.argv[1]) if len(sys.argv) > 1 else 30
ctx.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 500
class D:
    def __init__(s, v, d=0): s.v = v if isinstance(v, arb) else arb(v); s.d = d if isinstance(d, arb) else arb(d)
    def __add__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v + o.v, s.d + o.d)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v - o.v, s.d - o.d)
    def __rsub__(s, o): return D(o) - s
    def __neg__(s): return D(-s.v, -s.d)
    def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v * o.v, s.v * o.d + s.d * o.v)
    __rmul__ = __mul__
    def __truediv__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v / o.v, (s.d * o.v - s.v * o.d) / (o.v * o.v))
    def log(s): assert s.v > 0; return D(s.v.log(), s.d / s.v)
def xlx2(z):            # z^2 log z, z > 0
    return z * z * z.log()
def sep(a, b):
    dif = a - b
    if dif.v < 0: dif = -dif
    assert dif.v > 0
    return dif
def gam_o(a, b, same):
    return -4 * xlx2(2 * a) / 4 * 4 if False else (-(xlx2(a + b)) if same else xlx2(sep(a, b)) - xlx2(a + b))
def gam_2e(a, b, same):
    v = 2 * xlx2(a) + 2 * xlx2(b) - xlx2(a + b)
    return v if same else v - xlx2(sep(a, b))
def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
def solve3(G, rhs):
    dG = det3(G)
    return [det3([[rhs[i] if j == c else G[i][j] for j in range(3)] for i in range(3)]) / dG for c in range(3)], dG
def F(mu, nu):
    X = [D(1), mu, nu]
    Go = [[gam_o(X[i], X[j], i == j) for j in range(3)] for i in range(3)]
    Ge = [[gam_2e(X[i], X[j], i == j) for j in range(3)] for i in range(3)]
    b0 = [D(0) - 4 * x * x.log() - 2 * x for x in X]
    zb, dGo = solve3(Go, b0)
    ze, dGe = solve3(Ge, [D(1)] * 3)
    q = sum((X[i] * zb[i] for i in range(3)), D(0))
    e = sum((X[i] * X[i] * ze[i] for i in range(3)), D(0))
    Uo = [[X[1], D(-1), D(0)], [X[2], D(0), D(-1)]]; Ue = [[D(1), D(-1), D(0)], [D(1), D(0), D(-1)]]
    Ro = [[sum((Uo[a][i] * Go[i][j] * Uo[b][j] for i in range(3) for j in range(3)), D(0)).v for b in range(2)] for a in range(2)]
    Re = [[-sum((Ue[a][i] * Ge[i][j] * Ue[b][j] for i in range(3) for j in range(3)), D(0)).v for b in range(2)] for a in range(2)]
    return (q - 1, e), dGo.v, dGe.v, Ro, Re
def FJ(mu, nu):
    (f1m, f2m), dGo, dGe, Ro, Re = F(D(mu, 1), D(nu, 0))
    (f1n, f2n), _, _, _, _ = F(D(mu, 0), D(nu, 1))
    return (f1m.v, f2m.v), [[f1m.d, f1n.d], [f2m.d, f2n.d]], dGo, dGe, Ro, Re
cen = [l.split() for l in open("centres_s3_star.txt")]
allok = True
for name, (cm, cn) in zip(("round-3 branch", "second branch"), cen):
    t0 = time.time(); w = arb(10) ** (-wexp)
    c = (arb(cm), arb(cn))
    Fc, Jc, _, _, _, _ = FJ(*c)
    a = [[Fraction(Jc[i][j].mid().str(40, radius=False)) for j in range(2)] for i in range(2)]
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    Pre = [[arb(str(a[1][1] / det)), arb(str(-a[0][1] / det))], [arb(str(-a[1][0] / det)), arb(str(a[0][0] / det))]]
    _, JB, dGo, dGe, Ro, Re = FJ(arb(c[0], w), arb(c[1], w))
    dl = arb(0, w); K = []
    for i in range(2):
        PF = Pre[i][0] * Fc[0] + Pre[i][1] * Fc[1]
        M0 = (1 if i == 0 else 0) - (Pre[i][0] * JB[0][0] + Pre[i][1] * JB[1][0])
        M1 = (1 if i == 1 else 0) - (Pre[i][0] * JB[0][1] + Pre[i][1] * JB[1][1])
        K.append(-PF + M0 * dl + M1 * dl)
    S1 = all(bool(abs(k).upper() < w * (1 - arb(10) ** -6)) for k in K)
    S2 = bool((dGo > 0) or (dGo < 0)) and bool((dGe > 0) or (dGe < 0))
    S3 = all(bool(R[0][0] > 0) and bool(R[0][0] * R[1][1] - R[0][1] * R[1][0] > 0) for R in (Ro, Re))
    S4 = bool(arb(c[0], w) > 1) and bool(arb(c[1], w) - arb(c[0], w) > 0)
    ok = S1 and S2 and S3 and S4; allok &= ok
    print(f"{name}: centre mu = {cm[:32]}, nu = {cn[:32]}, box 1e-{wexp}, prec {ctx.prec}")
    print(f"  (S1) Krawczyk |K-c| <= {max(abs(k).upper() for k in K).str(3, radius=False)}: {'PASS' if S1 else 'FAIL'};  |F(c)| <= {max(abs(f).upper() for f in Fc).str(3, radius=False)};  J(c) = [[{Jc[0][0].str(8)}, {Jc[0][1].str(8)}], [{Jc[1][0].str(8)}, {Jc[1][1].str(8)}]]")
    print(f"  (S2) det Gam_o = {dGo.str(10)}, det Gam_2e = {dGe.str(10)}: {'PASS' if S2 else 'FAIL'}")
    print(f"  (S3) minors Gam_o|X^perp: {Ro[0][0].str(8)}, {(Ro[0][0]*Ro[1][1]-Ro[0][1]*Ro[1][0]).str(8)};  -Gam_2e|1^perp: {Re[0][0].str(8)}, {(Re[0][0]*Re[1][1]-Re[0][1]*Re[1][0]).str(8)}: {'PASS' if S3 else 'FAIL'}")
    print(f"  (S4) 1 < mu < nu: {'PASS' if S4 else 'FAIL'}   [{time.time()-t0:.2f}s]")
print("ALL PASS" if allok else "SOME CHECK FAILED")
