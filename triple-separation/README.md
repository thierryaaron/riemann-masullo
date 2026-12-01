# Does the width-zero statement imply triple separation? (issue #7406, 2 < s ≤ 3)

This package holds one study for issue #7406 of a Lean formalisation project, in three rounds. Each round has a referee report. The package also holds the scripts, their outputs and the referees' re-runs.

**Provenance.** The study, the scripts and the referee reports were written by AI agents (Claude models). Each referee was a separate agent instance asked to look for errors. No human has checked any of it. Read every claim with that in mind. Claims carry markers: [P] means proved on paper in these notes, [P+C] proved on paper with a finite list of inequalities checked by computer in ball arithmetic (interval arithmetic with rigorous error bounds), [N] numerical evidence, [S] a sketch with a named gap, and [M] stated from memory and not checked against a source.

## The question

The issue concerns Theorem 10.4.3.5(2) of the source text (p. 472), in the case of **width zero**. In that case all the zeros considered lie on one vertical line Re w = a, and each zero is described by its height γ.

The setting uses the following objects.

- **Zeros of one angular type.** The zeros of one Hecke L-function. Over ℚ these are the zeros of one Dirichlet L-function.
- **Sobolev order s.** Functions of the height variable are measured in the Sobolev space H^{s/2}, whose norm weights the Fourier transform by (1 + τ²)^{s/2}. This study treats 2 < s ≤ 3.
- **Lift of a zero ζ.** The function ℓ_ζ of smallest H^{s/2} norm that equals 1 at ζ and 0 at every other zero.
- **Test.** A compactly supported smooth function on the idele class group. On the line it acts by multiplying functions of the height by a smooth bounded function M, its Mellin transform.
- **Row of a zero.** The trace norm b_ζ of the rank-one operator ("geometric block") attached to the zero. It equals a constant times the norm of (M − M(ζ))ℓ_ζ.
- **Row factor.** Φ_ζ, the H^{s/2} norm of (t − γ)ℓ_ζ. It is the part of the row that does not depend on the test.
- **The statement.** The open Lean statement: for every test, the trace norms of the sums of blocks over finite sets of zeros are bounded.
- **`LineTripleSep` (triple separation).** For every test there are c > 0 and N such that any three distinct zeros of one type, near height γ, are not all within c(1 + |γ| + size)^(−N) of each other. Here size is the archimedean size of the character. In words, no three zeros cluster super-polynomially tightly.
- **PolyΦ.** For each type, every row factor is bounded by a polynomial in the height: Φ_ζ ≤ C(1 + |γ_ζ|)^K.

The formalisation already proves, over ℚ, that the statement is equivalent to polynomial separation of zeros (`LinePolySep`) exactly when it implies `LineTripleSep`. **So the question is whether the statement implies `LineTripleSep`.**

## The answer in short

- **What is proved about the statement.**
  - A "first-moment lemma" (round 1). If a cluster of n zeros with diameter d has no other zero within distance 2r of its centre, then some zero of the cluster has row factor at least c·n^(−3/2)·r^(β/2)·d^(1−β), with β = s − 1. This holds whatever the zeros outside the window do.
  - **Link (R)** (round 2, Theorem R). The statement bounds every row factor polynomially in the height, that is, it implies PolyΦ.
  - **The characterisation** (round 2). In the one-dimensional model with a zero count, the statement holds for every test exactly when PolyΦ holds.
- **What it gives.** Run along a chain of growing clusters, the lemma gives a **weak** triple separation: diameter at least exp(−Q^c) for s < 3, and at least Q^(−C log Q) at s = 3, where Q is the height plus the size. It also gives a **reduction**: the statement together with `LineKSep(A)` implies `LineTripleSep`. Here `LineKSep(A)` says that no A distinct zeros of one type lie within a polynomially small interval. Both results used link (R), which round 2 proves.
- **Why the method cannot do better.** "Hidden triples" are synthetic zero sets, not zeros of any L-function. Each contains a tight triple surrounded by nested **screens**: rings of extra zeros at tuned positions that cancel the triple's influence as seen from outside. Round 3 proves, at the 19 values s = 2.05, 2.10, …, 2.95, that the row factors of a hidden triple stay below C·D^{1−β}, however many screens it has, once the scale D of its outermost screen is small enough (Theorem A). It then builds a synthetic zero set that satisfies the statement for every test, zero counting and relative separation, and fails `LineTripleSep` (Theorem B). So at those values of s these three properties alone cannot prove `LineTripleSep`. At s = 3, and for the values of s between the 19, this is still numerical evidence only.
- **What is not decided.** Whether the zeros of actual Dirichlet L-functions satisfy `LineTripleSep`. Nothing here bears on that.

## Status, following the referee reports

| claim | status, as the referee reports put it | where |
|---|---|---|
| First-moment lemma | proved. review_triple checked each step | report §2.1, review_triple |
| Numerics of round 1 | reproduce digit for digit in the referee's re-runs (review_triple) | `attack_triple/`, `referee/` |
| Moment lemma ‖(x − ζ)^j ℓ_ζ‖ ≤ C_{σ,j}Φ_ζ, and localisation relative to Φ | review_round2: holds | round2 §1.2 |
| Link (R), Theorem R | review_round2: "holds. No real gap". Absolute constants and one clash of notation still need tidying (F3) | round2 §1.3 to §1.5 |
| Converse row bound, and the characterisation (statement ⇔ PolyΦ) | review_round2: holds on paper in the one-dimensional model with zero counting. The Lean form needs the extra hypotheses of the existing Lean converse (U1) | round2 §1.6 |
| Weak triple separation, and the reduction to `LineKSep(A)` | now rest on (R), which is proved. review_round2 gives each probability 0.85 | report §2.3, §2.5, round2 §1.7 |
| Lean plan, statements L1 to L7 | a plan of about 4,700 to 7,000 lines (round 2 §3). review_round2 gives 0.25 to it landing within 1.5 times that | round2 §3 |
| Theorem A: uniform hiding in depth, and the law max Φ ≤ C·D^{1−β} for outer scale D, at s = 2.05, 2.10, …, 2.95 | [P+C]. review_round3: holds, with no error in any [P] or [P+C] step. The three finite checks (C1) to (C3) in ball arithmetic, on which the proof rests, were independently re-implemented and pass at all 19 values. D₀ and C are not explicit, and D₀ can be astronomically small near the ends of the grid (U3) | round3 §1 to §4, review_round3 §3.1 to §3.4 |
| Theorem B: the synthetic refutation at the same 19 values | [P+C], given round-2 items that their reviews passed. review_round3 found the assembly to hold, and its second round found that it "goes through" with Lemma 5.2 | round3 §5, review_round3 §3.5, §6.2 |
| Lemma 5.2: the moment lemma and the row bound for infinite synthetic zero sets | review_round3, second round: holds. For Theorem B it resolves the open point U3 of review_round2 | round3 §5.2, review_round3 §6.1 |
| s = 3, and the values of s between the 19 | not proved. At s = 3 the evidence is numerical (10 levels), and round 3 §6 says where the proof breaks. Between the 19 values there is a numerical scan only | round3 §6, §7 |
| Illustrations of round 3 at s = 2.5 | numerical. The levels interleave there, so they lie outside the geometry of the proof (review_round3 F2, fixed in the revision) | round3 §0, §4.7 |

Rounds 1 and 3 were revised after review. The report (`report.md`) has the referee's five corrections applied, marked [corrected]. `round3/round3.md` was revised in place, with the passages marked "[revised after review]", and the second round of `round3/review_round3.md` checks every one of them. Round 2 was not revised. Its failures F1 to F3 are minor, and round 3 cites round 2 only for items that review_round2 passed.

The report, `review_triple.md` and `review_round2.md` also carry notes in square brackets that begin "Audit note". They were added after review, when a separate audit checked every claim the notes make from memory, and `../AUDIT_FIXES.md` lists each one.

## Probabilities

These are modelled judgements, not results.

| outcome | report | review_triple | round 2 | review_round2 | review_round3 |
|---|---|---|---|---|---|
| Synthetic refutation: a synthetic zero set satisfies the full statement, zero counting and relative separation, and fails `LineTripleSep` | 0.9 | 0.8 | 0.9 | 0.85 | 0.94 at the 19 certified values (second round), 0.88 for every s in (2, 3), 0.75 at s = 3 |
| Theorem A at the 19 certified values | not given | not given | not given | not given | 0.95 |
| (R) true | not given | not given | 0.93 | 0.9 | 0.9 |
| Statement ⇔ PolyΦ, on paper | not given | not given | [P] | 0.88 | not given |
| The reduction (statement and `LineKSep(A)` imply `LineTripleSep`) is correct as written | 0.8 | 0.7 | 0.88 | 0.85 | 0.85 |
| Weak triple separation follows from the statement | not given | 0.7 | 0.88 | 0.85 | 0.85 |
| `LineKSep(A)` is known for Dirichlet L-functions | about 0.02 | about 0.02 | about 0.02 | about 0.02 | about 0.02 |
| An unconditional proof that the statement implies `LineTripleSep` is found | about 0.02 | about 0.02 to 0.03 | about 0.02 | about 0.02 | about 0.02 |
| Lean statements L1 to L7 within 1.5 times the estimate | not given | not given | 0.3 | 0.25 | 0.25 |

## Reading order

1. This README.
2. `report.md`, in this order:
   - §0, the verdict.
   - §1, the setting and the identities for the row factor.
   - §2.1, the lemma.
   - §2.3 and §2.5, the chain and the reduction.
   - §3, the hidden triples, with §3.5 for the assembly.
   - §7, the limits.
3. `review_triple.md`: failures F1 to F5, unclear points U1 to U4, the checks that hold, and the referee's probabilities.
4. `round2.md`: link (R) through the moment lemma (§1), the characterisation (§1.6), localisation without separation (§2) and the Lean plan (§3).
5. `review_round2.md`: the referee report on round 2.
6. `round3/round3.md`: Theorem A (§2 to §4), Theorem B and Lemma 5.2 (§5), and why the proof does not reach s = 3 (§6).
7. `round3/review_round3.md`: the referee report on round 3, with its second round (§6) on the revised text.
8. The numerics in `attack_triple/`, `research_7406_mid/`, `round2/`, `round3/` and `referee/`.

The documents also cite material that is not included: the scope notes `scope_7406_forward/scope.md` and `attack.md`, the report of the earlier study `research_7406_mid`, the frozen Lean statements `Frozen.lean`, a local Lean file `build_7406frac/line/FrozenCheck.lean` that restates delivered theorems of #7921, two local listings of Lean signatures (`integ/sig/sig_head.txt`, `f127/after_all.txt`), and Lean files of the formalisation in the checkout `rm-7406f`. Where the report names `scope_7406_forward/attack_triple/`, the files are in `attack_triple/` here.

## Layout

- `report.md`: round 1, with the referee's corrections.
- `review_triple.md`: the referee report on round 1.
- `round2.md`, `review_round2.md`: round 2 and its referee report.
- `round3/`: round 3 (`round3.md`), its referee report (`review_round3.md`), its scripts and their outputs.
  - Part of the proof, in ball arithmetic: `certify_screen.py` → `certify_screen.out` (with an identical re-run, `certify_screen.out2`) and `certify_grid.py` → `certify_grid.out`, the checks (C1) to (C3) at s = 9/4, 5/2, 11/4 and at the 19 values.
  - Numerical only: `check_identities.py`, `check_screen_hat.py`, `family_check.py` with its driver `run_family.sh`, `scan_screens.py` and `explore_leak.py`, each with its outputs.
  - `certify_screen_s.py` → `certify_screen_s.out`: a failed attempt at a continuum in s, kept for the record. It certifies nothing.
  - `review/`: the referee's re-runs (`rerun_*.out`, driver `run_reruns.sh`) and own checks: an independent version of (C1) to (C3) (`indep_krawczyk.py`), the kernel lemmas (`kernel_check*.py`), the screen centres (`centre_compare.py`), the dipole after one screen (`onescreen_check.py`) and an independent computation of the family of Theorem A in ball arithmetic (`indep_family.py`, drivers `run_indep*.sh`).
- `round2/`: the scripts and outputs of round 2.
  - `moments_check.py` → `moments_check.out`: the moment lemma on 48 configurations.
  - `moment_constants.out`: the explicit constants C₂. It has no producing script (review_round2 U4).
  - `decay_scale_check.py` → `decay_scale_check.out`: decay of the lifts outside the cluster, and scaling with the top scale.
  - `s3_screens3_deep.out`, `s3_screens3_R1e12.out`: runs of `attack_triple/s3_screens3.py` at s = 3.
- `rerun_cheap.py`: a quick reproducibility check of round 1.
- `attack_triple/`: the scripts of round 1, the drivers `run_*.sh` and their stored outputs. The main files:
  - `lemma_check.py` → `lemma_check.out`: every inequality of the lemma on 144 configurations.
  - `screen_hp.py` → `screens_hp.txt`, `screen_hp.out`: the screen positions to 60 digits.
  - `triple_screens.py` → `hp.out`: the hidden triples and the threshold scan. Its older outputs are `triple_screens.out` and `threshold.out`.
  - `background_check.py` → `background_check.out`: a hidden triple inside a background lattice.
  - `s3_screens3.py` → `s3_screens3.out`, `s3_screens3_R1e8.out`: the main s = 3 construction. The variants are `s3_screens.py` and `s3_screens2.py`, and `s3_scan.py` scans the one-level condition.
- `research_7406_mid/`: files from an earlier study that the scripts import or the report cites.
  - `lib.py`: the Bessel kernel `kern_mp`.
  - `mpconf.py`: the row factor in high precision, through the function `analyse`.
  - `run_kappa2.py`: the original screens.
  - `run_perfect.py` → `out_perfect_*.txt`: the original hidden pairs.
  - `check_lib.py` → `out_check_lib.txt` and `run_rows_screened.py` → `out_rows_screened.txt`: the numerical evidence for link (R) that round 1 used.
- `referee/`: the referee's re-runs and checks for round 1.
  - `hp_a.out`, `hp_b.out`, `bg.out`, `s3.out`: re-runs of `triple_screens.py`, `background_check.py` and `s3_screens3.py` with the arguments listed below.
  - `mycheck.py` → `prec.out`, `pert.out`: the precision and tuning checks. The kernel check (`mycheck.py kernel`) prints to the terminal.
  - `round2/`: the referee's files for round 2. `c2_check.py` checks the constants C₂, the files `*.rerun` are re-runs, and `triple_screens_deep.py` is a patched copy of `triple_screens.py` for h below the range of double precision. Its run at h = 10^(−512) did not finish (`triple_1e512.out`, `triple_deep.out`).
- `LICENSE`: Apache License 2.0, copied from the formalisation repository.

**Edits made for this package.** No number in any output was changed. The edits were:
- Each script's import path now points to `research_7406_mid/` inside the package.
- `screens_hp.txt` and `s3_screens.py` are found relative to the script that opens them. The scripts of rounds 2 and 3 open `attack_triple/screens_hp.txt` in the same way.
- Stored warnings and tracebacks that contained an absolute file location were shortened to the file name. This affects `research_7406_mid/out_rows_screened.txt`, `round3/certify_screen_s.out`, `round3/review/rerun2_certify_screen_s.out` and `referee/round2/triple_1e512.out`.
- The referee reports' references to their working directories were changed to `referee/`, `referee/round2/` and `round3/review/`, and the drivers `round3/review/run_*.sh` now change to their own directory.
- In rounds 2 and 3, paths of the form `attack_triple/round2/`, `attack_triple/round3/` and `../screens_hp.txt` were changed to the locations in this package.

## Running

Requirements: Python 3 with numpy, scipy and mpmath. The checks of round 3 in ball arithmetic also need python-flint (`pip install python-flint`). The tested versions are Python 3.13, numpy 2.5.3, scipy 1.18.1, mpmath 1.4.1 and python-flint 0.9.0.

**Quick check.** From the package root:

```
python3 rerun_cheap.py
```

It runs `lemma_check.py` in full and four cases of `hp.out` (s = 2.5, h = 10^(−32) and 10^(−64), screen spacing ρ = 0.75 above the threshold and ρ = 0.62 below it). It then compares every printed number with the stored output, to within one unit in its last printed digit. It takes about 30 seconds and ends with `ALL AGREE`.

**Single cases.** Each script states its usage in its docstring. For example:

```
python3 attack_triple/triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64
python3 attack_triple/background_check.py 0.02 0.05 2.5 1e-32
python3 attack_triple/s3_screens3.py 1e5 1,2,3
python3 referee/mycheck.py kernel
python3 referee/mycheck.py precision 1e-64
python3 referee/mycheck.py perturb 1e-128 1e-6,1e-9,1e-12
```

The deepest case, h = 10^(−256), uses 1345 digits and takes between one and three minutes.

**Round 3.** The checks that are part of the proof run from `round3/`:

```
cd round3
python3 certify_screen.py        # (C1) to (C3) at s = 9/4, 5/2, 11/4, compare with certify_screen.out
python3 certify_grid.py          # the same at the 19 values, compare with certify_grid.out
python3 check_identities.py 2.5  # the exact identities of §2, numerically (first half of check_identities.out)
```

`run_family.sh` regenerates the outputs `family_*.out`, and `review/run_reruns.sh` and `review/run_indep*.sh` repeat the referee's runs. These drivers overwrite the stored outputs, so run them on a copy of the package. The referee's independent run at depth L = 24 took about 10 minutes.

**Full runs.** The drivers in `attack_triple/` (`run_hp.sh`, `run_screens.sh`, `run_threshold.sh`, `run_s3.sh` and `run_extra.sh`) regenerate the stored outputs of round 1. They overwrite them, so run them on a copy of the package.

**The referee's re-runs** of round 1 used these arguments:

| output | command |
|---|---|
| `referee/hp_a.out` | `triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64,1e-256`, then `triple_screens.py 2.25 0.3 0.05 perfectHP asym 1e-64` |
| `referee/hp_b.out` | `triple_screens.py 2.5 0.62 0.05 perfectHP asym 1e-32,1e-64,1e-128`, then `triple_screens.py 2.75 0.9 0.05 perfectHP asym 1e-32` |
| `referee/bg.out` | `background_check.py 0.02 0.05 2.5 1e-32` |
| `referee/s3.out` | `s3_screens3.py 1e5 1,2,3,6`, then `s3_screens3.py 1e8 2` |
| `referee/prec.out` | `mycheck.py precision 1e-64` |
| `referee/pert.out` | `mycheck.py perturb 1e-128 1e-6,1e-9,1e-12,1e-20` |

The run times in square brackets in these outputs depend on the machine. Everything else should reproduce exactly.
