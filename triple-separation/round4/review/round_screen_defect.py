"""Referee [N]: the screen actually used by round 4's fix_family.py at nu = NUS (29 digits): its mu string
(30 significant digits of the mpmath root) and the resulting defects q - 1 and e."""
import mpmath as mp, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inversion_check import q_e
mp.mp.dps = 40
nu29 = mp.mpf('6.7110974178102487162397904286')
def qd(m, n): return q_e(m, n)[0]
mu = mp.findroot(lambda m: qd(m, nu29) - 1, 1.45)
mu30 = mp.nstr(mu, 30)
print("round-4 strings: mu =", mu30, " nu =", mp.nstr(nu29, 30))
mp.mp.dps = 80
q, e = q_e(mp.mpf(mu30), mp.mpf('6.7110974178102487162397904286'))
print("q - 1 =", mp.nstr(q - 1, 5), "   e =", mp.nstr(e, 5))
star_mu = mp.mpf('1.44777129516704947243179155886993675485252819730340427817577')
print("mu30 - mu* =", mp.nstr(mp.mpf(mu30) - star_mu, 5))
