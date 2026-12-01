"""[N] (mpmath, not part of a proof): continuation of the perfect screen F(mu,nu)=0 (certify_screen.py) in s,
with det J and the least eigenvalue of Gamma along the branch.  A rigorous version on s-intervals was
attempted (certify_screen_s.py) and fails: naive ball evaluation with s as a ball loses ~10^4 to dependency
in the 6x6 solve (see round3.md Sec. 7)."""
import mpmath as mp
mp.mp.dps = 40
def F(b, m, n):
    P = [mp.mpf(1), -1, m, -m, n, -n]
    G = mp.matrix([[2*abs(x)**b if i == j else abs(x)**b + abs(y)**b - abs(x-y)**b for j, y in enumerate(P)] for i, x in enumerate(P)])
    r0 = mp.matrix([abs(x)**b for x in P]); one = mp.matrix([1]*6); xx = mp.matrix(P)
    q1 = mp.matrix([b*abs(x)**(b-1)*mp.sign(x) for x in P])
    return [1 - (r0.T*mp.lu_solve(G, one))[0], 1 - (xx.T*mp.lu_solve(G, q1))[0]], G
hp = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
rows = {}
for direction, grid in ((+1, [mp.mpf('2.25') + mp.mpf('0.05')*i for i in range(0, 15)]), (-1, [mp.mpf('2.25') - mp.mpf('0.05')*i for i in range(1, 5)])):
    m, n = hp["2.25"]
    for s in grid:
        b = s - 1
        try:
            sol = mp.findroot(lambda a, c: F(b, a, c)[0], (m, n), tol=mp.mpf(10)**-30)
        except Exception as e:
            print(f"s={mp.nstr(s,4)}: Newton failed ({str(e)[:60]})"); break
        m, n = sol[0], sol[1]
        h = mp.mpf(10)**-12
        f0 = F(b, m, n)[0]; fm = F(b, m+h, n)[0]; fn = F(b, m, n+h)[0]
        detJ = ((fm[0]-f0[0])*(fn[1]-f0[1]) - (fn[0]-f0[0])*(fm[1]-f0[1]))/h**2
        lam = min(mp.eigsy(F(b, m, n)[1])[0])
        rows[float(s)] = (m, n, detJ, lam)
for s in sorted(rows):
    m, n, dj, lam = rows[s]
    rs = 2*(s-2)/(s-1)
    print(f"s={s:.2f}: mu*={mp.nstr(m,10)} nu*={mp.nstr(n,10)}  det J={mp.nstr(dj,4)}  min eig Gamma={mp.nstr(lam,4)}  rho*={rs:.3f}")
