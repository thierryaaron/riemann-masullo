"""Round 5, E12: the single-bump Key Lemma on the Fourier side (writeup.md section 5, numerics N5).

Model M0 = H^2(S), S = {|Im z| < alpha}, realised on the two boundary lines y +- i alpha:
  L2(dS) inner product <f,g> = (1/2pi) sum_+- int f_+- conj(g_+-) dy.
  x-picture: f_+-(y) = int a_+-(x) e^{iyx} dx;  H^2 = {a_- = e^{2 alpha x} a_+};
  P+ = 2x2 multiplier [[1/(1+e^{4ax}), sech(2ax)/2],[sech(2ax)/2, 1/(1+e^{-4ax})]];
  M_e (multiplication by e^{-4a|x|} in the x-picture) = multiplier e^{-4a|x|} on both lines;
  B = Blaschke product of the zeros, unimodular on both lines;  P' = P+ - B P+ conj(B) (projection onto K_B),
  G' = B P+ conj(B) (cosh projection onto Theta = B H^2).
Push-through (writeup Lemma 5.2):  G = G' - G' M_e (1 + P' M_e P')^{-1} P'   (max-weight projection).
Key Lemma: ||A G p_tau|| <= C <tau>^{-2},  p_tau <-> P_tau(z) = (1/2pi) 8a/(16a^2 + (z - tau)^2).
Reported:  tau^2 ||Psi'(tau)||, tau^2 ||A G p_tau|| (cosh and max norms), tau^2 int |Y_tau| <t>^{-2} dt,
           tau ||rho Y_tau||_{L2(R)} with the two-centred weight rho = <eps(y - tau)>/<eps y>.
"""
import numpy as np, sys, time
from scipy.special import expit

alpha = 1.0
N = 2**18
dy = 0.05
y = (np.arange(N) - N//2)*dy
Ly = N*dy
x = 2*np.pi*np.fft.fftfreq(N, d=dy)          # conjugate variable (signed), dx = 2 pi / Ly
dx = 2*np.pi/Ly

ax = np.abs(x)
mpp = expit(-4*alpha*x)                        # 1/(1+e^{4ax})
mmm = expit(4*alpha*x)                         # 1/(1+e^{-4ax})
mpm = np.exp(-2*alpha*ax)/(1 + np.exp(-4*alpha*ax))   # 1/(2cosh 2ax)
me = np.exp(-4*alpha*ax)

def Pplus(fp, fm):
    cp, cm = np.fft.fft(fp), np.fft.fft(fm)
    return np.fft.ifft(mpp*cp + mpm*cm), np.fft.ifft(mpm*cp + mmm*cm)

def Me(fp, fm):
    return np.fft.ifft(me*np.fft.fft(fp)), np.fft.ifft(me*np.fft.fft(fm))

def ip(f, g):
    return (np.vdot(g[0], f[0]) + np.vdot(g[1], f[1]))*dy/(2*np.pi)

def nrm(f):
    return np.sqrt(ip(f, f).real)

# ------------------------------------------------------------------ Blaschke product on the lines
def logB_line(gam, b, sgn, W=40.0):
    """log B(y + i sgn alpha) up to a global constant; exact per-factor formulas, far factors as constants."""
    order = np.argsort(gam); gam = gam[order]; b = b[order]
    zeta_im = sgn*alpha
    # far constants: y >= gamma_m : i pi b/2a ;  y < gamma_m : i pi - i pi b /2a
    c_right = 1j*np.pi*b/(2*alpha)              # contribution when y >= gamma_m
    c_left = 1j*np.pi - 1j*np.pi*b/(2*alpha)    # when y < gamma_m
    cumR = np.concatenate([[0], np.cumsum(c_right)])
    totL = np.concatenate([np.cumsum(c_left[::-1])[::-1], [0]])
    k = np.searchsorted(gam, y, side='right')   # number of zeros with gamma_m <= y
    L = cumR[k] + totL[k]
    iW = int(W/dy)
    for g, bb, cr, cl in zip(gam, b, c_right, c_left):
        i0 = int(round(g/dy)) + N//2
        lo, hi = max(i0 - iW, 0), min(i0 + iW + 1, N)
        yy = y[lo:hi]
        z = yy + 1j*zeta_im
        u = np.pi*(z - (g - 1j*bb))/(4*alpha)
        v = np.pi*(z - (g + 1j*bb))/(4*alpha)
        right = yy >= g
        exact = np.where(right,
                         cr + np.log(1 - np.exp(-2*np.where(right, u, 0))) - np.log(1 + np.exp(-2*np.where(right, v, 0))),
                         cl + np.log(1 - np.exp(2*np.where(right, 0, u))) - np.log(1 + np.exp(2*np.where(right, 0, v))))
        far = np.where(right, cr, cl)
        L[lo:hi] += exact - far
    return L

class Config:
    def __init__(self, gam, b):
        self.gam, self.b = np.asarray(gam, float), np.asarray(b, float)
        if len(self.gam):
            Lp = logB_line(self.gam, self.b, +1); Lm = logB_line(self.gam, self.b, -1)
            self.unimod = max(np.abs(Lp.real).max(), np.abs(Lm.real).max())
            self.Bp, self.Bm = np.exp(1j*Lp.imag), np.exp(1j*Lm.imag)
        else:
            self.unimod = 0.0
            self.Bp = self.Bm = np.ones(N, complex)

    def Gp(self, f):            # G' = B P+ conj(B)
        a, b_ = Pplus(np.conj(self.Bp)*f[0], np.conj(self.Bm)*f[1])
        return self.Bp*a, self.Bm*b_

    def Pp(self, f):            # P' = P+ - B P+ conj(B)
        p = Pplus(*f); g = self.Gp(f)
        return p[0] - g[0], p[1] - g[1]

    def Aop(self, f):           # 1 + P' M_e P'
        q = self.Pp(f); q = Me(*q); q = self.Pp(q)
        return f[0] + q[0], f[1] + q[1]

    def solve(self, rhs, tol=1e-13, maxit=200):
        xk = (np.zeros(N, complex), np.zeros(N, complex))
        r = rhs; p = r; rr = ip(r, r).real; r0 = np.sqrt(rr)
        if r0 == 0:
            return xk, 0
        for it in range(maxit):
            Ap = self.Aop(p)
            al = rr/ip(Ap, p).real
            xk = (xk[0] + al*p[0], xk[1] + al*p[1])
            r = (r[0] - al*Ap[0], r[1] - al*Ap[1])
            rn = ip(r, r).real
            if np.sqrt(rn) < tol*r0:
                return xk, it + 1
            p = (r[0] + rn/rr*p[0], r[1] + rn/rr*p[1]); rr = rn
        return xk, maxit

# ------------------------------------------------------------------ test function phi and its transform on the lines
xs = np.linspace(-1, 1, 4001)[1:-1]
phi = np.exp(-1/(1 - xs**2))*(1 + 0.4*xs)
phi /= np.trapezoid(phi, xs)
def phihat(sgn):
    out = np.zeros(N, complex)
    sel = np.abs(y) < 600
    ys = y[sel]
    w = phi*np.exp(-sgn*alpha*xs)*(xs[1] - xs[0])
    res = np.empty(len(ys), complex)
    for s in range(0, len(ys), 4000):
        res[s:s+4000] = np.exp(1j*np.outer(ys[s:s+4000], xs)) @ w
    out[sel] = res
    return out
PHp, PHm = phihat(+1), phihat(-1)
def Aphi(f):
    return PHp*f[0], PHm*f[1]

def Ptau(tau):
    z1 = y + 1j*alpha - tau; z2 = y - 1j*alpha - tau
    return (8*alpha/(16*alpha**2 + z1**2))/(2*np.pi), (8*alpha/(16*alpha**2 + z2**2))/(2*np.pi)

def realline(f):
    """values on R of the H^2 function with boundary values f (x-picture: u = (e^{-ax}a+ + e^{ax}a-)/(e^{-2ax}+e^{2ax}))."""
    cp, cm = np.fft.fft(f[0]), np.fft.fft(f[1])
    u = (np.exp(-alpha*x - 2*alpha*ax)*cp + np.exp(alpha*x - 2*alpha*ax)*cm)/(np.exp(-2*alpha*x - 2*alpha*ax) + np.exp(2*alpha*x - 2*alpha*ax))
    return np.fft.ifft(u), u

def maxnorm(f):
    """||v||_max^2 = int |u|^2 e^{2a|x|} dx, from the x-picture (a(x_n) = C_n/(N dx), up to a phase)."""
    cp, cm = np.fft.fft(f[0]), np.fft.fft(f[1])
    # stable: e^{a|x|} u = (e^{-ax + a|x| - 2a|x|} cp + ...)/(...)
    num = np.exp(-alpha*x - alpha*ax)*cp + np.exp(alpha*x - alpha*ax)*cm
    den = np.exp(-2*alpha*x - 2*alpha*ax) + np.exp(2*alpha*x - 2*alpha*ax)
    ue = num/den/(N*dx)          # e^{a|x|} u(x_n)
    return np.sqrt(np.sum(np.abs(ue)**2)*dx)

def run(name, cfg, taus, eps=0.1):
    print(f"--- {name}: {len(cfg.gam)} zeros, max|Re log B| on lines = {cfg.unimod:.1e}", flush=True)
    # discretisation check: B H^2 inside H^2, and P' idempotent
    rng = np.random.default_rng(0)
    f = Pplus(np.exp(-((y - 30)/3)**2)*(1 + rng.normal(size=N)*0), np.exp(-((y + 50)/5)**2) + 0j)
    Bf = (cfg.Bp*f[0], cfg.Bm*f[1]); PBf = Pplus(*Bf)
    e1 = nrm((PBf[0] - Bf[0], PBf[1] - Bf[1]))/nrm(f)
    q = cfg.Pp(Ptau(100.0)); qq = cfg.Pp(q); e2 = nrm((qq[0] - q[0], qq[1] - q[1]))/nrm(q)
    print(f"   checks: |(1-P+) B f|/|f| = {e1:.1e} (f in H^2);  |P'P'g - P'g|/|P'g| = {e2:.1e}", flush=True)
    print("   tau | t^2|Psi'| | t^2|AGp| cosh | t^2|AGp| max | t^2|Ap| cosh | t^2 int|Y|<t>^-2 | t|rho Y| | |y|/|P'P| | CG")
    for tau in taus:
        P = Ptau(tau)
        Gp = cfg.Gp(P)
        psi = Aphi(Gp)
        rhs = cfg.Pp(P)
        yt, its = cfg.solve(rhs)
        corr = cfg.Gp(Me(*yt))
        GP = (Gp[0] - corr[0], Gp[1] - corr[1])
        AGP = Aphi(GP)
        AP = Aphi(P)
        Y, _ = realline(yt)
        rho = np.sqrt(1 + (eps*(y - tau))**2)/np.sqrt(1 + (eps*y)**2)
        I2 = np.sum(np.abs(Y)/(1 + y**2))*dy
        wY = np.sqrt(np.sum(np.abs(rho*Y)**2)*dy)
        print(f"{tau:6.0f} | {tau**2*nrm(psi):9.4f} | {tau**2*nrm(AGP):12.4f} | {tau**2*maxnorm(AGP):11.4f} | {tau**2*nrm(AP):11.4f} |"
              f" {tau**2*I2:15.4f} | {tau*wY:8.3f} | {nrm(yt)/max(nrm(rhs),1e-300):8.4f} | {its}", flush=True)

if __name__ == "__main__":
    rng = np.random.default_rng(5)
    taus = [10, 20, 40, 80, 160, 320, 640, 1280]
    which = sys.argv[1:] or ["none", "lattice", "offline", "poisson", "nearbd"]
    Gmax = 6000.0
    for nm in which:
        t0 = time.time()
        if nm == "none":
            cfg = Config([], [])
        elif nm == "lattice":      # centre-line lattice, alpha L = 20, heights 5 <= |gamma| <= Gmax
            h = 2*np.pi/20; g = np.arange(5, Gmax, h); cfg = Config(np.concatenate([-g[::-1], g]), np.zeros(2*len(g)))
        elif nm == "offline":      # lattice, 30% of zeros moved to random real parts in (-0.9a, 0.9a)
            h = 2*np.pi/20; g = np.arange(5, Gmax, h); g = np.concatenate([-g[::-1], g])
            b = np.where(rng.uniform(size=len(g)) < 0.3, rng.uniform(-0.9, 0.9, len(g))*alpha, 0.0)
            cfg = Config(g, b)
        elif nm == "poisson":      # Poisson heights with density 20/(2 pi), all on the centre line
            n = rng.poisson(2*Gmax*20/(2*np.pi)); g = rng.uniform(-Gmax, Gmax, n); cfg = Config(g, np.zeros(n))
        elif nm == "nearbd":       # lattice, 20% of zeros at depth 0.25 alpha from the boundary
            h = 2*np.pi/20; g = np.arange(5, Gmax, h); g = np.concatenate([-g[::-1], g])
            b = np.where(rng.uniform(size=len(g)) < 0.2, rng.choice([-1, 1], len(g))*0.75*alpha, 0.0)
            cfg = Config(g, b)
        elif nm == "far":          # lattice only at heights 200 <= |gamma| <= Gmax (no zeros near the bump frequency 0)
            h = 2*np.pi/20; g = np.arange(200, Gmax, h); cfg = Config(np.concatenate([-g[::-1], g]), np.zeros(2*len(g)))
        elif nm == "dense":        # centre-line lattice alpha L = 60
            h = 2*np.pi/60; g = np.arange(5, Gmax, h); cfg = Config(np.concatenate([-g[::-1], g]), np.zeros(2*len(g)))
        run(nm, cfg, taus)
        print(f"   ({time.time() - t0:.0f} s)", flush=True)
