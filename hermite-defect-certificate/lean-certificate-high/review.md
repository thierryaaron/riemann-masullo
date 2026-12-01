# Referee report on `lean-certificate-high/` (Lean-form certificates for B1 and the higher-jet bound on 5 < s ≤ 9)

**Scope.** I read `README.md` in full, and these files line by line:
- the verifiers: `verify_high.py`, `verify_hj_exact.py`;
- the shared exact code: `certcore.py`, `lfcore_high.py`, and `lfcore.py` (md5 a7e985c2…, identical to `../lean-certificate/lfcore.py`);
- `mutate_test.py`, `crosscheck_fourier_high.py`, `check_finite_gap_high.py`;
- the generator `make_cert_high.py`;
- the three json files and every log.

`opt_high.py` and `explore/` I only skimmed: they choose the data, and the check does not use them. I compared the
directory with `../lean-certificate/README.md` and `../lean-certificate/review.md`.

**Lean source.** I read `LineCapHermiteDefect` and `LineCapHigherJetBound` with
`git -C rm-7406f show 42b57ac8:<path>`, read-only. I also read the following, at the same commit:
- `spectralStripMultiplicity` and `spectralBoundaryMultiplicity` (`Sec2.lean:2090`, `:733`);
- `sobM` (`Sec4b_LineSobSufficient.lean:63`);
- `FracAdmissible` (`RiemannMasullo/ForMathlib/Analysis/Fourier/FracEnergy.lean:79`);
- the uses of both hypotheses in `Sec4b_LineCapPairsHigh.lean`.

All line numbers in README §1.1 are correct. No Lean file was compiled.

**Ground rules.**
- No web access. Nothing outside `stage0_high_review/` was written, apart from this file.
- I ran no git command other than `git show` / `git grep` / `git log` on the commit.
- Every heavy run used `nice -n 10`, with at most two at a time.
- Facts from memory are marked [M].

**My scripts and outputs** are in `stage0_high_review/`. The certificate's own scripts were re-run from
md5-identical copies in `rerun/`, so that nothing is written into this directory.

| file | what it checks |
|---|---|
| `rerun/*.rerun.*`, `crosscheck_sample_*.out`, `check_finite_gap_K32.rerun.out` | the requested re-runs (§3.1) |
| `ft.py` | the referee's own Fourier transform, sharing no code with `lfcore*`, `certcore` or `indep_fourier` (below) |
| `fg_cert.py` → `fg_cert_m3_K32.out`, `fg_cert_m3_rest.out`, `fg_cert_m4.out` | three things, with `ft.py`: the Plancherel normalisation; every form and D2 value (a third evaluator); the finite-gap bound on the certificates' own functions |
| `fg_hj.py` → `fg_hj.out` | the same for `cert_hj_exact.json` |
| `fg_pointwise.py`, `fg_pointwise_b.py`, `fg_hj_range.py` (`.out`) | the finite-gap bound pointwise in τ, which is the worst case over all u, with each hypothesis broken |
| `fg_synthetic.py` → `fg_synthetic.out` | the finite-gap bound on 2,160 synthetic cases, with norms computed exactly in physical space |
| `check_constants.py` → `check_constants.out` | every constant of both json files against mpmath at 80 digits |
| `check_structure.py` → `check_structure.out` | in own code (Fractions only): regularity, Ψ constraints, orthogonality, primitives and jets, identity constants, B, Ec, the Lean constants |
| `check_readme_tables.py` → `check_readme_tables.out` | every number of the README §4 tables against the json |
| `check_claims.py` → `check_claims.out` | README §2.6 (mode H against mode Q) and §2.8 (correlated Γ against independent) |
| `mutate_more.py` → `mutate_more.out`, `mut/` | 31 further mutations: the J = 7 constants and the K = 32 interval of `cert_m3.json`, `cert_hj_exact.json`, and trusted fields |

`ft.py` evaluates û in python-flint arb at 600 bits:
- below τ = 2, by the Taylor series with exact rational moments;
- above τ = 2, by the exact jump sum Σ_x e^{−iτx} Σ_n J_n(x)/(iτ)^{n+1};
- above τ = 200, the same sum in float64.

Each evaluation asserts an arb radius below 10⁻²⁵ relative. The τ-integrals use Gauss-Legendre up to 2·10⁴, plus the
leading tail term and a rigorous bound on the rest.

**Verdict.** I found no mathematical error and no wrong certified number. Every certified quantity holds:
- the 15 + 12 rows;
- the uniform pairs c = 473/500000 and 223/200000, with η₀ = 23/512;
- C = 0.033457 and 0.036348, with η₀ = 23/512;
- the exact higher-jet certificate (C = 1.00725 and 1.231913, with η₀ = 1).

The new ingredients are correct:
- the AM-GM endpoint combination;
- the mode-H finite-gap weight, which I derived independently;
- the correlated Γ bound;
- the data-derived regularity class;
- the jet-count and C quantifiers.

Every constant of the bottom of (5, 7] contains its true value. All requested re-runs reproduce the stored outputs line
for line.

The failures are of two kinds:
- three verifier gaps, where a json field is trusted (F1 to F3). One of them, F1, lets `verify_high.py` accept false Γ
  enclosures. The current data are correct in all three places.
- two text failures (F4, F5): README tables whose upper bounds are rounded down, one of them stale, and a coverage
  claim that is not checked.

The stage-0 points F1 to F5 are all handled (§3.10).

**Fit to formalise:** yes. Fix F1 to F3 first; each is a few lines.

---

## 1. Failures

None of these changes a certified number.

**F1. `verify_high.py` takes the Bohr–Mollerup index n from the json, but hard-wires 256^x and 257^x.**
- `verify_constants(cert['constants'], cert['bohr_mollerup_n'])` (`verify_high.py:237`) uses n! and ∏_{k≤n}(x + k) with
  the stored n (`:58`, `:63–65`).
- The powers are fixed regardless of n:
  - the lower power is 2^{8x}, that is 256^x (`:66–72`);
  - the upper power is `root_257[i]`, that is 257^x (`:73`).
- For n ≠ 256 the checked "sandwich" [256^x n!/∏, 257^x n!/∏] is not a valid enclosure of Γ(x). For n > 257 it lies
  entirely below Γ(x).
- *Mutation* (`mutate_more.py`, "n = 260"):
  - set `bohr_mollerup_n = 260` in `cert_m4.json`;
  - replace Γ(1/4), Γ(1/8) and Γ(1/16) by that n = 260 sandwich. The intervals then lie 0.35 to 0.45%, 0.17 to 0.22%
    and 0.085 to 0.11% below the true values;
  - recompute the reflections;
  - regenerate every claim, D2, C̄, LB0, F0, G_k, LBη, F0η, c and C with the shared exact code, as a generator using
    these constants would.
- *Result:* the verifier prints `ALL CHECKS PASSED`.
- *Control:* the same regeneration with the true constants also passes, so the regeneration itself is faithful.
- *Current data:* both json files have n = 256. Every Γ interval contains the true value and the n = 256 sandwich,
  which I recomputed in mpmath (`check_constants.out`).
- *Fix:* `check(n == 256)`, or use n^x and (n + 1)^x for the stored n. A Lean proof would not be affected: it proves the
  Γ bounds itself.

**F2. `verify_hj_exact.py` does not check which cap sizes the certificate covers.**
- It loops over whatever intervals the file holds (`verify_hj_exact.py:51`).
- *Mutations:* either of these gives `ALL CHECKS PASSED`, with one row missing from the printed table:
  - drop the m = 4 interval;
  - replace it by a second copy of m = 3.
- `verify_high.py` does not have this gap: its coverage check fails on an empty or partial range.
- *Current data:* both m = 3 and m = 4 are present.
- *Fix:* require exactly one interval for each m ∈ {3, 4}.

**F3. The "Ψ" column (`cont`, `mean0`, `free`) is printed from the json, unchecked.**
- The column appears in `verify_high.log` and in the README §4 tables.
- It is the field `constraints`, passed through `verify_high.py:227` and printed at `:254`.
- *Mutation:* relabel the free row [−127/256, −63/128] of `cert_m3.json` as `cont, mean0`. The result is `ALL CHECKS PASSED`,
  with the new label printed.
- *Soundness is not affected.* What each endpoint order needs is enforced by checks (H) and (L) of `lfcore.bracket`:
  - a discontinuous Ψ at the bottom interval is rejected ("(H) fails … at order s = 9/16") in `mutate_more.out`;
  - the same holds in `cert_hj_exact.json`, at order 1.
- This is the same kind of gap as stage-0 F1 and F2: a printed column that looks verified.
- *Current data:* the labels are true (`check_structure.out`). They are also incomplete: every m = 3 row has ∫Ψ = 0, and
  the bottom m = 3 row is `mean0` as well as `cont`.
- *Fix:* print the constraints computed from Ψ, namely Ψ(0+) = Ψ(2−) = 0 and ∫Ψ = 0.

**F4. README §4 does not round upper bounds up, contrary to its stated rule. One row is stale.**
- §4 says "upper bounds and C up".
- `check_readme_tables.out` finds the 4-decimal columns |g₀(1)| ≤ and |g_k(1)| ≤ rounded to nearest, hence often down,
  in 26 of the 27 rows. For example:
  - the m = 3 bottom row prints 0.6560, against a certified 0.656020;
  - the m = 4 row [29/4, 15/2] prints |g₃(1)| ≤ 0.0156, against a certified 0.015612.
- The source is `verify_high.py`'s `%.4f` (`:252–255`), copied into the README.
- The m = 4 row [71/8, 143/16] is stale. The README prints F0η 0.5935, |g₂(1)| 0.1366, C₂ 0.034159 and C₃ 0.002986.
  The certified values are 0.593594, 0.136657, 0.034165 and 0.002987 (see also `verify_high.log`, which has 0.5936, 0.1367,
  0.034165 and 0.002987).
- §4.3 states "|g₂(1)| ≤ 0.1338 (m = 3)". The certified maximum is 0.133825.
- *What is correct:* every lower bound, η₀, c and every other C column, and the uniform constants of the summary table:
  - c = 473/500000 and 223/200000;
  - C = 0.033457 and 0.036348;
  - η₀ = 23/512.
- *Fix:* print upper bounds with a ceiling in `verify_high.py`, and regenerate both tables from its output.

**F5. README §5 claims coverage that is not checked.**
- *Claim:* "So one δ-interval [−1, 1] per cap size suffices. It covers s ∈ [2m − 2, 2m + 2]."
- *Actual:* the finite-gap constants of `cert_hj_exact.json` are derived only for δ ≤ 1/2 (s ≤ 2m + 1):
  - Ec ≥ (m + 1/2)2^{m−3/2};
  - mode H with max(δ, 0) replaced by 1/2.

  `verify_hj_exact.py` certifies only (2m − 1, 2m + 1].
- Pointwise, the stored constants happen to hold up to δ = 1 (sup ratio 0.81 for m = 3; `fg_hj_range.out`). That is
  slack, not the stated derivation.
- The η → 0 bound does hold on all of [−1, 1], by convexity.
- This is moot for Lean, since jetCount changes outside (2m − 1, 2m + 1].
- *Fix:* say "covers (2m − 1, 2m + 1]; the η → 0 bound holds on [2m − 2, 2m + 2]".

**Minor text points.**
- **§3, per-interval table.** The column "trigonometric values" lists only the reductions of cos(πb/2). Every reflected
  Γ value (exponent e = +1 in `certcore.split_form`) also uses sin(π2^{−i}). For example:
  - [−9/16, −127/256] also needs sin(π/8) and sin(π/128);
  - [−127/256, −63/128] also needs sin(π/64) and sin(π/128).

  The overall list in the introduction is complete. A Stage-B work list built per interval from this table would miss
  these. `constants_used.py` has the same omission.
- **§2.8.** "raises LB0 by 0.0001 to 0.0005 (at most 3%)". Recomputed from the json, the gain on the intervals with
  K ≤ 12 is 0.00007 to 0.00051, at most 3.1% (`check_claims.out`).
- **§6.** "The smallest K with a positive bound … is 24, 24, 16, 12 and 8 (`make_cert_m3.log`)". The log tries only K = 24
  (and 32) on the first two intervals. For [−127/256, −63/128], K = 16 was never tried, so "smallest" is not shown.
- **§6, table.** "δ_a = −17/32 (−9/16 for w = 1/256)". The non-dyadic column uses [−501/1000, −499/1000]
  (`explore/bottom_scan.out`).
- **§1.1, path.** The FracEnergy path is `RiemannMasullo/ForMathlib/Analysis/Fourier/FracEnergy.lean`.
- **§3.** "The square-root chains are exact to 10⁻³⁰ or better". This is true of the chains. The derived sines are
  wider: for m = 4, sin(π/32) has relative width 2·10⁻²⁹, and sin(π/256) has 9·10⁻²⁸ (unused).

## 2. Unclear points

**U1. The certificate proves the hypotheses at width α = 0 only.**
- Both definitions take any `hα : 0 ≤ α`.
- The reduction of README §1.1, jetCount z = c_s, is the boundary case of `spectralStripMultiplicity` (`Sec2.lean:2090`).
  At α > 0 a zero with b = 0 is interior and keeps all N of its jets.
- Every use is at α = 0:
  - `lineCap_multiplePair_spacing_high` (`Sec4b_LineCapPairsHigh.lean:2046`), which has `hline : α = 0`;
  - section `Core` (lines 930 to 1973, with `hα : (0 : ℝ) ≤ 0` at `:949`), whose `lineCapHigh_pair_core` (`:1632`) takes
    both hypotheses.

  So nothing is lost. README §1 should still state the restriction.

**U2. A zero of order ⊤.**
- jetCount uses `(order).untop₀.toNat`, and `WithTop.untop₀ ⊤ = 0` [M].
- The premise c_s ≤ order(z′) holds when order(z′) = ⊤. Then z′ keeps no jets, and the model's "zero m-jets at 2"
  fails. For z itself an order ⊤ only makes the conclusion vacuous.
- So the Lean proof needs `meromorphicOrderAt (continuedCompletedHeckeL χ) s ≠ ⊤`.
- This is proved, but only as a `have` inside the private theorem `introTrace_divisor_pos_iff_order_pos`
  (`Ch01_Introduction/Sec4.lean:11575`), via preconnectedness and non-vanishing at 2. It will have to be extracted.
- README §1.1 states jetCount z = c_s without this caveat.

**U3. The authors' mutation test covers only `cert_m4.json`.**
- The bottom of (5, 7] was not mutation-tested: J = 7 chains, Γ(1/128), K = 32, `cont` Ψ.
- Neither was `verify_hj_exact.py`.
- My 31 further mutations found F1 to F3. The other 26 were all rejected:
  - Γ(1/128) moved above or below its true value;
  - sin(π/256), sin(π/128), sqrtTwoAddSeries 0 6, and the 128th roots of 2, 3 and 257, each moved below the true value;
  - the reflection Γ(127/128) narrowed;
  - the bottom Ψ made discontinuous, with a consistent p;
  - the K = 32 χ coefficient, the K field, the bottom interval dropped, η₀, Ec, and the δ_b⁺‖u‖² term of W;
  - in `cert_hj_exact.json`: the m field, a stored value, Ec, G₃, C, an η₀ = 2 row, Ψ, χ, the δ-interval and the gap
    mode.
- Adding these to `mutate_test.py` would cover F1 to F3.

**U4. The cap σ_max = m + min(δ_b, 1/2) is justified by coverage, not by the derivation.**
- README §2.6 derives E(u) ≤ σ2^{σ−2}η²(…) at each δ. Ec ≥ σ_max 2^{σ_max−2} with the cap at 1/2 is enough only because
  the bound is applied only at s ≤ 2m + 1.
- On the two top rows (δ_b = 17/32), the forms are evaluated at 17/32, but the finite-gap bound must not be.
- `verify_high.py` gets this right, through the coverage range (2m − 1, 2m + 1]. Stage A must restrict the same way.
- README §2.6 should say so.

**U5. The verifiers share code with the generator.**
- They share `certcore.py`, `lfcore_high.py` and `lfcore.py`, as README §10 says.
- Code-independent evidence now covers:
  - the arb flags (150 + 144 forms, all inside);
  - the stored Fourier quadrature (the full run; a sample re-run here);
  - my evaluator, on 5 of the 27 intervals and on `cert_hj_exact.json`: the bottom two, both straddles of s = 7, and the
    straddle of s = 9.
- No disagreement anywhere. For Lean this is moot.

**U6. Lean-side facts taken from memory.**
- The Mathlib names of README §3 [M].
- The Sobolev facts behind `FracAdmissible` for piecewise polynomials (README §9) [M]. In particular, the FULL rows need
  X^{(m−1)} ∈ H^{1+δ} for −1/2 < δ < 0.
- The (2π)⁻¹ normalisation caveat of stage-0 U5 is not restated for the integer-order Plancherel step of §5 and §9.

## 3. What holds

### 3.1 Re-runs

| run | result |
|---|---|
| `verify_high.py cert_m3.json cert_m4.json` | ALL CHECKS PASSED, 11 s; output identical to `verify_high.log` |
| `verify_hj_exact.py` | ALL CHECKS PASSED; identical to `verify_hj_exact.log` |
| `mutate_test.py cert_m4.json` | 18 of 18 rejected; identical to `mutate_m4.out` (the root mutation by a crash, as stated) |
| `crosscheck_fourier_high.py` on a sample | 82 values (68 forms and 14 D2), 0 outside or above a claim; every line identical to the stored output |
| `check_finite_gap_high.py` on [−9/16, −127/256] (K = 32) and [15/32, 17/32] | 48 cases OK; every line identical to `check_finite_gap.out` |

The cross-check sample covers:
- m = 3 at K = 32 [−9/16, −127/256] and K = 24 [−127/256, −63/128];
- the straddles of s = 7: m = 3 [15/32, 17/32] and m = 4 [−17/32, −15/32];
- the straddle of s = 9: m = 4 [15/32, 17/32];
- both intervals of `cert_hj_exact.json`.

The stored script works at mpmath 20 digits, with the transform at 90 digits.

### 3.2 The AM-GM endpoint combination (README §2.5, item 1)

- **For each fixed t > 0, at each δ.**
  - g(1) = const(dat) + ⟨Ψ, g^{(m)}⟩.
  - ⟨χ, g^{(m)}⟩_W = 0, so |⟨Ψ, g^{(m)}⟩| ≤ D_η N_η.
  - D_η N_η ≤ ½(t D_η² + N_η²/t).

  These are valid for every t > 0 and every δ. The cross term ⟨Ψ̂/W, χ̂⟩_W = ⟨Ψ, χ⟩ does not depend on η.
- **Convexity in δ.**
  - D²(δ) = Q(Ψ, −δ) − 2B + Q(χ, δ) is convex: each Q is an integral of exponentials in δ.
  - N²(δ) is log-convex, hence convex.
  - So t·D² + N²/t is convex for fixed t, and is at most its larger endpoint value.
  - Bounding each endpoint value by stored upper bounds is safe.
  - At finite η, E(χ) and E(f) enter as t·Ec η₀² W_χ + Ec η₀² W_f/t. This is uniform in δ and increasing in η.
- **The verifier.** It computes C̄ = max_x(t·D2(x) + N(x)/t) from the stored claims and checks it exactly
  (`verify_high.py:188–195`, `:219`). It checks t > 0 (`:114`).
- **The other bounds.** g₀ and g_k use the product of the endpoint maxima, D̄·N̄, which is also valid.

### 3.3 The minimax choice (item 2)

- The minimax choice is not part of the check. `verify_high.py` imports neither `opt_high.py` nor the published code.
- The README calls the λ-mix "the dual of minimising the larger endpoint value". That is right: the function is convex
  in the coefficients and linear in λ ∈ [0, 1], so Sion's minimax theorem applies [M]. On a λ-grid it is approximate,
  which only affects how good the data are.
- **Measured effect** (`check_claims.out`):
  - mode H against mode Q raises η₀ by factors 2.42 to 5.78 for m = 4, with 19/1024 → 23/512 at the bottom, as the
    README says;
  - the factors are 1.77 to 4.12 for m = 3.

### 3.4 The finite-gap bound with weight ‖U₂‖² + ‖U₁‖² + δ_b⁺‖u‖² + ‖U_m‖² (item 3)

**My derivation.** Fix m ∈ {3, 4}, δ ∈ [−1, 1] with σ = m + δ ≥ 2, and 0 < η ≤ 1. Write a = τ², b = η² and
p = σ − 1 ≥ 1.

| step | statement | reason |
|---|---|---|
| 1 | (a + b)^σ − a^σ ≤ σ b (a + b)^{σ−1} | mean value theorem, since σ − 1 ≥ 0 |
| 2 | (a + b)^p ≤ 2^{p−1}(a^p + b^p) | convexity, since p ≥ 1; the factor is 2^{σ−2} |
| 3 | divide by τ^{2m}: a^p τ^{−2m} = \|τ\|^{2δ−2}, and b^p τ^{−2m} ≤ τ^{−2m} | b^p ≤ 1, since η ≤ 1 |
| 4 | \|τ\|^{2δ−2} ≤ τ⁻⁴ + τ⁻² + max(δ, 0) | \|τ\|^x is convex in x ∈ [−4, 0] (below) |
| 5 | integrate against (2π)⁻¹\|û\|² | (2π)⁻¹∫\|û\|²τ^{−2j} = ‖U_j‖² for j = 1, 2, m, and ‖u‖² for j = 0 |
| 6 | Ec ≥ σ_max 2^{σ_max−2} | σ2^{σ−2} is increasing in σ |
| 7 | the bound is increasing in η | so certifying at η₀ covers every η ≤ η₀ |

Step 4 in detail:
- for δ ≤ 0, \|τ\|^{2δ−2} ≤ (−δ)τ⁻⁴ + (1 + δ)τ⁻²;
- for δ ≥ 0, \|τ\|^{2δ−2} ≤ (1 − δ)τ⁻² + δ.

In step 5, the identity for j = 1, 2, m needs U_j compactly supported. That holds because u has m vanishing moments
(checked as the support of the m-fold primitive).

Mode Q replaces step 4 by \|τ\|^{2δ−2} ≤ τ⁻⁴ + \|τ\|^{2δ}, and then uses Q(u, δ) ≤ Q̄ by convexity. This is also valid.
The README chain is correct. `verify_high.py` checks it as follows:
- δ ∈ [−1, 1] and σ − 1 ≥ 1 (`:106`);
- Ec against σ_max with 2^{δ_b} bounded above through the chain (`:205–207`);
- the weight with max(δ_b, 0), conservative when δ_b > 1/2 (`:215`);
- η₀ ≤ 1 (`:208`).

**Pointwise, the worst case over every u** (`fg_pointwise.out`, `fg_pointwise_b.out`). Since \|û\|² ≥ 0, the integrated
bound holds for every admissible u if and only if sup_τ LHS/RHS ≤ 1.

| range | m = 3 | m = 4 |
|---|---|---|
| claimed range, δ ∈ [2 − m, 1/2], η ∈ [10⁻⁶, 1], τ ∈ [10⁻⁷, 10⁷] | 0.577 (δ = −1, η = 1, τ ≈ 0.60) | 0.736 (δ = −2) |
| δ ∈ [−1, 1/2] | 0.577 | 0.416 |
| the certificates' range δ ∈ [−9/16, 1/2] | 0.500 (δ = 0, τ → ∞) | 0.355 |
| each stored row with its own Ec, including η = 1 | 0.500 | 0.322 |

The hypotheses are needed:

| broken hypothesis | m = 3 | m = 4 |
|---|---|---|
| η = 2 | 3.23 | 6.26 |
| σ = 1.5 | 0.95 (but δ = −1.5 is outside [−1, 1]) | 1.11 |
| Ec without 2^{σ−2} | → 1 (limit) | 1.39 |
| without τ⁻² | ~10¹³ | ~10¹³ |
| without the max(δ, 0) term | 3.5·10⁶ | 1.8·10⁶ |
| without τ^{−2m} | ~10¹³ | ~10²⁷ |

Only the τ⁻⁴ term turns out to be unnecessary: without it the sup ratio is 0.81 and 0.90. That is slack, not an error.

**On the certificates' own functions** (`fg_cert_*.out`, `fg_hj.out`), with my transform:

| case | worst ratio E/(Ec η² W) | evaluations |
|---|---|---|
| m = 3: [−9/16, −127/256] (K = 32), [−127/256, −63/128] (K = 24), [15/32, 17/32] | 0.2471 | δ ∈ {max(δ_a, −1/2), the midpoint, min(δ_b, 1/2), δ_b}, η ∈ {10⁻², η₀, 1} |
| m = 4: [−17/32, −15/32], [15/32, 17/32] | 0.0870 | same grid |
| `cert_hj_exact.json`, η₀ ∈ {1, 1/4, 1/16} | 0.164 | δ ∈ [−1/2, 1/2] |

On the K = 32 interval the bound exceeds E by at least 4.06. My E values agree with the stored and re-run
`check_finite_gap.out` to 7 digits: for example, f at δ = −1/2, η = 1 gives 1.299175·10¹ in both. The Plancherel
normalisation is confirmed:
- (1/π)∫\|û\|²τ^{−2j} equals the stored exact A1, A2 and Am to 3·10⁻¹² or better;
- it equals L2 to 2.4·10⁻⁷, where the slow τ⁻² tail limits the accuracy.

**Hard synthetic cases** (`fg_synthetic.out`). The test functions are u = U^{(m)} with U = (4 − t²)^k C_L(ωt), where C_L is a
degree-68 Taylor polynomial of cos. So U = U_m is compactly supported, and every ‖U_j‖² is computed exactly in physical
space. The grid is:
- m ∈ {3, 4};
- k ∈ {m, m + 1, m + 3};
- ω ∈ {0, 1/2, …, 6};
- 8 values of δ from 2 − m to 1/2;
- η ∈ {10⁻³, 23/512, 1/4, 1/2, 1}.

That is 2,160 cases. The worst ratio is 0.4998 (m = 3, δ = 0, η = 1). The Fourier side matches the physical norms to
≤ 10⁻⁹.

### 3.5 The correlated Γ bound (item 4)

- **The structure.**
  - b_P + b_R = (2m + 2x) + (2K + 2 − 2x) is an integer, so b₀ of P and of R are x and 1 − x, or both 1/2 or 1.
  - The form with b₀ = 1 − x is rewritten by the reflection formula as A·Γ(x), with A containing sin(πx)/π. The other is
    A/Γ(x). So both carry the same g = Γ(x), with exponents −1 and +1.
- **The bound.** For any true A_P ≤ A_P.hi and A_R ≤ A_R.hi, P + R ≤ A_P.hi/g + A_R.hi·g. This is convex in g > 0, so it
  is at most its larger value at the ends of g's interval (`certcore.d2_upper`). The verifier asserts A.lo > 0.
- **The fallback.** When the structure does not apply, the code falls back to independent upper bounds.
- **Checks.**
  - Every stored D2 is above my quadrature, with the smallest margins 1.4·10⁻⁵ relative (m = 4 D2(17/32)) and 1.6·10⁻⁵
    (m = 3 D2(−127/256)).
  - Every stored D2 is above the re-run cross-check.
- **Effect.** Recomputed from the json, the gain in LB0 over independent P and R is between 0.00001 and 0.00051 on all
  rows, at most 3.1% (`check_claims.out`).

### 3.6 Regularity against `FracAdmissible (sobM s) (sobD s)` (item 5)

Read at 42b57ac8:
- `sobM s = ⌊s/2⌋₊` and `sobD s = s/2 − ⌊s/2⌋₊` (`Sec4b_LineSobSufficient.lean:63`);
- `FracAdmissible m δ ψ` = `ContDiff ℝ m ψ`, derivatives of order ≤ m in L¹ ∩ L², and `fracEnergy m δ ψ ≠ ⊤`
  (`FracEnergy.lean:79`).

So the profiles must be:
- C² on (5, 6), C³ on [6, 8) and C⁴ on [8, 9];
- that is, C^{m−1} below s = 2m and C^m from s = 2m on.

The verifier:
- computes the class from the value jumps of χ, f, f00 and f_k at −2, 0, 1 and 2 (`verify_high.py:139–142`; `L.jumps`
  includes the end points);
- rejects a mismatched label;
- lets a C^{m−1} row cover only s < 2m, half-open at 2m (`:82–99`).

My own code reproduces every class (`check_structure.out`):
- m = 3: rows 1 to 9 are C², used on (5, 6); rows 10 to 15 are C³, used on [6, 7];
- m = 4: rows 1 to 6 are C³, used on (7, 8); rows 7 to 12 are C⁴, used on [8, 9];
- `cert_hj_exact.json`: C³ and C⁴ throughout.

The fractional-energy condition (X^{(m−1)} ∈ H^{1+δ} with 1 + δ < 3/2 on the C^{m−1} rows; X^{(m)} = χ ∈ H^{δ} on the C^m rows) is
standard for piecewise polynomials [M]. README §9 also marks it [M].

### 3.7 The quantifiers (item 6)

- **jetCount.** At α = 0 (U1), a zero has b = 0 = α. So `spectralStripMultiplicity` takes its boundary branch,
  `min N ⌈(s − 1)/2⌉` (`Sec2.lean:733`).
  - With N ≥ c_s, jetCount = c_s. This is 3 on (5, 7] and 4 on (7, 9]: at s = 7, ⌈3⌉ = 3, and just above 5, the ceiling is 3.
  - The caveat N = ⊤ is U2.
  - So the higher jets are k = 2 (m = 3), and k = 2, 3 (m = 4).
- **The jet normalisation.** The docstring normalisation F̃_k^{(j)}(γ) = δ_{jk}, with F̃_k = (−i)^k F_k, gives jets e_k at 0
  after the rescaling y ↦ γ + ηy. Then ‖(−i)^k F_k(m)‖ = η^k\|g_k(1)\|.
- **The higher-jet bound.** With \|γ′ − γ\| = 2η, it holds if and only if C ≥ \|g_k(1)\|/2^k. The verifier checks
  C_k·2^k ≥ G_kη (`:225`). The uniform C is the maximum over rows, with the minimum η₀. C need not be positive in Lean.
- **The Hermite defect.** F₁′(γ) = i gives iF₁ = −F̃₁. So
  - Δ = (m − γ)F₀(m) − F̃₁(m) = η·g(1), with g having data (1, −1, 0, …);
  - for γ′ < γ, the reflection gives \|Δ\| = η\|g(1)\| again.

  The verifier checks c ≤ LBη/2 and c·F0η ≤ 1 (`:226`).
- **The uniform constants.** Recomputed from the json: c = 473/500000 and 223/200000, η₀ = 23/512 for both,
  C = 33457/10⁶ and 9087/250000 = 0.036348. A smaller c and η₀ only weaken both statements, so taking them uniform is
  valid.

### 3.8 The bottom of (5, 7] and its constants (item 7)

Every enclosure contains the mpmath value at 80 digits (`check_constants.out`).

| constant | relative width | note |
|---|---|---|
| Γ(1/128) | 3.05e-5 | |
| Γ(1/64) | 6.09e-5 | |
| Γ(1/32) | 1.22e-4 | |
| Γ(1/16), Γ(1/8), Γ(1/4) | 2.44e-4, 4.87e-4, 9.75e-4 | |
| their reflections | the same | 31/32, 63/64, 127/128 as well; reflection identity to 10⁻⁸⁰ |
| sin(π/2^k), k = 2 … 11 | ≤ 5.3e-46 | m = 3 |
| cos(π/2^k), k = 2 … 10 | ≤ 1.0e-50 | m = 3 |
| sqrtTwoAddSeries 0 n, n ≤ 10 | — | m = 3 |
| 2^{2^{−i}}, 3^{2^{−i}}, 257^{2^{−i}}, i ≤ 10 | ≤ 2.0e-50 | so the 128th roots of 2 and 3 |
| π | 3.18e-7 | Mathlib d6 |
| √π | 1.59e-7 | |

The Bohr–Mollerup sandwich at n = 256 behaves as it should:
- I recomputed it in mpmath with the true 256^x and 257^x;
- it contains Γ(2^{−i}) for i = 2 … 7;
- each stored interval contains it.

The README's constants table matches the forms' b values, apart from the reflection sines (minor text points).

On the K = 32 interval:
- the closed forms cancel by up to 1.7·10²⁰ against 50-digit chains;
- every form lies inside its enclosure, by three evaluators: arb, the stored quadrature and its re-run, and mine;
- the deviations stay within the Γ widths.

### 3.9 Other recomputations (own code, `check_structure.out`)

- **χ and the primitives.**
  - χ is orthogonal to t^i, i < m, on each half.
  - Every m-fold primitive is supported in [−2, 2], with jets (0, …), (1, −1, 0, …), e₀ and e_k at 0.
  - The stored L2, A1, A2 and Am are exact.
- **The identity constants.** const(d) = G(1) − ∫₀²Ψ G^{(m)}, for the degree-(2m − 1) Hermite interpolant G. This is
  independent of the L(q, d) formula, which I also re-derived (Taylor plus m integrations by parts). All agree with the
  json. In `cert_hj_exact.json`, m = 3 gives p = (t − 1)/16, as stated.
- **Ψ.**
  - Ψ is continuous wherever δ_a < −1/2 (both bottom rows).
  - ∫Ψ = 0 wherever δ_b > 1/2 (both top rows).
  - These are exactly what (H) and (L) need at the endpoint orders. No endpoint is at δ = ±1/2.
- **Ec and B.** Ec ≥ σ_max 2^{σ_max−2} on every row: equal to 6 digits where it is tight, and larger on δ_b ≤ 0. B is
  exact.
- **arb flags.** Every form has `arb_inside` (150 + 144).
- **README §8 counts.** 308 forms, 58 D2 and 36 point enclosures, all as stated.

### 3.10 The stage-0 review points

| stage-0 point | here |
|---|---|
| F1: regularity class from a label | Fixed: the class is computed from the jumps (`verify_high.py:139–142`; `verify_hj_exact.py:77–78`), and coverage uses the computed class. Mutations `mut_kind` and `mut_profiles` are rejected. The analogous gaps for other trusted fields are F1 to F3 above. |
| F2: printed s-range from the json | Fixed: s is computed from δ (`:107`). `verify_hj_exact.py` prints (2m − 1, 2m + 1] from m and checks δ = [−1, 1]. The json fields `s` and `covers` are unused. |
| F3: δ = 0 point enclosures not compared with the L² norm | Fixed: `verify_high.py:177–178` (22 forms). In `cert_hj_exact.json` every form is compared with a direct ‖u′‖² or ‖U₁‖² (`:95`). |
| F4: ProbeGamma's Γ(1/4) | Fixed: README §3 says the probe proves a looser interval, and §10 marks it [M]. |
| F5: cross-check criterion | Fixed: the cross-check uses relative 10⁻²⁵ for point enclosures, as README §8 says. My re-run reports 0 outside. |
| U1: shared code | Stated in README §10. Further code-independent evidence in U5 above. |
| U2: metadata not read | Fixed: b, q, b₀, n, ∏, cos, the Γ factor, the enclosure strings and the primitive norms are all checked (`:136`, `:162–176`). |
| U3: δ_a < δ_b | Fixed (`:105`); `mut_delta` is rejected. |
| U4: η₀ of the exact certificate | Both pairs are stated (README summary table and §5). |
| U5: Lean facts from memory | Improved: sobM, FracAdmissible and jetCount are now [C], and the lines are confirmed. The Mathlib names are still [M], and the 2π remark is not restated (U6). |
| minor: sin(π/32) width, LB_MIN | Not applicable here. |

## 4. Fit to formalise?

**Yes.** Every certified number holds:
- the 27 rows of `cert_m3.json` and `cert_m4.json`;
- the uniform `LineCapHermiteDefect` constants, c = 473/500000 and 223/200000 with η₀ = 23/512;
- the uniform `LineCapHigherJetBound` constants, C = 0.033457 and 0.036348 with η₀ = 23/512;
- the exact higher-jet certificate, C = 1.00725 and 1.231913 with η₀ = 1.

Before the json files are frozen as Lean input:
1. Fix F1: pin n = 256 in `verify_constants`.
2. Fix F2: require both cap sizes in `verify_hj_exact.py`.
3. Fix F3: print the Ψ constraints computed from Ψ.
4. Correct F4: print upper bounds with a ceiling, and regenerate the §4 tables. This fixes the stale row
   [71/8, 143/16].
5. Correct F5 and the minor text points, in particular the reflection sines per interval.
6. State U1 (α = 0) and U2 (order ≠ ⊤) in README §1.1, and U4 (the finite-gap bound only at δ ≤ 1/2) in §2.6.
7. Add the mutations of U3 to `mutate_test.py`.

## 5. Summary

- **New ingredients.**
  - The AM-GM endpoint combination is valid for each t and convex in δ.
  - The minimax choice lies outside the check.
  - The mode-H finite-gap weight is correct. I derived it independently. Pointwise its worst case is 0.58 for m = 3 and
    0.74 for m = 4. Every hypothesis is needed. On the certificates' functions the ratio is at most 0.25, and on 2,160
    synthetic cases at most 0.50.
  - The correlated Γ bound is a valid convexity argument.
  - The regularity class is computed from the data and matches sobM.
  - The quantifiers match the Lean statements, at α = 0 (U1) and for finite orders (U2).
- **Constants and forms.** Every constant of the bottom of (5, 7] is valid at 80 digits. All forms of five intervals,
  including K = 32, and of the exact certificate agree with my own transform.
- **Re-runs.** Both verifiers, the mutation test, the sampled cross-check and the K = 32 finite-gap quadrature all
  reproduce the stored outputs exactly.
- **Defects.** None is mathematical.
  - Three verifier gaps trust a json field: the Bohr–Mollerup n, which lets false Γ enclosures pass (F1); the set of cap
    sizes in the exact certificate (F2); and the printed Ψ constraint (F3).
  - Two text failures: §4 tables whose upper bounds are rounded down, with one stale row (F4); and the §5 coverage claim
    (F5).
  - Fix F1 to F3 before formalising.
