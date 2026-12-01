# Referee check of Lemma S4 / Cor S6 constants at s = 2 with a dense tau scan (the sup over tau is part of the claim).
# Same formulas as num/r6_S2constants.py, alpha as a parameter, eps2' = sup|h''/h| + 2 eps1^2.
import numpy as np
from scipy.integrate import quad
def logh(z,eps,tau): return 0.5*(np.log(1+eps**2*(z-tau)**2)-np.log(1+eps**2*z**2))
def dlogh(z,eps,tau): return eps**2*(z-tau)/(1+eps**2*(z-tau)**2)-eps**2*z/(1+eps**2*z**2)
def d2logh(z,eps,tau):
    f=lambda w: (1-eps**2*w**2)*eps**2/(1+eps**2*w**2)**2
    return f(z-tau)-f(z)
def consts(al,eps,taus):
    e1=e2=r=w1=w1p=0.0; argtau=None
    for tau in taus:
        Y=np.concatenate([np.linspace(-50/eps,50/eps,40001),tau+np.linspace(-5/eps,5/eps,4001)])
        for v in np.linspace(-al,al,11):
            z=Y+1j*v; m=np.abs(dlogh(z,eps,tau)).max()
            if m>e1: e1=m; argtau=tau
        for v in (al,-al):
            z=Y+1j*v; L=dlogh(z,eps,tau); L2=d2logh(z,eps,tau)
            e2=max(e2,np.abs(L2+L**2).max())
            rho=np.sqrt(1+eps**2*(Y-tau)**2)/np.sqrt(1+eps**2*Y**2)
            r=max(r,np.abs(np.exp(logh(z,eps,tau).real)/rho-1).max())
            ar=logh(z,eps,tau).imag
            w1=max(w1,np.abs(np.exp(2j*ar)-1).max()); w1p=max(w1p,np.abs(2*L.imag).max())
    e2p=e2+2*e1**2
    c=4*al*e1/np.pi
    dh=(1/(2*np.pi))*(quad(lambda a:(np.exp(c*a)-1)/np.sinh(a),0,60)[0]*2
                      +quad(lambda a:(np.exp(c*a+2*al*e1)-1)/np.cosh(a),0,60)[0]*2)
    n2=w1+w1p+(2+e1)*(e2p+2*e1)/(1-e1)
    x2=(1+dh)*(1+2*e1)*n2
    K2=8+25*np.pi
    dM=(4*al/np.pi)*eps*((np.exp(e1/eps)-1)*np.log(1+1/(16*al**2*eps**2))+2+(1+r)/(1-r)*K2)
    dM2=dM+2*e1*(1+dM)
    dP2=x2/(1-x2) if x2<1 else np.inf
    dX=(1+dP2)**2*(1+dM2)-1
    return dict(al=al,eps=eps,e1_over_eps=e1/eps,argtau_eps=argtau*eps,r=r,x2=x2,dM2=dM2,dP2=dP2,dX=dX)
if __name__=="__main__":
    for al in (0.05,0.3,1.0,3.0,10.0):
        eps=1e-3*min(1,1/al)
        old=(0.,3.,10.,30.,100.,1e3,1e4)
        dense=tuple(np.concatenate([np.array(old),np.linspace(0.2,6,59)/eps]))
        for lab,taus in (('author taus',old),('dense taus',dense)):
            c=consts(al,eps,taus)
            print(f"{lab:12s} "+" ".join(f"{k}={v:.4g}" for k,v in c.items()),flush=True)
