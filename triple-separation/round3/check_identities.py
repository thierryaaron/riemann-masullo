"""[N] check (plain mpmath, not part of the proof) of the exact level-update identities of round3.md Sec. 2:
  m'  = m_pt + Z + (I-Y)(I - dm X)^{-1} dm (I-Y)^T,     dm = m - m_pt,  m_pt = e0 e0^T / k(0)
  M'(zeta) = (I-Y)(I - dm X)^{-1} M(zeta)               (inner zero zeta)
  M(w)   = [Sp^{-1} Rp + Sp^{-1} Q (I - dm X)^{-1} dm (Y^T - I)]_w   (new zero w in S)
with Q_{w,a} = (-1)^a k^(a)(w)/a!, T_{w,a} = w^a, Rp = T - Q m_pt, Sp = k(S-S) - k(S)k(S)^T/k(0),
Y = Rp^T Sp^{-1} Q, X = Q^T Sp^{-1} Q, Z = Rp^T Sp^{-1} Rp.  Moments truncated at order p."""
import mpmath as mp, sys
mp.mp.dps = 80
s = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf('2.5')
sig = s/2; nu_ = sig - mp.mpf(1)/2
def k(x):
    x = abs(x)
    if x == 0: return mp.sqrt(mp.pi)*mp.gamma(sig-mp.mpf(1)/2)/mp.gamma(sig)
    return 2*mp.sqrt(mp.pi)/mp.gamma(sig)*(x/2)**nu_*mp.besselk(nu_, x)
k0 = k(0)
def kder(x, a):   # a-th derivative at x != 0
    return mp.diff(k, x, a) if a > 0 else k(x)
h = mp.mpf('1e-6'); d = mp.mpf('1e-3'); p = 10
# [revised after review, F1] the screen is read for the given s (previously the s = 2.5 screen was used for every s)
hp = {l.split()[0]: (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
mu, nu = mp.mpf(hp[sys.argv[1] if len(sys.argv) > 1 else "2.5"][0]), mp.mpf(hp[sys.argv[1] if len(sys.argv) > 1 else "2.5"][1])
I = [-h/2, mp.mpf(0), h/2]
S = [d, -d, mu*d, -mu*d, nu*d, -nu*d]
def gram(P): return mp.matrix([[k(x-y) for y in P] for x in P])
def moments(Ginv, P, p):
    T = mp.matrix([[x**a for a in range(p+1)] for x in P])
    return T.T*Ginv*T, Ginv*T
GI = gram(I); GIi = GI**-1
m, UI = moments(GIi, I, p)
Z_all = I + S
G = gram(Z_all); Gi = G**-1
m_new, U_new = moments(Gi, Z_all, p)
Q = mp.matrix([[(-1)**a*kder(w, a)/mp.factorial(a) for a in range(p+1)] for w in S])
T = mp.matrix([[w**a for a in range(p+1)] for w in S])
mpt = mp.zeros(p+1, p+1); mpt[0, 0] = 1/k0
Rp = T - Q*mpt
Sp = mp.matrix([[k(x-y) - k(x)*k(y)/k0 for y in S] for x in S])
Spi = Sp**-1
Y = Rp.T*Spi*Q; X = Q.T*Spi*Q; Z = Rp.T*Spi*Rp
dm = m - mpt
Id = mp.eye(p+1)
W = (Id - dm*X)**-1
pred_m = mpt + Z + (Id - Y)*W*dm*(Id - Y).T
def rel(A, B, n):   # error scaled by sqrt(|B_ii B_jj|) (entries with a+b odd vanish by symmetry)
    return max(abs(A[i, j]-B[i, j])/mp.sqrt(abs(B[i, i]*B[j, j])) for i in range(n) for j in range(n))
print("s =", s, " h/d =", h/d, " p =", p, " screen (mu, nu) =", mp.nstr(mu, 12), mp.nstr(nu, 12))
print("unscreened (triple alone) M_1 of the end zero -h/2:", mp.nstr(UI[0, 1], 6))
print("moment matrix m' (orders <= 4): max rel. error", mp.nstr(rel(pred_m, m_new, 5), 3))
for z in range(3):
    M = UI[z, :].T
    pred = (Id - Y)*W*M
    true = U_new[z, :].T
    print(f"inner zero {z}: max rel err of M' (orders<=4)", mp.nstr(max(abs(pred[a]-true[a])/max(abs(true[a]), abs(true[a % 2])) for a in range(5)), 3),
          " M'_0..3 =", [mp.nstr(true[a], 4) for a in range(4)])
newM = Spi*Rp + Spi*Q*W*dm*(Y.T - Id)
for i, w in enumerate(S[:2]):
    true = U_new[3+i, :]
    print(f"new zero {mp.nstr(w,3)}: max rel err (orders<=4)", mp.nstr(max(abs(newM[i, a]-true[a])/abs(true[a]) for a in range(5)), 3))
# parity of point-model matrices
print("max |Y_ab|, a+b odd:", mp.nstr(max(abs(Y[a, b]) for a in range(p+1) for b in range(p+1) if (a+b) % 2), 3),
      "  max |Y_ab| a+b even:", mp.nstr(max(abs(Y[a, b]) for a in range(4) for b in range(4) if (a+b) % 2 == 0), 3))
