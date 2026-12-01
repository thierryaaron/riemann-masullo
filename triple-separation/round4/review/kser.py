"""Series for the s = 3 kernels (DLMF 10.31.1 [M], cross-checked against arb bessel_k and the Lean
subordination integral in check_kernel.py).  For x > 0, z = x:
 k_{3/2}(x) = 2 x K_1(x),  k_{5/2}(x) = (2/3) x^2 K_2(x),  k_{7/2}(x) = (2/15) x^3 K_3(x).
 x^n K_n(x) = polynomial part + (-1)^{n+1} ln(x/2) x^n I_n(x) + (-1)^n (1/2) x^n (x/2)^n S_n(x)."""
from flint import arb

def xnKn(x, n, terms=None):
    """x^n K_n(x) for 0 < x <= 4, by DLMF 10.31.1, summed until terms < 2^-prec (tail bounded below)."""
    from flint import ctx
    x = arb(x)
    q = x * x / 4
    half = x / 2
    # polynomial part: (1/2) (x/2)^{-n} sum_{k<n} (n-k-1)!/k! (-q)^k, times x^n = 2^{n-1} sum ...
    poly = arb(0)
    fact = [1]
    for i in range(1, 60):
        fact.append(fact[-1] * i)
    for k in range(n):
        poly += arb(fact[n - k - 1]) / fact[k] * (-q) ** k
    poly = poly * arb(2) ** (n - 1)
    # series
    eps = arb(2) ** (-ctx.prec - 10)
    In = arb(0); Sn = arb(0)
    psi = lambda m: arb(m).digamma()
    k = 0; term = arb(1) / fact[n]      # q^k/(k!(n+k)!)
    while True:
        In += term
        Sn += (psi(k + 1) + psi(n + k + 1)) * term
        k += 1
        term = term * q / (k * (n + k))
        if abs(term) < eps and k > 3:
            # geometric tail bound: ratio <= q/(k(n+k)) <= 1/2 for x<=4, k>=3; psi <= k+n+1
            tail = 2 * abs(term) * (2 * (k + n + 2))
            In += arb(0, tail.upper()); Sn += arb(0, tail.upper())
            break
    xn = x ** n
    res = poly + (-1) ** (n + 1) * half.log() * xn * half ** n * In + (-1) ** n * xn * half ** n * Sn / 2
    return res

def kern(x, which=0):
    """which = 0,1,2 -> k_{3/2}, k_{5/2}, k_{7/2} (Lean besselKernel normalisation)."""
    x = abs(arb(x))
    if x == 0:
        return [arb(2), arb(4) / 3, arb(16) / 15][which]
    if x > 4:
        n = which + 1
        v = x ** n * x.bessel_k(n)
    else:
        v = xnKn(x, which + 1)
    return [2 * v, 2 * v / 3, 2 * v / 15][which]
