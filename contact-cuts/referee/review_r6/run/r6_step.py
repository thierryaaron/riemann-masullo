# Round 6, Gap O: exact lambda'_K (cosh weight, s = 0) for configurations where the local valley line
# of the potential changes inside a cluster ("step"), against the line-c drops D_c at the cuts.
# Convention (kl.py): zero rho = b + i gamma, zeta = gamma - i b, so Im zeta = v  <->  b = -v.
import sys, numpy as np
sys.path.insert(0,'.')
import kl
al=1.0
def line_drop(P,t,c):
    vs=np.linspace(-0.999,0.999,1999)*al
    col=np.array([kl.logabs_b([t],v,P.g,P.b,al)[0] for v in vs])
    return kl.logabs_b([t],c,P.g,P.b,al)[0]-col.min(), vs[col.argmin()]
def run(name,gam,v,cuts_list,Lfac):
    b=-np.asarray(v)
    lam=kl.Lam(al,gam,b=b,weight='cosh')
    P=kl.Pot(gam,al,b=b)
    for (t1,t2) in cuts_list:
        K=[i for i,g in enumerate(gam) if t1<g<t2]
        lam.prepare(K)
        l=lam.lamK(K)
        ds=[]
        for c in (0.5,0.0,-0.5):
            ds.append((line_drop(P,t1,c)[0],line_drop(P,t2,c)[0]))
        print(f"{name:10s} aL={Lfac:4.0f} cuts=({t1:7.3f},{t2:7.3f}) |K|={len(K):3d} lambda'={l:.4f}  "
              +"  ".join(f"D_{c:+.1f}=({a:5.2f},{bb:5.2f})" for c,(a,bb) in zip((0.5,0.0,-0.5),ds)),flush=True)
if __name__=="__main__":
    for Lfac in (20.0,30.0):
        h=2*np.pi/Lfac; H=34.0
        idx=np.arange(-int(H/h),int(H/h)+1); gam=(idx+0.5)*h   # heights avoid 0
        # A: step at 0
        v=np.where(gam<0,0.5,-0.5)
        cuts=[(-8*h-1e-9+0*h,8*h),(-8*h,-1e-9),(1e-9,8*h),(-3*h,3*h)]
        cuts=[(np.floor(t/h)*h+1e-9 if t!=0 else t, np.floor(u/h)*h+1e-9) for (t,u) in cuts]
        run('step',gam,v,[(-4.0,4.0),(-4.0,0.0),(0.0,4.0),(-1.0,1.0)],Lfac)
        # B: alternating blocks of length 1
        v=np.where(np.floor(gam)%2==0,0.5,-0.5)
        run('blocks1',gam,v,[(-4.0,4.0),(-3.5,3.5),(-4.25,3.75)],Lfac)
        # C: random v in (-0.9,0.9)
        rng=np.random.default_rng(7); v=rng.uniform(-0.9,0.9,len(gam))
        run('randv',gam,v,[(-4.0+h/2*0,4.0),(-3.3,3.6),(-5.1,2.2)],Lfac)
