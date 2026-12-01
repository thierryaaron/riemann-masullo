"""[N] Lemma 3 against the spectrum of explore_jacobi.out: eigenvalues of the Jacobi-scaled even block
J^T(-2 Gamma_2e)J, J(v, q, w) = W(-v/2, q/2) + w f (W the least-squares right inverse of g -> (1^T g, w^T g),
f the unit vector along 1 x w), which is the basis of hier.py up to diagonal scaling.
usage: python3 even_block_check.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import leading_model as LM
for sc in ['star', 'nu4']:
    d = LM.data(*LM.SC[sc]); X = d['X']; G = d['Ge']
    one = mp.matrix([1, 1, 1]); w = mp.matrix([x * x for x in X])
    f = mp.matrix([one[1] * w[2] - one[2] * w[1], one[2] * w[0] - one[0] * w[2], one[0] * w[1] - one[1] * w[0]]); f = f / mp.norm(f)
    A = mp.matrix([[1, 1, 1], [w[0], w[1], w[2]]]).T
    Wt = A * mp.inverse(A.T * A)
    J = mp.matrix(3, 3)
    for i in range(3):
        J[i, 0] = -Wt[i, 0] / 2; J[i, 1] = Wt[i, 1] / 2; J[i, 2] = f[i]
    M = J.T * (-2 * G) * J
    S = mp.diag([1 / mp.sqrt(M[i, i]) for i in range(3)])
    print(sc, 'Jacobi-scaled J^T(-2 Gamma_2e)J eigenvalues:', [mp.nstr(v, 6) for v in sorted(mp.eigsy(S * M * S)[0])])
