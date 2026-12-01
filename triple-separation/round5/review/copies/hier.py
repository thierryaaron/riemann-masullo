"""Hierarchical coordinates for the family Z(R0, L, top) (see fdlib).
Coordinates y (dimension 6L + 3), in this order:
  for n = 0..L: the cumulative moments of levels <= n:  V_n = sum c,  M_n = sum c t,  Q_n = sum c t^2;
  for n = 1..L: the moment-free part of level n, omega_n in R^3 (1 even, 2 odd), in units c = omega / d_n^2.
Map c = B y:
  level 0: c^(0) = Vandermonde^{-1} (V_0, M_0, Q_0);
  level n >= 1: c^(n) = W_n (V_n - V_{n-1}, M_n - M_{n-1}, Q_n - Q_{n-1}) + F_n omega_n / d_n^2,
  W_n: the right inverse of the level-n moment map built from the even pairs (value, quadrupole) and the odd
  pairs (dipole) by least squares in the unit-scale shape {1, mu, nu}; F_n: an orthonormal basis of its null space.
All in python-flint arb (exact up to ball radii)."""
from flint import arb, arb_mat, ctx


def level_maps(mu, nu, d):
    """returns W (6x3) and Fm (6x3) for a level of scale d with ordering (+d, -d, +mu d, -mu d, +nu d, -nu d)."""
    X = [arb(1), mu, nu]
    # even: alpha on pairs e_X = delta_{dX} + delta_{-dX}: V = 2 sum alpha, Q = 2 d^2 sum alpha X^2
    A = arb_mat([[1, X[i] ** 2] for i in range(3)])          # 3x2, moment map in unit shape: (sum a, sum a X^2)
    AtA = A.transpose() * A
    We = A * AtA.inv()                                       # 3x2: alpha = We (Vt, Qt) gives sum a = Vt, sum aX^2 = Qt
    # free even direction: cross product of columns (1,1,1) x (X^2)
    fe = [X[1] ** 2 * 1 - X[2] ** 2 * 1, X[2] ** 2 - X[0] ** 2, X[0] ** 2 - X[1] ** 2]
    nrm = (sum(v * v for v in fe)).sqrt(); fe = [v / nrm for v in fe]
    # odd: beta on pairs o_X = delta_{dX} - delta_{-dX}: M = 2 d sum beta X
    xx = sum(x * x for x in X)
    wo = [x / xx for x in X]                                 # sum beta X = 1
    # odd free: orthonormal basis of X^perp (Gram-Schmidt on (mu,-1,0), (nu,0,-1))
    u1 = [mu, arb(-1), arb(0)]; n1 = (sum(v * v for v in u1)).sqrt(); u1 = [v / n1 for v in u1]
    u2 = [nu, arb(0), arb(-1)]; pr = sum(u2[i] * u1[i] for i in range(3)); u2 = [u2[i] - pr * u1[i] for i in range(3)]
    n2 = (sum(v * v for v in u2)).sqrt(); u2 = [v / n2 for v in u2]
    W = arb_mat(6, 3); Fm = arb_mat(6, 3)
    for i in range(3):
        # even: V-column: alpha = We[:,0]/2 ; Q-column: alpha = We[:,1]/(2 d^2)
        aV = We[i, 0] / 2; aQ = We[i, 1] / (2 * d * d)
        bM = wo[i] / (2 * d)
        W[2 * i, 0] = aV; W[2 * i + 1, 0] = aV
        W[2 * i, 2] = aQ; W[2 * i + 1, 2] = aQ
        W[2 * i, 1] = bM; W[2 * i + 1, 1] = -bM
        Fm[2 * i, 0] = fe[i]; Fm[2 * i + 1, 0] = fe[i]
        Fm[2 * i, 1] = u1[i]; Fm[2 * i + 1, 1] = -u1[i]
        Fm[2 * i, 2] = u2[i]; Fm[2 * i + 1, 2] = -u2[i]
    return W, Fm


def triple_map(h):
    """3x3 inverse of the moment map on h{-1/2, 0, 1/2}: c = V0inv (V, M, Q)."""
    t = [-h / 2, arb(0), h / 2]
    Vm = arb_mat([[t[j] ** a for j in range(3)] for a in range(3)])
    return Vm.inv()


def build_B(L, ds, mu, nu):
    n = 6 * L + 3
    B = arb_mat(n, n)
    # column index of (V_k, M_k, Q_k): 3k, 3k+1, 3k+2;  omega_k (k>=1): 3(L+1) + 3(k-1) + j
    T0 = triple_map(ds[0])
    for i in range(3):
        for a in range(3):
            B[i, a] = T0[i, a]
    for k in range(1, L + 1):
        W, Fm = level_maps(mu, nu, ds[k])
        r0 = 3 + 6 * (k - 1)
        for i in range(6):
            for a in range(3):
                B[r0 + i, 3 * k + a] += W[i, a]
                B[r0 + i, 3 * (k - 1) + a] -= W[i, a]
                B[r0 + i, 3 * (L + 1) + 3 * (k - 1) + a] = Fm[i, a] / (ds[k] ** 2)
    return B


def labels(L):
    lab = []
    for k in range(L + 1):
        lab += [f"V{k}", f"M{k}", f"Q{k}"]
    for k in range(1, L + 1):
        lab += [f"we{k}", f"wo{k}a", f"wo{k}b"]
    return lab


def gamma_o(mu, nu):
    X = [arb(1), mu, nu]
    G = arb_mat(3, 3)
    for i in range(3):
        for j in range(3):
            a, b = X[i], X[j]
            s = (a + b) ** 2 * (a + b).log()
            G[i, j] = -s if i == j else (a - b) ** 2 * abs(a - b).log() - s
    b0 = arb_mat([[-4 * x * x.log() - 2 * x] for x in X])
    return G, b0


def build_B_dressed(L, ds, mu, nu):
    """As build_B, but the odd part of level n >= 1 is dressed by the screen response to the inner dipole:
    column M_{n-1} carries, on level n, the odd coefficients -(1/(2 d_n)) Gamma_o^{-1} b0 (on the pairs
    delta_{dX} - delta_{-dX}) in place of -W^o.  With q = X^T Gamma_o^{-1} b0 = 1 this keeps the cumulative
    dipole of level n equal to (1 - q) M_{n-1} + (own part) = own part."""
    B = build_B(L, ds, mu, nu)
    Go, b0 = gamma_o(mu, nu)
    r = Go.solve(b0)            # Gamma_o^{-1} b0
    for k in range(1, L + 1):
        W, Fm = level_maps(mu, nu, ds[k])
        r0 = 3 + 6 * (k - 1)
        col = 3 * (k - 1) + 1   # M_{k-1}
        for i in range(3):
            bx = -r[i, 0] / (2 * ds[k])
            B[r0 + 2 * i, col] += W[2 * i, 1] + bx       # undo -W, add dressing
            B[r0 + 2 * i + 1, col] += W[2 * i + 1, 1] - bx
    return B
