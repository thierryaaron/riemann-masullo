"""COMPUTER-ASSISTED PART (round4.md Sec. 3.4).  Ball arithmetic only (python-flint arb).
The s = 3 homogeneous odd-sector level data, for half-points X = (1, mu, nu):
   Gam_o(X,Y) = (X-Y)^2 log|X-Y| - (X+Y)^2 log(X+Y)   (X != Y),   Gam_o(X,X) = -(2X)^2 log(2X)
   b0(X)      = -4 X log X - 2 X                        (point-dipole field, = lim_{t->0} Gam_o(t,X)/t)
   q(mu,nu)   = X^T Gam_o^{-1} b0,      p(mu,nu) = X^T Gam_o^{-1} X
The perfect dipole screen at s = 3 is q = 1 (round4.md Lemma 3.3).
Checks, for nu in {4, 667/100} (exact rationals) and the box B = c + [-w, w] (c = 40-digit centre):
 (D1) Krawczyk test for f(mu) = q(mu,nu) - 1 on B:  K = c - f(c)/s + (1 - f'(B)/s)(B - c),  s = mid f'(c);
      K strictly inside B  =>  f has exactly one zero mu_* in B  [Krawczyk, M].  f' by forward-mode
      differentiation (dual numbers) in ball arithmetic, evaluated with mu = the whole box.
 (D2) det Gam_o != 0 on B (so q is defined), and enclosures of p, q', det Gam_o on B.
 (D3) Gam_o is positive definite on the dipole-free plane X^perp, for every mu in B: with the basis
      u1 = (mu, -1, 0), u2 = (nu, 0, -1) of X^perp, the 2x2 matrix U^T Gam_o U has positive leading minors.
      Consequence (D3'): Gam_o + c X X^T is positive definite iff 1 + c p < 0 when det Gam_o < 0 ... (see text).
      [revised after review: this line had the inequality reversed ("1 + c p > 0"). Docstring only, the code is unchanged.]
 (D4) 1 < mu < nu on B.
usage: python3 certify_s3.py [w_exp=30] [prec=400]"""
import sys, time
from flint import arb, ctx
wexp = int(sys.argv[1]) if len(sys.argv) > 1 else 30
ctx.prec = int(sys.argv[2]) if len(sys.argv) > 2 else 400

class D:
    """dual number over arb: v + d*eps"""
    def __init__(self, v, d=0):
        self.v = arb(v) if not isinstance(v, arb) else v
        self.d = arb(d) if not isinstance(d, arb) else d
    def __add__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v + o.v, s.d + o.d)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v - o.v, s.d - o.d)
    def __rsub__(s, o): return D(o) - s
    def __neg__(s): return D(-s.v, -s.d)
    def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v * o.v, s.v * o.d + s.d * o.v)
    __rmul__ = __mul__
    def __truediv__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v / o.v, (s.d * o.v - s.v * o.d) / (o.v * o.v))
    def log(s):
        assert s.v > 0
        return D(s.v.log(), s.d / s.v)

def gam(a, b):
    if a is b:
        return -(4 * a * a) * (2 * a).log()
    dif = a - b
    if dif.v < 0:
        dif = -dif
    assert dif.v > 0, "points not separated on the box"
    return dif * dif * dif.log() - (a + b) * (a + b) * (a + b).log()

def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

def qp(mu, nu):
    X = [D(1), mu, D(nu)]
    G = [[gam(X[i], X[j]) for j in range(3)] for i in range(3)]
    b = [D(0) - 4 * x * x.log() - 2 * x for x in X]
    dG = det3(G)
    def solve(rhs):   # Cramer
        out = []
        for c in range(3):
            Mc = [[rhs[i] if j == c else G[i][j] for j in range(3)] for i in range(3)]
            out.append(det3(Mc) / dG)
        return out
    zb = solve(b); zx = solve(X)
    q = sum((X[i] * zb[i] for i in range(3)), D(0))
    p = sum((X[i] * zx[i] for i in range(3)), D(0))
    # restriction to X^perp: u1 = (mu,-1,0), u2 = (nu,0,-1)
    U = [[X[1], D(-1), D(0)], [X[2], D(0), D(-1)]]
    R = [[sum((U[a][i] * G[i][j] * U[b_][j] for i in range(3) for j in range(3)), D(0)) for b_ in range(2)] for a in range(2)]
    return q, p, dG, R

cases = [("4", arb(4), open("centres_s3.txt").read().split()[0]), ("667/100", arb(667) / 100, open("centres_s3.txt").read().split()[1])]
allok = True
for name, nu, cstr in cases:
    t0 = time.time()
    w = arb(10) ** (-wexp)
    c = arb(cstr)
    qc, _, _, _ = qp(D(c, 1), nu)
    s = qc.d.mid()                                   # slope at the centre (any real number is admissible)
    B = arb(c, w)                                    # the box c + [-w, w]
    qB, pB, dGB, RB = qp(D(B, 1), nu)
    K = -(qc.v - 1) / s + (1 - qB.d / s) * arb(0, w)   # K - c
    D1 = bool(abs(K).upper() < w * (1 - arb(10) ** -6))
    D2 = bool((dGB.v > 0) or (dGB.v < 0))
    D3 = bool(RB[0][0].v > 0) and bool((RB[0][0].v * RB[1][1].v - RB[0][1].v * RB[1][0].v) > 0)
    D4 = bool(B > 1) and bool(nu - B > 0)
    ok = D1 and D2 and D3 and D4
    allok &= ok
    print(f"nu = {name}: box centre {cstr}, radius 1e-{wexp}, prec {ctx.prec} bits")
    print(f"  (D1) Krawczyk: |K - c| <= {abs(K).upper().str(3, radius=False)}  < w = 1e-{wexp}: {'PASS' if D1 else 'FAIL'};  |f(c)| <= {abs(qc.v - 1).upper().str(3, radius=False)}")
    print(f"  (D2) det Gam_o on B = {dGB.v.str(12)} (nonzero: {'PASS' if D2 else 'FAIL'});  q'(B) = {qB.d.str(12)};  p(B) = {pB.v.str(12)}")
    print(f"  (D3) Gam_o on X^perp: minors {RB[0][0].v.str(10)}, {(RB[0][0].v*RB[1][1].v-RB[0][1].v*RB[1][0].v).str(10)}: {'PASS' if D3 else 'FAIL'}")
    print(f"  (D4) 1 < mu < nu on B: {'PASS' if D4 else 'FAIL'}    [{time.time()-t0:.2f}s]")
print("ALL PASS" if allok else "SOME CHECK FAILED")
