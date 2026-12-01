# Round 6, Gap S: explicit constants of Lemma S3 (s = 2) for the holomorphic two-centred weight
#   h(z) = sqrt((1+eps^2 (z-tau)^2)/(1+eps^2 z^2)),  alpha = 1 (everything scale-free in alpha*eps).
# eps1 = sup_strip |h'/h|, eps2 = sup_dS |h''/h|, r = sup_dS ||h|/rho - 1|, w1 = sup_dS|omega-1|, w1p = sup_dS|omega'|,
# delta_h (Schur bound for hP+h^{-1}-P+), n2, x2 = (1+delta_h)(1+2eps1) n2  (bound for ||1-HH^{-*}||_{H_2}),
# deltaM_h (Lemma 5.3 analogue), and the Neumann-series quantity of Lemma 5.4(3) at order 2.
import numpy as np
from scipy.integrate import quad
al=1.0
def logh(z,eps,tau): return 0.5*(np.log(1+eps**2*(z-tau)**2)-np.log(1+eps**2*z**2))
def dlogh(z,eps,tau): return eps**2*(z-tau)/(1+eps**2*(z-tau)**2)-eps**2*z/(1+eps**2*z**2)
def d2logh(z,eps,tau):
    f=lambda w: (1-eps**2*w**2)*eps**2/(1+eps**2*w**2)**2
    return f(z-tau)-f(z)
def consts(eps,taus=(0.,3.,10.,30.,100.,1e3,1e4)):
    e1=e2=r=w1=w1p=0.0
    for tau in taus:
        Y=np.concatenate([np.linspace(-50/eps,50/eps,200001),tau+np.linspace(-5/eps,5/eps,20001)])
        for v in np.linspace(-al,al,21):
            z=Y+1j*v; e1=max(e1,np.abs(dlogh(z,eps,tau)).max())
        for v in (al,-al):
            z=Y+1j*v; L=dlogh(z,eps,tau); L2=d2logh(z,eps,tau)
            e2=max(e2,np.abs(L2+L**2).max())
            rho=np.sqrt(1+eps**2*(Y-tau)**2)/np.sqrt(1+eps**2*Y**2)
            r=max(r,np.abs(np.exp(logh(z,eps,tau).real)/rho-1).max())
            ar=logh(z,eps,tau).imag
            w1=max(w1,np.abs(np.exp(2j*ar)-1).max()); w1p=max(w1p,np.abs(2*L.imag).max())
    c=4*al*e1/np.pi
    dh=(1/(2*np.pi))*(quad(lambda a:(np.exp(c*a)-1)/np.sinh(a),0,60)[0]*2
                      +quad(lambda a:(np.exp(c*a+2*al*e1)-1)/np.cosh(a),0,60)[0]*2)
    n2=w1+w1p+(2+e1)*(e2+2*e1)/(1-e1)
    x2=(1+dh)*(1+2*e1)*n2
    K2=8+25*np.pi
    dM=(4*al/np.pi)*eps*((np.exp(e1/eps)-1)*np.log(1+1/(16*al**2*eps**2))+2+(1+r)/(1-r)*K2)
    dM2=dM+2*e1*(1+dM)          # ||h Me h^-1 - Me||_{L^2_2}
    dP2=x2/(1-x2) if x2<1 else np.inf   # ||H P'_2 H^-1 - P'_2||_{H_2}
    dX=(1+dP2)**2*(1+dM2)-1
    return dict(eps=eps,e1=e1,e2=e2,r=r,w1=w1,w1p=w1p,dh=dh,n2=n2,x2=x2,dM2=dM2,dP2=dP2,dX=dX)
if __name__=="__main__":
    for eps in (0.05,0.15,1e-2,3e-3,1.72e-3,1e-3,5e-4):
        c=consts(eps)
        print(" ".join(f"{k}={v:.4g}" for k,v in c.items()),flush=True)
