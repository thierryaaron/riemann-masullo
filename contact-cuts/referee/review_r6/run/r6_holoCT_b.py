# Round 6: diagnostic re-run of r6_holoCT.py with the invariance defect
#   inv = || P' H (1-P') H^{-1} ||  (exactly 0 in the continuum: H maps Theta onto Theta)
# The abstract bound d <= xP/(1-xP) is only meaningful where inv is small.
import numpy as np, sys
import r6_holoCT as M
def run(s,hf,zeros,label,N,X):
    x,dx=M.setup(N,X) if False else (np.linspace(-X,X,N,endpoint=False),2*X/N)
    Hv,w=M.hmult_matrix(x,dx,s,hf); Hi=np.linalg.inv(Hv)
    R=M.riesz(x,dx,w,zeros); P=M.proj(R); I=np.eye(N)
    d=np.linalg.norm(Hv@P@Hi-P,2)
    inv=np.linalg.norm(P@Hv@(I-P)@Hi,2)
    Ns=I-Hv@Hi.conj().T
    xP=np.linalg.norm(Ns@P,2)
    print(f"{label:34s} s={s} N={N} X={X}: d={d:.4f} xP={xP:.4f} bound={xP/(1-xP) if xP<1 else float('inf'):.4f} inv={inv:.2e}",flush=True)
np.random.seed(3)
g=np.sort(np.random.uniform(-12,12,20))
nb=[(np.random.choice([-1,1])*(M.al-np.random.uniform(0.02,0.1)),gg) for gg in g]
nb2=[(np.sign(b)*(M.al-0.15),gg) for (b,gg) in nb]
for (N,X) in [(1024,32.0),(2048,96.0)]:
  for s in [0,2]:
    for lab,hf in [('2c eps=.05',M.h2c(0.05,10.0)),('exp mu=.1',M.hexp(0.1,0.0)),('exp mu=.25',M.hexp(0.25,0.0))]:
        run(s,hf,nb,'near-bd .02-.1 | '+lab,N,X)
        run(s,hf,nb2,'near-bd .15 | '+lab,N,X)
