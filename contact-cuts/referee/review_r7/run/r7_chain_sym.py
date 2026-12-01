# Round 7, E17'' : the chain test of r7_chain.py on configurations that satisfy (Z1) and (Z2) with a = 1/2
# (zeros in |Im zeta| <= 1/2, symmetric about Im zeta = 0 at each height), alpha = 1, total density L/2pi.
#   sym-rand : pairs at +-v, v ~ U(0, 1/2), pair spacing 2h (jittered)
#   sym-step : pairs at +-1/2 for gamma < 0, double zeros on Im zeta = 0 for gamma >= 0
#   sym-blocks: pairs at +-1/2 on blocks of length 1, double zeros at 0 on the others
import numpy as np, sys
sys.path.insert(0,'.')
import r6_curves as RC, r7_chain as CH
def config(name,Lf,H=60,seed=0):
    h=2*np.pi/Lf; rng=np.random.default_rng(seed)
    g=(np.arange(-int(H/(2*h)),int(H/(2*h))+1)+0.5)*2*h
    if name=='sym-rand':
        g=g+rng.uniform(-0.3,0.3,len(g))*h; v=rng.uniform(0,0.5,len(g))
    elif name=='sym-step': v=np.where(g<0,0.5,0.0)
    elif name=='sym-blocks': v=np.where(np.floor(g)%2==0,0.5,0.0)
    gam=np.concatenate([g,g]); vz=np.concatenate([v,-v]); o=np.argsort(gam)
    return gam[o],vz[o]
RC.config=config; CH.config=config
if __name__=="__main__":
    for Lf in [float(a) for a in sys.argv[1:]] or (40.,80.,160.):
        for name in ('sym-rand','sym-step','sym-blocks'):
            CH.run(name,Lf)
