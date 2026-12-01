"""Stage 0 for 5 < s <= 9: build the Lean-form certificates of LineCapHermiteDefect (B1) and of
LineCapHigherJetBound on the same intervals, for cap size m = 3 (5 < s <= 7) and m = 4 (7 < s <= 9).

The coefficients are chosen in floating point (opt_high.py, on top of the published
b1_cert_m.Cap) and rounded to dyadic rationals.  Every number written to cert_m<m>.json is then
exact: Lemma C.1 brackets and L2 quantities in rational arithmetic, constants as rational intervals
from lfcore_high.build_constants.  verify_high.py re-checks all of it from the json alone.

Usage: python3 make_cert_high.py m [only=<index list>]
"""
import sys, os, json, math, random, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore_high as H
import lfcore as L
import certcore as CC
import opt_high as O
E = O.E

# per cap size: orders in (1/2^J)Z, Gamma(2^-i) for i <= IGAMMA, DIG-digit square-root chains
CONST_PARAMS = {3: (7, 7, 50), 4: (4, 4, 30)}
CLAIM_DIG = 16                     # decimal places of the claimed upper bounds
ETA_DEN = 1024
ND = 6                             # decimal places of LB, F0, G_k, c
S_ = lambda x: "%d/%d" % (Fr(x).numerator, Fr(x).denominator) if Fr(x).denominator != 1 else str(Fr(x).numerator)
F = Fr

# (delta_a, delta_b, kind, constraints, K candidates, target LB0)
SPEC = {
    3: [
        (F(-9, 16), F(-127, 256), 'FULL', ('cont',), [24, 32], F(2, 1000)),
        (F(-127, 256), F(-63, 128), 'FULL', (), [24, 32], F(4, 1000)),
        (F(-63, 128), F(-31, 64), 'FULL', (), [16, 24, 32], F(5, 1000)),
        (F(-31, 64), F(-15, 32), 'FULL', (), [12, 16, 24], F(5, 1000)),
        (F(-15, 32), F(-7, 16), 'FULL', (), [8, 12, 16], F(5, 1000)),
        (F(-7, 16), F(-3, 8), 'FULL', (), [8, 12], F(5, 1000)),
        (F(-3, 8), F(-1, 4), 'FULL', (), [8, 12], F(5, 1000)),
        (F(-1, 4), F(-1, 8), 'FULL', (), [8], 0),
        (F(-1, 8), F(0), 'FULL', (), [8], 0),
        (F(0), F(1, 8), 'CONT', (), [8], 0),
        (F(1, 8), F(1, 4), 'CONT', (), [8], 0),
        (F(1, 4), F(3, 8), 'CONT', (), [8], 0),
        (F(3, 8), F(7, 16), 'CONT', (), [8], 0),
        (F(7, 16), F(15, 32), 'CONT', (), [8], 0),
        (F(15, 32), F(17, 32), 'CONT', ('mean0',), [8], 0),
    ],
    4: [
        (F(-17, 32), F(-15, 32), 'FULL', ('cont',), [10, 12], F(4, 1000)),
        (F(-15, 32), F(-7, 16), 'FULL', (), [8], 0),
        (F(-7, 16), F(-3, 8), 'FULL', (), [8], 0),
        (F(-3, 8), F(-1, 4), 'FULL', (), [8], 0),
        (F(-1, 4), F(-1, 8), 'FULL', (), [8], 0),
        (F(-1, 8), F(0), 'FULL', (), [8], 0),
        (F(0), F(1, 8), 'CONT', (), [8, 10], F(5, 1000)),
        (F(1, 8), F(1, 4), 'CONT', (), [8, 10], F(5, 1000)),
        (F(1, 4), F(3, 8), 'CONT', (), [8, 10], F(5, 1000)),
        (F(3, 8), F(7, 16), 'CONT', (), [8], 0),
        (F(7, 16), F(15, 32), 'CONT', (), [8], 0),
        (F(15, 32), F(17, 32), 'CONT', ('mean0',), [8], 0),
    ],
}


def pw_json(f):
    return {str(i): [S_(a) for a in L.ptrim([Fr(x) for x in p])] for i, p in sorted(f.items())}


def plain(f):
    return {i: [Fr(a) for a in p] for i, p in f.items()}


def form_record(name, fun, s, Kk, Kc, cap_arb=None):
    b, q, R = L.bracket(fun, s, Kk)
    A, e, x, Sb = CC.split_form(b, q, R, Kc)
    val = CC.form_value(A, e, x, Kc)
    b0, n, poly = H.gamma_split(b)
    sign, ckind, ci = H.cos_split(b, Kc['J'])
    rec = dict(name=name, order=S_(s), K=Kk, b=S_(b), q=S_(q), b0=S_(b0), gamma_shift=n, gamma_poly=S_(poly),
               cos=[sign, ckind, ci], gamma_primary=(S_(x) if x is not None else None), gamma_exp=e,
               R={str(int(dd)): S_(r) for dd, r in R.items()},
               enclosure=["%.17e" % float(val.lo), "%.17e" % float(val.hi)], rel_width="%.2e" % val.width_rel(),
               cancellation="%.1e" % H.cancellation(q, R))
    if cap_arb is not None:
        a = E.bilinear(fun, fun, s, Kk)
        av = Fr(a.mid().str(60, radius=False))
        rec['arb_value'] = "%.17e" % float(a.mid())
        rec['arb_inside'] = bool(val.lo - abs(val.hi) * Fr(1, 10 ** 30) <= av <= val.hi + abs(val.hi) * Fr(1, 10 ** 30))
    return rec, (A, e, x), val


def dec_floor(x, nd=ND):
    return L.dec_floor(x, nd)


def dec_ceil(x, nd=ND):
    return L.dec_ceil(x, nd)


def abs_bound(c0, X):
    """Smallest ND-decimal G >= |c0| with X <= (G - |c0|)^2 (X >= 0)."""
    a = abs(c0)
    G = dec_ceil(a + L.isqrt_ceil(X, 24))
    while not (G >= a and X <= (G - a) ** 2):
        G += Fr(1, 10 ** ND)
    return G


def exact_record(m, K, da, db, kind, cons, X, Kc, rng):
    dat, dat0, datk = CC.data_vectors(m)
    ks = sorted(datk)
    Psi, chi, f, f00 = plain(X['Psi']), plain(X['chi']), plain(X['f']), plain(X['f00'])
    fk = {k: plain(X['fk'][k]) for k in ks}
    t = Fr(X['t'])
    KPsi = m - 1
    forms, claims, trip = [], {}, {}
    for x in (da, db):
        for nm, fun, s, Kk in [('P', Psi, -x, KPsi), ('R', chi, x, K), ('N', f, x, K), ('N0', f00, x, K)] + \
                              [('N%d' % k, fk[k], x, K) for k in ks]:
            rec, tr, val = form_record('%s(%s)' % (nm, S_(x)), fun, s, Kk, Kc, cap_arb=True)
            rec['claim_upper'] = S_(L.dec_ceil(val.hi, CLAIM_DIG))
            assert val.lo > 0
            forms.append(rec)
            claims[(nm, x)] = Fr(rec['claim_upper'])
            trip[(nm, x)] = tr
    Bc = L.l2(Psi, chi)
    D2c = {}
    for x in (da, db):
        D2c[x] = L.dec_ceil(CC.d2_upper(trip[('P', x)], trip[('R', x)], Bc, Kc), CLAIM_DIG)
    Cbar = max(t * D2c[x] + claims[('N', x)] / t for x in (da, db))
    cdef = CC.const_of(Psi, dat, m)
    c0 = CC.const_of(Psi, dat0, m)
    ck = {k: CC.const_of(Psi, datk[k], m) for k in ks}
    LB0 = dec_floor(cdef - Cbar / 2)
    Dbar = max(D2c.values())
    N0bar = max(claims[('N0', x)] for x in (da, db))
    Nkbar = {k: max(claims[('N%d' % k, x)] for x in (da, db)) for k in ks}
    F00 = abs_bound(c0, Dbar * N0bar)
    Gk0 = {k: abs_bound(ck[k], Dbar * Nkbar[k]) for k in ks}
    # finite gaps
    prim = {}
    for nm, u in [('chi', chi), ('f', f), ('f00', f00)] + [('f%d' % k, fk[k]) for k in ks]:
        ok, A2, L2, Am, prims = CC.primitive_norms(u, m)
        assert ok, "primitive not compactly supported: " + nm
        prim[nm] = dict(A1=L.l2(prims[0], prims[0]), A2=A2, L2=L2, Am=Am, data=[L.value(prims[m - 1 - j], 0) for j in range(m)])
    assert prim['chi']['data'] == [0] * m
    assert prim['f']['data'] == dat and prim['f00']['data'] == dat0
    for k in ks:
        assert prim['f%d' % k]['data'] == datk[k]
    sig = m + min(db, Fr(1, 2))
    two = H.pow_interval(2, Fr(math.ceil(min(db, Fr(1, 2)) * 2 ** Kc['J']), 2 ** Kc['J']), Kc).hi if db > 0 else Fr(1)
    Ec = L.dec_ceil(sig * Fr(2) ** (m - 2) * two, 6)
    # E(u) <= Ec eta^2 (|U_2|^2 + Q(u, delta) + |U_m|^2), and Q(u, delta) <= its larger endpoint claim
    Qbar = {'chi': max(claims[('R', x)] for x in (da, db)), 'f': max(claims[('N', x)] for x in (da, db)),
            'f00': N0bar}
    Qbar.update({'f%d' % k: Nkbar[k] for k in ks})
    GW = {nm: CC.gap_weight(v['A1'], v['A2'], v['L2'], v['Am'], Qbar[nm], db) for nm, v in prim.items()}
    W = {nm: GW[nm][1] for nm in prim}
    if LB0 <= 0:
        return dict(m=m, delta=[S_(da), S_(db)], K=K, kind=kind, LB0=S_(LB0), failed=True,
                    LBfloat=X['LBfloat'], LBarb=X['LBarb'], forms=forms)
    Leta = dec_floor(LB0 / 2)
    def comb_eta(eta):
        return Cbar + Ec * eta * eta * (t * W['chi'] + W['f'] / t)
    def ok(eta):
        return cdef - comb_eta(eta) / 2 >= Leta
    den = ETA_DEN
    while True:
        lo, hi = 0, den
        if ok(Fr(1)):
            lo = den
        else:
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if ok(Fr(mid, den)):
                    lo = mid
                else:
                    hi = mid
        if lo > 0:
            break
        den *= 8
    eta0 = Fr(lo, den)
    e2 = Ec * eta0 * eta0
    LBeta = dec_floor(cdef - comb_eta(eta0) / 2)
    F0eta = abs_bound(c0, (Dbar + e2 * W['chi']) * (N0bar + e2 * W['f00']))
    Gketa = {k: abs_bound(ck[k], (Dbar + e2 * W['chi']) * (Nkbar[k] + e2 * W['f%d' % k])) for k in ks}
    c = min(dec_floor(LBeta / 2), dec_floor(1 / F0eta))
    Chj = {k: dec_ceil(Gketa[k] / 2 ** k) for k in ks}
    cont = all(row[0] == 0 for u in [chi, f, f00] + [fk[k] for k in ks] for row in L.jumps(u, K))
    assert kind != 'CONT' or cont
    assert CC.midpoint_identity_check(Psi, m, rng)
    sa, sb = 2 * m + 2 * da, 2 * m + 2 * db
    cov_lo, cov_hi = max(sa, Fr(2 * m - 1)), min(sb, Fr(2 * m + 1))
    covers = "[%s, %s%s" % (S_(cov_lo), S_(cov_hi) if (kind == 'CONT' or sb < 2 * m) else S_(Fr(2 * m)), "]" if (kind == 'CONT' or sb < 2 * m) else ")")
    if cov_lo == 2 * m - 1:
        covers = "(" + covers[1:]
    return dict(m=m, delta=[S_(da), S_(db)], s=[S_(sa), S_(sb)], covers=covers, kind=kind,
                profiles="C%d" % (m if kind == 'CONT' else m - 1), constraints=list(cons), K=K,
                p=[S_(a) for a in X['a']], y=[S_(v) for v in X['y']], Psi=pw_json(Psi), chi=pw_json(chi), f=pw_json(f), f00=pw_json(f00),
                fk={str(k): pw_json(fk[k]) for k in ks}, coef_chi=[S_(v) for v in X['coef_chi']],
                lam=X['lam'], t=S_(t), forms=forms, B=S_(Bc), D2={S_(x): S_(D2c[x]) for x in (da, db)},
                Cbar=S_(Cbar), const_def=S_(cdef), const_0=S_(c0), const_k={str(k): S_(ck[k]) for k in ks},
                LB0=S_(LB0), F0_0=S_(F00), Gk_0={str(k): S_(Gk0[k]) for k in ks},
                prim={nm: dict(A1=S_(v['A1']), A2=S_(v['A2']), L2=S_(v['L2']), Am=S_(v['Am']), Qbar=S_(Qbar[nm]), gap_mode=GW[nm][0], W=S_(W[nm])) for nm, v in prim.items()},
                Ec=S_(Ec), eta0=S_(eta0), LBeta=S_(LBeta), F0eta=S_(F0eta), Gketa={str(k): S_(Gketa[k]) for k in ks},
                c=S_(c), C_hj={str(k): S_(Chj[k]) for k in ks}, continuous=cont,
                LBfloat=X['LBfloat'], LBarb=X['LBarb'])


_SETUPS = {}


def setup(m, K):
    if (m, K) not in _SETUPS:
        _SETUPS[(m, K)] = O.Setup(m, K)
    return _SETUPS[(m, K)]


def main():
    m = int(sys.argv[1])
    only = None
    for a in sys.argv[2:]:
        if a.startswith('only='):
            only = [int(x) for x in a[5:].split(',')]
    t0 = time.time()
    J, IGAMMA, DIG = CONST_PARAMS[m]
    Kc, rec = H.build_constants(J, IGAMMA, DIG)
    rng = random.Random(7406 + m)
    out_path = os.path.join(HERE, 'cert_m%d.json' % m)
    old = json.load(open(out_path)) if (only is not None and os.path.exists(out_path)) else None
    results = []
    for idx, (da, db, kind, cons, Ks, target) in enumerate(SPEC[m]):
        if only is not None and idx not in only:
            results.append(old['intervals'][idx])
            continue
        best = None
        for K in Ks:
            S = setup(m, K)
            X = O.choose(S, da, db, kind, cons)
            r = exact_record(m, K, da, db, kind, cons, X, Kc, rng)
            print("  [%s, %s] %s K=%d: LB0 >= %s (float %.5f, arb %.5f)  %.0fs" % (S_(da), S_(db), kind, K, float(Fr(r['LB0'])),
                  r['LBfloat'], r['LBarb'], time.time() - t0), flush=True)
            if best is None or Fr(r['LB0']) > Fr(best['LB0']):
                best = r
            if Fr(r['LB0']) >= target and Fr(r['LB0']) > 0:
                break
        r = best
        results.append(r)
        if r.get('failed'):
            print("[%s, %s] FAILED: best LB0 %s at K=%d" % (r['delta'][0], r['delta'][1], r['LB0'], r['K']), flush=True)
            continue
        print("[%s, %s] s=[%.4f, %.4f] %s K=%d %s LB0 %.6f F0 %.4f G %s | eta0 %s LBeta %.6f F0eta %.4f Geta %s c %.6f C_hj %s | max rel width %s  max cancellation %s  arb inside %s  %.0fs" % (
            r['delta'][0], r['delta'][1], float(Fr(r['s'][0])), float(Fr(r['s'][1])), kind, r['K'], ','.join(cons),
            float(Fr(r['LB0'])), float(Fr(r['F0_0'])), {k: float(Fr(v)) for k, v in r['Gk_0'].items()}, r['eta0'],
            float(Fr(r['LBeta'])), float(Fr(r['F0eta'])), {k: float(Fr(v)) for k, v in r['Gketa'].items()}, float(Fr(r['c'])),
            {k: float(Fr(v)) for k, v in r['C_hj'].items()}, max(fm['rel_width'] for fm in r['forms']),
            max(float(fm['cancellation']) for fm in r['forms']), all(fm['arb_inside'] for fm in r['forms']), time.time() - t0), flush=True)
    out = dict(version=1, m=m, s_range=["%d" % (2 * m - 1), "%d" % (2 * m + 1)], J=J, digits=DIG, claim_digits=CLAIM_DIG,
               coef_den=O.COEF_DEN, bohr_mollerup_n=H.BM_N, constants=H.constants_json(Kc), constant_sources=rec,
               intervals=results)
    with open(out_path, 'w') as fh:
        json.dump(out, fh, indent=1)
    print("written %s in %.0f s" % (os.path.basename(out_path), time.time() - t0))


if __name__ == '__main__':
    main()
