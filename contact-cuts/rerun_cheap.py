#!/usr/bin/env python3
"""Re-run the cheap numerics of this package and compare them with the stored outputs.

Usage (from the package root):
    python3 rerun_cheap.py          # the cheap checks, about 3 minutes
    python3 rerun_cheap.py --more   # also three slower checks, about 15 minutes more

Each check runs one script in its own directory (the scripts import their neighbours),
captures standard output, extracts every number and compares it with the stored output
file, with relative tolerance 1e-6. Lines that are Python warnings are ignored.
Requirements: Python 3 with numpy, scipy and mpmath. python-flint is not needed here.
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
]
MORE = [
    ("num", "r7_weights.py", "out_r7_weights.txt", "round 7, exponential-weight constants (Lemma S9)"),
    ("num", "r7_band_threshold.py", "out_r7_band_threshold.txt", "round 7, Prop O10 exponent and threshold"),
    ("num", "r7_S4test.py", "out_r7_S4test.txt", "round 7, y-space test of Lemma S4 (E18)"),
]
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?|[-+]?inf\b")
SKIP = ("Warning", "warn(", "  return", "the requested tolerance", "extrapolation table",
        "best which can be obtained", "If increasing the limit", "subdivisions")

def numbers(text):
    out = []
    for line in text.splitlines():
        if any(k in line for k in SKIP):
            continue
        out.extend(float(x) for x in NUM.findall(line))
    return out

def close(a, b):
    if a == b:
        return True
    return abs(a - b) <= 1e-6 * max(abs(a), abs(b), 1e-12)

def run(checks):
    ok = True
    for d, script, stored, what in checks:
        cwd = os.path.join(ROOT, d)
        t0 = time.time()
        p = subprocess.run([sys.executable, script], cwd=cwd, capture_output=True, text=True)
        dt = time.time() - t0
        new = numbers(p.stdout)
        old = numbers(open(os.path.join(cwd, stored), encoding="utf-8").read())
        if p.returncode != 0:
            verdict = f"FAIL (exit code {p.returncode})"
        elif len(new) != len(old):
            verdict = f"FAIL ({len(new)} numbers against {len(old)} stored)"
        else:
            bad = [i for i, (a, b) in enumerate(zip(new, old)) if not close(a, b)]
            verdict = "PASS" if not bad else f"FAIL ({len(bad)} of {len(old)} numbers differ, first: {new[bad[0]]} vs {old[bad[0]]})"
        ok = ok and verdict == "PASS"
        print(f"{verdict:8s} {d}/{script} -> {stored}  [{len(old)} numbers, {dt:.0f} s]  {what}", flush=True)
    return ok

if __name__ == "__main__":
    checks = CHEAP + (MORE if "--more" in sys.argv else [])
    good = run(checks)
    print("ALL PASS" if good else "SOME CHECKS FAILED")
    sys.exit(0 if good else 1)
