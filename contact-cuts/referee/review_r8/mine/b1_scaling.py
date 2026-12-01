# Referee check of Prop B1 (round 8): for a zero at depth delta below the line Im = alpha (alpha = 1),
# H_2 norm on dS of K(., zeta_p) (Szego kernel K(z,w) = (pi/4a) sech(pi(z - conj w)/4a)) and of the
# residue contribution K(.,zeta_p)/|b_p'(zeta_p)|, |b_p'(zeta_p)| = (pi/4a)/sin(pi delta/2a).
import numpy as np
from scipy.integrate import quad
a=1.0
def norms(delta):
    v=a-delta                      # Im zeta_p
    out=0.0
    for line in (a,-a):            # both boundary lines
        def K(y): return (np.pi/(4*a))/np.cosh(np.pi*((y+1j*line)-(0-1j*v))/(4*a))
        def dK(y):
            z=np.pi*((y+1j*line)-(0-1j*v))/(4*a)
            return -(np.pi/(4*a))**2*np.tanh(z)/np.cosh(z)
        pts=[-50,-1,-delta,0,delta,1,50]
        l2=sum(quad(lambda y:abs(K(y))**2,p,q,limit=400)[0] for p,q in zip(pts[:-1],pts[1:]))
        d2=sum(quad(lambda y:abs(dK(y))**2,p,q,limit=400)[0] for p,q in zip(pts[:-1],pts[1:]))
        out+=(l2+d2)/(2*np.pi)
    H2=np.sqrt(out); bprime=(np.pi/(4*a))/np.sin(np.pi*delta/(2*a))
    return H2, H2/bprime
for d in (0.1,0.03,0.01,0.003,0.001):
    H2,res=norms(d)
    print(f"delta={d:6.3f}: ||K(.,zeta_p)||_H2={H2:10.4f} (x delta^1.5 = {H2*d**1.5:.4f});  residue term ~ {res:9.4f} (x delta^0.5 = {res*d**0.5:.4f})")
