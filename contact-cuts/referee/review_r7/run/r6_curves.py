# Round 6, Gap O: drops at contact cuts on horizontal lines versus on a valley-following curve.
# Potential only (Phi = log|B|), alpha = 1, kappa = 0.6.  zeta = gamma + i v  (v = Im zeta).
# For each cluster = pair of consecutive windows [y_j-2, y_j+2], [y_{j+1}-2, y_{j+1}+2]:
#   lines : min_c max_{i=j,j+1} min_{t contact cut of Phi_c in window i} q_c(t)
#   curve : max_{i} min_{t contact cut of Phi_l in window i} q_l(t), one global curve l = graph(phi).
# q(t) = sup_y [Phi_l(y) - kappa|y-t|] - min_v Phi(t+iv)  (sup-drop of section 3.2, measured on l).
import numpy as np, sys
al=1.0; kap=0.6
def logabs(y,v,gam,vz):
    # sum_m log|b_m(y+iv)|, zero zeta_m = gam_m + i vz_m ; v may be array same shape as y
    X=np.pi*(y[:,None]-gam[None,:])/(4*al)
    s2=np.sinh(np.clip(X,-300,300))**2
    vv=np.broadcast_to(np.asarray(v,float),y.shape)[:,None]
    num=s2+np.sin(np.pi*(vv-vz[None,:])/(4*al))**2
    den=s2+np.cos(np.pi*(vv+vz[None,:])/(4*al))**2
    with np.errstate(divide='ignore'):
        return 0.5*(np.log(num)-np.log(den)).sum(1)
def config(name,Lf,H=60,seed=0):
    h=2*np.pi/Lf; rng=np.random.default_rng(seed)
    gam=(np.arange(-int(H/h),int(H/h)+1)+0.5)*h
    if name=='step': vz=np.where(gam<0,0.5,-0.5)
    elif name=='blocks1': vz=np.where(np.floor(gam)%2==0,0.5,-0.5)
    elif name=='blocks4': vz=np.where(np.floor(gam/4)%2==0,0.6,-0.6)
    elif name=='randv': vz=rng.uniform(-0.9,0.9,len(gam)); gam=gam+rng.uniform(-0.3,0.3,len(gam))*h
    elif name=='pm-rand': vz=rng.choice([-0.6,0.6],len(gam)); gam=gam+rng.uniform(-0.3,0.3,len(gam))*h
    elif name=='ramp': vz=0.8*np.sin(gam/3.0)
    return np.sort(gam),vz[np.argsort(gam)] if name in('randv','pm-rand') else vz
def run(name,Lf):
    gam,vz=config(name,Lf)
    y=np.arange(-30,30,0.004); V=np.linspace(-0.98,0.98,99)
    PH=np.array([logabs(y,v,gam,vz) for v in V])      # (nv, ny)
    vmin=PH.min(0)
    # valley curve: argmin over v of horizontally smoothed potential, then smoothed
    w=int(0.5/0.004); ker=np.exp(-0.5*(np.arange(-3*w,3*w+1)/w)**2); ker/=ker.sum()
    PHf=np.where(np.isfinite(PH),PH,-50)
    PS=np.array([np.convolve(r,ker,'same') for r in PHf])
    phi=V[PS.argmin(0)]; phi=np.convolve(phi,ker,'same'); phi=np.clip(phi,-0.9,0.9)
    lip=np.abs(np.diff(phi)).max()/0.004
    def cuts(Phl):
        # all kappa-contact points of Phl whose abscissa lies in [-18,18]
        T=set()
        for t0 in np.arange(-25,25,0.25):
            T.add(int(np.argmax(Phl-kap*np.abs(y-t0))))
        out=[]
        for t in sorted(T):
            if -18<y[t]<18:
                env=np.max(Phl-kap*np.abs(y-y[t]))
                out.append((y[t],env-vmin[t]))
        return out
    cs=np.linspace(-0.8,0.8,17)
    best=None
    for c in cs:
        cl=cuts(logabs(y,c,gam,vz))
        m=max(q for _,q in cl)
        if best is None or m<best[0]: best=(m,c,len(cl))
    cc=cuts(logabs(y,phi,gam,vz))
    qs=np.array([q for _,q in cc])
    def winbest(cl):
        out=[]
        for a in range(-16,16,8):
            v=[q for (yy,q) in cl if a<=yy<a+8]
            out.append(min(v) if v else np.inf)
        return max(out)
    cl_best=min(winbest(cuts(logabs(y,c,gam,vz))) for c in cs)
    print(f"   [per-window(8) best cut, worst window]: best line {cl_best:6.2f}  curve {winbest(cc):6.2f}")
    print(f"{name:8s} aL={Lf:4.0f} Lip(phi)={lip:5.2f} | best single line c={best[1]:+.1f}: #cuts={best[2]:3d} max q={best[0]:6.2f} | curve: #cuts={len(cc):3d} max q={qs.max():6.2f} median q={np.median(qs):5.2f}",flush=True)
if __name__=="__main__":
    import sys
    Ls=[float(a) for a in sys.argv[1:]] or [40.,80.,160.]
    for Lf in Ls:
        for name in ('step','blocks1','blocks4','ramp','randv','pm-rand'):
            run(name,Lf)
