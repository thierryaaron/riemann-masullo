"""[N] (plain mpmath; exploratory) homogeneous point-model screen matrix  Yhat_hom = Rhat^T Gamma^{-1} Qhat
(round3.md Sec. 3): Gamma(X,Y)=|X|^b+|Y|^b-|X-Y|^b on P={+-1,+-mu,+-nu}; Rhat[:,0]=|X|^b, Rhat[:,a]=X^a;
Qhat[:,0]=1, Qhat[:,a]= -(-1)^a binom(b,a) |X|^(b-a) sgn(X)^a.  Screen <=> Yhat_00 = Yhat_11 = 1.
Also the Bessel version at scale d: deviation of (1 - Yhat(d))_{00}, _{11} vs d^(2-b)."""
import mpmath as mp
mp.mp.dps = 60
hp = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
def yhat_hom(b, mu, nu, amax=4):
    P = [mp.mpf(1), -mp.mpf(1), mu, -mu, nu, -nu]
    G = mp.matrix([[abs(x)**b + abs(y)**b - abs(x-y)**b for y in P] for x in P]); Gi = G**-1
    R = mp.matrix([[abs(x)**b if a == 0 else x**a for a in range(amax)] for x in P])
    Q = mp.matrix([[1 if a == 0 else -(-1)**a*mp.binomial(b, a)*abs(x)**(b-a)*mp.sign(x)**a for a in range(amax)] for x in P])
    return R.T*Gi*Q, G
def yhat_bessel(s, mu, nu, d, amax=4):
    sig = s/2; nv = sig-mp.mpf(1)/2; b = s-1
    k = lambda x: (mp.sqrt(mp.pi)*mp.gamma(sig-mp.mpf(1)/2)/mp.gamma(sig)) if x == 0 else 2*mp.sqrt(mp.pi)/mp.gamma(sig)*(abs(x)/2)**nv*mp.besselk(nv, abs(x))
    k0 = k(0)
    # A: k(x) = k0 - A|x|^b + ...;  A = -E2(0)
    A = (2*mp.sqrt(mp.pi)/mp.gamma(sig))*2**(-nv)*(mp.pi/(2*mp.sin(nv*mp.pi)))*2**(-nv)/mp.gamma(nv+1)
    P = [mp.mpf(1), -mp.mpf(1), mu, -mu, nu, -nu]
    w = [d*x for x in P]
    S = mp.matrix([[k(x-y) - k(x)*k(y)/k0 for y in w] for x in w])
    R = mp.matrix([[(k0 - k(x))/(A*d**b) if a == 0 else (x/d)**a for a in range(amax)] for x in w])
    Q = mp.matrix([[k(x)/k0 if a == 0 else (-1)**a*mp.diff(k, x, a)/mp.factorial(a)*d**(a-b)/A for a in range(amax)] for x in w])
    return R.T*((S/(A*d**b))**-1)*Q, A, k0
for key in ("2.25", "2.5", "2.75"):
    s = mp.mpf(key); b = s-1; mu, nu = hp[key]
    Y, G = yhat_hom(b, mu, nu)
    ev = mp.eigsy(G)[0]
    print(f"s={key}: hom 1-Y00={mp.nstr(1-Y[0,0],3)} 1-Y11={mp.nstr(1-Y[1,1],3)}  Y01={mp.nstr(Y[0,1],3)} Y10={mp.nstr(Y[1,0],3)}  "
          f"min eig Gamma={mp.nstr(min(ev),5)}  |Y_0,2|={mp.nstr(abs(Y[0,2]),4)} |Y_1,3|={mp.nstr(abs(Y[1,3]),4)}")
    for d in ('1e-2', '1e-4', '1e-6'):
        Yd, A, k0 = yhat_bessel(s, mu, nu, mp.mpf(d))
        dd = mp.mpf(d)
        print(f"     d={d}: (1-Yd)00={mp.nstr(1-Yd[0,0],4)}  (1-Yd)11={mp.nstr(1-Yd[1,1],4)}   /d^(2-b): {mp.nstr((1-Yd[0,0])/dd**(2-b),4)}, {mp.nstr((1-Yd[1,1])/dd**(2-b),4)}   A={mp.nstr(A,6)} k0={mp.nstr(k0,6)}")
