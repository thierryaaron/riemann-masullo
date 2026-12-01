"""Referee [N]: continue round 3's perfect-screen branch F(mu,nu) = (1 - Yhat00, 1 - Yhat11) = 0 (round3.md Sec. 3.1,
my own transcription of the homogeneous point model, 6 points P = {+-1, +-mu, +-nu}, Gamma = |X|^b + |Y|^b - |X-Y|^b)
from s = 2.95 towards s = 3, and compare with round 4's certified (mu*, nu*) of {q = 1, e = 0}.
Also prints the rescaled defects (1 - q) and e at the round-3 root, which should be O(eps), eps = 3 - s."""
import mpmath as mp
mp.mp.dps = 80
def F(b, m, n):
    P = [mp.mpf(1), -1, m, -m, n, -n]
    G = mp.matrix([[2*abs(x)**b if i == j else abs(x)**b + abs(y)**b - abs(x-y)**b for j, y in enumerate(P)] for i, x in enumerate(P)])
    r0 = mp.matrix([abs(x)**b for x in P]); one = mp.matrix([1]*6); xx = mp.matrix(P)
    q1 = mp.matrix([b*abs(x)**(b-1)*mp.sign(x) for x in P])
    return [1 - (r0.T*mp.lu_solve(G, one))[0], 1 - (xx.T*mp.lu_solve(G, q1))[0]]
def f(u): return u*u*mp.log(abs(u)) if u != 0 else mp.mpf(0)
def q_e(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    Go = mp.matrix([[(-f(2*a) if i == j else f(a-b) - f(a+b)) for j, b in enumerate(X)] for i, a in enumerate(X)])
    Ge = mp.matrix([[(4*f(a) - f(2*a) if i == j else 2*f(a) + 2*f(b) - f(a-b) - f(a+b)) for j, b in enumerate(X)] for i, a in enumerate(X)])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    return (mp.matrix(X).T * mp.lu_solve(Go, b0))[0], (mp.matrix([x*x for x in X]).T * mp.lu_solve(Ge, mp.matrix([1,1,1])))[0]
star = (mp.mpf('1.44777129516704947243179155886993675485252819730340427817577'),
        mp.mpf('6.71109741781024871623979042860451191975405474907874992789716'))
m, n = mp.mpf('1.47849412635'), mp.mpf('7.01686157441')        # round 3 certified root at s = 2.95
for s in ['2.95', '2.97', '2.98', '2.99', '2.995', '2.999', '2.9995', '2.9999', '2.99999']:
    s = mp.mpf(s); b = s - 1; eps = 3 - s
    # Newton on a rescaled system: (1 - Y11, eps*(1 - Y00)) is O(1)-conditioned near s = 3
    sol = mp.findroot(lambda a, c: [F(b, a, c)[1], eps * F(b, a, c)[0]], (m, n), tol=mp.mpf(10)**-60)
    m, n = sol[0], sol[1]
    q, e = q_e(m, n)
    print(f"s={mp.nstr(s,6)}: mu={mp.nstr(m,15)} nu={mp.nstr(n,15)}   mu-mu*={mp.nstr(m-star[0],4)} nu-nu*={mp.nstr(n-star[1],4)}"
          f"   (mu-mu*)/eps={mp.nstr((m-star[0])/eps,6)} (nu-nu*)/eps={mp.nstr((n-star[1])/eps,6)}   q-1={mp.nstr(q-1,4)} e={mp.nstr(e,4)}", flush=True)
