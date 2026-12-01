"""[N] exploratory: the s=3 'perfect dipole screen' of the homogeneous CPD-2 model.
Odd sector, half-points X=(1,mu,nu). Gam_o(X,Y) = (X-Y)^2 log|X-Y| - (X+Y)^2 log(X+Y)  (X != Y), diag -(2X)^2 log(2X).
Point-dipole field b0(X) = lim_{x->0} Gam_o(x,X)/x = -4 X log X - 2 X.
Equation: q(mu) = X^T Gam_o^{-1} b0 = 1."""
import mpmath as mp
mp.mp.dps = 40
def Go(X, Y):
    if X == Y: return -(2*X)**2*mp.log(2*X)
    return (X-Y)**2*mp.log(abs(X-Y)) - (X+Y)**2*mp.log(X+Y)
def q(mu, nu=4):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    G = mp.matrix([[Go(a, b) for b in X] for a in X])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    return (mp.matrix(X).T * mp.lu_solve(G, b0))[0]
for mu in [2.5, 2.9, 2.98, 2.99, 3.0, 3.5]:
    print(mu, mp.nstr(q(mu) - 1, 10))
r = mp.findroot(lambda m: q(m) - 1, 2.99)
print("mu_inf =", mp.nstr(r, 20))
