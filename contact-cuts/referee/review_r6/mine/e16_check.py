# Referee re-run of E16 (round6 §1.6): the configurations of r6_holoCT.py (seed 1), regenerated exactly,
# on the author's small grid (N=1024, X=32) and on the large grid (N=2048, X=96), with the invariance defect inv.
import sys, numpy as np
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'run'))
import r6_holoCT as M
np.random.seed(1)
configs={}
g=np.sort(np.random.uniform(-15,15,25)); configs['interior']=[(np.random.uniform(-0.7,0.7),gg) for gg in g]
g=np.sort(np.random.uniform(-15,15,25)); configs['nearbd']=[(np.random.choice([-1,1])*(M.al-np.random.uniform(0.02,0.1)),gg) for gg in g]
configs['cluster']=[(0.3*np.cos(k),0.05*k) for k in range(12)]
def run(s,hf,zeros,label,N,X):
    x=np.linspace(-X,X,N,endpoint=False); dx=2*X/N
    Hv,w=M.hmult_matrix(x,dx,s,hf); Hi=np.linalg.inv(Hv)
    R=M.riesz(x,dx,w,zeros); P=M.proj(R); I=np.eye(N)
    d=np.linalg.norm(Hv@P@Hi-P,2)
    inv=np.linalg.norm(P@Hv@(I-P)@Hi,2)
    xP=np.linalg.norm((I-Hv@Hi.conj().T)@P,2)
    print(f"{label:30s} s={s} N={N} X={X:5.1f}: d={d:.4f} xP={xP:.4f} bound={xP/(1-xP) if xP<1 else float('inf'):.4f} inv={inv:.2e}",flush=True)
cases=[(0,'exp mu=.1',M.hexp(0.1,0.0),'nearbd'),(0,'exp mu=.25',M.hexp(0.25,0.0),'nearbd'),
       (2,'2c eps=.05',M.h2c(0.05,10.0),'interior'),(2,'exp mu=.25',M.hexp(0.25,0.0),'nearbd')]
for (N,X) in [(1024,32.0),(2048,96.0)]:
    for s,lab,hf,cn in cases:
        run(s,hf,configs[cn],cn+' | '+lab,N,X)
