"""s = 3: scan of the one-level screening condition (first moment of the odd triple lift over
triple + screen, relative to the triple alone) for screens +-d{1, mu, nu}, d = R0 h."""
import os, sys
sys.argv = ['x', '1e4', sys.argv[1], '2', '1']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's3_screens.py')).read().split("for L in Ls:")[0])
h = mp.mpf('0.05') / (nu * R0); mp.mp.dps = 120
for m in ['1.1', '1.3', '1.6', '2', '2.5', '3', '3.5', '5', '7', '10', '15', '25', '40']:
    if mp.mpf(m) == nu: continue
    print(f"nu={float(nu)} mu={m}: moment ratio = {mp.nstr(moments(h, 1, [mp.mpf(m)])[0], 6)}", flush=True)
