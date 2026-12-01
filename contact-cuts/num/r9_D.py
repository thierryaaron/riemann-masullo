# Round 9, Lemma B4: the price of the wide strip in the cut selection.
#   D(eta0) := sup_{|w| <= alpha} int_R sup_{|v| <= alpha} (G'' - G)(x + i v, i w) dx,
# G = Green function of S = {|Im| < alpha}, G'' of S'' = {|Im| < alpha + eta0}.  Claim: D(eta0) -> 0 (proof gives
# O(eta0^{1/2} log(1/eta0))).  Then avg_t [inf_v Phi(t+iv) - inf_v Phi''(t+iv)] <= density * D(eta0) + tails, so every
# averaged-cut bound for q transfers to Qhat = Phitilde - inf_v Phi'' with an o(log T) loss once eta0 -> 0.
# Part B: a random configuration (with shallow and boundary zeros): the average of inf Phi - inf Phi'' over cuts.
import numpy as np

alpha = 1.0

def G(x, v, w, a):
    X = np.pi * x / (4 * a)
    s2 = np.sinh(X) ** 2
    num = s2 + np.sin(np.pi * (v - w) / (4 * a)) ** 2
    den = s2 + np.cos(np.pi * (v + w) / (4 * a)) ** 2
    return -0.5 * (np.log(num) - np.log(den))

def Dfun(eta0, nw=41):
    a2 = alpha + eta0
    xs = np.concatenate([-np.logspace(-7, np.log10(40), 1400)[::-1], np.logspace(-7, np.log10(40), 1400)])
    best = (0.0, None)
    for w in np.linspace(0, alpha, nw):
        vs = np.unique(np.concatenate([np.linspace(-alpha, alpha, 801), w + np.logspace(-7, -1, 60), w - np.logspace(-7, -1, 60)]))
        vs = vs[np.abs(vs) <= alpha]
        diff = G(xs[:, None], vs[None, :], w, a2) - G(xs[:, None], vs[None, :], w, alpha)
        f = np.max(diff, axis=1)
        val = np.trapezoid(f, xs)
        if val > best[0]: best = (val, w)
    return best

print("Part A: D(eta0) = sup_w int sup_v (G'' - G)  (alpha = 1)")
print(" eta0    D(eta0)   argmax w   D/(eta0^0.5 log(1/eta0))   D/eta0")
for e in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
    D, w = Dfun(e)
    print(f" {e:6.3f}  {D:8.5f}   {w:6.3f}     {D/(e**0.5*np.log(1/e)):8.4f}            {D/e:8.3f}", flush=True)

print("\nPart B: random zero set, density 4 per unit height, 20% of zeros at depth < 1e-3 (incl. 5% on the boundary)")
rng = np.random.default_rng(11)
n = 4 * 60; g = np.sort(rng.uniform(-30, 30, n))
b = rng.uniform(-0.9, 0.9, n) * alpha
sh = rng.random(n) < 0.2
b[sh] = np.sign(rng.uniform(-1, 1, sh.sum())) * (alpha - 10 ** rng.uniform(-6, -3, sh.sum()))
bd = rng.random(n) < 0.05; b[bd] = np.sign(rng.uniform(-1, 1, bd.sum())) * alpha
inter = np.abs(b) < alpha
def Phi(t, v, a, mask):
    return -np.sum(G((t - g[mask])[None, :], v[:, None], (-b[mask])[None, :], a), axis=1)
ts = np.linspace(-10, 10, 1201) + 1e-4
v = np.linspace(-alpha, alpha, 801)
for e in (0.3, 0.1, 0.03, 0.01):
    a2 = alpha + e
    d1 = []; dq = []
    for t in ts:
        p_in = Phi(t, v, alpha, inter)          # S-potential: interior zeros only
        p_2 = Phi(t, v, a2, np.ones(n, bool))  # S''-potential: all zeros (boundary ones too)
        d1.append(p_in.min() - p_2.min()); dq.append(-p_in.min())
    d1 = np.array(d1); dq = np.array(dq)
    D, _ = Dfun(e, nw=21)
    print(f" eta0 = {e:5.2f}: avg_t[inf Phi - inf Phi''] = {d1.mean():7.3f} (median {np.median(d1):6.3f}, 90% {np.quantile(d1,0.9):6.3f});"
          f"  density*D(eta0) = {4*D:6.3f};  avg_t[-inf Phi] = {dq.mean():7.3f}", flush=True)
