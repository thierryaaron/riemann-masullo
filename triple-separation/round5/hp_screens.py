"""[N] The two screens to 150 digits (Newton in mpmath at 170 digits, started from round 4's certified centres):
  nu4:  mu_inf, root of q(mu, 4) = 1;   star: (mu*, nu*), root of (q - 1, e) = 0 on the round-3 branch.
Writes centres_hp.txt (mu nu per line: nu4, star) and prints |q - 1|, |e| at the printed strings.
usage: python3 hp_screens.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
mp.mp.dps = 170
import leading_model as LM
LM.mp.mp.dps = 170


def qe(mu, nu):
    d = LM.data(mu, nu)
    return d['q'] - 1, d['e']


mu4 = mp.findroot(lambda m: qe(m, mp.mpf(4))[0], mp.mpf('2.98935876073925765298593490351269164403219383778511494385084'))
ms, ns = mp.findroot(lambda m, n: qe(m, n), (mp.mpf('1.44777129516704947243179155886993675485252819730340427817577'),
                                                mp.mpf('6.71109741781024871623979042860451191975405474907874992789716')))
out = [(mp.nstr(mu4, 150), '4'), (mp.nstr(ms, 150), mp.nstr(ns, 150))]
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, 'centres_hp.txt'), 'w') as f:
    for a, b in out:
        f.write(f"{a} {b}\n")
for name, (a, b) in zip(['nu4', 'star'], out):
    q1, e = qe(mp.mpf(a), mp.mpf(b))
    print(f"{name}: mu = {a[:40]}...  nu = {b[:40]}...  |q-1| = {mp.nstr(abs(q1), 3)}  |e| = {mp.nstr(abs(e), 3)}")
