"""Referee mutation tests not covered by mutate_test.py: cert_m3.json (the bottom intervals, J = 7
constants), cert_hj_exact.json, and fields the verifiers might trust.

Each mutated json goes to a temporary file in mut/ and is run through the (copied, md5-identical)
verifier in ../rerun/.  'caught' means a nonzero exit status.

Usage: python3 mutate_more.py
"""
import sys, os, json, copy, subprocess, math
from fractions import Fraction as Fr
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
RR = os.path.join(HERE, 'rerun')
MUT = os.path.join(HERE, 'mut')
os.makedirs(MUT, exist_ok=True)
S_ = lambda x: "%d/%d" % (Fr(x).numerator, Fr(x).denominator)
mp.mp.dps = 60


def run(verifier, c, name):
    import re
    p = os.path.join(MUT, re.sub(r'[^A-Za-z0-9]+', '_', name) + '.json')
    json.dump(c, open(p, 'w'))
    out = subprocess.run([sys.executable, os.path.join(RR, verifier), p], capture_output=True, text=True)
    first = next((l for l in out.stdout.splitlines() if l.startswith('FAIL')), None)
    if first is None:
        tail = (out.stderr.strip().splitlines() or ['(no stderr)'])[-1]
        first = ('(crash) ' + tail) if out.returncode else ''
    last = (out.stdout.strip().splitlines() or [''])[-1]
    print("%-44s caught: %-5s %s" % (name, out.returncode != 0, (first or last)[:150]), flush=True)
    return out.returncode != 0


base3 = json.load(open(os.path.join(RR, 'cert_m3.json')))
base4 = json.load(open(os.path.join(RR, 'cert_m4.json')))
basehj = json.load(open(os.path.join(RR, 'cert_hj_exact.json')))
res = {}

# ---------------------------------------------------------------- cert_m3.json
def m3(fn, name):
    c = copy.deepcopy(base3)
    fn(c)
    res[name] = run('verify_high.py', c, name)


def g128_lo(c):            # Gamma(1/128) lower bound raised above the true value (still below the upper)
    g = c['constants']['Gamma']['1/128']
    true = mp.gamma(mp.mpf(1) / 128)
    g[0] = S_(Fr(mp.nstr(true * (1 + mp.mpf(10) ** -8), 30)))
m3(g128_lo, 'm3: Gamma(1/128) lo above true value')


def g128_hi(c):            # Gamma(1/128) upper bound lowered below the true value
    g = c['constants']['Gamma']['1/128']
    true = mp.gamma(mp.mpf(1) / 128)
    g[1] = S_(Fr(mp.nstr(true * (1 - mp.mpf(10) ** -8), 30)))
m3(g128_hi, 'm3: Gamma(1/128) hi below true value')


mp.mp.dps = 120


def below_true(v, true):   # upper end moved to (lo + true)/2: still >= lo, but below the true value
    lo = Fr(v[0])
    t = Fr(mp.nstr(true, 110))
    assert lo < t
    v[1] = S_((lo + t) / 2)


def sin256(c):             # sin(pi/256) upper bound moved below the true value
    below_true(c['constants']['sin_pi_2pow']['8'], mp.sin(mp.pi / 256))
m3(sin256, 'm3: sin(pi/256) hi below true value')


def sin128(c):             # sin(pi/128) (reflection of Gamma(127/128)) upper bound below the true value
    below_true(c['constants']['sin_pi_2pow']['7'], mp.sin(mp.pi / 128))
m3(sin128, 'm3: sin(pi/128) hi below true value')


def root2_7(c):            # 2^(1/128) upper bound below the true value
    below_true(c['constants']['root_2'][7], mp.mpf(2) ** (mp.mpf(1) / 128))
m3(root2_7, 'm3: 2^(1/128) hi below true value')


def root3_7(c):
    below_true(c['constants']['root_3'][7], mp.mpf(3) ** (mp.mpf(1) / 128))
m3(root3_7, 'm3: 3^(1/128) hi below true value')


def root257_7(c):          # 257^(1/128) upper bound below the true value (Bohr-Mollerup input)
    below_true(c['constants']['root_257'][7], mp.mpf(257) ** (mp.mpf(1) / 128))
m3(root257_7, 'm3: 257^(1/128) hi below true value')


def s2a_6(c):              # sqrtTwoAddSeries 0 6 upper bound below the true value
    below_true(c['constants']['s2a'][6], 2 * mp.cos(mp.pi / 128))
m3(s2a_6, 'm3: sqrtTwoAddSeries 0 6 hi below true')


def g127(c):               # reflection value Gamma(127/128) narrowed from above
    v = c['constants']['Gamma']['127/128']
    lo, hi = Fr(v[0]), Fr(v[1])
    v[1] = S_(hi - (hi - lo) / 4)
m3(g127, 'm3: Gamma(127/128) narrowed (reflection)')


def psi_cont(c):           # bottom interval: Psi made discontinuous at 0 (p and Psi shifted consistently)
    r = c['intervals'][0]
    for piece in ('1', '2'):
        r['Psi'][piece][0] = S_(Fr(r['Psi'][piece][0]) + Fr(1, 2 ** 16))
    r['p'][0] = S_(Fr(r['p'][0]) + Fr(1, 2 ** 16))
m3(psi_cont, 'm3: bottom Psi discontinuous (consistent p)')


def k32_chi(c):            # K = 32 chi coefficient
    r = c['intervals'][0]
    r['chi']['0'][31] = S_(Fr(r['chi']['0'][31]) * (1 + Fr(1, 10 ** 9)))
m3(k32_chi, 'm3: K=32 chi top coefficient')


def k_lower(c):            # K field lowered below the degree
    c['intervals'][0]['K'] = 24
m3(k_lower, 'm3: K field 32 -> 24')


def drop_bottom(c):
    del c['intervals'][0]
m3(drop_bottom, 'm3: bottom interval dropped')


def cont_label(c):         # constraint label changed (printed in the table, not checked)
    c['intervals'][1]['constraints'] = ['cont', 'mean0']
m3(cont_label, 'm3: constraint label of a free row -> cont,mean0')


def eta_m3(c):
    r = c['intervals'][0]
    r['eta0'] = S_(Fr(r['eta0']) + Fr(1, 1024))
m3(eta_m3, 'm3: bottom eta0 + 1/1024')


def ec_m3(c):              # Ec without the 2^(sigma-2) factor
    r = c['intervals'][14]
    r['Ec'] = S_(Fr(3) + Fr(1, 2))
m3(ec_m3, 'm3: top Ec = sigma_max (no 2^(sigma-2))')


def w_m3(c):               # finite-gap weight of chi with max(db,0) dropped (top interval, db > 0)
    r = c['intervals'][14]
    p = r['prim']['chi']
    p['W'] = S_(Fr(p['A2']) + Fr(p['A1']) + Fr(p['Am']))
m3(w_m3, 'm3: top W_chi without the db+ |u|^2 term')

# ---------------------------------------------------------------- Bohr-Mollerup index taken from the json
# verify_constants reads n from the json but hard-wires 256^x and 257^x.  With n = 260 the checked
# "sandwich" is [L(260), U(260)] with L(n) = 256^x n!/prod_{k<=n}(x+k), U(n) = 257^x n!/prod: an interval
# about 0.15% below the true Gamma(1/8).  The mutated certificate is then regenerated consistently
# (claims, D2, Cbar, LB0, F0, G_k, LBeta, F0eta, G_k eta, c, C) with the shared exact code, as a generator
# using these constants would, and run through the full verifier.
sys.path.insert(0, RR)
import lfcore as L
import lfcore_high as H
import certcore as CC
import verify_high as VH


def bm_mutation(c, n=260):
    """Every primary Gamma(2^-i) replaced by [L(n), U(n)] (rounded outward to 12 decimals), reflections
    recomputed; bohr_mollerup_n = n."""
    c['bohr_mollerup_n'] = n
    fact = Fr(math.factorial(n))
    K0 = H.constants_from_json(c['constants'])
    for xs in list(c['constants']['Gamma']):
        x = Fr(xs)
        if not x < Fr(1, 2):
            continue
        i = int(math.log2(x.denominator))
        P = Fr(1)
        for k in range(n + 1):
            P *= x + k
        e = 8 * x
        nx = Fr(2) ** int(e) if e.denominator == 1 else K0['root_2'][int(math.log2(e.denominator))].lo
        lo = nx * fact / P
        up = K0['root_257'][i].hi * fact / P
        glo, ghi = Fr(math.floor(lo * 10 ** 12), 10 ** 12), Fr(math.ceil(up * 10 ** 12), 10 ** 12)
        c['constants']['Gamma'][xs] = [S_(glo), S_(ghi)]
        g = mp.gamma(mp.mpf(x.numerator) / x.denominator)
        gt = Fr(mp.nstr(g, 40))
        print("    n = %d: Gamma(%s) = %s; mutated interval [%.12f, %.12f] (rel. %.2e .. %.2e)%s" % (
            n, xs, mp.nstr(g, 13), float(glo), float(ghi), float(glo / gt - 1), float(ghi / gt - 1),
            "  EXCLUDES the true value" if not glo <= gt <= ghi else ""))
    K = H.constants_from_json(c['constants'])
    for xs in list(c['constants']['Gamma']):
        x = Fr(xs)
        if x < Fr(1, 2):
            i = int(math.log2(x.denominator))
            refl = K['pi'] / (K['sin_pi_2pow'][i] * K['Gamma'][x])
            c['constants']['Gamma'][S_(1 - x)] = [S_(refl.lo), S_(refl.hi)]


def regenerate(c):
    K = H.constants_from_json(c['constants'])
    m = c['m']
    pw = lambda js: {int(i): [Fr(a) for a in p] for i, p in js.items()}
    dec = lambda x, nd, up: Fr(math.ceil(x * 10 ** nd) if up else math.floor(x * 10 ** nd), 10 ** nd)

    def absb(c0, X):
        a = abs(c0)
        G = dec(a + L.isqrt_ceil(X, 24), 6, True)
        while not (G >= a and X <= (G - a) ** 2):
            G += Fr(1, 10 ** 6)
        return G
    for r in c['intervals']:
        da, db = Fr(r['delta'][0]), Fr(r['delta'][1])
        Psi, chi, f, f00 = pw(r['Psi']), pw(r['chi']), pw(r['f']), pw(r['f00'])
        fk = {int(k): pw(v) for k, v in r['fk'].items()}
        funs = {'P': (Psi, m - 1, -1), 'R': (chi, r['K'], 1), 'N': (f, r['K'], 1), 'N0': (f00, r['K'], 1)}
        funs.update({'N%d' % k: (fk[k], r['K'], 1) for k in fk})
        claims, trip = {}, {}
        recs = {fm['name']: fm for fm in r['forms']}
        for xx in (da, db):
            xs = r['delta'][0] if xx == da else r['delta'][1]
            for nm, (u, Kk, sg) in funs.items():
                b, qq, R = L.bracket(u, sg * xx, Kk)
                A, e, xp = CC.split_form(b, qq, R, K)[:3]
                val = CC.form_value(A, e, xp, K)
                fm = recs['%s(%s)' % (nm, xs)]
                fm['claim_upper'] = S_(dec(val.hi, 16, True))
                fm['enclosure'] = ["%.17e" % float(val.lo), "%.17e" % float(val.hi)]
                claims[(nm, xx)] = Fr(fm['claim_upper'])
                trip[(nm, xx)] = (A, e, xp)
        B = Fr(r['B'])
        D2 = {}
        for xx in (da, db):
            D2[xx] = dec(CC.d2_upper(trip[('P', xx)], trip[('R', xx)], B, K), 16, True)
            r['D2'][r['delta'][0] if xx == da else r['delta'][1]] = S_(D2[xx])
        t = Fr(r['t'])
        Cbar = max(t * D2[xx] + claims[('N', xx)] / t for xx in (da, db))
        r['Cbar'] = S_(Cbar)
        cdef, c0 = Fr(r['const_def']), Fr(r['const_0'])
        ck = {k: Fr(r['const_k'][str(k)]) for k in fk}
        r['LB0'] = S_(dec(cdef - Cbar / 2, 6, False))
        Dbar = max(D2.values())
        N0bar = max(claims[('N0', xx)] for xx in (da, db))
        Nk = {k: max(claims[('N%d' % k, xx)] for xx in (da, db)) for k in fk}
        r['F0_0'] = S_(absb(c0, Dbar * N0bar))
        r['Gk_0'] = {str(k): S_(absb(ck[k], Dbar * Nk[k])) for k in fk}
        e2 = Fr(r['Ec']) * Fr(r['eta0']) ** 2
        W = {nm: Fr(v['W']) for nm, v in r['prim'].items()}
        LBe = dec(cdef - (Cbar + e2 * (t * W['chi'] + W['f'] / t)) / 2, 6, False)
        F0e = absb(c0, (Dbar + e2 * W['chi']) * (N0bar + e2 * W['f00']))
        Ge = {k: absb(ck[k], (Dbar + e2 * W['chi']) * (Nk[k] + e2 * W['f%d' % k])) for k in fk}
        r['LBeta'], r['F0eta'] = S_(LBe), S_(F0e)
        r['Gketa'] = {str(k): S_(Ge[k]) for k in fk}
        r['c'] = S_(min(dec(LBe / 2, 6, False), dec(1 / F0e, 6, False)))
        r['C_hj'] = {str(k): S_(dec(Ge[k] / 2 ** k, 6, True)) for k in fk}


c = copy.deepcopy(base4)
bm_mutation(c)
VH.FAILS.clear()
VH.verify_constants(c['constants'], c['bohr_mollerup_n'])
print("%-44s caught: %-5s (verify_constants alone: %d failures)" % ('m4: n = 260, all Gamma(2^-i) false', bool(VH.FAILS), len(VH.FAILS)))
res['bm_const'] = bool(VH.FAILS)
regenerate(c)
res['bm_full'] = run('verify_high.py', c, 'm4: same, regenerated certificate')
c = copy.deepcopy(base4)
regenerate(c)
res['regen_control'] = not run('verify_high.py', c, 'control: regenerated with true constants')

# ---------------------------------------------------------------- cert_hj_exact.json
def hj(fn, name):
    c = copy.deepcopy(basehj)
    fn(c)
    res[name] = run('verify_hj_exact.py', c, name)


def hj_drop4(c):
    c['intervals'] = [r for r in c['intervals'] if r['m'] != 4]
hj(hj_drop4, 'hj: m = 4 interval dropped')


def hj_dup(c):
    c['intervals'] = [c['intervals'][0], copy.deepcopy(c['intervals'][0])]
hj(hj_dup, 'hj: m = 3 twice, no m = 4')


def hj_m2(c):
    c['intervals'][0]['m'] = 2
hj(hj_m2, 'hj: m field 3 -> 2')


def hj_claim(c):
    fm = c['intervals'][0]['forms'][1]
    fm['claim_upper'] = S_(Fr(fm['claim_upper']) * (1 - Fr(1, 10 ** 6)))
hj(hj_claim, 'hj: stored form value lowered')


def hj_ec(c):
    r = c['intervals'][1]
    r['Ec'] = S_(Fr(r['Ec']) * Fr(99, 100))
hj(hj_ec, 'hj: Ec lowered 1%')


def hj_g(c):
    r = c['intervals'][1]
    row = r['eta_table']['1']
    row['Gketa']['3'] = S_(Fr(row['Gketa']['3']) * Fr(999, 1000))
hj(hj_g, 'hj: G_3 at eta0 = 1 lowered 0.1%')


def hj_C(c):
    r = c['intervals'][0]
    row = r['eta_table']['1']
    row['C'] = S_(Fr(row['C']) / 2)
    row['C_hj']['2'] = S_(Fr(row['C_hj']['2']) / 2)
hj(hj_C, 'hj: C halved')


def hj_eta(c):
    r = c['intervals'][0]
    r['eta_table']['2'] = r['eta_table']['1']
hj(hj_eta, 'hj: eta0 = 2 row added')


def hj_psi(c):             # Psi made discontinuous (consistent p): order 1 needs Psi in H^1
    r = c['intervals'][0]
    for piece in ('1', '2'):
        r['Psi'][piece][0] = S_(Fr(r['Psi'][piece][0]) + Fr(1, 2 ** 10))
    r['p'][0] = S_(Fr(r['p'][0]) + Fr(1, 2 ** 10))
hj(hj_psi, 'hj: Psi discontinuous (consistent p)')


def hj_chi(c):
    r = c['intervals'][1]
    r['chi']['1'][3] = S_(Fr(r['chi']['1'][3]) + Fr(1, 2 ** 20))
hj(hj_chi, 'hj: chi coefficient')


def hj_delta(c):
    c['intervals'][0]['delta'] = ['-1/2', '1/2']
hj(hj_delta, 'hj: delta interval [-1/2, 1/2]')


def hj_mode(c):
    r = c['intervals'][0]
    p = r['prim']['chi']
    p['gap_mode'] = 'Q' if p['gap_mode'] == 'H' else 'H'
hj(hj_mode, 'hj: gap mode switched')

print("caught: %d of %d (the control counts as caught when it passes)" % (sum(res.values()), len(res)))
