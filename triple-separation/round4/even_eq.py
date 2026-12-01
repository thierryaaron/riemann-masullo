"""[N] Candidate closed form of the s=3 even (value) screen equation, from the beta -> 2 limit of round 3's
Y00^hom = 1:  Gamma = 2XY - eps*Gamma_2 + O(eps^2), eps = 2 - beta, Gamma_2(X,Y) = X^2 log|X| + Y^2 log|Y| - (X-Y)^2 log|X-Y|,
so Y00 = -(1/eps) w^T (Gamma_2^e)^{-1} 1 + O(1) and Y00 = 1 forces  e(mu,nu) := w^T (Gamma_2^e)^{-1} 1 = 0,
w = (X_i^2), Gamma_2^e = even (pair) part: 2X^2 log X + 2Y^2 log Y - (X-Y)^2 log|X-Y| - (X+Y)^2 log(X+Y).
Prints e along both branches of q(mu,nu)=1 and solves the 2x2 system {q=1, e=0}."""
import mpmath as mp
from branch2 import qd
mp.mp.dps = 50
def G2e(X, Y):
    v = 2 * X * X * mp.log(X) + 2 * Y * Y * mp.log(Y) - (X + Y) ** 2 * mp.log(X + Y)
    if X != Y: v -= (X - Y) ** 2 * mp.log(abs(X - Y))
    return v
def ee(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    G = mp.matrix([[G2e(a, b) for b in X] for a in X])
    return (mp.matrix([x * x for x in X]).T * mp.lu_solve(G, mp.matrix([1, 1, 1])))[0]
if __name__ == "__main__":
    for nu in [4, 6, 6.5, 6.7, 6.72, 7, 7.5]:
        ms = mp.findroot(lambda m: qd(m, nu) - 1, 1.45); ml = mp.findroot(lambda m: qd(m, nu) - 1, 0.69 * nu)
        print(f"nu={nu}: small branch mu={mp.nstr(ms,10)} e={mp.nstr(ee(ms,nu),6)};  large branch mu={mp.nstr(ml,10)} e={mp.nstr(ee(ml,nu),6)}")
    for g in [(1.448, 6.717), (4.61, 6.67)]:
        try:
            r = mp.findroot([lambda m, n: qd(m, n) - 1, lambda m, n: ee(m, n)], g)
            print("root of {q=1, e=0} from", g, ":", mp.nstr(r[0], 30), mp.nstr(r[1], 30))
        except Exception as ex:
            print("no root from", g, ex)
