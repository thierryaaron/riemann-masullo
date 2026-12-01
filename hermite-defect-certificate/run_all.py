"""Run every certification of this package and compare with the stored outputs.

Usage (from any directory):
    python3 run_all.py                 # all certifications and tests, 4 at a time
    python3 run_all.py --jobs 1        # one at a time
    python3 run_all.py --skip-quadrature   # skip the slow double-precision quadrature test
    python3 run_all.py --independent   # also re-run the independent Fourier-side checks
                                       # (cmp_cert.py: defect and F0 forms, cmp_gk.py: higher jets)

Fresh outputs are written to ./rerun/ (next to this file). Each one is compared byte for byte with
./outputs/. The exit status is 0 when every comparison matches.
"""
import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "certify")
STORED = os.path.join(HERE, "outputs")
RERUN = os.path.join(HERE, "rerun")
INDEP = os.path.join(HERE, "independent_check")

# (output file, list of argument lists; the stdout of all of them is concatenated)
JOBS = [
    ("b1_exact_test.out", [["b1_exact_test.py"]]),
    ("b1_guard_test.out", [["b1_guard_test.py"]]),
    ("b1_cert.out", [["b1_cert.py"]]),
    ("b1_cert_m3.out", [["b1_cert_m.py", "3"]]),
    ("b1_cert_m4.out", [["b1_cert_m.py", "4"]]),
    ("b1_cert_m3_low.out", [["b1_cert_m3_low.py"]]),
    ("b1_cert_last.out", [["b1_cert_last.py", "4", "12"], ["b1_cert_last.py", "4", "16"],
                          ["b1_cert_last.py", "3", "12"], ["b1_cert_last.py", "2", "12"]]),
    ("b1_gk_m3low.out", [["b1_gk.py", "m3low"]]),
    ("b1_gk_m3.out", [["b1_gk.py", "m3"]]),
    ("b1_gk_m4.out", [["b1_gk.py", "m4"]]),
    ("b1_exact_test2.out", [["b1_exact_test2.py"]]),
]
# (script, case): cmp_cert.py checks the defect and F0 forms, cmp_gk.py the higher-jet forms
INDEP_CASES = [("cmp_cert.py", c) for c in ["m2lo", "m2mid", "m2hi", "m4last16", "m3low"]] + \
              [("cmp_gk.py", c) for c in ["m4lo", "m4last16", "m3low"]]


def run_job(name, cmds, cwd):
    t0 = time.time()
    out = []
    for args in cmds:
        r = subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True)
        out.append(r.stdout)
        if r.returncode != 0:
            out.append("\n[exit status %d]\n%s" % (r.returncode, r.stderr))
    return name, "".join(out), time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--skip-quadrature", action="store_true")
    ap.add_argument("--independent", action="store_true")
    a = ap.parse_args()
    os.makedirs(RERUN, exist_ok=True)
    jobs = [j for j in JOBS if not (a.skip_quadrature and j[0] == "b1_exact_test2.out")]
    t0 = time.time()
    ok_all = True
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        futures = [ex.submit(run_job, name, cmds, CERT) for name, cmds in jobs]
        for fut in futures:
            name, text, dt = fut.result()
            with open(os.path.join(RERUN, name), "w") as fh:
                fh.write(text)
            with open(os.path.join(STORED, name)) as fh:
                stored = fh.read()
            same = text == stored
            ok_all &= same
            print(f"{name:22s} {dt:7.1f} s   {'identical to stored output' if same else 'DIFFERS from stored output'}",
                  flush=True)
            if not same:
                new, old = text.splitlines(), stored.splitlines()
                for i, (x, y) in enumerate(zip(new, old)):
                    if x != y:
                        print(f"   first difference at line {i + 1}:\n   stored: {y}\n   rerun : {x}")
                        break
                if len(new) != len(old):
                    print(f"   line counts: stored {len(old)}, rerun {len(new)}")
    if a.independent:
        with ThreadPoolExecutor(max_workers=a.jobs) as ex:
            futures = [ex.submit(run_job, "%s_%s.out" % (scr[:-3], c), [[scr, c]], INDEP) for scr, c in INDEP_CASES]
            for fut in futures:
                name, text, dt = fut.result()
                with open(os.path.join(RERUN, name), "w") as fh:
                    fh.write(text)
                rows = [l for l in text.splitlines() if l.strip().startswith("s=")]
                good = rows and all(l.rstrip().endswith("OK") for l in rows)
                ok_all &= bool(good)
                print(f"{name:26s} {dt:7.1f} s   independent check: {len(rows)} quadratic forms, "
                      f"{'all agree (OK)' if good else 'MISMATCH or error'}", flush=True)
    print(f"total wall time {time.time() - t0:.1f} s; {'ALL MATCH' if ok_all else 'SOME DIFFER'}")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
