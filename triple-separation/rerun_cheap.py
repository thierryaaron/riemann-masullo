"""Re-run a fast subset of the numerics and compare with the stored outputs.

What it runs (a few minutes in total on one core):
  1. attack_triple/lemma_check.py, every inequality of the first-moment lemma on 144 configurations,
     compared line by line with attack_triple/lemma_check.out;
  2. four hidden-triple cases of attack_triple/hp.out (s = 2.5, h = 1e-32 and 1e-64, at rho = 0.75,
     above the threshold, and rho = 0.62, below it).

Comparison: the text of each line must agree once numbers are masked, and every number must agree with
the stored one to within one unit in its last printed digit (relative 1e-6 at least). Run times in
square brackets are ignored. The exit code is 0 when everything agrees.

usage: python3 rerun_cheap.py
"""
import os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "attack_triple")
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?")
TIMING = re.compile(r"\[[^\]]*s(?:, dps \d+)?\]")


def run(args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONWARNINGS="ignore")
    t0 = time.time()
    out = subprocess.run([sys.executable] + args, cwd=A, env=env, capture_output=True, text=True)
    if out.returncode != 0:
        print(out.stderr)
        raise SystemExit(f"FAILED to run {' '.join(args)}")
    return [l for l in out.stdout.splitlines() if l.strip()], time.time() - t0


def ulp(tok):
    """One unit in the last printed digit of a numeric token."""
    mant, _, exp = tok.lower().partition("e")
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 10.0 ** (-dec + (int(exp) if exp else 0))


def same(new, old):
    new, old = TIMING.sub("", new).strip(), TIMING.sub("", old).strip()
    if NUM.sub("#", new) != NUM.sub("#", old):
        return False, "text differs"
    for a, b in zip(NUM.findall(new), NUM.findall(old)):
        x, y = float(a), float(b)
        if abs(x - y) > max(1.0001 * ulp(b), 1e-6 * abs(y)):
            return False, f"{a} vs stored {b}"
    return True, ""


def compare(label, new_lines, old_lines):
    bad = 0
    for n, o in zip(new_lines, old_lines):
        ok, why = same(n, o)
        if not ok:
            bad += 1
            print(f"  MISMATCH ({why}):\n    new:    {n}\n    stored: {o}")
    if len(new_lines) != len(old_lines):
        bad += 1
        print(f"  MISMATCH: {len(new_lines)} lines against {len(old_lines)} stored")
    print(f"{label}: {len(new_lines)} lines compared, {bad} mismatches")
    return bad == 0


def stored(path, prefixes):
    lines = open(path).read().splitlines()
    return [next(l for l in lines if l.startswith(p)) for p in prefixes]


ok = True
new, dt = run(["lemma_check.py"])
old = [l for l in open(os.path.join(A, "lemma_check.out")).read().splitlines() if l.strip()]
ok &= compare(f"lemma_check.py [{dt:.0f}s]", new, old)

for rho in ("0.75", "0.62"):
    new, dt = run(["triple_screens.py", "2.5", rho, "0.05", "perfectHP", "asym", "1e-32,1e-64"])
    old = stored(os.path.join(A, "hp.out"),
                 [f"s=2.5 rho={float(rho)} perfectHP asym h={h}" for h in ("1e-32", "1e-64")])
    ok &= compare(f"triple_screens.py s=2.5 rho={rho} h=1e-32,1e-64 [{dt:.0f}s]", new, old)

print("ALL AGREE" if ok else "SOME OUTPUTS DIFFER")
sys.exit(0 if ok else 1)
