# Round 7, E17 redone (referee F7): per-cluster horizontal lines, cuts at the passes of Phi.
# alpha = 1, kappa = 0.6.  Windows W_j = [-18+6j, -12+6j], j = 0..5; clusters = consecutive windows.
# Candidate cuts in W_j: local maxima ("passes") of m(t) = min_v Phi(t+iv).
# Lines: q_c(t) = sup_y [Phi_c(y) - kappa|y-t|] - m(t);  each cluster (t_j, t_{j+1}) picks its own c;
#   chain value = min over cut sequences of max_j min_c max(q_c(t_j), q_c(t_{j+1}))   (bottleneck DP).
# Curve: one global valley curve l (as in r6_curves.py), q_l(t) = sup_y[Phi_l(y) - kappa|y-t|] - m(t);
#   value = max_j min_{t in cand_j} q_l(t).
import numpy as np, sys
sys.path.insert(0,'.')
from r6_curves import logabs, config
kap=0.6
def run(name,Lf):
    gam,vz=config(name,Lf)
    sel=np.abs(gam)<=45; gam,vz=gam[sel],vz[sel]
    y=np.arange(-24,24,0.005); V=np.linspace(-0.98,0.98,79)
    PH=np.array([logabs(y,v,gam,vz) for v in V]); m=PH.min(0)
    # valley curve
    w=int(0.5/0.005); ker=np.exp(-0.5*(np.arange(-3*w,3*w+1)/w)**2); ker/=ker.sum()
    PS=np.array([np.convolve(np.where(np.isfinite(r),r,-50),ker,'same') for r in PH])
    phi=np.clip(np.convolve(V[PS.argmin(0)],ker,'same'),-0.9,0.9)
    cs=np.round(np.linspace(-0.8,0.8,17),2)
    lines={c:logabs(y,c,gam,vz) for c in cs}; curve=logabs(y,phi,gam,vz)
    def env(F,i): return np.max(F-kap*np.abs(y-y[i]))
    wins=[(-18+6*j,-12+6*j) for j in range(6)]
    cand=[]
    for (a,b) in wins:
        idx=np.where((y>a)&(y<b))[0]
        loc=[i for i in idx[1:-1] if np.isfinite(m[i]) and m[i]>=m[i-1] and m[i]>=m[i+1]]
        loc=sorted(loc,key=lambda i:-m[i])[:12]
        cand.append(loc)
    ql={c:{i:env(lines[c],i)-m[i] for L in cand for i in L} for c in cs}
    qcur={i:env(curve,i)-m[i] for L in cand for i in L}
    # bottleneck DP over clusters with per-cluster line
    Vp={i:0.0 for i in cand[0]}
    for j in range(1,len(cand)):
        Vn={}
        for i in cand[j]:
            Vn[i]=min(max(Vp[k],min(max(ql[c][k],ql[c][i]) for c in cs)) for k in cand[j-1])
        Vp=Vn
    chain=min(Vp.values())
    # single global line, same DP
    single=min(max(min(ql[c][i] for i in L) for L in cand) for c in cs)
    cur=max(min(qcur[i] for i in L) for L in cand)
    print(f"{name:8s} aL={Lf:4.0f}: lines per cluster (passes) {chain:6.2f} | one global line {single:6.2f} | valley curve (passes) {cur:6.2f}",flush=True)
if __name__=="__main__":
    for Lf in [float(a) for a in sys.argv[1:]] or (40.,80.,160.):
        for name in ('step','blocks1','blocks4','ramp','randv','pm-rand'):
            run(name,Lf)
