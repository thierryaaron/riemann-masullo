# Round 7, Gap O with band confinement.  Strip Green function G(x+iv, iw) = -log|b|,
#   |b|^2 = (S + sin^2(pi(v-w)/4a)) / (S + cos^2(pi(v+w)/4a)),  S = sinh^2(pi x/4a).
# Zeros in the band |w - c| <= 1/2 (and |w| <= alpha); V := min(alpha, |c| + 1/2).
#   M_V(w)   = int_R sup_{|v|<=V} G(x+iv, iw) dx           (per-zero averaged vertical sup)
#   2piG1(c,w) = int_R G(x+ic, iw) dx = pi (a-max)(a+min)/a
#   P38(w)   = M_V(w) - 2piG1(c,w)                        (Prop 3.8 on line c, band-restricted)
#   g_c(x)   = inf_{w in band} G(x+ic, iw)
#   K        = sup_w M_V(w) - int_R g_c                  (main constant of Prop O2')
#   L(X0)    = int_0^{X0} g_c                            (RvM error term), X0 = 2 pi C_S / d
# beta(alpha,c,d,C_S) = (d/2pi) K + (d/pi) L(X0)         (exponent of Prop O2')
import numpy as np, sys
def G(x,v,w,a):
    S=np.sinh(np.pi*x/(4*a))**2
    num=S+np.sin(np.pi*(v-w)/(4*a))**2; den=S+np.cos(np.pi*(v+w)/(4*a))**2
    with np.errstate(divide='ignore'): return -0.5*(np.log(num)-np.log(den))
def xgrid(a):
    # log-spaced near 0, linear further, out to 40a (G ~ e^{-pi x/2a})
    return np.unique(np.concatenate([np.geomspace(1e-9,1.0,4000),np.linspace(1.0,40*a,8000)]))
def trap(f,x): return float(np.sum(0.5*(f[1:]+f[:-1])*np.diff(x)))
def M_V(w,a,V,nv=801):
    x=xgrid(a); vs=np.linspace(-V,V,nv)
    best=np.full_like(x,-np.inf)
    for v in vs: best=np.maximum(best,G(x,v,w,a))
    # refine: the sup is attained at v near w for small x; include v = w exactly when |w|<=V
    if abs(w)<=V: best=np.maximum(best,G(x,w,w,a))
    return 2*trap(best,x)
def twopiG1(c,w,a): M=max(c,w); m=min(c,w); return np.pi*(a-M)*(a+m)/a
def g_c(x,c,a,nw=201):
    lo=max(c-0.5,-a); hi=min(c+0.5,a); ws=np.linspace(lo,hi,nw)
    return np.min([G(x,c,w,a) for w in ws],axis=0)
def run(a,c,d=1,CS=0.112):
    V=min(a,abs(c)+0.5)
    lo=max(c-0.5,-a); hi=min(c+0.5,a); ws=np.linspace(lo,hi,11)
    MV=np.array([M_V(w,a,V) for w in ws])
    P38=np.array([MV[i]-twopiG1(c,w,a) for i,w in enumerate(ws)])
    x=xgrid(a); gc=g_c(x,c,a); Ig=2*trap(gc,x)
    K=MV.max()-Ig
    X0=2*np.pi*CS/d; xx=np.linspace(1e-9,X0,2001); L=trap(g_c(xx,c,a),xx)
    beta=(d/(2*np.pi))*K+(d/np.pi)*L
    print(f"alpha={a:7.2f} c={c:+.2f}  max_w M_V={MV.max():9.4f} int g_c={Ig:9.4f}  K={K:7.4f}  K/(2pi)={K/(2*np.pi):.4f}  "
          f"maxP38={P38.max():.4f} (pi/2={np.pi/2:.4f}, tanh-bound pi/2+pi|c|(|c|+1/2)/a={np.pi/2+np.pi*abs(c)*(abs(c)+0.5)/a:.4f})  "
          f"L(X0={X0:.3f})={L:.4f}  beta(d={d},C_S={CS})={beta:.4f}  O2-exponent alpha*d/2={a*d/2:.3f}",flush=True)
    return beta
if __name__=="__main__":
    for c in (0.0,0.25):
        for a in (0.75,1.0,2.0,5.0,10.0,30.0,100.0,300.0):
            if a>=abs(c)+0.5: run(a,c)
