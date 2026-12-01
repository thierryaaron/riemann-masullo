#!/usr/bin/env python3
"""Re-run the cheap numerics of this package and compare them with the stored outputs.

Usage (from the package root):
    python3 rerun_cheap.py          # the cheap checks, 8 to 15 minutes depending on the load
    python3 rerun_cheap.py --more   # also seven slower checks, about 45 minutes more on a loaded machine

Each check runs one script in its own directory (the scripts import their neighbours),
captures standard output, extracts every number and compares it with the stored output
file, with relative tolerance 1e-6. Lines that are Python warnings are ignored, and so are
the lines "exit 0" that some stored outputs end with. A check may also give the script its
command-line arguments, and for a script that ends each line with its run time ("| 13.1s"
or "(13s)") that last field is not compared.
Requirements: Python 3 with numpy, scipy and mpmath. The cheap checks do not need python-flint.
The round-9 checks r9_xi*.py in --more do (pip install python-flint).
The scripts r8_commutator.py and r9_xi2.py are not included here, because each runs for well over
15 minutes on a loaded machine. Run them by hand from num/ and compare with their outputs.
"""
import os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
CHEAP = [
    ("num", "r5_constants.py", "out_r5_constants.txt", "write-up constants c1, A0, A1, delta_P, delta_M, eps0, C_V"),
    ("num", "r5_constants_c.py", "out_r5_constants_c.txt", "write-up table of A0(c), A1(c, 0.6)"),
    ("num", "r6_S2constants.py", "out_r6_S2constants.txt", "round 6, Lemma S4 constants at s = 2"),
    ("num", "r6_lemmaO4.py", "out_r6_lemmaO4.txt", "round 6, Lemma O4 on random curves"),
    ("num", "r7_deltaX.py", "out_r7_deltaX.txt", "round 7, delta_X with a dense centre scan"),
    ("referee/review_r6/mine", "s2const_tau.py", "out_s2const_tau.txt", "referee, dense-tau constants"),
    ("referee/review_r6/mine", "r7_threshold.py", "out_r7_threshold.txt", "referee, threshold alpha* against C_S"),
    ("referee/checks", "thresh_check.py", "out_thresh_check.txt", "referee, Dirichlet and Dedekind thresholds, two ways"),
    ("referee/checks", "t0_check.py", "out_t0_check.txt", "referee, starting heights"),
    ("num", "r8_band_c.py", "out_r8_band_c.txt", "round 8, per-zero excess X(alpha, c) of Prop O13"),
    ("num", "r9_alphastar.py", "out_r9_alphastar.txt", "round 9, alpha* for C_S = 0.111 and 0.112"),
    ("num", "r10_pointwise_B4.py", "r10_pointwise_B4.out", "round 10, Lemma P (the wide-strip price on the evaluation line)"),
    ("num", "r10_lemma_check.py", "r10_lemma_check.out", "round 10, minimax crossing level against the axis minimum (Theorem SP)"),
    ("num", "r10_curved_xi.py", "r10_curved_xi.out", "round 10, Xi_K with a curved cut (Theorem B3')"),
    ("num", "r10_sp_geometry.py", "r10_sp_geometry_tight.out", "round 10, the component of Theorem SP at a tight level", ["tight"]),
    ("num", "r10_dip_adversary.py", "r10_dip_L120.out", "round 10, first well + guard runs at L = 120", ["120"], True),
    ("num", "zdq_bs12_checks.py", "zdq_out_bs12_checks.txt", "zero-density note, Lemma 2.7, Prop. A and the exponents"),
    ("num", "r11_e11s_constants.py", "r11_out_constants.txt", "round 11, constants of Theorems 1 and 2"),
    ("num", "r11_e11s_corner.py", "r11_out_s2.txt", "round 11, the order-s corner model at s = 2 (Table N1)", ["2", "8", "16", "32", "64"], True),
    ("num", "r11_e11s_corner.py", "r11_out_s3.5.txt", "round 11, the order-s corner model at s = 3.5 (Table N2)", ["3.5", "8", "16", "32"], True),
    ("referee/review_r11/order_s", "lemmaB_check.py", "out_lemmaB_D.txt", "round 11 referee, Lemma B in configuration D (alpha = 0.4)", ["D"]),
    ("referee/review_r11", "e11_rc_hs.py", "out_part1.txt", "round 11, M0 referee's test A, part 1 (pairs across the cuts)", ["1"], True),
    ("referee/review_r11", "e11_rc_hs.py", "out_part2.txt", "round 11, M0 referee's test A, part 2 (|K| scaling)", ["2"], True),
    ("referee/review_r11", "e11_rc_hs.py", "out_part3.txt", "round 11, M0 referee's test A, part 3 (off-line zeros, c = 0.5)", ["3"], True),
    ("referee/review_r11", "e11_rc_hs.py", "out_part4.txt", "round 11, M0 referee's test A, part 4 (near-boundary blocks)", ["4"], True),
    ("num", "r12_g1_profiles.py", "r12_g1_profiles.out", "round 12, E* on the critical line and the 1-D bridge values"),
    ("num", "r12_g3_constants.py", "r12_g3_constants.out", "round 12, the (N) constants K_beta and K_92 of Prop 5.5"),
    ("num", "r12_g4_asym_formula.py", "r12_g4_asym_formula.out", "round 12, Lemma 5.1(c) on random symmetric populations"),
]
MORE = [
    ("num", "r7_weights.py", "out_r7_weights.txt", "round 7, exponential-weight constants (Lemma S9)"),
    ("num", "r7_band_threshold.py", "out_r7_band_threshold.txt", "round 7, Prop O10 exponent and threshold"),
    ("num", "r7_S4test.py", "out_r7_S4test.txt", "round 7, y-space test of Lemma S4 (E18)"),
    ("num", "r9_D.py", "out_r9_D.txt", "round 9, D(eta0) and the cut transfer (Lemma B4)"),
    ("num", "r9_xi3.py", "out_r9_xi3.txt", "round 9, the two forms of Xi_K in a wide cluster (Theorem B3)"),
    ("num", "r9_xi.py", "out_r9_xi.txt", "round 9, Xi_K and the true norm of Pi_K as the depth tends to 0 (Theorem B3)"),
    ("num", "r9_xi2c.py", "out_r9_xi2c.txt", "round 9, cuts that minimise Qhat (Theorem B3)"),
]
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?|[-+]?inf\b")
SKIP = ("Warning", "warn(", "  return", "the requested tolerance", "extrapolation table",
        "best which can be obtained", "If increasing the limit", "subdivisions")
EXIT = re.compile(r"^exit \d+$")
RUNTIME = re.compile(r"(?:\|\s*[\d.]+s|\(\s*[\d.]+s\))\s*$")

def numbers(text, timed=False):
    out = []
    for line in text.splitlines():
        if any(k in line for k in SKIP) or EXIT.match(line.strip()):
            continue
        if timed:
            line = RUNTIME.sub("", line)
        out.extend(float(x) for x in NUM.findall(line))
    return out

def close(a, b):
    if a == b:
        return True
    return abs(a - b) <= 1e-6 * max(abs(a), abs(b), 1e-12)

def run(checks):
    ok = True
    for d, script, stored, what, *opt in checks:
        args = opt[0] if opt else []
        timed = len(opt) > 1 and opt[1]
        cwd = os.path.join(ROOT, d)
        t0 = time.time()
        p = subprocess.run([sys.executable, script, *args], cwd=cwd, capture_output=True, text=True)
        dt = time.time() - t0
        new = numbers(p.stdout, timed)
        old = numbers(open(os.path.join(cwd, stored), encoding="utf-8").read(), timed)
        if p.returncode != 0:
            verdict = f"FAIL (exit code {p.returncode})"
        elif len(new) != len(old):
            verdict = f"FAIL ({len(new)} numbers against {len(old)} stored)"
        else:
            bad = [i for i, (a, b) in enumerate(zip(new, old)) if not close(a, b)]
            verdict = "PASS" if not bad else f"FAIL ({len(bad)} of {len(old)} numbers differ, first: {new[bad[0]]} vs {old[bad[0]]})"
        ok = ok and verdict == "PASS"
        print(f"{verdict:8s} {d}/{' '.join([script, *args])} -> {stored}  [{len(old)} numbers, {dt:.0f} s]  {what}", flush=True)
    return ok

if __name__ == "__main__":
    checks = CHEAP + (MORE if "--more" in sys.argv else [])
    good = run(checks)
    print("ALL PASS" if good else "SOME CHECKS FAILED")
    sys.exit(0 if good else 1)
