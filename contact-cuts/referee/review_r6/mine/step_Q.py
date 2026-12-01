# Referee: the averaged drop Q_c (write-up §3.2) and the full Theorem 3.4 bound A0(c)+A1(c,k)(Q1+Q2)
# on the step configuration of E15/Prop O3, versus the sup-drop e^D the round compares with.
# alpha = 1, kappa = 0.6.  zeta = gamma + i v, v = +1/2 for gamma < 0 and -1/2 for gamma >= 0.
import sys, numpy as np
from scipy.integrate import quad
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'run'))
import kl
al=1.0; kap=0.6
def Jk(th):
    s2=np.sin(np.pi*th/4)**2
    f=lambda a: np.exp((8*kap/np.pi)*a)/(np.sinh(a)**2+s2)
    v=2*(quad(f,0,1,points=[0.0],limit=200)[0]+quad(f,1,40,limit=200)[0])
    return np.sqrt(np.pi/4*v)
def W(th,c): return np.cos(np.pi*th/2)**-0.5*Jk(th-c/al)
def c1(sig): return 2*quad(lambda a:(np.sinh(a)**2+sig**2)**-0.5,0,60,limit=200)[0]
def Mr(r): return ((1+r)/(1-r))**((1+r)/2)*(1-r)/2
def A0(c): return np.sqrt(2*Mr(abs(c)/al))+max(c1(np.sin(np.pi*(al-c)/(4*al))),c1(np.sin(np.pi*(al+c)/(4*al))))/np.pi
def intW(c,g=lambda th:1.0):
    pts=sorted(set([-1.0,c/al,1.0]))
    tot=0.0
    for a,b in zip(pts[:-1],pts[1:]):
        # theta = a + (b-a) * (1-cos(pi u))/2 clusters nodes at both ends of each piece
        tot+=quad(lambda u: W(a+(b-a)*(1-np.cos(np.pi*u))/2,c)*g(a+(b-a)*(1-np.cos(np.pi*u))/2)*(b-a)*np.pi*np.sin(np.pi*u)/2,0,1,limit=400)[0]
    return tot
def A1(c): return intW(c)/(2*np.pi**1.5)*(np.pi/4)**0.5
def config(Lf,H=60.0):
    h=2*np.pi/Lf; idx=np.arange(-int(H/h),int(H/h)+1); g=(idx+0.5)*h
    v=np.where(g<0,0.5,-0.5); return g,-v   # kl convention b = -v
def Qc(g,b,t,c):
    y=np.linspace(-40,40,80001)
    Phic=np.concatenate([kl.logabs_b(y[i:i+2000],c,g,b,al) for i in range(0,len(y),2000)])
    Phit=np.max(Phic-(kap/al)*np.abs(y-t))
    E=lambda th: np.exp(Phit-kl.logabs_b([t],al*th,g,b,al)[0])
    q=Phit-min(kl.logabs_b([t],al*th,g,b,al)[0] for th in np.linspace(-0.999,0.999,3997))
    return intW(c,E)/intW(c), q
if __name__=="__main__":
    cs=(0.5,0.25,0.0,-0.25,-0.5)
    A={c:(A0(c),A1(c)) for c in cs}
    print("A0, A1(c,0.6):",{c:(round(a,4),round(b,4)) for c,(a,b) in A.items()},flush=True)
    for Lf in [float(a) for a in sys.argv[1:]] or (30.0,40.0,80.0,160.0):
        g,b=config(Lf)
        for (t1,t2) in ((-4.0,4.0),(-1.0,1.0)):
            best=None
            for c in cs:
                Q1,q1=Qc(g,b,t1,c); Q2,q2=Qc(g,b,t2,c)
                bound=A[c][0]+A[c][1]*(Q1+Q2)
                if best is None or bound<best[0]: best=(bound,c,Q1,Q2,q1,q2)
            bd,c,Q1,Q2,q1,q2=best
            print(f"aL={Lf:5.0f} cuts=({t1:+.1f},{t2:+.1f}): best line c={c:+.2f}  Q=({Q1:.3g},{Q2:.3g})  q=({q1:.2f},{q2:.2f})  e^q=({np.exp(q1):.3g},{np.exp(q2):.3g})  Thm3.4 bound={bd:.4g}",flush=True)
