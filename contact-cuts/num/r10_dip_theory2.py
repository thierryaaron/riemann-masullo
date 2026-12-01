"""Continuum/log approximation of the well+guard family with BOTH constraints:
 (i) local min of A at 0: mu < 2 w^2 / H ;  (ii) the hole is the GLOBAL min of A:
     guard bump 2 m G(0, i w) < hole depth n * int_{-H/2}^{H/2} G(y, 0) dy   (exact strip Green function, al = 1).
 drop/n ~ (2/H - mu/w^2) r_c^2, r_c = (w/2) exp(-Delta/mu) < H/2."""
import numpy as np
al=1.0
def G0(x):  # G((x,0),(0,0)) = -log tanh(pi|x|/4al)
    return -np.log(np.tanh(np.pi*np.abs(x)/(4*al)))
def Gw(w):  # G((0,0),(0,w)) = -log|b| at x=0: |b|^2 = sin^2(pi(-w)/4al)/cos^2(pi w/4al)
    return -np.log(np.tan(np.pi*w/(4*al)))
best=(0,None)
for H in np.linspace(0.02,1.0,99):
    y=(np.arange(4000)+0.5)/4000*(H/2); depth=2*np.sum(G0(y))*(H/2)/4000
    for w in np.linspace(0.01,0.5,99):
        D = np.pi*w - ((H/2)*np.log(1+4*w*w/(H*H)) + 2*w*np.arctan(H/(2*w)))
        mumax = min(2*w*w/H, depth/(2*Gw(w)))
        for mu in np.linspace(1e-4, mumax, 300)[:-1]:
            rc = (w/2)*np.exp(-D/mu)
            if rc >= H/2: continue
            val = (2/H - mu/w**2)*rc**2
            if val > best[0]: best=(val,(H,w,mu,rc,D,2*mu/H))
print("best drop/n %.6f  drop/L %.7f  at H=%.3f w=%.3f mu=%.4f r_c=%.4f Delta=%.4f mass ratio %.3f"%(best[0],best[0]/(2*np.pi),*best[1]))
