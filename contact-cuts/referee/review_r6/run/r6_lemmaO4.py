# Round 6: numerical check of Lemma O4:  ||M_e u||_{M0} <= pi^{-1/2} (2/sqrt3) (1+L0^2)^{1/2} ||U on l||_{L2(dy)}
import numpy as np
rng=np.random.default_rng(5); al=1.0
x=np.linspace(-30,30,6001); dx=x[1]-x[0]; w=2*np.cosh(2*al*x)
y=np.linspace(-60,60,2401); dy=y[1]-y[0]
worst=0
for trial in range(40):
    # random u in M0: sum of modulated decaying bumps, normalised in M0
    u=np.zeros_like(x,dtype=complex)
    for k in range(6):
        c=rng.uniform(-8,8); g=rng.uniform(-20,20); s=rng.uniform(0.3,3)
        u+=rng.normal()*np.exp(-((x-c)/s)**2)*np.exp(1j*g*x)
    u/=np.sqrt(np.sum(np.abs(u)**2*w)*dx)
    lhs=np.sqrt(np.sum(np.abs(u*np.exp(-4*al*np.abs(x)))**2*w)*dx)
    L0=rng.uniform(0,2); amp=rng.uniform(0,0.9)*al; fr=L0/max(amp,1e-9)
    phi=amp*np.sin(fr*y+rng.uniform(0,6))
    Lip=np.abs(np.diff(phi)).max()/dy
    Z=y+1j*phi
    U=np.exp(1j*np.outer(Z,x))@u*dx
    rhs=np.pi**-0.5*(2/np.sqrt(3))*np.sqrt(1+Lip**2)*np.sqrt(np.sum(np.abs(U)**2)*dy)
    worst=max(worst,lhs/rhs)
print(f"max over 40 trials of ||M_e u|| / bound = {worst:.4f}  (must be <= 1)")
