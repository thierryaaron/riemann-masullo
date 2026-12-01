"""Regression test of the membership guards: bilinear() must refuse inputs whose Hdot^s energy is +oo
(missing vanishing moments at low frequency), and accept the objects that the certificates use."""
from fractions import Fraction as Fr
import b1_exact as E
import b1_cert as C

ind = {1: [Fr(1)]}                              # 1_[0,1]: mean 1
lin = E.half([Fr(-1), Fr(1)], 'R')              # (t-1) 1_(0,2): mean 0, first moment 2/3
q = E.half([Fr(0), Fr(-2), Fr(1)], 'R')         # t^2 - 2t on (0,2): mean -2/3 (the optional quadratic shift)
cases = [("1_[0,1]", ind, 0, Fr(-52, 100)), ("1_[0,1]", ind, 0, Fr(-152, 100)),
         ("(t-1)1_(0,2)", lin, 1, Fr(-152, 100)), ("t^2-2t on (0,2)", q, 2, Fr(-52, 100)),
         ("psi", E.PSI, 1, Fr(-152, 100)), ("psi", E.PSI, 1, Fr(-52, 100)),
         ("f0'' walls", E.F0, 1, Fr(-152, 100)), ("P2 on [0,2]", E.leg_half(2, 'R'), 2, Fr(-152, 100)),
         ("(t-1)1_(0,2)", lin, 1, Fr(-52, 100)), ("1_[0,1]", ind, 0, Fr(-1, 4))]
for name, f, K, s in cases:
    try:
        v = E.bilinear(f, f, s, K)
        print(f"{name:18s} s={float(s):+.2f}: accepted, value {float(v.mid()):.6f}   (moments needed: {E.required_moments(s)})")
    except ValueError as e:
        print(f"{name:18s} s={float(s):+.2f}: REFUSED ({e})")
