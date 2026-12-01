"""Referee [N]: is the pair of roots of q(.,nu)=1 related by mu -> nu/mu (inversion x -> nu/x of {1,mu,nu})?"""
import mpmath as mp
mp.mp.dps = 50
def f(u): return u*u*mp.log(abs(u)) if u != 0 else mp.mpf(0)
def q_e(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    Go = mp.matrix([[(-f(2*a) if i == j else f(a-b) - f(a+b)) for j, b in enumerate(X)] for i, a in enumerate(X)])
    Ge = mp.matrix([[(4*f(a) - f(2*a) if i == j else 2*f(a) + 2*f(b) - f(a-b) - f(a+b)) for j, b in enumerate(X)] for i, a in enumerate(X)])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    q = (mp.matrix(X).T * mp.lu_solve(Go, b0))[0]
    e = (mp.matrix([x*x for x in X]).T * mp.lu_solve(Ge, mp.matrix([1,1,1])))[0]
    return q, e
if __name__ == '__main__':
  for nu in [mp.mpf(4), mp.mpf('6.67'), mp.mpf('6.7110974178102487162397904286045119'), mp.mpf(9)]:
      for mu in [mp.mpf('1.3'), mp.mpf(2), nu/mp.mpf('1.7')]:
          q1, e1 = q_e(mu, nu); q2, e2 = q_e(nu/mu, nu)
          print(f"nu={mp.nstr(nu,6)} mu={mp.nstr(mu,6)}: q-1={mp.nstr(q1-1,8)}  q(nu/mu)-1={mp.nstr(q2-1,8)}  ratio={mp.nstr((q2-1)/(q1-1),12)}   e={mp.nstr(e1,8)} e(nu/mu)={mp.nstr(e2,8)}")
  r1 = mp.mpf('1.44777129516704947243179155886993675485252819730340427817577')
  r2 = mp.mpf('4.63546793627780570342783140636263389515766700816744800654025')
  n = mp.mpf('6.71109741781024871623979042860451191975405474907874992789716')
  print("mu1*mu2 - nu* =", mp.nstr(r1*r2 - n, 5))
