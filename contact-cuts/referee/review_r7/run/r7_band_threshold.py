# Round 7: exponent of Prop O2' at c = 0 (a = 1/2):  beta(alpha) = d/4 + (d/pi) int_0^{X0} g_0(x) dx,
#   g_0(x) = G(x, i/2) = -1/2 log[(S + sin^2(pi/8a))/(S + cos^2(pi/8a))], S = sinh^2(pi x/4a), X0 = 2 pi C_S/d,
# and the cruder closed form d/4 + 2 C_S log cot(pi/(8 alpha)).  Threshold alpha* where beta = 1.
# Also K(alpha,c) for c != 0 (numerical, r7_band.run).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import r7_band as RB
def g0(x,a):
    S=np.sinh(np.pi*x/(4*a))**2
    return -0.5*np.log((S+np.sin(np.pi/(8*a))**2)/(S+np.cos(np.pi/(8*a))**2))
def beta(a,d,CS):
    X0=2*np.pi*CS/d
    return d/4+(d/np.pi)*quad(lambda x:g0(x,a),0,X0,limit=200)[0]
def crude(a,d,CS): return d/4+2*CS*np.log(1/np.tan(np.pi/(8*a)))
if __name__=="__main__":
    CS=0.112
    for a in (0.5,1,2,5,10,13,15,20):
        print(f"zeta (d=1, C_S={CS}): alpha={a:5.1f}  beta={beta(a,1,CS):.4f}  crude={crude(a,1,CS):.4f}")
    print("threshold alpha* (beta=1), zeta:",brentq(lambda a:beta(a,1,CS)-1,1,1e4))
    for d,cs in ((2,0.112),(2,0.2),(3,0.112),(3,0.2)):
        f=lambda a:beta(a,d,cs)-1
        try: print(f"d={d} C_S={cs}: threshold alpha* = {brentq(f,0.51,1e5):.3f}")
        except ValueError: print(f"d={d} C_S={cs}: beta(0.51)={beta(0.51,d,cs):.3f} (no alpha >= 1/2 with beta < 1)" if f(0.51)>0 else f"d={d} C_S={cs}: beta<1 up to 1e5")
    for c in (0.5,1.0):
        for a in (abs(c)+0.75,abs(c)+1.5,5.0,10.0):
            RB.run(a,c)
