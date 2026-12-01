"""Referee: distance between the 65-digit centres of ../../attack_triple/screens_hp.txt and the referee's own Newton roots
(200 digits) of F = (1 - Yh00, 1 - Yh11); checks the round's claim that the exact screen is within 1e-45 of them."""
import mpmath as mp
mp.mp.dps = 200
def F(b, m, n):
    P = [mp.mpf(1), -1, m, -m, n, -n]
    G = mp.matrix([[abs(x)**b + abs(y)**b - abs(x-y)**b for y in P] for x in P])
    r0 = mp.matrix([abs(x)**b for x in P]); q = mp.matrix([b*abs(x)**(b-1)*mp.sign(x) for x in P])
    return [1 - (r0.T*mp.lu_solve(G, mp.matrix([1]*6)))[0], 1 - (mp.matrix(P).T*mp.lu_solve(G, q))[0]]
for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', 'attack_triple', 'screens_hp.txt')):
    key, a, c = l.split()
    b = mp.mpf(key) - 1
    sol = mp.findroot(lambda x, y: F(b, x, y), (mp.mpf(a), mp.mpf(c)), tol=mp.mpf(10)**-190)
    print(f"s={key}: |mu_hp - mu*| = {mp.nstr(abs(mp.mpf(a)-sol[0]),3)}, |nu_hp - nu*| = {mp.nstr(abs(mp.mpf(c)-sol[1]),3)};  "
          f"F at hp centre = ({mp.nstr(F(b, mp.mpf(a), mp.mpf(c))[0],3)}, {mp.nstr(F(b, mp.mpf(a), mp.mpf(c))[1],3)})")
