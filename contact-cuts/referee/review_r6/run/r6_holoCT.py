# Round 6, Gap S: test of the holomorphic-weight Combes-Thomas lemma (Lemma S1 / Thm S2 in round6.md).
# Discretised H_s = L^2(w_cosh <x>^s dx) in x-space; element u(x).  Transform U(zeta)=int u e^{i zeta x}.
# Multiplication by a holomorphic h acts on boundary values U(y +- i alpha) via FFT.
# We compute, for random zero sets (interior, near-boundary, clustered):
#   d   = || H P'_s H^{-1} - P'_s ||_{H_s}
#   x   = || 1 - H H^{-*} ||_{H_s}     (bound: d <= x/(1-x) when x<1)
import numpy as np, sys
np.random.seed(1)
al=1.0
def setup(N=1024, X=32.0):
    x=np.linspace(-X,X,N,endpoint=False); dx=x[1]-x[0]
    return x,dx
def hmult_matrix(x,dx,s,hfun):
    # returns matrix of multiplication by h in coordinates v=u*sqrt(w)
    N=len(x); w=2*np.cosh(2*al*x)*(1+x**2)**(s/2); sw=np.sqrt(w)
    # boundary value on line +i alpha: F+(y)=sum u e^{-alpha x} e^{i y x} dx ; y grid dual
    y=np.fft.fftfreq(N,d=dx)*2*np.pi  # frequencies
    # F(y)= sum_x a(x) e^{i y x} dx  -> use ifft-like: a -> F via exp(+i y x)
    E=np.exp(1j*np.outer(y,x))*dx            # N x N  (F = E a)
    Einv=np.exp(-1j*np.outer(x,y))*(y[1]-y[0])/(2*np.pi)  # a = Einv F (approx inverse on periodic grid)
    hp=hfun(y+1j*al); hm=hfun(y-1j*al)
    Mp=Einv@(hp[:,None]*E)   # acts on a_+
    Mm=Einv@(hm[:,None]*E)
    # u -> a_+ = u e^{-al x}; a_- = u e^{al x}. new u from + line for x<0, from - line for x>=0
    ep=np.exp(-al*x); em=np.exp(al*x)
    Hp=(1/ep)[:,None]*Mp*ep[None,:]
    Hm=(1/em)[:,None]*Mm*em[None,:]
    H=np.where((x<0)[:,None],Hp,Hm)
    return sw[:,None]*H/sw[None,:], w
def riesz(x,dx,w,zeros):
    # v_k = r_k sqrt(w), r_k = e^{conj(rho) x}/w, rho=b+i gamma ; ev_k(u)=sum u e^{rho x} dx
    cols=[]
    for (b,g) in zeros:
        r=np.exp((b-1j*g)*x)/w
        cols.append(r*np.sqrt(w)*np.sqrt(dx))
    return np.array(cols).T
def proj(R):
    Q,_=np.linalg.qr(R); return Q@Q.conj().T
_cache={}
def run(s,hfun,zeros,label,key=None):
    x,dx=setup()
    if key not in _cache:
        Hv,w=hmult_matrix(x,dx,s,hfun); Hi=np.linalg.inv(Hv)
        Ns=np.eye(len(x))-Hv@Hi.conj().T
        _cache.clear(); _cache[key]=(Hv,w,Hi,Ns,np.linalg.norm(Ns,2))
    Hv,w,Hi,Ns,xx=_cache[key]
    R=riesz(x,dx,w,zeros)
    P=proj(R)
    d=np.linalg.norm(Hv@P@Hi-P,2)
    # also the sharper quantity ||(1-HH^{-*})P'|| (X restricted to Theta^perp... here (1-G)=P')
    xr=np.linalg.norm(Ns@P,2)
    print(f"{label:28s} s={s} n={len(zeros):3d}  d={d:.4f}  x={xx:.4f}  x/(1-x)={xx/(1-xx) if xx<1 else float('inf'):.4f}  xP={xr:.4f}",flush=True)
def h2c(eps,tau):
    return lambda z: np.sqrt((1+eps**2*(z-tau)**2)/(1+eps**2*z**2))
def hexp(mu,t,L=8.0,a=1.5):
    return lambda z: np.exp(L*np.tanh(mu*np.sqrt((z-t)**2+a**2)/L))
if __name__=="__main__":
    configs={}
    g=np.sort(np.random.uniform(-15,15,25)); configs['interior random']=[(np.random.uniform(-0.7,0.7),gg) for gg in g]
    g=np.sort(np.random.uniform(-15,15,25)); configs['near-boundary (depth .02-.1)']=[(np.random.choice([-1,1])*(al-np.random.uniform(0.02,0.1)),gg) for gg in g]
    configs['tight cluster']=[(0.3*np.cos(k),0.05*k) for k in range(12)]
    for s in [0,2,3.5]:
        for lab,hf in [('2c eps=.05 tau=10',h2c(0.05,10.0)),('2c eps=.15 tau=10',h2c(0.15,10.0)),('exp mu=.1 t=0',hexp(0.1,0.0)),('exp mu=.25 t=0',hexp(0.25,0.0))]:
            for name,z in configs.items():
                run(s,hf,z,name+' | '+lab,key=(s,lab))
