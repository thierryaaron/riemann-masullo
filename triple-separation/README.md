# Does the width-zero statement imply triple separation? (issue #7406, 2 < s ≤ 3)

This package holds one study for issue #7406 of a Lean formalisation project, together with a referee report on it, the scripts, their outputs and the referee's re-runs.

**Provenance.** The study, the scripts and the referee report were written by AI agents (Claude models). The referee was a separate agent instance asked to look for errors. No human has checked any of it. Read every claim with that in mind. Claims carry markers: [P] means proved on paper in these notes, [N] numerical evidence, [S] a sketch with a named gap, and [M] stated from memory and not checked against a source.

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

The formalisation already proves, over ℚ, that the statement is equivalent to polynomial separation of zeros (`LinePolySep`) exactly when it implies `LineTripleSep`. **So the question is whether the statement implies `LineTripleSep`.**

## The answer in short

- **What is proved.** A "first-moment lemma". If a cluster of n zeros with diameter d has no other zero within distance 2r of its centre, then some zero of the cluster has row factor at least c·n^(−3/2)·r^(β/2)·d^(1−β), with β = s − 1. This holds whatever the zeros outside the window do.
- **What it gives.** Run along a chain of growing clusters, it gives a **weak** triple separation: diameter at least exp(−Q^c) for s < 3, and at least Q^(−C log Q) at s = 3, where Q is the height plus the size. It also gives a **reduction**: the statement together with `LineKSep(A)` implies `LineTripleSep`. Here `LineKSep(A)` says that no A distinct zeros of one type lie within a polynomially small interval. Both results need **link (R)**, explained below.
- **Why the method cannot do better.** "Hidden triples" are synthetic zero sets, not zeros of any L-function. Each contains a tight triple surrounded by nested **screens**: rings of extra zeros at tuned positions that cancel the triple's influence as seen from outside. In these sets every row factor stays bounded while the triple's diameter shrinks to 10^(−256). The threshold for the screen spacing predicted by the lemma is attained. This suggests that no argument using only what the statement says about the rows can prove `LineTripleSep`.
- **Link (R).** The claim that the statement bounds every row factor polynomially in the height. It is a sketch, with numerical support.

## Status, following the referee review

1. **The lemma is proved.** The referee checked each step: the duality with an explicit test function, the scaling, the Schur-complement comparison and the moment bound. The lemma needs only a bound on the row factors, not link (R).
2. **The numerics reproduce.** The referee re-ran representative cases, including the 10^(−256) configuration, the background check and the s = 3 screens, and got the stored outputs digit for digit. The results do not change at 1.5 times the working precision. The Bessel kernel agrees with direct quadrature, and the required tuning accuracy of the screens was confirmed by perturbing them. `rerun_cheap.py` (below) repeats a fast subset.
3. **The refutation is evidence, not a proof.** The numerics cover finite clusters of up to 189 zeros, with and without one background lattice. Turning them into one infinite zero set that satisfies the full statement is a sketch (report §3.5).
4. **The assembly needs an unproved localisation estimate.** For the rows to be summable, the lifts must decay quickly away from their zero. The available localisation result (#7921) assumes polynomial separation, which these configurations violate on purpose. A new estimate is needed. It is plausible but not proved.
5. **The positive results rest on link (R), which is a sketch.** This covers the weak triple separation, the direct estimate in row form and the reduction to `LineKSep(A)`. The numerical support for (R) comes from single-level screened pairs at moderate scales, not from the deep multi-level clusters where it matters most.

The report (`report.md`) has the referee's five corrections applied, marked [corrected]. The report and `review_triple.md` also carry notes in square brackets that begin "Audit note". They were added after review, when a separate audit checked every claim the notes make from memory, and `../AUDIT_FIXES.md` lists each one.

## Probabilities

These are modelled judgements, not results.

| outcome | author | referee |
|---|---|---|
| Synthetic refutation holds: a synthetic zero set satisfies the full statement, zero counting and relative separation, and fails `LineTripleSep` | 0.9 | 0.8 |
| The reduction (statement and `LineKSep(A)` imply `LineTripleSep`) is correct as written | 0.8 | 0.7 |
| Weak triple separation follows from the statement | not given | 0.7 |
| `LineKSep(A)` is known for Dirichlet L-functions | about 0.02 | about 0.02 |
| An unconditional proof that the statement implies `LineTripleSep` is found | about 0.02 | about 0.02 to 0.03 |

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
4. The numerics in `attack_triple/`, `research_7406_mid/` and `referee/`.

The report also cites documents that are not included: the scope notes `scope_7406_forward/scope.md` and `attack.md`, the report of the earlier study `research_7406_mid`, and Lean files of the formalisation. Where the report names `scope_7406_forward/attack_triple/`, the files are in `attack_triple/` here.

## Layout

- `report.md`: the study, with the referee's corrections.
- `review_triple.md`: the referee report.
- `rerun_cheap.py`: a quick reproducibility check.
- `attack_triple/`: the study's scripts, the drivers `run_*.sh` and their stored outputs. The main files:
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
  - `check_lib.py` → `out_check_lib.txt` and `run_rows_screened.py` → `out_rows_screened.txt`: the numerical evidence for link (R).
- `referee/`: the referee's re-runs and checks.
  - `hp_a.out`, `hp_b.out`, `bg.out`, `s3.out`: re-runs of `triple_screens.py`, `background_check.py` and `s3_screens3.py` with the arguments listed below.
  - `mycheck.py` → `prec.out`, `pert.out`: the precision and tuning checks. The kernel check (`mycheck.py kernel`) prints to the terminal.
- `LICENSE`: Apache License 2.0, copied from the formalisation repository.

**Edits made for this package.** No number in any output was changed. The edits were:
- Each script's import path now points to `research_7406_mid/` inside the package.
- `screens_hp.txt` and `s3_screens.py` are found relative to the script that opens them.
- One stored warning in `research_7406_mid/out_rows_screened.txt` contained an absolute file location. It was shortened to the file name.
- The referee report's reference to its working directory was changed to `referee/`.

## Running

Requirements: Python 3 with numpy, scipy and mpmath. The tested versions are Python 3.13, numpy 2.5.3, scipy 1.18.1 and mpmath 1.4.1.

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

**Full runs.** The drivers in `attack_triple/` (`run_hp.sh`, `run_screens.sh`, `run_threshold.sh`, `run_s3.sh` and `run_extra.sh`) regenerate the stored outputs. They overwrite them, so run them on a copy of the package.

**The referee's re-runs** used these arguments:

| output | command |
|---|---|
| `referee/hp_a.out` | `triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64,1e-256`, then `triple_screens.py 2.25 0.3 0.05 perfectHP asym 1e-64` |
| `referee/hp_b.out` | `triple_screens.py 2.5 0.62 0.05 perfectHP asym 1e-32,1e-64,1e-128`, then `triple_screens.py 2.75 0.9 0.05 perfectHP asym 1e-32` |
| `referee/bg.out` | `background_check.py 0.02 0.05 2.5 1e-32` |
| `referee/s3.out` | `s3_screens3.py 1e5 1,2,3,6`, then `s3_screens3.py 1e8 2` |
| `referee/prec.out` | `mycheck.py precision 1e-64` |
| `referee/pert.out` | `mycheck.py perturb 1e-128 1e-6,1e-9,1e-12,1e-20` |

The run times in square brackets in these outputs depend on the machine. Everything else should reproduce exactly.
