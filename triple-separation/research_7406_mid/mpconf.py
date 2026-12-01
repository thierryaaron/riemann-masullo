"""Fast-ish mpmath configurations with a global kernel cache (for gaps down to 1e-40)."""
import mpmath as mp
from lib import kern_mp

_cache = {}

def K(d, sig):
    d = abs(d)
    key = (float(sig), mp.mp.dps, mp.nstr(d, mp.mp.dps - 5))
    v = _cache.get(key)
    if v is None:
        v = kern_mp(d, sig)
        _cache[key] = v
    return v

def analyse(t, s, idx=None, want_xhat=False, phi=True):
    """returns dict with Phi (list), m1 (first moments over idx, centred at mean of idx), norm."""
    sig = mp.mpf(s) / 2
    t = [mp.mpf(x) for x in t]
    n = len(t)
    G = mp.matrix(n, n); K2 = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            d = t[i] - t[j]
            G[i, j] = G[j, i] = K(d, sig)
            if phi:
                K2[i, j] = K2[j, i] = K(d, sig + 1) - K(d, sig + 2)
    Ginv = mp.inverse(G)
    Ginv = (Ginv + Ginv.T) / 2
    idx = list(range(n)) if idx is None else idx
    cen = mp.fsum(t[j] for j in idx) / len(idx)
    out = {"Phi": [], "m1": [], "norm": []}
    for z in range(n):
        c = Ginv[:, z]
        if phi:
            u = mp.matrix([(t[j] - t[z]) * c[j] for j in range(n)])
            val = 4 * sig ** 2 * (c.T * K2 * c)[0] - (u.T * G * u)[0]
            out["Phi"].append(mp.sqrt(val) if val > 0 else -mp.sqrt(-val))
        out["m1"].append(mp.fsum(c[j] * (t[j] - cen) for j in idx))
        out["norm"].append(mp.sqrt(c[z]))
    return out
