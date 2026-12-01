"""Sobolev weights w = e^{2a|x|} <x>^s for s = 2, 3, 4 (max weight), with zeros allowed on the strip boundary
(|b| = alpha).  Kernel int e^{zx} m(x) dx = F_s(r - z) + F_s(r + z), r = 2a (Gram) or 10a (M_e Gram),
F_s(p) = int_0^inf e^{-px} <x>^{-s} dx  (closed forms checked against quadrature)."""
import numpy as np, mpmath as mp
import kl
from kl import arb, acb, ctx

def _G(p):  return p.ci()*p.sin() - (p.si() - acb.pi()/2)*p.cos()
def F_s(p, s):
    if p == 0:
        return {2: acb.pi()/2, 3: acb(1), 4: acb.pi()/4}[s]
    if s == 2: return _G(p)
    if s == 4: return (_G(p) - p*(p.ci()*p.cos() + (p.si() - acb.pi()/2)*p.sin()))/2
    if s == 3:
        mp.mp.prec = ctx.prec + 20
        q = mp.mpc(p.real.mid().str(radius=False, more=True) if False else str(p.real.mid()).split(' ')[0].strip('[]'),
                   str(p.imag.mid()).split(' ')[0].strip('[]'))
        v = q*(mp.pi/2)*(mp.struveh(1, q) - mp.bessely(1, q)) - q
        return acb(arb(mp.nstr(v.real, int(ctx.prec/3.3))), arb(mp.nstr(v.imag, int(ctx.prec/3.3))))
    raise ValueError(s)

_orig = kl.kernel
def kernel(z, alpha, which, weight):
    if weight.startswith('maxs'):
        s = int(weight[4:]); a = arb(alpha); r = 2*a if which == 'G' else 10*a
        return F_s(r - z, s) + F_s(r + z, s)
    return _orig(z, alpha, which, weight)
kl.kernel = kernel
