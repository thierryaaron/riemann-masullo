"""LineCapHigherJetBound for 5 < s <= 9 with no special constants: one delta-interval [-1, 1] per cap
size m (s in [2m - 2, 2m + 2], which contains (2m - 1, 2m + 1]), where every form is an exact rational.

At the orders +-1, Lemma C.1 has b an even integer, Gamma(b) a factorial and cos(pi b/2) = +-1, so each
form is a rational (and equals |u'|^2 or |U_1|^2, which verify_hj_exact.py also checks directly).
Convexity in delta (D2) and log-convexity (N_k^2) bound every delta in [-1, 1] by the endpoint
values, so a single interval suffices: the higher-jet bound needs only finiteness, not a sign.

Psi = psi_m + p with Psi continuous and of mean zero (it is paired at the orders +1 and -1);
chi and the competitors are continuous (profiles C^m, as sobM s = m for s >= 2m needs).

Usage: python3 make_hj_exact.py      (writes cert_hj_exact.json)
"""
import sys, os, json, math, random, time
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lfcore_high as H
import lfcore as L
import certcore as CC
import opt_high as O
from make_cert_high import form_record, pw_json, plain, abs_bound, S_, CLAIM_DIG, ND

K_DEG = 8


def choose(S, da, db):
    """chi minimising max_x D2(x), each competitor f_k minimising max_x N_k^2(x) (minimax over lambda);
    Psi: the free shift parameter (m = 4) by a 1-D search on max_x D2(x)."""
    ed = O.EndpointData(S, 'CONT', da, db, ('cont', 'mean0'))
    nz = len(ed.Z)
    best_chi = None
    lams = [i / 40 for i in range(41)]
    ys = [np.zeros(nz)] if nz == 0 else [np.array([v]) for v in np.linspace(-0.05, 0.05, 41)]
    for lam in lams:
        Gl = lam * ed.G[0] + (1 - lam) * ed.G[1]
        Mchi = np.column_stack([O.lsolve(Gl, ed.Bm[:, j]) for j in range(ed.nf)])
        for y in ys:
            c = np.concatenate([[1.0], y])
            chi = Mchi @ c
            v = max(c @ ed.QP[x] @ c - 2 * c @ ed.Bm.T @ chi + chi @ ed.G[x] @ chi for x in range(2))
            if best_chi is None or v < best_chi[0]:
                best_chi = (v, y, chi)
    comps = []
    for i in range(len(ed.comps)):
        bc = None
        for lam in lams:
            Gl = lam * ed.G[0] + (1 - lam) * ed.G[1]
            d = -O.lsolve(Gl, lam * ed.g[0][i] + (1 - lam) * ed.g[1][i])
            v = max(ed.q[x][i] + 2 * ed.g[x][i] @ d + d @ ed.G[x] @ d for x in range(2))
            if bc is None or v < bc[0]:
                bc = (v, d)
        comps.append(bc[1])
    o = dict(y=best_chi[1], chi=best_chi[2], dk=comps, t=1.0)
    X = O.exact_objects(S, ed, o)
    return X


def build(m, Kc, rng):
    S = O.Setup(m, K_DEG)
    da, db = Fr(-1), Fr(1)
    X = choose(S, da, db)
    dat, dat0, datk = CC.data_vectors(m)
    ks = sorted(datk)
    Psi, chi = plain(X['Psi']), plain(X['chi'])
    fk = {k: plain(X['fk'][k]) for k in ks}
    forms, claims, trip = [], {}, {}
    for x in (da, db):
        for nm, fun, s, Kk in [('P', Psi, -x, m - 1), ('R', chi, x, K_DEG)] + [('N%d' % k, fk[k], x, K_DEG) for k in ks]:
            rec, tr, val = form_record('%s(%s)' % (nm, S_(x)), fun, s, Kk, Kc, cap_arb=True)
            assert val.lo == val.hi, "integer order: the form must be an exact rational"
            rec['claim_upper'] = S_(val.hi)
            forms.append(rec)
            claims[(nm, x)] = val.hi
            trip[(nm, x)] = tr
    Bc = L.l2(Psi, chi)
    D2 = {x: claims[('P', x)] - 2 * Bc + claims[('R', x)] for x in (da, db)}
    Dbar = max(D2.values())
    ck = {k: CC.const_of(Psi, datk[k], m) for k in ks}
    Nkbar = {k: max(claims[('N%d' % k, x)] for x in (da, db)) for k in ks}
    Gk0 = {k: abs_bound(ck[k], Dbar * Nkbar[k]) for k in ks}
    prim = {}
    for nm, u in [('chi', chi)] + [('f%d' % k, fk[k]) for k in ks]:
        ok, A2, L2, Am, prims = CC.primitive_norms(u, m)
        assert ok
        prim[nm] = dict(A1=L.l2(prims[0], prims[0]), A2=A2, L2=L2, Am=Am)
    Qbar = {'chi': max(claims[('R', x)] for x in (da, db))}
    Qbar.update({'f%d' % k: Nkbar[k] for k in ks})
    # the actual orders are delta <= 1/2, so the 'H' weight uses max(delta, 0) <= 1/2
    GW = {nm: CC.gap_weight(v['A1'], v['A2'], v['L2'], v['Am'], Qbar[nm], Fr(1, 2)) for nm, v in prim.items()}
    W = {nm: GW[nm][1] for nm in prim}
    # the actual orders are delta in (-1/2, 1/2]: sigma <= m + 1/2, Ec >= (m + 1/2) 2^(m - 3/2)
    Ec = L.dec_ceil((m + Fr(1, 2)) * Fr(2) ** (m - 2) * L.isqrt_ceil(2, 12), 6)
    rows = {}
    for eta0 in (Fr(1), Fr(1, 4), Fr(1, 16)):
        e2 = Ec * eta0 * eta0
        Ge = {k: abs_bound(ck[k], (Dbar + e2 * W['chi']) * (Nkbar[k] + e2 * W['f%d' % k])) for k in ks}
        Chj = {k: L.dec_ceil(Ge[k] / 2 ** k, ND) for k in ks}
        rows[S_(eta0)] = dict(Gketa={str(k): S_(Ge[k]) for k in ks}, C_hj={str(k): S_(Chj[k]) for k in ks},
                              C=S_(max(Chj.values())))
    cont = all(row[0] == 0 for u in [chi] + [fk[k] for k in ks] for row in L.jumps(u, K_DEG))
    assert cont
    assert CC.midpoint_identity_check(Psi, m, rng)
    return dict(m=m, delta=[S_(da), S_(db)], s=[S_(2 * m + 2 * da), S_(2 * m + 2 * db)], covers="(%d, %d]" % (2 * m - 1, 2 * m + 1),
                kind='CONT', profiles="C%d" % m, constraints=['cont', 'mean0'], K=K_DEG,
                p=[S_(a) for a in X['a']], Psi=pw_json(Psi), chi=pw_json(chi), fk={str(k): pw_json(fk[k]) for k in ks},
                forms=forms, B=S_(Bc), D2={S_(x): S_(D2[x]) for x in (da, db)}, const_k={str(k): S_(ck[k]) for k in ks},
                Gk_0={str(k): S_(Gk0[k]) for k in ks},
                prim={nm: dict(A1=S_(v['A1']), A2=S_(v['A2']), L2=S_(v['L2']), Am=S_(v['Am']), Qbar=S_(Qbar[nm]), gap_mode=GW[nm][0], W=S_(W[nm])) for nm, v in prim.items()},
                Ec=S_(Ec), eta_table=rows)


def main():
    t0 = time.time()
    Kc, rec = H.build_constants(2, 2, 30)          # only Gamma(1), integer orders: the table is not used
    out = dict(version=1, K=K_DEG, intervals=[])
    for m in (3, 4):
        r = build(m, Kc, random.Random(99 + m))
        out['intervals'].append(r)
        print("m = %d: delta in [-1, 1], s in [%s, %s]; |g_k(1)| <= %s at eta -> 0; for eta <= eta0: %s  (%.0f s)" % (
            m, r['s'][0], r['s'][1], {k: float(Fr(v)) for k, v in r['Gk_0'].items()},
            {e: {k: float(Fr(v)) for k, v in row['Gketa'].items()} for e, row in r['eta_table'].items()}, time.time() - t0), flush=True)
        print("   Lean constants (C, eta0): %s" % {e: float(Fr(row['C'])) for e, row in r['eta_table'].items()}, flush=True)
    with open(os.path.join(HERE, 'cert_hj_exact.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print("written cert_hj_exact.json in %.0f s" % (time.time() - t0))


if __name__ == '__main__':
    main()
