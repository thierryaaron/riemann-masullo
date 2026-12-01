"""Referee: Lemma K1 bound |rho_k(z)| <= C_rho |z|^2 on the sector, with the integral I_2 of the proof computed
directly (rho_k = sqrt(pi)/Gamma(sig) * I_2, I_2 = int r^{al-1}(e^{-r}-1)(e^{-w/r}-1) dr, w = z^2/4), and with the
closed Bessel form continued to complex z [M] as a cross-check.  Fine quadrature subdivision near r = 0."""
import mpmath as mp
mp.mp.dps = 30
def k_closed_c(sig, z):
    nu = sig - mp.mpf(1)/2
    return 2*mp.sqrt(mp.pi)/mp.gamma(sig)*(z/2)**nu*mp.besselk(nu, z)
for s in ('2.25', '2.6', '2.75', '2.95'):
    s = mp.mpf(s); sig = s/2; beta = s-1; al = sig-mp.mpf(1)/2
    A = -mp.sqrt(mp.pi)*mp.gamma(-al)/(2**beta*mp.gamma(sig))
    Crho = mp.sqrt(mp.pi)*(1/al + 1/(1-al))/(4*mp.gamma(sig))
    k0 = mp.sqrt(mp.pi)*mp.gamma(al)/mp.gamma(sig)
    worst_I2 = worst_cl = 0; arg_w = None
    for R in ('1e-3', '0.1', '0.5', '1', '3'):
        for th in (0, 0.3, 0.6, 0.78):
            z = mp.mpf(R)*mp.expj(th); w = z*z/4
            pts = [0] + [mp.mpf(2)**(-k) for k in range(40, 0, -1)] + [1, 2, 4, 8, 16, 64, mp.inf]
            I2 = mp.quad(lambda r: r**(al-1)*(mp.exp(-r)-1)*(mp.exp(-w/r)-1), pts)
            rk1 = mp.sqrt(mp.pi)/mp.gamma(sig)*I2
            rk2 = k_closed_c(sig, z) - k0 + A*z**beta
            r1 = abs(rk1)/(Crho*abs(z)**2); r2 = abs(rk2)/(Crho*abs(z)**2)
            if r1 > worst_I2: worst_I2, arg_w = r1, (R, th)
            worst_cl = max(worst_cl, r2)
    print(f"s={s}: max |rho_k|/(C_rho|z|^2): via I_2 = {mp.nstr(worst_I2,4)} (at |z|,arg = {arg_w}); via complex Bessel closed form = {mp.nstr(worst_cl,4)}")
