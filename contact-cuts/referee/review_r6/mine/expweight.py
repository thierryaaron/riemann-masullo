# Referee check of the exponential weight h(z) = exp(Lam tanh(mu sqrt((z-t)^2+a^2)/Lam)), a = 3 alpha/2 (round6 §1.6).
# (1) Is log|h(y +- i alpha)| = min(mu|y-t|, Lam) + O(mu alpha)?
# (2) eps1 = sup|h'/h| on the closed strip, eps2 = sup|h''/h| on dS, sup|omega-1|, and the Lemma S4 bound
#     n2 = sup|w-1| + sup|w'| + (2+e1)(e2'+2e1)/(1-e1)  for small alpha with mu = c0 = 0.1 (the "min(1,1/alpha)" rate).
import numpy as np
def logh(z,mu,t,Lam,a):
    s=np.sqrt((z-t)**2+a**2)          # principal branch; Re((z-t)^2+a^2)>0 on the strip
    return Lam*np.tanh(mu*s/Lam)
def derivs(z,mu,t,Lam,a):
    s=np.sqrt((z-t)**2+a**2); sp=(z-t)/s; spp=a**2/s**3
    u=mu*s/Lam; T=np.tanh(u); S2=1-T**2
    L1=mu*S2*sp                         # (log h)'
    L2=mu*S2*spp-2*mu**2/Lam*S2*T*sp**2 # (log h)''
    return L1,L2
print("(1) modulus on dS:  max over y of [log|h| - min(mu|y-t|,Lam)] and min of the same, alpha=1, mu=0.1")
for Lam in (1.0,5.0,20.0,50.0):
    y=np.linspace(-2000,2000,400001)
    for al in (1.0,):
        a=1.5*al; z=y+1j*al
        d=logh(z,0.1,0.0,Lam,a).real-np.minimum(0.1*np.abs(y),Lam)
        print(f"   Lam={Lam:5.1f}: max diff={d.max():+.3f}  min diff={d.min():+.3f}  (claim: |diff| = O(mu alpha) = O(0.1))")
print("(2) eps1, eps2, n2 at mu=0.1 (alpha<1: claimed rate mu ~ min(1,1/alpha) = const), Lam=10")
for al in (1.0,0.5,0.25,0.1,0.05):
    mu=0.1; Lam=10.0
    for a in (1.5*al, max(1.5*al,1.0)):
        y=np.linspace(-200,200,400001)
        e1=0; e2=0; w1=0; w1p=0
        for v in np.linspace(-al,al,21):
            L1,L2=derivs(y+1j*v,mu,0.0,Lam,a); e1=max(e1,np.abs(L1).max())
        for v in (al,-al):
            z=y+1j*v; L1,L2=derivs(z,mu,0.0,Lam,a)
            e2=max(e2,np.abs(L2+L1**2).max())
            ar=logh(z,mu,0.0,Lam,a).imag
            w1=max(w1,np.abs(np.exp(2j*ar)-1).max()); w1p=max(w1p,np.abs(2*L1.imag).max())
        e2p=e2+2*e1**2
        n2=w1+w1p+(2+e1)*(e2p+2*e1)/(1-e1)
        print(f"   alpha={al:5.2f} a={a:5.3f}: eps1={e1:.4f} eps2={e2:.4f} sup|w-1|={w1:.4f} sup|w'|={w1p:.4f}  n2={n2:.3f}")
