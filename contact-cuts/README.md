# Contact cuts at positive strip width (issue #7406)

This package collects the research notes, referee reports, scripts and numerical outputs of the "contact cuts" programme. The programme concerns one row of issue #7406 of the Lean formalisation `mccorvie/riemann-masullo`. The row is "clusters of zeros at strip width α > 0", part of Theorem 10.4.3.5(2) on p. 472 of the paper being formalised.

The notes were written with AI assistance. One language-model agent wrote each round, and a separate agent refereed it adversarially. No human mathematician has checked them. Every claim in the notes carries a marker that says how far it is established (see "Markers" below).

Licensed under the Apache License, Version 2.0, as the repository is. See `LICENSE`.

## What the programme is

The formalisation needs bounds on how zeros of Hecke L-functions influence certain projections in Hardy–Sobolev spaces of a horizontal strip. The terms used throughout are these.

- **Strip and model.** S = {ζ : |Im ζ| < α} is a strip of half-width α. A zero ρ = β + iγ of the L-function sits at the point ζ_ρ = γ − i(β − a) of the strip, where a is a fixed real parameter of the statement. The "model" M₀ is the Hardy space of S (Sobolev order s = 0). The project's spaces have Sobolev order s > 1.
- **Cluster and cut.** A cluster K is the set of zeros whose heights lie between two cut heights t₁ < t₂. The cluster projection Π_K picks out the part of a function that is determined by the zeros in K. Its weighted norm is called λ_K.
- **Blaschke product and potential.** B is the Blaschke product of the zeros in the strip, and Φ = log|B| ≤ 0 is its potential.
- **Contact cut.** A height t where the potential along an evaluation line touches its own Lipschitz upper envelope. Contact cuts exist in every dyadic range of heights, using only an upper count of zeros.
- **Drop.** The quantities q (sup-drop) and Q (averaged drop) measure how far the potential falls along the vertical segment through a cut. The cut estimates bound λ_K by a constant plus a multiple of Q.
- **Key Lemma and corner term C3.** The Key Lemma is a decay estimate for a single modulated bump, ‖A G p_τ‖ ≤ C⟨τ⟩⁻². It controls the "corner term" C3, one of the terms of the transfer identity that the row needs.
- **C2 and C5.** C2 is the middle term of the same identity. C5 is the final assembly, which includes the "fringe lemma" connecting contact cuts with the grid heights used elsewhere in the project.
- **The three gaps.**
  - Gap S is the passage from s = 0 to the project's Sobolev orders s > 1.
  - Gap O is the control of the drops for zeros off the evaluation line.
  - Gap B concerns zeros on or near the boundary of the strip.
- **Zero facts.** (Z1) is the statement that every zero has 0 ≤ β ≤ 1 (the critical strip). (Z2) is the symmetry of the zeros under ρ ↦ 1 − ρ̄. RvM is the Riemann–von Mangoldt count of zeros, with an error term S(T) whose coefficient of log T is called C_S.
- **Classical inputs (S) and (D).** Rounds 8 and 9 use two hypotheses about a fixed L-function. (S) says that for every ε > 0, outside a set of heights of measure o(T) in [T, 2T], the error term S(t) of the zero count stays below ε log T. (D) is a zero-density estimate. It says that only O(T^{1−c(δ)} log T) zeros with heights in [T, 2T] lie farther than δ from the line Re s = ½. Round 8 §4 states both precisely.
- **Wide strip and Q̂.** Round 9 works in the strip S″ = {|Im ζ| < α + η₀}, slightly wider than S. Every zero of the closed strip, including the zeros on its boundary, lies at distance at least η₀ from the boundary of S″. Q̂ is the drop at a cut measured with the potential of S″ in place of that of S.

## Reading order

1. `docs/writeup.md`. The round-5 write-up, revised after the first review. It is the reference for the s = 0 theory, the Key Lemma and C3 in M₀. It replaces `docs/report.md` and the earlier hand-backs.
2. `reviews/review.md`. The referee's two rounds on the write-up. The second round lists four small remaining imprecisions.
3. `docs/round6.md`. Gap S through a holomorphic Combes–Thomas estimate, and a first attack on Gap O.
4. `reviews/review_r6.md`. The referee report on round 6.
5. `docs/round7.md`. Lemma C₂ written out at s = 2, and Gap O using the geometry of the zeros.
6. `reviews/review_r7.md`. The referee report on round 7.
7. `docs/round8.md`. C2 and C5 written out, the commutator bound for every s (Lemma S12), Gap O from the inputs (S) and (D), and the reason the round-7 method cannot reach zeros close to the boundary (Prop B1).
8. `reviews/review_r8.md`. The referee report on round 8, with a check of (S) and (D) for ζ against two papers.
9. `docs/sources_SD.md`. Which source supports (S), (D) and the main term of the zero count, for each family of L-functions.
10. `docs/round9.md`. The repairs asked for by review_r8, an order-s cluster projection for every zero set (Theorem B3, which reduces Gap B to Gap O), the link between two Lean names of the completed L-function, and the interfaces with #7871.
11. `reviews/review_r9.md`. The referee report on round 9.

`docs/report.md` contains short summaries of rounds 1 to 4. It is kept for the record only.

### Which document supersedes which

The reviewed documents carry notes in square brackets that begin "Audit note" or "Erratum". They were added after review, when a separate audit checked every claim the notes make from memory. Where a note records a removal, it says what was removed. Otherwise the text is as the referee saw it. `../AUDIT_FIXES.md` lists each note. The erratum paragraphs at the top of `docs/round7.md`, `docs/round8.md` and `reviews/review_r8.md` add two lines each, so line numbers that other documents cite in these three files are now 2 too low.

The review files list errors. Most of them are corrected in a later document, so a reader should not take a review's list of failures as the current state.

- **`docs/writeup.md` supersedes `docs/report.md`.** Its changelog at the end records the corrections made after the first round of `reviews/review.md`.
- **`docs/round6.md` supersedes** the status of hypothesis (H_s), the Sobolev part of §6 and the probability of §10 of the write-up. It does not edit the write-up.
- **`docs/round7.md` supersedes** in round 6:
  - the exponential weights and the rate claimed for them
  - the reading of Prop O3 and of the experiments E15 and E17
  - the probability.

  Its §1 answers each failure of `reviews/review_r6.md`.
- **`reviews/review_r7.md` is answered in part.** Round 9 settles its F6 by Lemma M3, and review_r9 found M3 to hold. Rounds 8 and 9 do not mention its F3 and F5. Its corrections are taken into the status table below, in particular α\* = 14.35, the s-dependent constants and the revised probabilities.
- **`docs/round8.md` supersedes** the C2 and C5 sketches of rounds 2 and 3, and the commutator lemma that rounds 6 and 7 took from memory (Lemma S12). Its citations of Selberg for (S) and (D) of Dirichlet L-functions are wrong, as the erratum at its top says.
- **`docs/sources_SD.md` replaces** those citations. It is the reference for which source supports (S), (D) and the main term of the zero count.
- **`docs/round9.md` answers** the failures F1 to F4 and the unclear points U1 to U5 of `reviews/review_r8.md`. U6, Gap O near the edge for a ≠ ½, stays open. Round 9 was revised in place after `reviews/review_r9.md`. The revised passages are marked "[revised after review r9]", and no referee has read them.
- **`reviews/review_r9.md` has not been answered by a later round**, apart from those revisions of round 9.

## Status

Markers used in the notes: [P] proved on paper in the notes, [C] cited from a source that was read, [M] from memory, [S] sketch with the gap named, [N] numerical evidence only.

| piece | status | where |
|---|---|---|
| s = 0 theory: contour formula, cut estimate on any line, existence of contact cuts, Key Lemma, C3 in M₀ | proved on paper, refereed sound | writeup §3 to §5, review.md |
| Order-s Key Lemma (holomorphic Combes–Thomas estimate, uniform in the zero set) | proved on paper for every s > 0. Round 8 proves the relative commutator bound for J^σ at every σ > 0 (Lemma S12), which rounds 6 and 7 took from memory. Round 9 adds Lemmas M1 and M2 for the multiplier and Poisson parts at non-even s. review_r8 found S12 to hold, with a slip in one kernel bound (F4) that round 9 §1.4 repairs. review_r9 found M1, M2 and the repair to hold. The constants are not evaluated for s > 2 (review_r9 U5) | round6 Thm S5 to S7, round8 §3, round9 §1.4, §1.6, review_r8, review_r9 |
| Exponential weights (Lemma S9) | modulus bound proved exactly. The defect constant x₂ ≤ 0.27 holds by grid suprema (maximum 0.2697), and x₂ ≤ 0.30 follows from the analytic bounds | round7 §2.1, review_r7 F2 |
| λ_K and the order-s tail of C3 (Theorem S11) | proved on paper for α > \|a − ½\| + ½ and s ∈ (1, 2], given (Z1). For 1 < s < 2 the weight rate and the constants depend on s: μ₀(α, s) and C(α, s), because the constant of Lemma S4″ grows like 2/(2 − s) as s → 2. Of the three small repairs asked for by review_r7, F6 is settled by Lemma M3 of round 9 (review_r9: holds). Rounds 8 and 9 do not mention F3 and F5. Lemma C_{2m} of round 9 extends the theorem to s > 2 (review_r9: holds) | round7 §2.4 to §2.5, round9 §1.5, §1.6, review_r7, review_r9 |
| Theorem B3: the order-s cluster projection for every zero set | proved on paper for every s > 1, with no assumption on how close the zeros are to the boundary. The norm is at most a polylogarithmic factor times 1 + e^{μ(t₁)} + e^{μ(t₂)}, where μ(t) is the depth of the S″ potential along the cut at t. It gives a second proof of Theorem S11 that does not use Lemma C₂. review_r9: holds, with a constant-factor repair of the line bound (F2) that round 9 has made | round9 §2.2 to §2.3, review_r9 §3.1 |
| Gap B (zeros near the boundary, s > 1) | reduced to the choice of cuts with small Q̂, that is, to Gap O, by Theorem B3 and Lemma B4 of round 9 (review_r9: hold). Round 8's Prop B1 shows that the round-7 construction cannot reach zeros close to the boundary (review_r8: holds). Void for α > \|a − ½\| + ½, given (Z1) | round8 §2, round9 §2, review_r8, review_r9 |
| Gap O for α < 2/d (d = degree of the field) | proved on paper given RvM, for every a | round6 Prop O2, round7 §3.5 |
| Gap O at a = ½ for larger α (Prop O10) | proved on paper given (Z1) and RvM. The main term is exactly d/4 for every α ≥ ½. For ζ the exponent stays below 1 for α < **α\* = 14.35**, with Trudgian's coefficient C_S = 0.111. See the sensitivity table below | round7 §3.3, review_r7 F1 |
| Gap O at a = ½ for every α, given (S) (Prop O12) | proved on paper for degree d ≤ 3, where the exponent d/4 + o(1) is below 1. For ζ, (S) follows from Selberg's moment theorem, so Gap O holds for ζ at a = ½ for every α (review_r8: holds, on checked sources) | round8 §4, round9 §1.3, review_r8 §3.4 |
| Gap O at a = ½, given (S) and (D) (Prop O13) | proved on paper. The exponent tends to 0, for every degree d and every α (review_r8: holds) | round8 §4, review_r8 §3.4 |
| Gap O in the edge case \|a − ½\| = α (Prop B5) | proved on paper given (D) and an upper count of zeros. The exponent tends to 0 (review_r9: holds) | round9 §2.5, review_r9 §3.3 |
| Gap O with Q̂ in place of q (Lemma B4, Cor. B4.1) | every bound above holds for Q̂ with an o(1) change of exponent (review_r9: holds) | round9 §2.5 |
| Sources of (S) and (D) | ζ: both checked on the page in Selberg's paper on the zeta function. Dirichlet L-functions: (D) from Montgomery 1969, Theorem 1, checked on the page. (S) has only a secondary source, Fujii (V) quoting Fujii (I), with a Minkowski step (review_r9 U4). Hecke L-functions of degree n ≥ 2: no source for (S), and (D) only for σ > 1 − 1/(2n). Round 8's attributions to Selberg for Dirichlet L-functions are wrong | sources_SD.md, round9 §5, review_r8 U2, review_r9 §3.8 |
| Gap O for Dirichlet L-functions | real characters: Prop O10 at a = ½ for α < 5.97, from Trudgian's count (next section). Every character at a = ½ and every α through Prop O12, given (S), whose source is secondary. The edge case through Prop B5 | round9 §5, this README |
| Gap O for Hecke L-functions of degree d ≥ 2 | Prop O2 for α < 2/d. For Dedekind zeta functions also Prop O10 at a = ½, for α < 1.21 (d = 2) and α < 0.69 (d = 3). For Dedekind zeta functions of abelian fields round 9 carries over the Dirichlet results through a factorisation taken from memory [M]. Beyond that open, since neither (S) nor (D) near σ = ½ has a source | round9 §5, review_r8 U2 |
| Gap O in general | open for degree d ≥ 2 beyond the ranges above, and for a ≠ ½ near the edge with large dα (review_r8 U6) | round9 §5, review_r8 U6 |
| Prop O3 (an obstruction for horizontal evaluation lines) | holds for abstract configurations only. It contains no zero set of a Hecke L-function, and it is vacuous for d ≤ 16 | round7 Prop O11 |
| Evaluation curves instead of lines (Lemma O4, Theorems O5, O6) | proved on paper | round6 §2.4 |
| Numerics E12 to E18, rounds 8 and 9, constants | numerical. Every re-run by the referees that finished reproduces the stored output (review_r8 §3.5, review_r9 §3.9) | num/, referee/ |
| C2 (middle term) | proved on paper. It is super-polynomially small at cuts with μ ≤ C log T, for every zero set (round 8 Lemmas C2.1 to C2.3, round 9 Lemma C2.2′). review_r8 found Lemma C2.2 to hold after a repair of its localisation weight (F1), which round 9 §1.1 makes. review_r9 found the repair and C2.2′ to hold | round8 §1, round9 §1.1, §2.4, review_r8, review_r9 |
| C5 (assembly, including the fringe lemma) | proved on paper modulo the port of #7871's bounds for its cosh clusters and the Gap O cuts (round 8 Theorem C5.3, review_r8: holds modulo these and the matching of the Lean interfaces, which round 9 §4 checks and review_r9 found to hold). The fringe lemma holds for the cosh block only. The frozen intermediate statements (a1) to (a3) must be restated with clusters between selected cuts. Round 9 gives their shapes, which are not elaborated in Lean (review_r9 U3) | round8 §1, round9 §1.2, §4, review_r8 F2, review_r9 U3 |
| (Z1) for the frozen zero sets in Lean | the two Lean names of the completed L-function are the same definition, so the link is `rfl` (review_r9: holds). The form of (Z1) that the frozen file needs is a sketch, not compiled (review_r9 U1) | round9 §3, review_r9 §3.7 |

**The threshold α\* and its sensitivity.** α\* is the supremum of the strip half-widths for which Prop O10 gives an exponent below 1 for ζ at a = ½. Every α\* in this README is rounded down, because a supremum rounded up would overstate the range. It depends exponentially on the coefficient C_S, roughly as α\* ≈ (π/8)exp(3/(8C_S)). Values from `referee/review_r6/mine/out_r7_threshold.txt`:

| C_S | 0.111 (Trudgian) | 0.112 | 0.12 | 0.15 | 0.193 | 0.26 |
|---|---|---|---|---|---|---|
| α\* | **14.35** | 13.96 | 11.43 | 6.66 | 4.29 | 3.04 |

The value 13.97 in `docs/round7.md` used 0.112, which is not Trudgian's constant. It was also rounded up: the true value at 0.112 is 13.9692. With 0.111 the true value is 14.3555. The lower-order terms of the zero count do not change α\*, but they set the starting height T₀. At α = 13 the bound holds only for log T > 1177. The frozen statements only ask for "some T₀" per type, so this is allowed, but it means the result concerns astronomically large heights.

"Closed for ζ" means the trivial character of F = ℚ. The other types need their own explicit counts (next section).

**Probabilities** (modelled judgements, not results):

| | row as stated (every number field, type, α ≥ 0 and s > 1) | instances α < 2/d only |
|---|---|---|
| author, round 7 | ≈ 0.035 (range 0.024 to 0.045, after review_r7 F7) | ≈ 0.065 |
| referee, review_r7 | ≈ 0.028 (range 0.018 to 0.04) | ≈ 0.06 |
| author, round 8 | ≈ 0.045 (range 0.03 to 0.06) | ≈ 0.085 (range 0.06 to 0.11) |
| referee, review_r8 | ≈ 0.045 (range 0.03 to 0.06) | ≈ 0.075 (range 0.055 to 0.10) |
| author, round 9 | ≈ 0.055 (range 0.035 to 0.07) | ≈ 0.09 (range 0.06 to 0.12) |
| referee, review_r9 | ≈ 0.06 (range 0.045 to 0.075) | ≈ 0.10 (range 0.075 to 0.13) |

In round 7 the referee is lower on the row because it covers every number field and every type, and Gap O is open for degree d ≥ 4. The row stays low in rounds 8 and 9 for the same reason, since neither (S) nor (D) near σ = ½ has a source for degree d ≥ 2. The author's round-9 figures discount Theorem B3 for being unrefereed, and the referee's check of B3 removes that discount.

## Facts about the zeros, as now verified

The notes mark (Z1), (Z2) and the zero counts as from memory. These facts have since been checked, as follows.

- **(Z1) is proved in Lean on main.** The theorem is `explicitFormulaCompletedHeckeL_zero_re_mem` in `RiemannMasullo/AppB_AnalyticNT/Sec4b.lean` (Lemma B.4.4.9, pp. 624 to 625 of the paper). Moreover `explicitFormulaCompletedHeckeL χ = continuedCompletedHeckeL χ` holds by `rfl`, so the theorem covers the function used in the frozen statement.
  - Round 9 §3 states the order form of (Z1) that the frozen file needs, `continuedCompletedHeckeL_order_pos_re_mem`, with a proof route through public lemmas. It is not compiled (review_r9 U1).
- **Symmetry for the trivial character.** The symmetry ρ ↦ 1 − ρ follows from `completedHeckeL_continuation_functionalEquation` in `RiemannMasullo/Ch03_IdelicZeta/Sec2.lean`. Round 7 uses (Z2) in the form ρ ↦ 1 − ρ̄. For the trivial character, whose inverse is itself, the extra symmetry ρ ↦ ρ̄ follows from the conjugation identities described under "Hecke characters in general" below.
- **Zero counts with explicit constants.**
  - For ζ: Trudgian, arXiv:1208.5846, Corollary 1: |N(T) − (T/2π)log(T/2πe) − 7/8| ≤ 0.111 log T + 0.275 log log T + 2.450 + 0.2/T₀. Here N(T) counts zeros with 0 < γ ≤ T, so this gives C_S = 0.111 in the notation of Prop O10 directly.
  - For primitive Dirichlet characters χ mod k: Trudgian, arXiv:1206.1844, Theorem 1: |N(T, χ) − (T/π)log(kT/2πe)| ≤ 0.317 log kT + 6.401, where N(T, χ) counts zeros with |γ| ≤ T.
  - For Dedekind zeta functions of a field K of degree n_K and discriminant d_K: the same paper, Theorem 2: |N_K(T) − (T/π)log(d_K(T/2πe)^{n_K})| ≤ 0.317(log d_K + n_K log T) + 6.333 n_K + 3.482.
- **Hecke characters in general.** The count for each sign of γ, with main term (d/2π)T log(T/e), follows from Palojärvi's explicit zero count for the Selberg class (arXiv:1709.07170, Theorem 5.2). The Hecke L-functions of the statement belong to this class with degree d = [F:ℚ]. Büthe (arXiv:1308.6704, §4.2) writes out their Gamma factors and functional equation, and their Dirichlet coefficients are bounded by those of the Dedekind zeta function. The remaining membership conditions are checked as follows.
  - *Entire.* For the nontrivial angular types of the statement the continuation is entire, by `completedHeckeL_continuation_entire` (`RiemannMasullo/Ch03_IdelicZeta/Sec2.lean`).
  - *Order at most 1.* This is the argument checked by the referee in `referee/checks/contact_cuts_checks.md` §2. Its inputs are:
    - the strip bound `finiteHeckeL_continuation_isBigO_exp`
    - the explicit functional equation `completedHeckeL_functionalEquation_conductorScale`
    - Mathlib's `Complex.Gamma_eq_integral` and `Complex.Gamma_mul_Gamma_one_sub`
    - two elementary bounds: the Dirichlet series is dominated by ζ_F(Re s), and Γ(x) ≤ x^x on [2, ∞).

    The referee notes points to settle in Lean. The two elementary bounds are not yet stated in terms of the Lean definition of `finiteHeckeL`. The trivial type ω = 1 needs a pole factor (s − s₀). The referee could not see the strip range of `finiteHeckeL_continuation_isBigO_exp`. Its statement (`AppB_AnalyticNT/Sec1.lean`) takes any a < b and bounds the continuation by O(e^{B|Im s|}) at large height on a ≤ Re s ≤ b, which is what the argument uses.
  - *Conjugate form of the functional equation.* The Selberg class uses the functional equation in conjugated form. It follows from Mathlib's `Complex.Gamma_conj` (through `Complex.Gammaℝ_conj` and `Complex.Gammaℂ_conj`) and from the fact that the archimedean parameters of χ⁻¹ are the conjugates of those of χ.
    - The second fact is proved in the repository as `realHeckeCharacter_parameters_inv` and `complexHeckeCharacter_parameters_inv` (`RiemannMasullo/AppB_AnalyticNT/Sec1.lean`), from the uniqueness clauses of `realHeckeCharacter_parameters` and `complexHeckeCharacter_parameters`. The radial exponent is purely imaginary, so negating it is conjugating it. The angular weight enters the Gamma factor only through its absolute value, which inversion does not change.
    - The Dirichlet-series counterpart, finiteHeckeL χ⁻¹ s = conj(finiteHeckeL χ (conj s)) for Re s > 1, is `introTrace_finite_euler_conj` (`RiemannMasullo/Ch01_Introduction/Sec4.lean`).
    - **What is missing in Lean.** The repository proves only the norm form ‖heckeGammaFactor χ⁻¹ (conj s)‖ = ‖heckeGammaFactor χ s‖ (`norm_heckeGammaFactor_inv_conj`, `AppB_AnalyticNT/Sec1.lean`). The identity heckeGammaFactor χ⁻¹ (conj s) = conj(heckeGammaFactor χ s) itself is not stated, although the same proof gives it with the norms removed. Also, the two parameter lemmas, the norm lemma and `introTrace_finite_euler_conj` are all `private`, so a proof in another file needs them made public or repeated. Nothing else is needed.

**What the Dirichlet and Dedekind counts give in Prop O10.** These thresholds were computed with `num/r7_band_threshold.py` and checked by the referee (`referee/checks/contact_cuts_checks.md` §1).
- The counts in arXiv:1206.1844 include both signs of γ. When the zeros are symmetric under γ ↦ −γ, as for real characters and for Dedekind zeta functions, the error for one sign is half the total. That gives C_S = 0.1585·d. The referee confirmed that this halving step is valid: the main term halves with it, and the zeros with γ = 0 add only a constant.
- The values recompute with two scripts, the referee's `thresh` function and an independent quadrature (`referee/checks/thresh_check.py`, output `out_thresh_check.txt`). Rounded down, at a = ½:

  | case | C_S | α\* | adds to Prop O2 (α < 2/d) |
  |---|---|---|---|
  | real Dirichlet character (d = 1) | 0.1585 | 5.97 | [2, 5.97) |
  | Dedekind zeta, d = 2 | 0.317 | 1.21 | [1, 1.21) |
  | Dedekind zeta, d = 3 | 0.4755 | 0.69 | [2/3, 0.69) |

- **Imprimitive characters.** Theorem 1 is for primitive characters. An imprimitive character adds Euler factors whose zeros lie on Re s = 0. They number only O(H) in a window of length H, so they are absorbed by the C₂H term of Prop O10 and C_S is unchanged.
- **Starting heights.** As for ζ, the lower-order terms set the height from which the bound holds (`referee/checks/t0_check.py`). For example, log T > 483 is needed for a real character mod 5 at α = 5.5, and log T > 170 for d = 2 (d_K = 5) at α = 1.15. The frozen statements allow any starting height per type.
- **Complex characters.** Theorem 1 of arXiv:1206.1844 does not bound the count for one sign of γ. Palojärvi's count does, but its error coefficient was not evaluated here, so Prop O10 gives no threshold for these types. Rounds 8 and 9 reach them another way, through (S) and (D) (status table).

## Contents

- `docs/`: `writeup.md`, `report.md`, `round6.md`, `round7.md`, `round8.md`, `round9.md`, and `sources_SD.md`, the check of the sources of (S) and (D).
- `reviews/`: `review.md`, `review_r6.md`, `review_r7.md`, `review_r8.md`, `review_r9.md`.
- `num/`: the author's scripts and their stored outputs (`out_*.txt`), for all rounds. `model.py` is the grid model used by `e9_chain.py` and `e11_bump.py`.
- `referee/review_KL/`, `referee/review_r6/`, `referee/review_r7/`, `referee/review_r8/`, `referee/review_r9/`: the referee's own checks (`mine/`) and the referee's re-runs of the author's scripts (`run/`), with their outputs.
- `referee/checks/`: the referee's check of the thresholds and of the finite-order argument (`contact_cuts_checks.md`), with its two scripts and their outputs.
- `rerun_cheap.py`: re-runs the cheap numerics and compares them with the stored outputs.
- `LICENSE`: the Apache License 2.0, copied from the repository.

**Paths.** Paths inside the documents are relative to the package root (`num/…`, `referee/…`, `docs/…`, `reviews/…`). Some documents also name material that is not included:
- `dl/`: the arXiv papers that were read (1504.00287, math/0601728, 2407.21123, 1312.5018, 0904.0386, 1103.2748 and others). Third-party papers are not redistributed here.
- `scope_7406_poswidth2/` and `research_poswidth/`: earlier internal notes, including the frozen Lean statements that were checked against.
- `rm-7406f`, `rm-7616`, `rm-7854`, `rm-walls`, `riemann-masullo`: local checkouts of the repository at different branches.
- Local copies of the papers and scans read for `docs/sources_SD.md` and `reviews/review_r8.md`. Third-party texts are not redistributed here.
- `memory_audit.md`: the audit of the claims made from memory. `../AUDIT_FIXES.md` lists what was done about each row that concerns this branch.
- `comment_7406_contactcuts_v2.md`: a draft of a comment on issue #7406, which round 9 §1.6 mentions.

**Edits made for this package** in rounds 8 and 9. No number and no mathematical statement was changed. The edits were these.
- Paths were made relative to the package (`num/`, `referee/review_r8/`, `referee/review_r9/`). The scripts `num/r9_xi*.py` and `referee/review_r9/mine/b3_indep_tail.py` now find their neighbours relative to their own location.
- Two stored warnings, in `num/out_r9_xi.txt` and `referee/review_r9/run/out_r9_xi.rerun`, contained an absolute file location. It was shortened to the file name.
- Where `docs/sources_SD.md`, `reviews/review_r8.md` and `reviews/review_r9.md` named the local copies of the sources or said where they came from, the names were replaced by a neutral description. §5 of `docs/sources_SD.md` now lists the pages read without file names.
- The errata and audit notes described above.

## Re-running the numerics

The scripts need Python 3 with numpy, scipy and mpmath. The scripts that compute Gram matrices in ball arithmetic (`kl.py`, `kls.py` and their users, among them `r9_xi.py`, `r9_xi2.py`, `r9_xi2c.py` and `r9_xi3.py`) also need python-flint (`pip install python-flint`).

From the package root:

```
python3 rerun_cheap.py          # eleven cheap checks, about 3 minutes
python3 rerun_cheap.py --more   # seven slower checks in addition, about 45 minutes on a loaded machine
```

Each check runs one script in its own directory, extracts every number from its output and compares it with the stored output, with relative tolerance 10⁻⁶. The cheap checks cover:
- the write-up constants (`r5_constants.py`, `r5_constants_c.py`)
- the round-6 constants and Lemma O4 test (`r6_S2constants.py`, `r6_lemmaO4.py`)
- the round-7 value δ_X = 0.153 (`r7_deltaX.py`)
- the referee's dense-centre constants and the threshold table above (`s2const_tau.py`, `r7_threshold.py`)
- the referee's check of the Dirichlet and Dedekind thresholds and starting heights (`thresh_check.py`, `t0_check.py`)
- round 8's per-zero excess X(α, c) and round 9's α\* = 14.3555 (`r8_band_c.py`, `r9_alphastar.py`).

The slower checks are round 7's `r7_weights.py`, `r7_band_threshold.py` and `r7_S4test.py`, and round 9's `r9_D.py`, `r9_xi3.py`, `r9_xi.py` and `r9_xi2c.py`.

Two scripts of rounds 8 and 9 are left out of `rerun_cheap.py` because they are slow. They are `num/r8_commutator.py`, which works with dense 2048 × 2048 matrices, and `num/r9_xi2.py`, whose own run stopped at a 20-minute limit. `num/r9_xi2c.py` computes the two rows that `r9_xi2.py` missed. Run them by hand from `num/` and compare with `out_r8_commutator.txt` and `out_r9_xi2.txt`. The referee's re-run of `r8_commutator.py` was still running when review_r8 was written. It later finished, and its output `referee/review_r8/run/out_commutator_rerun.txt` is identical to `num/out_r8_commutator.txt`.

**Re-runs made for this package.** The six round-8 and round-9 scripts in `rerun_cheap.py` were re-run from `num/` under `python3 -I`, on a machine with a load average of about 30 on 4 cores. Every output matched the stored one, apart from a closing line `exit 0` and a warning that some stored files contain. The times were 4 s (`r9_alphastar.py`), 11 s (`r8_band_c.py`), 277 s (`r9_xi3.py`), 323 s (`r9_D.py`), 644 s (`r9_xi2c.py`) and 654 s (`r9_xi.py`).
