"""List, for every interval of cert_m3.json and cert_m4.json, the special constants its forms use:
Gamma at 2^-i (and its reflection 1 - 2^-i), the trigonometric values (the cosine factor
cos(pi b/2) = +-cos(pi/2^i) or +-sin(pi/2^i), and sin(pi 2^-i) for every reflected Gamma(1 - 2^-i)),
and the depth of the square-root chains of 2 and 3 (orders in (1/2^j)Z).  pi enters through every
reflection and through sqrt(pi) = Gamma(1/2).  Reads the
stored metadata (verify_high.py checks it against recomputation)."""
import sys, os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
for path in sys.argv[1:] or [os.path.join(HERE, 'cert_m3.json'), os.path.join(HERE, 'cert_m4.json')]:
    cert = json.load(open(path))
    print("=== %s" % os.path.basename(path))
    print("| delta-interval | K | Gamma values | trigonometric values | roots of 2, 3 |")
    print("|---|---|---|---|---|")
    allg, allt, alld = set(), set(), 0
    for r in cert['intervals']:
        g, t, dep = set(), set(), 0
        for fm in r['forms']:
            b0 = Fr(fm['b0'])
            g.add(b0)
            sign, kind, i = fm['cos']
            if kind != 'one':
                t.add('%s(pi/%d)' % (kind, 2 ** i))
            if fm['gamma_exp'] == 1:                   # Gamma(1 - x) = pi / (sin(pi x) Gamma(x)): needs sin(pi x)
                x = Fr(fm['gamma_primary'])
                t.add('sin(pi/%d)' % x.denominator)
            q = Fr(fm['q']) - (Fr(fm['q']).numerator // Fr(fm['q']).denominator)
            if q:
                dep = max(dep, Fr(q).denominator.bit_length() - 1)
        allg |= g; allt |= t; alld = max(alld, dep)
        gs = ", ".join("Gamma(%s)" % x for x in sorted(g))
        print("| [%s, %s] | %d | %s | %s | %s |" % (r['delta'][0], r['delta'][1], r['K'], gs, ", ".join(sorted(t)) or "none",
                                                  "2^(k/%d), 3^(k/%d)" % (2 ** dep, 2 ** dep) if dep else "integer powers"))
    print("all: Gamma at %s; %s; roots to 1/%d" % (sorted(str(x) for x in allg), sorted(allt), 2 ** alld))
