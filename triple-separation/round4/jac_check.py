"""[N] Jacobian of the round-2 tuning system (own implementation) dF_k/dlog mu_j at the solution, by central
differences in arb; reports |J_{k,k-1}/J_kk|, |J_{k,k+1}/J_kk| and row sums.  usage: python3 jac_check.py R0 L"""
import sys, math
from flint import arb, arb_mat, ctx
import s3lib as S
R0 = float(sys.argv[1]); L = int(sys.argv[2]); top = '0.05'; MU = '2.989358760739257653'
hf = float(top) / (4 * R0 ** L); ctx.prec = int(3.33 * (6.6 * (-math.log10(hf)) + 80))
h = arb(top) / (4 * arb(R0) ** L)
x = [arb(MU).log()] * (L - 1) + [arb('2.9912').log()]
def F(x): return S.round2_equations(h, R0, [v.exp() for v in x])
def jac(x, eps):
    J = arb_mat(L, L)
    for j in range(L):
        xp = list(x); xm = list(x); xp[j] += eps; xm[j] -= eps
        Fp, Fm = F(xp), F(xm)
        for k in range(L): J[k, j] = ((Fp[k] - Fm[k]) / (2 * eps)).mid()
    return J
for it in range(30):
    Fx = F(x)
    if max(abs(f.mid()) for f in Fx) < arb(10) ** (-(ctx.prec // 5)): break
    dx = jac(x, arb(10) ** (-(ctx.prec // 8))).solve(arb_mat([[f.mid()] for f in Fx]))
    x = [(x[j] - dx[j, 0]).mid() for j in range(L)]
J = jac(x, arb(10) ** (-(ctx.prec // 12)))
lo = [float(abs(J[k, k - 1] / J[k, k]).mid()) for k in range(1, L)]
up = [float(abs(J[k, k + 1] / J[k, k]).mid()) for k in range(L - 1)]
rs = [float((sum((abs(J[k, j]) for j in range(L) if j != k), arb(0)) / abs(J[k, k])).mid()) for k in range(L)]
print(f"R0={R0:g} L={L}: |J_k,k-1/J_kk| = {['%.3g' % v for v in lo]}  |J_k,k+1/J_kk| = {['%.3g' % v for v in up]}  max row sum {max(rs):.3g};  "
      f"interior inward coupling * R0^2/ln R0 = {lo[len(lo)//2] * R0**2 / math.log(R0):.1f}")
