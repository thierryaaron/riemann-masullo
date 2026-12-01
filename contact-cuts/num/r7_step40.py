# Round 7, E15 extension: exact lambda'_K (cosh weight, s = 0, arb) on the step configuration at alpha*L = 40,
# heights in [-40, 40] (padding >= 36 beyond the cluster), clusters (-4,4), (-1,1), (-4,0).
import sys, numpy as np
sys.path.insert(0,'.')
import kl
al=1.0; Lf=40.0; h=2*np.pi/Lf; H=40.0
idx=np.arange(-int(H/h),int(H/h)+1); gam=(idx+0.5)*h
v=np.where(gam<0,0.5,-0.5); b=-v
lam=kl.Lam(al,gam,b=b,weight='cosh')
for (t1,t2) in ((-4.0,4.0),(-1.0,1.0),(-4.0,0.0)):
    K=[i for i,g in enumerate(gam) if t1<g<t2]
    lam.prepare(K)
    print(f"step aL=40 n={len(gam)} prec={lam.prec} cuts=({t1:+.1f},{t2:+.1f}) |K|={len(K)} lambda'={lam.lamK(K):.4f}",flush=True)
