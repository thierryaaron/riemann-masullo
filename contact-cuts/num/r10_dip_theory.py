"""Continuum/log approximation of the well+guard family (small H, w): straight drop / n
   ~ max (2/H - mu/w^2) r_c^2,  r_c = (w/2) exp(-Delta/mu),  Delta = pi w - h_H(w),
   h_H(w) = (H/2) log(1 + 4w^2/H^2) + 2 w arctan(H/(2w)),  constraint mu < 2 w^2/H, r_c < H/2.
   n = L/(2 pi): drop/L = (drop/n)/(2 pi)."""
import numpy as np
best=(0,None)
for H in np.linspace(0.02,1.0,99):
    for w in np.linspace(0.01,0.5,99):
        D = np.pi*w - ((H/2)*np.log(1+4*w*w/(H*H)) + 2*w*np.arctan(H/(2*w)))
        for mu in np.linspace(1e-3, 2*w*w/H, 200)[:-1]:
            rc = (w/2)*np.exp(-D/mu)
            if rc >= H/2: continue
            val = (2/H - mu/w**2)*rc**2
            if val > best[0]: best=(val,(H,w,mu,rc,D))
print("best drop/n %.5f  drop/L %.6f  at H=%.3f w=%.3f mu=%.4f r_c=%.4f Delta=%.4f"%(best[0],best[0]/(2*np.pi),*best[1]))
H,w,mu,rc,D=best[1]; print("mass ratio 2m/(nH) =", 2*mu/H)
