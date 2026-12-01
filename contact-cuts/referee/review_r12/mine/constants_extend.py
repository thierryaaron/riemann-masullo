"""Referee: K_beta and K_92 of round12_gapO_offhalf.md Prop 5.5 at more (al, c, eta0), to test 'for zeta, |a - 1/2| <~ 0.5 at every al'.
Uses G and supsum from the author's g3_constants.py (copied to ../run).  Condition for zeta: A*K < 2, A = 1/2pi + 0.222."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'run')); sys.dont_write_bytecode = True
from g3_constants import G, supsum
A = 1 / (2 * np.pi) + 0.222
print(f"A = {A:.4f}, threshold K < {2/A:.3f}")
for eta0 in (0.01,):
    print(f"eta0 = {eta0}")
    for al in (4.0, 20.0, 50.0, 200.0):
        for c in (0.5, 0.75):
            a2 = al + eta0; vps = np.linspace(c - 0.5, c + 0.5, 41); vb = 2 * c - a2; ac = a2 + c
            Fb = lambda y: np.max(G(y[:, None], vb, vps[None, :], a2), axis=1)
            F92 = lambda y: np.max(G(y[:, None], 0.0, (vps - c)[None, :], ac) - G(y[:, None], c, vps[None, :], al), axis=1)
            K = int(max(80, 14 * al))
            Kb, K92 = supsum(Fb, K=K), supsum(F92, K=K)
            print(f"  al={al:6.1f} c={c:4.2f}: K_beta={Kb:7.3f} K_92={K92:7.3f}  A*min={A*min(Kb,K92):6.3f}  {'ok' if A*min(Kb,K92) < 2 else 'FAILS'}")
