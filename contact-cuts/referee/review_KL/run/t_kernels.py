import mpmath as mp, numpy as np
from kl import kernel, acb, arb, ctx
ctx.prec = 120
a = 0.7
for weight in ['max','cosh','max2']:
    for which in ['G','E']:
        for z in [complex(0,0.3), complex(0.2,1.7), complex(-0.4,-2.5)]:
            val = kernel(acb(z.real, z.imag), a, which, weight)
            def m(x):
                if weight=='max': w = mp.e**(2*a*abs(x))
                elif weight=='cosh': w = 2*mp.cosh(2*a*x)
                else: w = mp.e**(2*a*abs(x))*(1+x*x)
                f = 1/w if which=='G' else mp.e**(-8*a*abs(x))/w
                return mp.e**(mp.mpc(z)*x)*f
            ref = mp.quad(m, [-mp.inf, 0, mp.inf])
            print(weight, which, z, complex(float(val.real.mid()), float(val.imag.mid())), complex(ref))
