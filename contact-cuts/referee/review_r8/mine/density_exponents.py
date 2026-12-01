# Exponent of T (single modulus, Q fixed) in the density bounds as transcribed from the rendered pages:
#  Montgomery (1.1) as quoted by Hinz p.167:  (Q^2 T)^{3(1-s)/(2-s)},  1/2 <= s <= 4/5
#  Hinz Satz A(a), p.168: {Q^2 T^{(2/3)n(2-s)} ...}^{3(1-s)/(2-s)},  1/2 <= s <= 1-1/(2n), n>=2
#  Hinz Satz A(b), first form: {Q^2 T^b ...}^{3(1-s)/(2-s)}, b = (n+2)/3 + (2/3)(1-1/n)((n+1)s-n)/(4s+s/n-2-2s^2)
#  Hinz Satz A(b), 'oder' form: T^{(n+4)/3-2/(3n)-b} {Q^2 T^b ...}^{3(1-s)/(2-s)}, b = (2-s)(n-5+6s+1/n)/(6s-3)
#  Hinz Satz B, p.169: (Q^2 T^n)^{2(1-s)/s}, 3/4 <= s <= 1
#  Jutila (1.4), (1.5), p.208 (a = left edge): (X^7 T^4)^{(1-a)/a};  (X^5 T^2)^{(1-a)/a} T
import numpy as np
def mont(s): return 3*(1-s)/(2-s)
def A_a(s,n): return (2/3)*n*(2-s)*3*(1-s)/(2-s)
def bA(s,n): return (n+2)/3+(2/3)*(1-1/n)*((n+1)*s-n)/(4*s+s/n-2-2*s*s)
def A_b1(s,n): return bA(s,n)*3*(1-s)/(2-s)
def bO(s,n): return (2-s)*(n-5+6*s+1/n)/(6*s-3)
def A_b2(s,n): b=bO(s,n); return (n+4)/3-2/(3*n)-b+b*3*(1-s)/(2-s)
def B(s,n): return n*2*(1-s)/s
print("Montgomery (1.1), single modulus: exponent of T at s=1/2+d:", [(d, round(mont(0.5+d),4)) for d in (0.01,0.05,0.1,0.2,0.3)])
for n in (2,3,4):
    e=1-1/(2*n)
    print(f"n={n}: Satz A(a) exponent 2n(1-s): at s=1/2: {A_a(0.5,n):.3f}, at s=1-1/2n: {A_a(e,n):.3f}")
    for s in (e, e+0.01, e+0.05, (e+1)/2, 0.99):
        b1=bA(s,n); b2=bO(s,n); c2=(n+4)/3-2/(3*n)-b2
        ok1=(2*n+1)/3-1e-9<=b1<=n+1e-9; ok2=(n/3+1/3+1/(3*n)-1e-9<=b2<=n/3+5/6+1/(3*n)+1e-9) and (0.5-1/n-1e-9<=c2<=1-1/n+1e-9)
        print(f"   s={s:.3f}: A(b) form1 exponent={A_b1(s,n):.4f} (b={b1:.3f}, in range {ok1}); 'oder' exponent={A_b2(s,n):.4f} (b={b2:.3f}, constraints {ok2});"
              + (f" Satz B exponent={B(s,n):.4f}" if s>=0.75 else ""))
    print(f"   Satz B exponent < 1 iff s > 2n/(2n+1) = {2*n/(2*n+1):.4f}")
for a in (0.55,0.6,0.7,0.8,0.85,0.9):
    print(f"Jutila a={a}: (1.4) exponent 4(1-a)/a={4*(1-a)/a:.3f};  (1.5) exponent 2(1-a)/a+1={2*(1-a)/a+1:.3f}")
