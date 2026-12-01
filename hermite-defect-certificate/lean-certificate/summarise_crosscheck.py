"""Summary of crosscheck_fourier output.  An interval enclosure uses the script's own exact
comparison ("inside True").  A point enclosure (delta = 0, one exact rational) is compared on the
printed 16-digit values, to relative 1e-15 (crosscheck_fourier.py itself uses relative 1e-25 on
the exact values; the actual agreement is 2e-40 to 2e-41)."""
import sys, re
from fractions import Fraction as Fr
n = bad = 0
worst = 0.0
for line in open(sys.argv[1]):
    m = re.search(r"quad (\S+)\s+enclosure \[(\S+), (\S+)\]", line)
    if not m:
        continue
    q, lo, hi = (float(x) for x in m.groups())
    n += 1
    if lo == hi:      # point enclosure: the printed 16-digit values must agree
        ok = abs(q - lo) <= abs(lo) * 1e-15 and "below claim True" in line
    else:             # interval enclosure: the script's exact comparison
        ok = "inside True" in line and "below claim True" in line
    bad += not ok
    worst = max(worst, abs(q / ((lo + hi) / 2) - 1))
print("forms: %d, outside the enclosure or above the claim: %d, max relative deviation from the centre: %.2e" % (n, bad, worst))
