import numpy as np, time
from kl import Pot, Lam
alpha=1.0; cpar=0.6; L=40; k=4; d=3.0
h = 2*np.pi/L; H = 0.64*L + 10 + d/2; N = int(H/h); n = np.arange(-N, N+1)
c1 = int(round(-d/2/h)); c2 = int(round(d/2/h))
rm = set(range(c1-(k-1)//2, c1-(k-1)//2+k-1)) | set(range(c2-(k-1)//2, c2-(k-1)//2+k-1))
g = np.array([i for i in n if i not in rm])*h
tl, tr = -np.pi/2, np.pi/2
K = np.where((g > tl) & (g < tr))[0]
y = np.arange(tl-25, tr+25, h/60)
def Uj(j):
    X = np.pi*(y[:,None]-np.delete(g,j)[None,:])/(4*alpha)
    X0 = np.pi*(g[j]-np.delete(g,j))/(4*alpha)
    t = np.tanh(X); t0 = np.tanh(X0)
    lg = np.sum(np.log(np.abs(t)), axis=1) - np.sum(np.log(np.abs(t0)))
    sg = np.prod(np.sign(t), axis=1)*np.prod(np.sign(t0))
    return sg*np.exp(lg)/np.cosh(np.pi*(y-g[j])/(4*alpha))
Us = np.array([Uj(j) for j in K])
dy = h/60
A = Us @ Us.T * dy
GK = (np.pi/(4*alpha))/np.cosh(np.pi*(g[K][:,None]-g[K][None,:])/(4*alpha))
w, V = np.linalg.eigh(GK); S = V@np.diag(np.sqrt(np.clip(w,0,None)))@V.T
print("sup ||Pi U|_R||^2/||U||^2 =", np.linalg.eigvalsh(S@A@S).max(), " bound on lambda':", np.sqrt(np.linalg.eigvalsh(S@A@S).max()/np.pi))
print("max |U_j| on R:", np.abs(Us).max(), " at y=", y[np.unravel_index(np.abs(Us).argmax(), Us.shape)[1]])
m = Lam(alpha, g, weight='cosh', prec=260).prepare(K)
print("lambda' (Gram):", m.lamK(K))
# per-j comparison: ell_j (Gram) vs explicit upper bound sqrt((1/pi) int U_j^2)
for c_, j in enumerate(K[:17:4]):
    p = m.pos[j]
    print(j, "ell_j Gram", np.sqrt(m.CJ[p,p]), " explicit bound", np.sqrt(A[c_*4 if False else list(K).index(j), list(K).index(j)]/np.pi))
# direct x-space check of M_e u_j for one j: u_j(x) = (1/2pi) int U_j(y) e^{-iyx} dy
j = K[8]; Uy = Us[8]
xs = np.linspace(-3, 3, 601)
ux = np.array([np.sum(Uy*np.exp(-1j*y*x))*dy/(2*np.pi) for x in xs])
w8 = np.exp(-8*np.abs(xs))*2*np.cosh(2*xs)
print("x-space ell_j (|x|<3):", np.sqrt(np.sum(np.abs(ux)**2*w8)*(xs[1]-xs[0])), " Gram:", np.sqrt(m.CJ[m.pos[j], m.pos[j]]))
