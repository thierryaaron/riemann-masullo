"""[N] The leading-order level data at s = 3 (report Sec. 2-3), in mpmath, for a screen (mu, nu):
  Gamma_o, b0, r = Gamma_o^{-1} b0, q = X^T r, p = X^T Gamma_o^{-1} X, p_b = b0^T r;
  Gamma_2e (round 4 (4.2)), w = X^2, psi = X^2 log X, u = 3/2 + log X, e = w^T Gamma_2e^{-1} 1;
  eigenvalues of -Gamma_2e;
  the leading-order even transfer of report Prop. 5 acting on (q_{n-1}, kappa_{n-1}) (G = Gamma_2e):
     g_n = G^{-1}(q_{n-1} u + kappa_{n-1} 1),  q_n = q_{n-1} + 2 w^T g_n,  kappa_n = kappa_{n-1} + ell q_n - 2 psi^T g_n,
  i.e. T(ell) = [[a, 2e], [ell a - 2 psi^T G^{-1} u, b + 2 ell e]],  a = 1 + 2 w^T G^{-1} u,  b = 1 - 2 psi^T G^{-1} 1,
  and its spectral radius rho(ell), to compare with the measured per-level even transfer c(R0) of round 4 and of
  its referee.  Optional: a scan along the dipole branch q = 1 (small-mu root) at given nu.
usage: python3 leading_model.py screen        (screen = star | nu4)
       python3 leading_model.py nu NUVALUE     (small-mu root of q(mu, NU) = 1)
[corrected after review: this docstring said "Prop. 4". The note numbers it Proposition 5 (review_round5 E8).
Docstring only.]"""
import sys
import mpmath as mp
mp.mp.dps = 50
SC = {'star': ('1.44777129516704947243179155886993675485252819730340427817577', '6.71109741781024871623979042860451191975405474907874992789716'),
      'nu4': ('2.98935876073925765298593490351269164403219383778511494385084', '4')}


def data(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    xl = lambda z: z * z * mp.log(z) if z > 0 else mp.mpf(0)
    Go = mp.matrix(3, 3); Ge = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            a, b = X[i], X[j]
            Go[i, j] = xl(abs(a - b)) - xl(a + b)
            Ge[i, j] = 2 * xl(a) + 2 * xl(b) - xl(abs(a - b)) - xl(a + b)
    b0 = mp.matrix([-4 * x * mp.log(x) - 2 * x for x in X])
    Xv = mp.matrix(X)
    one = mp.matrix([1, 1, 1]); w = mp.matrix([x * x for x in X]); psi = mp.matrix([x * x * mp.log(x) for x in X])
    u = mp.matrix([mp.mpf(3) / 2 + mp.log(x) for x in X])
    r = mp.lu_solve(Go, b0)
    out = dict(X=X, Go=Go, Ge=Ge, b0=b0, r=r, q=(Xv.T * r)[0], p=(Xv.T * mp.lu_solve(Go, Xv))[0], pb=(b0.T * r)[0],
               detGo=mp.det(Go), detGe=mp.det(Ge))
    Gi1 = mp.lu_solve(Ge, one); Giu = mp.lu_solve(Ge, u)
    out.update(e=(w.T * Gi1)[0], wGu=(w.T * Giu)[0], psGu=(psi.T * Giu)[0], psG1=(psi.T * Gi1)[0])
    out['eig_mGe'] = sorted(mp.eigsy(-Ge)[0])
    return out


def T(dd, ell):
    a = 1 + 2 * dd['wGu']; b = 1 - 2 * dd['psG1']
    return mp.matrix([[a, 2 * dd['e']], [ell * a - 2 * dd['psGu'], b + 2 * ell * dd['e']]])


def qfun(mu, nu):
    return data(mu, nu)['q']


if __name__ == '__main__':
    sc = sys.argv[1]
    if sc == 'nu':
        nu = sys.argv[2]
        mu = mp.nstr(mp.findroot(lambda m: qfun(m, mp.mpf(nu)) - 1, mp.mpf('1.4477')), 45)
    else:
        mu, nu = SC[sc]
    dd = data(mu, nu)
    print(f"screen {sc}: mu={mu[:22]} nu={nu[:22]}")
    for k in ['q', 'p', 'pb', 'detGo', 'detGe', 'e', 'wGu', 'psGu', 'psG1']:
        print(f"  {k:6s} = {mp.nstr(dd[k], 15)}")
    print("  eig(-Gamma_2e) =", [mp.nstr(v, 10) for v in dd['eig_mGe']])
    print(f"  odd block thresholds: ell > p_b/4 = {mp.nstr(dd['pb']/4, 8)};  4 ell - p_b > 1/|p| <=> ell > {mp.nstr((dd['pb'] + 1/abs(dd['p']))/4, 8)}")
    a0 = 2 + 2 * dd['wGu'] - 2 * dd['psG1']
    print(f"  a = 1 + 2 w^T G^-1 u = {mp.nstr(1 + 2*dd['wGu'], 12)},  b = 1 - 2 psi^T G^-1 1 = {mp.nstr(1 - 2*dd['psG1'], 12)}")
    print(f"  trace T = {mp.nstr(a0, 12)} + 2e ell = {mp.nstr(a0, 12)} + ({mp.nstr(2*dd['e'], 12)}) ell;  det T = {mp.nstr(mp.det(T(dd, 0)), 12)} (independent of ell)")
    print("   R0      ell     eigenvalues of T(ell)            rho")
    for R0 in ['1e2', '1e3', '1e4', '1e5', '1e8', '1e9', '1e10', '1e12', '1e20', '1e30', '1e50']:
        ell = mp.log(mp.mpf(R0))
        ev = mp.eig(T(dd, ell))[0]
        rho = max(abs(v) for v in ev)
        print(f"  {R0:>5s}  {mp.nstr(ell, 6):>8s}  {', '.join(mp.nstr(mp.re(v), 6) + ('' if abs(mp.im(v)) < 1e-30 else ('+' + mp.nstr(mp.im(v), 3) + 'i')) for v in ev):>30s}   {mp.nstr(rho, 6)}")
