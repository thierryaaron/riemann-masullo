# Round 8, Lemma S12: relative commutators of J^sigma = <D>^sigma with a slowly varying weight, for sigma > 1
# (non-even s = 2 sigma > 2).  Periodic y-grid (period P, N points), alias-free inputs |xi| <= 8.
#   E(h)  = h^{-1} J^s h J^{-s} - 1 = h^{-1}[J^s,h]J^{-s}        (left-relative)
#   Et(h) = J^s h J^{-s} h^{-1} - 1 = [J^s,h]J^{-s}h^{-1}        (right-relative)
# Claim: both are O(eps) uniformly in the centre tau (two-centred weight) for every sigma.
import numpy as np
P,N=320.0,2048; y=np.arange(N)*(P/N)-P/2; xi=2*np.pi*np.fft.fftfreq(N,d=P/N)
F=np.fft.fft(np.eye(N),axis=0); Fi=np.linalg.inv(F)
keep=np.abs(xi)<=8.0; Q=Fi[:,keep]; Q=Q/np.linalg.norm(Q,axis=0)
def per(z): return (P/(2*np.pi))*np.sin(2*np.pi*z/P)
def h2c(eps,tau): return np.sqrt((1+eps**2*(per(y)-tau)**2)/(1+eps**2*per(y)**2))
for sig in (0.5,1.25,1.5,1.75,2.5):
    Js=Fi@np.diag((1+xi**2)**(sig/2))@F; Jm=Fi@np.diag((1+xi**2)**(-sig/2))@F
    row=[]
    for eps in (0.01,0.02,0.05):
        e1=e2=0.0
        for tau in (0.0,20.0,60.0):
            h=h2c(eps,tau); H=np.diag(h); Hi=np.diag(1/h)
            e1=max(e1,np.linalg.norm((Hi@Js@H@Jm-np.eye(N))@Q,2))
            e2=max(e2,np.linalg.norm((Js@H@Jm@Hi-np.eye(N))@Q,2))
        row.append((eps,e1,e2))
    print(f"sigma={sig:4.2f} (s={2*sig:4.1f}): "+"  ".join(f"eps={e:.2f}: |E|={a:.4f} |Et|={b:.4f} (|E|/eps={a/e:.2f})" for e,a,b in row),flush=True)
