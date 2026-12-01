"""COMPUTER-ASSISTED (ball arithmetic, python-flint arb): the perfect screen on a CONTINUUM of s.
For s in [S_LO, S_HI] cut into intervals s_i of width DS: with s a ball, (C1') parametric Krawczyk test
    K = c - Pre F(s_i, c) + (I - Pre J(s_i, B)) (B - c)  strictly inside B   (componentwise)
=> for EVERY s in s_i, F(s, .) has exactly one zero in B [Krawczyk, M; F, J evaluated with s as a ball].
(C2') Gamma positive definite on s_i x B (6 leading minors > 0), (C3') 1 < mu < nu on B.
Centres c come from a plain Newton continuation (not part of the proof: only the ball checks are).
F, J as in certify_screen.py (same formulas, imported).  usage: certify_screen_s.py S_LO S_HI DS [prec]"""
import sys, time
from flint import arb, arb_mat, ctx
import certify_screen as cs          # reuses FJ(b, mu, nu) (its module-level loop is guarded below)
s_lo, s_hi, ds = (arb(x) for x in sys.argv[1:4]); ctx.prec = int(sys.argv[4]) if len(sys.argv) > 4 else 256
hp = {l.split()[0]: (l.split()[1], l.split()[2]) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}

def newton(b, m, n, it=8):
    for _ in range(it):
        (f0, f1), J, _ = cs.FJ(b, arb(m), arb(n))
        J = [[float(J[i][j].mid()) for j in range(2)] for i in range(2)]
        f0, f1 = float(f0.mid()), float(f1.mid())
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        m -= (J[1][1] * f0 - J[0][1] * f1) / det; n -= (-J[1][0] * f0 + J[0][0] * f1) / det
    return m, n

def check(s_mid, s_rad, m, n):
    b_ball = arb(s_mid - 1, s_rad); b_mid = arb(s_mid - 1)
    c = (arb(m), arb(n))
    Fc, Jc, _ = cs.FJ(b_mid, c[0], c[1])
    J = [[float(Jc[i][j].mid()) for j in range(2)] for i in range(2)]
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    Pre = [[arb(J[1][1] / det), arb(-J[0][1] / det)], [arb(-J[1][0] / det), arb(J[0][0] / det)]]
    Fs, _, _ = cs.FJ(b_ball, c[0], c[1])
    PF = [Pre[i][0] * Fs[0] + Pre[i][1] * Fs[1] for i in range(2)]
    wv = [3 * float(abs(PF[i]).upper()) + 1e-30 for i in range(2)]     # box half-widths
    B = (arb(m, wv[0]), arb(n, wv[1]))
    _, JB, GB = cs.FJ(b_ball, B[0], B[1])
    dl = (arb(0, wv[0]), arb(0, wv[1]))
    ok = True
    for i in range(2):
        M = [(1 if i == k else 0) - (Pre[i][0] * JB[0][k] + Pre[i][1] * JB[1][k]) for k in range(2)]
        Ki = -PF[i] + M[0] * dl[0] + M[1] * dl[1]
        ok = ok and bool(abs(Ki).upper() < arb(wv[i]) * arb("0.999"))
    minors = [arb_mat([[GB[i, j] for j in range(k)] for i in range(k)]).det() for k in range(1, 7)]
    pd = all(bool(mm > 0) for mm in minors)
    sep = bool(B[0] > 1) and bool(B[0] < B[1])
    return ok and pd and sep, wv, min(float(mm.lower()) for mm in minors)

t0 = time.time()
DSMAX = float(ds.mid()); DSMIN = DSMAX / 2 ** 12
out = []
for direction in (+1, -1):
    s = 2.25; mm, nn = float(hp["2.25"][0]), float(hp["2.25"][1]); step = DSMAX / 16
    while (direction > 0 and s < float(s_hi.mid()) - 1e-15) or (direction < 0 and s > float(s_lo.mid()) + 1e-15):
        lo, hi = (s, min(s + step, float(s_hi.mid()))) if direction > 0 else (max(s - step, float(s_lo.mid())), s)
        smid = (lo + hi) / 2
        try:
            m2, n2 = newton(arb(smid - 1), mm, nn)
            ok, wv, minmin = check(smid, (hi - lo) / 2 * (1 + 1e-9), m2, n2)
        except ZeroDivisionError:
            ok = False
        if ok:
            out.append((lo, hi, m2, n2, wv, minmin)); mm, nn = m2, n2
            s = hi if direction > 0 else lo
            step = min(step * 2, DSMAX)
        else:
            step /= 2
            if step < DSMIN:
                print(f"STOP: no certified step at s = {s:.6f} (direction {direction})", flush=True); break
out.sort()
# contiguity check of the certified cover
cov_lo, cov_hi = out[0][0], out[0][1]
for lo, hi, *_ in out[1:]:
    assert abs(lo - cov_hi) < 1e-15 or lo <= cov_hi, (lo, cov_hi)
    cov_hi = max(cov_hi, hi)
print(f"{len(out)} certified s-intervals, contiguous cover [{cov_lo:.6f}, {cov_hi:.6f}], time {time.time()-t0:.0f}s")
for lo, hi, m2, n2, wv, minmin in out[::max(1, len(out) // 15)] + [out[-1]]:
    print(f"  s in [{lo:.6f}, {hi:.6f}]: mu~{m2:.8f} nu~{n2:.6f}  box half-widths {wv[0]:.1e},{wv[1]:.1e}  min leading minor >= {minmin:.4g}")
