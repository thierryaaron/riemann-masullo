import sys, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'research_7406_mid'))
import mpmath as mp
from mpconf import analyse
for dps, n in [(100, 20), (200, 20), (200, 40)]:
    mp.mp.dps = dps
    t = [mp.mpf(i) / 37 + mp.mpf(10) ** (-i) for i in range(n)]
    t0 = time.time(); a = analyse(t, 2.5); print(dps, n, time.time() - t0, flush=True)
