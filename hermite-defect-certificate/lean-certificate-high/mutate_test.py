"""Mutation test of the verifiers: each mutation of a stored certificate must make verify_high.py or
verify_hj_exact.py fail.  Writes the mutated json to a temporary file in this directory, runs the
verifier on it, and reports whether it failed.  Exit status 0 iff every mutation was caught.

The mutations cover cert_m4.json (18), cert_m3.json (the J = 7 constants, the K = 32 interval, the
Psi constraints) and cert_hj_exact.json, including the three gaps of the referee report
(F1: the Bohr-Mollerup index, F2: the cap sizes of the exact certificate, F3: the Psi constraints).

Usage: python3 mutate_test.py
"""
import sys, os, json, copy, subprocess
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(HERE, 'cert_m4.json')))
base3 = json.load(open(os.path.join(HERE, 'cert_m3.json')))
basehj = json.load(open(os.path.join(HERE, 'cert_hj_exact.json')))
S_ = lambda x: "%d/%d" % (Fr(x).numerator, Fr(x).denominator)


def bump(x, rel=Fr(1, 10 ** 6)):
    return S_(Fr(x) * (1 + rel) if Fr(x) != 0 else Fr(1, 2 ** 30))


def mut_chi(c):          # perturb one coefficient of chi
    r = c['intervals'][3]
    r['chi']['1'][2] = bump(r['chi']['1'][2])


def mut_f(c):            # perturb one coefficient of the walls competitor
    r = c['intervals'][2]
    r['f']['0'][3] = bump(r['f']['0'][3])


def mut_psi(c):          # perturb Psi on one piece only
    r = c['intervals'][1]
    r['Psi']['2'][0] = bump(r['Psi']['2'][0])


def mut_kind(c):         # relabel a FULL interval as CONT
    r = c['intervals'][2]
    r['kind'] = 'CONT'


def mut_profiles(c):     # claim C^m for a C^(m-1) interval
    r = c['intervals'][2]
    r['profiles'] = 'C%d' % c['m']


def mut_drop(c):         # remove an interval (coverage)
    del c['intervals'][4]


def mut_lb(c):           # raise LB0 above what the forms give
    r = c['intervals'][5]
    r['LB0'] = S_(Fr(r['const_def']) - Fr(r['Cbar']) / 2 + Fr(1, 10 ** 9))


def mut_claim(c):        # lower a claimed upper bound of a form below its enclosure
    r = c['intervals'][6]
    fm = r['forms'][2]
    fm['claim_upper'] = S_(Fr(fm['claim_upper']) * (1 - Fr(1, 10 ** 3)))


def mut_d2(c):           # lower a D2 claim
    r = c['intervals'][7]
    k = list(r['D2'])[0]
    r['D2'][k] = S_(Fr(r['D2'][k]) * (1 - Fr(1, 10 ** 3)))


def mut_eta(c):          # double eta0
    r = c['intervals'][8]
    r['eta0'] = S_(2 * Fr(r['eta0']))


def mut_c(c):            # double the Lean constant c
    r = c['intervals'][9]
    r['c'] = S_(2 * Fr(r['c']))


def mut_chj(c):          # halve a higher-jet constant
    r = c['intervals'][10]
    k = list(r['C_hj'])[0]
    r['C_hj'][k] = S_(Fr(r['C_hj'][k]) / 2)


def mut_gamma(c):        # tighten a Gamma bound beyond Bohr-Mollerup
    g = c['constants']['Gamma']
    k = '1/8'
    lo, hi = Fr(g[k][0]), Fr(g[k][1])
    g[k] = [S_(lo + (hi - lo) / 2), g[k][1]]


def mut_root(c):         # a wrong square-root bound
    ch = c['constants']['root_3']
    ch[3] = [S_(Fr(ch[3][0]) * (1 + Fr(1, 10 ** 20))), ch[3][1]]


def mut_bracket(c):      # a stored bracket entry
    r = c['intervals'][0]
    fm = r['forms'][0]
    k = list(fm['R'])[0]
    fm['R'][k] = bump(fm['R'][k])


def mut_delta(c):        # reverse an interval
    r = c['intervals'][0]
    r['delta'] = [r['delta'][1], r['delta'][0]]


def mut_ec(c):           # Ec too small
    r = c['intervals'][1]
    r['Ec'] = S_(Fr(r['Ec']) / 2)


def mut_gapmode(c):      # switch a finite-gap weight mode without changing W
    r = c['intervals'][1]
    p = r['prim']['chi']
    p['gap_mode'] = 'Q' if p['gap_mode'] == 'H' else 'H'


def mut_bm_n(c):          # F1: Bohr-Mollerup index changed (the checks use 256^x and 257^x)
    c['bohr_mollerup_n'] = 260


# ---------------------------------------------------------------- cert_m3.json
def m3_label(c):         # F3: the imposed-constraint label of a free row
    c['intervals'][1]['constraints'] = ['cont', 'mean0']


def m3_psi_jump(c):      # bottom Psi discontinuous at 0, with a consistent p
    r = c['intervals'][0]
    for piece in ('1', '2'):
        r['Psi'][piece][0] = S_(Fr(r['Psi'][piece][0]) + Fr(1, 2 ** 16))
    r['p'][0] = S_(Fr(r['p'][0]) + Fr(1, 2 ** 16))


def m3_k32_chi(c):       # the top coefficient of chi on the K = 32 interval
    r = c['intervals'][0]
    r['chi']['0'][31] = bump(r['chi']['0'][31], Fr(1, 10 ** 9))


def m3_g128(c):          # Gamma(1/128) lower bound raised to the middle of its interval
    g = c['constants']['Gamma']['1/128']
    g[0] = S_((Fr(g[0]) + Fr(g[1])) / 2)


def m3_root2_7(c):       # 2^(1/128) upper bound lowered to its lower bound
    ch = c['constants']['root_2']
    ch[7] = [ch[7][0], ch[7][0]]


def m3_drop_bottom(c):   # the bottom interval removed (coverage of s -> 5+)
    del c['intervals'][0]


def m3_k_field(c):       # the K field below the degree
    c['intervals'][0]['K'] = 24


# ---------------------------------------------------------------- cert_hj_exact.json
def hj_drop4(c):         # F2: the m = 4 interval removed
    c['intervals'] = [r for r in c['intervals'] if r['m'] != 4]


def hj_dup3(c):          # F2: m = 3 twice, no m = 4
    c['intervals'] = [c['intervals'][0], copy.deepcopy(c['intervals'][0])]


def hj_psi_jump(c):      # Psi discontinuous, with a consistent p
    r = c['intervals'][0]
    for piece in ('1', '2'):
        r['Psi'][piece][0] = S_(Fr(r['Psi'][piece][0]) + Fr(1, 2 ** 10))
    r['p'][0] = S_(Fr(r['p'][0]) + Fr(1, 2 ** 10))


def hj_ec(c):            # Ec lowered by 1%
    r = c['intervals'][1]
    r['Ec'] = S_(Fr(r['Ec']) * Fr(99, 100))


def hj_eta2(c):          # a row with eta0 = 2
    r = c['intervals'][0]
    r['eta_table']['2'] = r['eta_table']['1']


def hj_c(c):             # the Lean C halved
    row = c['intervals'][0]['eta_table']['1']
    row['C'] = S_(Fr(row['C']) / 2)
    row['C_hj']['2'] = S_(Fr(row['C_hj']['2']) / 2)


V, VHJ = 'verify_high.py', 'verify_hj_exact.py'
MUTS = [(base, V, mu) for mu in [mut_chi, mut_f, mut_psi, mut_kind, mut_profiles, mut_drop, mut_lb, mut_claim, mut_d2,
                                  mut_eta, mut_c, mut_chj, mut_gamma, mut_root, mut_bracket, mut_delta, mut_ec, mut_gapmode,
                                  mut_bm_n]] + \
       [(base3, V, mu) for mu in [m3_label, m3_psi_jump, m3_k32_chi, m3_g128, m3_root2_7, m3_drop_bottom, m3_k_field]] + \
       [(basehj, VHJ, mu) for mu in [hj_drop4, hj_dup3, hj_psi_jump, hj_ec, hj_eta2, hj_c]]

missed = 0
for b0, verifier, mu in MUTS:
    c = copy.deepcopy(b0)
    mu(c)
    tmp = os.path.join(HERE, '_mutated.json')
    json.dump(c, open(tmp, 'w'))
    p = subprocess.run([sys.executable, os.path.join(HERE, verifier), tmp], capture_output=True, text=True)
    caught = p.returncode != 0
    first = next((l for l in p.stdout.splitlines() if l.startswith('FAIL')), None)
    if first is None:
        first = ('(error) ' + (p.stderr.strip().splitlines() or [''])[-1]) if caught else '(no FAIL line)'
    print("%-16s %-18s caught: %-5s  %s" % (mu.__name__, verifier, caught, first[:140]), flush=True)
    missed += not caught
os.remove(os.path.join(HERE, '_mutated.json'))
print("mutations: %d, missed: %d" % (len(MUTS), missed))
sys.exit(1 if missed else 0)
