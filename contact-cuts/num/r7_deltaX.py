# Round 7: delta_X of Cor S6 at s = 2 for the two-centred weight with a dense scan of the centre tau
# (referee F9), eps = 1e-3 min(1, 1/alpha); eps2' = sup|h''/h| + 2 eps1^2.
import numpy as np, r6_S2constants as R
for al in (0.05,0.3,1.0,3.0,10.0):
    R.al=al; eps=1e-3*min(1.0,1.0/al)
    taus=tuple(np.concatenate([[0.0],np.geomspace(0.1/eps,100/eps,61)]))
    c=R.consts(eps,taus=taus)
    e1,e2=c['e1'],c['e2']+2*c['e1']**2
    n2=c['w1']+c['w1p']+(2+e1)*(e2+2*e1)/(1-e1); x2=(1+c['dh'])*(1+2*e1)*n2
    dP2=x2/(1-x2); dX=(1+dP2)**2*(1+c['dM2'])-1
    print(f"alpha={al:5.2f} eps={eps:.1e}: eps1/eps={e1/eps:.4f} r={c['r']:.2e} x2={x2:.4f} dM2={c['dM2']:.4f} deltaX={dX:.4f}",flush=True)
