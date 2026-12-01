# Round 7, E15 redone with the averaged drop Q (write-up sec. 3.2) and the full Theorem 3.4 bound
#   A0(c) + A1(c,0.6)(Q1+Q2), best of c in {0, +-0.25, +-0.5} per cluster, against the exact lambda' of E15.
# Formulas for J_kappa, W_c, A0, A1 follow write-up sec. 3.2 (same as the referee's step_Q.py, re-implemented here).
import sys, numpy as np
from scipy.integrate import quad
sys.path.insert(0,'.')
import kl
al=1.0; kap=0.6
def Jk(th):
    s2=np.sin(np.pi*th/4)**2
    f=lambda a: np.exp((8*kap/np.pi)*a)/(np.sinh(a)**2+s2)
    return np.sqrt(np.pi/4*2*(quad(f,0,1,points=[0.0],limit=200)[0]+quad(f,1,40,limit=200)[0]))
def W(th,c): return np.cos(np.pi*th/2)**-0.5*Jk(th-c/al)
def c1(sig): return 2*quad(lambda a:(np.sinh(a)**2+sig**2)**-0.5,0,60,limit=200)[0]
def Mr(r): return ((1+r)/(1-r))**((1+r)/2)*(1-r)/2
def A0(c): return np.sqrt(2*Mr(abs(c)/al))+max(c1(np.sin(np.pi*(al-c)/(4*al))),c1(np.sin(np.pi*(al+c)/(4*al))))/np.pi
_nodes={}
def nodes(c,n=160):
    # piecewise Gauss-Legendre in u with theta = a+(b-a)(1-cos(pi u))/2 (clusters at the singular points -1, c, 1)
    if c in _nodes: return _nodes[c]
    pts=sorted(set([-1.0,c/al,1.0])); X=[]; Wt=[]
    u,wu=np.polynomial.legendre.leggauss(n); u=(u+1)/2; wu=wu/2
    for a,b in zip(pts[:-1],pts[1:]):
        th=a+(b-a)*(1-np.cos(np.pi*u))/2; jac=(b-a)*np.pi*np.sin(np.pi*u)/2
        X.append(th); Wt.append(wu*jac*np.array([W(t,c) for t in th]))
    _nodes[c]=(np.concatenate(X),np.concatenate(Wt)); return _nodes[c]
def A1(c): th,w=nodes(c); return w.sum()/(2*np.pi**1.5)*(np.pi/4)**0.5
def Qq(g,b,t,c):
    y=np.linspace(t-40,t+40,40001)
    Phic=np.concatenate([kl.logabs_b(y[i:i+2000],c,g,b,al) for i in range(0,len(y),2000)])
    Phit=np.max(Phic-(kap/al)*np.abs(y-t))
    th,w=nodes(c)
    ph=np.array([kl.logabs_b([t],al*x,g,b,al)[0] for x in th])
    Q=(w*np.exp(Phit-ph)).sum()/w.sum()
    vv=np.linspace(-0.999,0.999,3997); q=Phit-min(kl.logabs_b([t],al*x,g,b,al)[0] for x in vv)
    return Q,q
def configs(Lf,H=34.0):
    h=2*np.pi/Lf; idx=np.arange(-int(H/h),int(H/h)+1); gam=(idx+0.5)*h
    out={'step':np.where(gam<0,0.5,-0.5),'blocks1':np.where(np.floor(gam)%2==0,0.5,-0.5)}
    rng=np.random.default_rng(7); out['randv']=rng.uniform(-0.9,0.9,len(gam))
    return gam,out
CUTS={'step':[(-4.0,4.0),(-4.0,0.0),(0.0,4.0),(-1.0,1.0)],'blocks1':[(-4.0,4.0),(-3.5,3.5),(-4.25,3.75)],'randv':[(-4.0,4.0),(-3.3,3.6),(-5.1,2.2)]}
if __name__=="__main__":
    cs=(0.5,0.25,0.0,-0.25,-0.5); A={c:(A0(c),A1(c)) for c in cs}
    print("A0, A1(c,0.6):",{c:(round(a,4),round(bb,4)) for c,(a,bb) in A.items()},flush=True)
    for Lf in (20.0,30.0):
        gam,cf=configs(Lf)
        for name,v in cf.items():
            b=-v
            for (t1,t2) in CUTS[name]:
                best=None
                for c in cs:
                    Q1,q1=Qq(gam,b,t1,c); Q2,q2=Qq(gam,b,t2,c); bd=A[c][0]+A[c][1]*(Q1+Q2)
                    if best is None or bd<best[0]: best=(bd,c,Q1,Q2,q1,q2)
                bd,c,Q1,Q2,q1,q2=best
                print(f"{name:8s} aL={Lf:3.0f} cuts=({t1:+.2f},{t2:+.2f}) best c={c:+.2f}: Q=({Q1:.3g},{Q2:.3g}) e^q=({np.exp(q1):.3g},{np.exp(q2):.3g}) Thm3.4 bound={bd:.4g}",flush=True)
