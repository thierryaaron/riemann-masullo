"""[N] Second branch of the s=3 dipole-screen equation q(mu,nu)=1 (mu < 2), continuation of round 3's
(mu*, nu*) as s -> 3-.  Scans q(mu, nu)-1 in mu for a few nu, finds the small-mu root."""
import mpmath as mp
mp.mp.dps = 40
def Go(X, Y):
    if X == Y: return -(2*X)**2*mp.log(2*X)
    return (X-Y)**2*mp.log(abs(X-Y)) - (X+Y)**2*mp.log(X+Y)
def qd(mu, nu):
    X = [mp.mpf(1), mp.mpf(mu), mp.mpf(nu)]
    G = mp.matrix([[Go(a, b) for b in X] for a in X])
    b0 = mp.matrix([-4*x*mp.log(x) - 2*x for x in X])
    return (mp.matrix(X).T * mp.lu_solve(G, b0))[0]
if __name__ == "__main__":
  for nu in [6.5, 6.67, 6.717, 7.0]:
      vals = [(m, qd(m, nu) - 1) for m in [1.1, 1.3, 1.4, 1.45, 1.5, 1.7, 2.0, 3.0, 4.0, 4.6, 5.0]]
      print(f"nu={nu}: " + " ".join(f"{m}:{mp.nstr(v,3)}" for m, v in vals))
      try:
          r = mp.findroot(lambda m: qd(m, nu) - 1, 1.45); print(f"   small root mu = {mp.nstr(r, 15)}")
      except Exception as e: print("   no small root:", e)
