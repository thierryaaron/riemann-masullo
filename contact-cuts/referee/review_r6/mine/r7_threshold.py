# Referee check of Prop O10 at a = 1/2: beta(alpha, C) = 1/4 + (1/pi) int_0^{2 pi C} g0(x) dx  (d = 1),
# g0(x) = G(x, i/2) = -1/2 log[(S + sin^2(pi/8a))/(S + cos^2(pi/8a))], S = sinh^2(pi x/4a).
# Threshold alpha*(C) where beta = 1, for several S(T)-coefficients C, and the effective coefficient
# C(T) = 0.111 + (0.275 log log T + 2.450)/log T of Trudgian's Theorem 1 (arXiv:1208.5846).
import numpy as np
from mpmath import mp, quad, log, sinh, sin, cos, pi, findroot, mpf, tan
mp.dps=30
def g0(x,a):
    S=sinh(pi*x/(4*a))**2
    return -log((S+sin(pi/(8*a))**2)/(S+cos(pi/(8*a))**2))/2
def beta(a,C,d=1):
    X0=2*pi*C/d
    return mpf(d)/4+(mpf(d)/pi)*quad(lambda x:g0(x,a),[0,X0])
def thresh(C,d=1):
    f=lambda a: beta(a,C,d)-1
    lo,hi=mpf('0.5'),mpf(1e6)
    if f(lo)>0: return None
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: hi=m
        else: lo=m
    return float(lo)
print("check vs author (C=0.112): beta(1)=%.4f beta(10)=%.4f beta(13)=%.4f"%(beta(1,0.112),beta(10,0.112),beta(13,0.112)))
for C in (0.112,0.111,0.1038,0.12,0.13,0.15,0.17,0.193,0.2,0.226,0.26):
    print(f"C_S={C:6.4f}: alpha* = {thresh(C)}")
# closed form threshold for comparison:  1/4 + 2C log cot(pi/8a) = 1
for C in (0.111,0.112):
    print(f"closed form, C_S={C}: alpha* = {float(pi/(8*mp.acot(mp.e**(0.75/(2*C))))):.3f}")
# sensitivity d alpha*/dC at C = 0.111
h=1e-4; print("d alpha*/dC at 0.111 ~", (thresh(0.111+h)-thresh(0.111-h))/(2*h))
# effective coefficient of Theorem 1 at height T, and the alpha* it gives
for lT in (np.log(1e6),np.log(1e15),100,1000,1e4,1e5):
    C=0.111+(0.275*np.log(lT)+2.450)/lT
    print(f"log T = {lT:9.1f}: C(T) = {C:.4f}, alpha*(C(T)) = {thresh(C)}")
# how large must log T be for beta(alpha, C(T)) < 1 at alpha = 5, 10, 13 ?
for a in (5,10,13):
    f=lambda lT: beta(a,0.111+(0.275*np.log(lT)+2.450)/lT)-1
    lo,hi=10.0,1e9
    if f(hi)>0: print(f"alpha={a}: never"); continue
    for _ in range(100):
        m=np.sqrt(lo*hi)
        if f(m)>0: lo=m
        else: hi=m
    print(f"alpha={a}: beta(alpha, C(T)) < 1 needs log T > {hi:.0f}  (Theorem-1 S-bound term only)")
