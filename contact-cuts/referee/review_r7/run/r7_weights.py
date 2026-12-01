# Round 7, Gap S: constants of Lemma S4 (s = 2) for
#  (a) the exponential weight h = exp(Lam*tanh(mu*s/Lam)), s = ((z-t)^2 + A^2)^{1/2}, A = max(3 alpha/2, 1)  (referee F2 repair)
#  (b) the two-centred weight with a dense scan of the centre tau (referee F9): delta_X at eps = 1e-3 min(1,1/alpha)
# All sups are over dense grids; t = 0 w.l.o.g. for (a).
import numpy as np
from scipy.integrate import quad
def lemmaS4(al,dlogh,d2logh,argh,Ys,vs_strip):
    e1=max(np.abs(dlogh(Ys+1j*v)).max() for v in vs_strip)
    e2=0.0; w1=0.0; w1p=0.0
    for v in (al,-al):
        z=Ys+1j*v; L=dlogh(z); L2=d2logh(z)
        # m = 1/conj(h): m''/m = conj( (log h)'^2 - (log h)'' )  -> |.| = |L^2 - L2|
        e2=max(e2,np.abs(L**2-L2).max())
        w1=max(w1,np.abs(np.exp(2j*argh(z))-1).max()); w1p=max(w1p,np.abs(2*L.imag).max())
    c=4*al*e1/np.pi
    dh=(1/np.pi)*(quad(lambda a:(np.exp(c*a)-1)/np.sinh(a),0,80,limit=300)[0]
                  +quad(lambda a:(np.exp(c*a+2*al*e1)-1)/np.cosh(a),0,80,limit=300)[0])
    n2=w1+w1p+(2+e1)*(e2+2*e1)/(1-e1) if e1<1 else np.inf
    x2=(1+dh)*(1+2*e1)*n2
    return e1,e2,w1,w1p,dh,n2,x2
def expweight(al,mu,Lam):
    A=max(1.5*al,1.0)
    s=lambda z: np.sqrt(z**2+A**2)
    logh=lambda z: Lam*np.tanh(mu*s(z)/Lam)
    dlogh=lambda z: mu*(z/s(z))/np.cosh(mu*s(z)/Lam)**2
    def d2logh(z):
        sz=s(z); u=mu*sz/Lam; sech2=1/np.cosh(u)**2
        return mu*(A**2/sz**3)*sech2 - 2*(mu**2/Lam)*(z/sz)**2*sech2*np.tanh(u)
    argh=lambda z: logh(z).imag
    Ys=np.concatenate([np.linspace(-6*Lam/mu,6*Lam/mu,60001),np.linspace(-10,10,20001)])
    return lemmaS4(al,dlogh,d2logh,argh,Ys,np.linspace(-al,al,41)), logh
if __name__=="__main__":
    print("(a) exponential weight, A = max(3alpha/2,1)")
    for al in (0.05,0.25,0.5,1.0,2.0,4.0):
        for mu in (0.01,0.02,0.05,0.1):
            for Lam in (1.0,5.0,20.0):
                (e1,e2,w1,w1p,dh,n2,x2),logh=expweight(al,mu,Lam)
                # modulus check: min over y of log|h(y+i al)| - tanh(1) min(mu|y|,Lam)  (claimed >= 0)
                y=np.linspace(-8*Lam/mu,8*Lam/mu,40001)
                chk=min((logh(y+1j*v).real-np.tanh(1)*np.minimum(mu*np.abs(y),Lam)).min() for v in (al,-al,0.0))
                print(f"alpha={al:5.2f} mu={mu:5.3f} Lam={Lam:5.1f}: eps1={e1:.4f} eps2'={e2:.4f} |w-1|={w1:.4f} dh={dh:.4f} n2={n2:.4f} x2={x2:.4f}  modulus-check min={chk:+.2e}",flush=True)
