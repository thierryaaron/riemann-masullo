# Round 7: faithful y-space test of Lemma S4 (s = 2).  Periodic model (cylinder of period P), two boundary lines,
# discrete Fourier variable xi_k = 2 pi k / P.  P+ = pointwise 2x2 symbol [[e^{-2a xi},1],[1,e^{2a xi}]]/(2cosh 2a xi),
# J = <xi>.  Weights are made periodic by composing with m(z) = (P/pi) sin(pi z / P) (holomorphic, period P... up to sign:
# m(z+P) = -m(z); we use m(z) = (P/2pi) sin(2 pi z / P) instead, which has period P).
# Inputs are restricted to Fourier modes |xi| <= XICUT (= 8, Nyquist 20): products with the slowly varying h then do not alias,
# so the discrete operators agree with the continuum ones on these inputs and the measured norms are lower bounds.
# Measured (operator 2-norms on the discretised L^2_2):  A1 = ||h P+ h^-1||, A2 = ||N_h||, A3 = ||h P+ h^-1 N_h||.
# Lemma S4 bounds (sups over the grid):  B1 = (1+dh)(1+2 eps1),  B2 = n2,  B3 = x2 = B1*B2.
import numpy as np
from scipy.integrate import quad
al=1.0
XICUT=8.0
def setup(P,N):
    y=np.arange(N)*(P/N)-P/2; xi=2*np.pi*np.fft.fftfreq(N,d=P/N)
    return y,xi
def per(z,P): return (P/(2*np.pi))*np.sin(2*np.pi*z/P)
def logh_2c(eps,tau,P):
    return lambda z: 0.5*(np.log(1+eps**2*(per(z,P)-tau)**2)-np.log(1+eps**2*per(z,P)**2))
def logh_exp(mu,Lam,P,t=0.0):
    A=max(1.5*al,1.0)
    return lambda z: Lam*np.tanh(mu*np.sqrt((per(z,P)-t)**2+A**2)/Lam)
def ops(y,xi,lh,s=2):
    N=len(y)
    F=np.fft.fft(np.eye(N),axis=0); Fi=np.linalg.inv(F)
    e=np.exp(-2*al*np.abs(xi)); den=1+e**2
    # symbol entries (stable form)
    p11=np.where(xi>=0,e**2,1.0)/den; p22=np.where(xi>=0,1.0,e**2)/den; p12=e/den
    def blk(d): return np.diag(d)
    Pp=np.block([[Fi@blk(p11)@F,Fi@blk(p12)@F],[Fi@blk(p12)@F,Fi@blk(p22)@F]])
    J=np.kron(np.eye(2),Fi@np.diag(np.sqrt(1+xi**2))@F); Ji=np.kron(np.eye(2),Fi@np.diag(1/np.sqrt(1+xi**2))@F)
    Js=np.kron(np.eye(2),Fi@np.diag((1+xi**2)**(s/2))@F); Jsi=np.kron(np.eye(2),Fi@np.diag((1+xi**2)**(-s/2))@F)
    hp=np.exp(lh(y+1j*al)); hm=np.exp(lh(y-1j*al)); h=np.concatenate([hp,hm])
    H=np.diag(h); Hi=np.diag(1/h); Hbi=np.diag(1/np.conj(h))
    T1=H@Pp@Hi
    Nh=H@Jsi@Hbi@Js-np.eye(2*N)
    # input restricted to |xi| <= xicut (no aliasing for slowly varying h); output measured in full L^2_2.
    keep=np.abs(xi)<=XICUT
    Q=np.kron(np.eye(2),Fi[:,keep])          # columns: Fourier modes |xi|<=xicut on each line
    Qn=Q/np.linalg.norm(Q,axis=0)            # orthonormal (DFT columns are orthogonal)
    A1=np.linalg.norm(J@T1@Ji@Qn,2); A2=np.linalg.norm(J@Nh@Ji@Qn,2); A3=np.linalg.norm(J@T1@Nh@Ji@Qn,2)
    return A1,A2,A3
def bounds(y,lh):
    dy=y[1]-y[0]; e1=0.0; e2=0.0; w1=0.0; w1p=0.0
    for v in np.linspace(-al,al,21):
        L=np.gradient(lh(y+1j*v),dy); e1=max(e1,np.abs(L).max())
    for v in (al,-al):
        f=lh(y+1j*v); L=np.gradient(f,dy); L2=np.gradient(L,dy)
        e2=max(e2,np.abs(L**2-L2).max()); w1=max(w1,np.abs(np.exp(2j*f.imag)-1).max()); w1p=max(w1p,np.abs(2*L.imag).max())
    c=4*al*e1/np.pi
    dh=(1/np.pi)*(quad(lambda a:(np.exp(c*a)-1)/np.sinh(a),0,80,limit=300)[0]+quad(lambda a:(np.exp(c*a+2*al*e1)-1)/np.cosh(a),0,80,limit=300)[0])
    B1=(1+dh)*(1+2*e1); n2=w1+w1p+(2+e1)*(e2+2*e1)/(1-e1)
    return B1,n2,B1*n2,e1
if __name__=="__main__":
    for (P,N) in ((160.0,1024),(320.0,2048)):
        y,xi=setup(P,N)
        for lab,lh in (("2c eps=0.05 tau=10",logh_2c(0.05,10.0,P)),("2c eps=0.15 tau=10",logh_2c(0.15,10.0,P)),
                       ("exp mu=0.02 Lam=5",logh_exp(0.02,5.0,P)),("exp mu=0.05 Lam=5",logh_exp(0.05,5.0,P))):
            A1,A2,A3=ops(y,xi,lh); B1,B2,B3,e1=bounds(y,lh)
            print(f"P={P:5.0f} N={N}: {lab:20s} measured ||hP+h^-1||={A1:.4f} <= {B1:.4f};  ||N_h||={A2:.4f} <= n2={B2:.4f};  ||hP+h^-1 N_h||={A3:.4f} <= x2={B3:.4f}   (eps1={e1:.4f})",flush=True)
