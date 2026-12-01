import mpmath as mp
mp.mp.dps = 20
pi = mp.pi
c1 = lambda s: 2*mp.quad(lambda a: 1/mp.sqrt(mp.sinh(a)**2 + s*s), [0, s, 1, mp.inf])
print("int_0^inf -log tanh =", mp.quad(lambda a: -mp.log(mp.tanh(a)), [0, 1, mp.inf]), " pi^2/8 =", pi**2/8)
print("c1(1/sqrt2) =", c1(1/mp.sqrt(2)), " A0(0) =", 1 + c1(1/mp.sqrt(2))/pi)
def J(k, th):
    s = abs(mp.sin(pi*th/4)); kk = 8*k/pi
    return mp.sqrt(pi/4*2*mp.quad(lambda a: mp.exp(kk*a)/(mp.sinh(a)**2 + s*s), [0, s, 1, 5, mp.inf]))
def A1(c, k):
    W = lambda th: mp.sec(pi*th/2)**0.5*J(k, th - c)
    v = mp.quad(W, [-1, c, 1])
    return mp.sqrt(pi/4)*v/(2*pi**1.5)
def M(r): return ((1+r)/(1-r))**((1+r)/2)*(1-r)/2
for k in [0.3, 0.5, 0.6, 0.7]:
    print(f"kappa={k}: A1(0) = {mp.nstr(A1(0, k), 6)}")
for c in [0.3, 0.6, 0.9, 0.99]:
    a0 = mp.sqrt(2*M(c)) + max(c1(mp.sin(pi*(1-c)/4)), c1(mp.sin(pi*(1+c)/4)))/pi
    a1 = A1(c, 0.6)
    # M(r) vs direct sup
    sup = mp.findroot(lambda t: c - mp.tanh(t), 0.5); Md = mp.exp(c*sup)/(2*mp.cosh(sup))
    print(f"c={c}: A0={mp.nstr(a0,6)} A1={mp.nstr(a1,6)} A0+2A1={mp.nstr(a0+2*a1,6)}   M={mp.nstr(M(c),8)} direct sup={mp.nstr(Md,8)}")
def dP(c): return mp.quad(lambda a: (mp.exp(c*a) - 1)*(1/mp.sinh(a) + mp.sech(a)), [0, 1, mp.inf])*2/(2*pi)
K2 = 8 + 25*pi
def dM(eps, al): return (4*al/pi)*eps*((mp.e - 1)*mp.log(1 + 1/(16*al**2*eps**2)) + 2 + K2)
al = mp.mpf(1); eps0 = mp.mpf('1.72e-3')
cc = 4*al*eps0/pi
dp, dm = dP(cc), dM(eps0, al); dX = (1 + 2*dp)**2*(1 + dm) - 1
print("eps0=1.72e-3: delta_P =", mp.nstr(dp, 5), " delta_M =", mp.nstr(dm, 5), " delta_X =", mp.nstr(dX, 5))
for e in ['1.75e-3', '1.8e-3']:
    e = mp.mpf(e); x = (1 + 2*dP(4*e/pi))**2*(1 + dM(e, al)) - 1; print("  eps=", e, " delta_X =", mp.nstr(x, 5))
print("delta_P(1/4) =", mp.nstr(dP(mp.mpf(1)/4), 6), " delta_P(1/2) =", mp.nstr(dP(mp.mpf(1)/2), 6))
cK = lambda l: mp.quad(lambda a: mp.exp(4*al*l/pi*abs(a))/mp.sqrt(mp.sinh(a)**2 + 0.5), [-mp.inf, 0, mp.inf])/(2*pi)
print("c_K(0) =", mp.nstr(cK(0), 6), " c_K(eps0) =", mp.nstr(cK(eps0), 6))
m_al = max(1, 1/(15*al**2))
KY = 2*mp.sqrt(pi)*cK(eps0)*(mp.mpf(4)/3)*(1 + 2*dp)*(4*al/pi)*m_al*8*mp.sqrt(pi)/eps0**2
print("K_Y(alpha=1) =", mp.nstr(KY, 5))
print("Ingham: 6(1 - pi^2/24) =", mp.nstr(6*(1 - pi**2/24), 6))
print("tail: 2 int_A^inf da/sinh a * e^A at A=1:", mp.nstr(2*mp.quad(lambda a: 1/mp.sinh(a), [1, mp.inf])*mp.e, 6))
# Lemma 7.4 C_m bound: ||m''||_1 numerically vs claim, alpha=1, several s
for s in [1.5, 2, 4]:
    hfun = lambda x: (1 + x*x)**(-s/2)
    m = lambda x: hfun(x) if x <= 0 else mp.exp(-4*al*x)*hfun(x)
    mpp = lambda x: mp.diff(m, x, 2)
    n2 = mp.quad(lambda x: abs(mpp(x)), [-mp.inf, -1/mp.sqrt(s+1), 0]) + mp.quad(lambda x: abs(mpp(x)), [0, 0.5, 2, mp.inf])
    print(f"s={s}: ||m''||_1 = {mp.nstr(n2,6)};  claimed C_m bound 8a+2s+4s/sqrt(s+1) = {mp.nstr(8*al + 2*s + 4*s/mp.sqrt(s+1),6)}; C_m = {mp.nstr(4*al + n2, 6)}")
