# B1 in Lean for 3 < s ≤ 5: Phase 1 scoping plan

Goal: prove `LineCapHermiteDefect` (`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean:111`)
for every s with 3 < s ≤ 5, so that the cap-pair theorems of #7921 (`lineCap_pair_core` :747,
`lineCap_lineMellinSpacing_core` :907, `lineCap_multiplePair_spacing` :1018) lose that hypothesis.

Status: scoping only. No repository edits were made. All Lean line numbers are from the checkout
`/home/user/mccorvie/rm-7406f` at 42b57ac8 (branch `cap-high-7406`, which contains 5c1d0e13 of #7921).
Lean scratch files and experiments are in `scratchpad/b1_lean/`, and Lean ran only through `leanrun.sh`.

## 0. Summary

| route | lines | P(success) | covers | main risk |
|---|---|---|---|---|
| 1. certificate in Lean (dyadic grid, closed forms, Bohr-Mollerup Γ bounds) | 4,000 to 6,500 | about 0.4 | all of (3, 5] | closed forms of the fractional norms (Lemma C.1 in Lean) |
| 2. less numerical (monotonicity, walls formula, interpolation) | no workable plan | at most 0.03 | none found | no argument exists |
| 3. perturbative near s = 4 | 2,200 to 3,500 (shares 1,850 to 3,000 with route 1) | about 0.6 | s in [4, about 4.2] only | does not reach s < 4 at all |

Recommendation (section 8): route 1, in stages. Stage A builds the reduction with the numerical
inputs as one explicit hypothesis. Stage B discharges that hypothesis by closed forms and the
certificate. Route 3 then comes for free as a sanity milestone at s = 4.

Findings of this phase that change the earlier estimates (attack.md §3.9 and §7.7):

1. **A Lean-sized certificate exists.** With 11 intervals in s (12 grid points), degree K = 8 (15 or 12 basis
   functions) and dyadic endpoints, every interval certifies at η → 0 (§2.1; the finite-gap table is Stage 0 work). The minimum is 0.0056 at
   s ∈ [4.9375, 5.0625], and 0.0090 with K = 12.
2. **No logarithmic kernels are needed.** The end intervals straddle s = 3 and s = 5 (§2.1).
3. **The special-function content is small.** Besides π, algebraic numbers and dyadic roots of 2
   and 3, the closed forms need only Γ(1/16), Γ(1/8) and Γ(1/4), and only to relative accuracy
   about 1e-3 (§2.2, §2.3).
4. **Γ bounds are cheap in Lean.** Γ(1/4) ∈ (3.6225, 3.6293) is proved, sorry-free and in
   seconds, from Mathlib's Bohr-Mollerup sandwich at n = 256 (`ProbeGamma.lean`, §2.4).
5. **Exact rational brackets are cheap in Lean.** An exact ℚ double sum of 729 terms with 53-bit
   dyadic data is checked by `decide +kernel` in seconds, with only the standard axioms
   (`ProbeQ.lean`). `norm_num` on the same sum hits the recursion limit.
6. **Coarser grids fail.** Quarter-width intervals with elementary endpoints fail, also with
   log-convex interpolation, and so does integer-order interpolation (§2.1). So Γ at non-half-integer
   points cannot be avoided by these means.
7. **The reduction needs no 1-D extraction of the lift.** The argument runs in W(s) with explicit
   `stripVec` vectors: Riesz vectors of the transform, a midpoint vector, test vectors in Θ₀ and a
   walls competitor. Hilbert-space Cauchy-Schwarz does the rest (§3). Most pieces have a pattern in
   `Sec4b_LineSobSufficient`, `Sec4b_StripSpacing` or `Sec4b_LineFourMultiple`.

## 1. What has to be proved

`LineCapHermiteDefect a hα hs χ x` asks, for one s, for c > 0 and η₀ > 0 with the following property.
Take a zero z at ordinate γ and its nearest zero z′ of the same type at γ′, both of order at least
⌈(s − 1)/2⌉ = 2, with |γ′ − γ| ≤ 2η₀, and put m = (γ + γ′)/2. Then
- ‖(m − γ)F₀(m) + i F₁(m)‖ ≥ c|γ′ − γ|, and
- ‖F₀(m)‖ ≤ 1/c,

where F_k is the transform of the lift S_a(x_{(z,k)}) of the basis vector of the jet (z, k). The
constants may depend on s. Since η₀ may be taken as small as we like, crude finite-gap
corrections suffice.

Lean conventions: `sobM s = ⌊s/2⌋` and `sobD s = s/2 − sobM s` (`Sec4b_LineSobSufficient.lean:63`,
:68). So sobM = 1 on (3, 4) and sobM = 2 on [4, 5]. Profiles fed to `lineSob_exists_profile` must
be `FracAdmissible (sobM s) (sobD s)`, that is C¹ below s = 4 and C² from s = 4 on. The certificate
below respects this: C¹ test profiles are used only for s < 3.75.

The paper proof is in `scratchpad/b1_certificate/README.md` §2 to §3: midpoint identity,
orthogonality to 𝒩_c, walls comparison, Cauchy-Schwarz, Lemma C.1 closed forms, and convexity in s.

## 2. Lean-oriented certificate: experiments of this phase

Write δ = s/2 − 2, so s = 4 + 2δ and (3, 5] is δ ∈ (−1/2, 1/2]. As in the published certificate,
the coefficients are fixed on each δ-interval and the bound uses the endpoint maxima (convexity in
δ). Below, LB is the certified lower bound on Δ/η in the scale-free model (η → 0), from ball
arithmetic, and must be positive. All scripts reuse `b1_certificate/certify/` unchanged.

### 2.1 Which grids and bases work

Bases: FULL means Legendre pieces with jumps, giving C¹ profiles. C2 means the jump-free basis
with the corrected walls pieces F0C/F00C, giving C² profiles.

| δ-interval | s-interval | basis | LB (K = 8) | LB (K = 12) | source |
|---|---|---|---|---|---|
| [−9/16, −7/16] | [2.875, 3.125] | FULL, m = −1/2 | 0.0832 | 0.0931 | exp_straddle2.out |
| [−7/16, −3/8] | [3.125, 3.25] | FULL | 0.0962 | 0.1052 | exp_straddle.out |
| [−3/8, −1/4] | [3.25, 3.5] | FULL | 0.0477 | 0.0529 | exp_eighth_c2.out |
| [−1/4, −1/8] | [3.5, 3.75] | FULL | 0.0876 | 0.0900 | exp_eighth_c2.out |
| [−1/8, 0] | [3.75, 4] | C2 | 0.0538 | | exp_c2_low.out |
| [0, 1/8] | [4, 4.25] | C2 | 0.0770 | 0.1052 | exp_eighth_c2.out |
| [1/8, 1/4] | [4.25, 4.5] | C2 | 0.0686 | 0.0792 | exp_eighth_c2.out |
| [1/4, 3/8] | [4.5, 4.75] | C2 | 0.0388 | 0.0448 | exp_eighth_c2.out |
| [3/8, 7/16] | [4.75, 4.875] | C2 | 0.0380 | 0.0436 | exp_straddle.out |
| [7/16, 15/32] | [4.875, 4.9375] | C2 | 0.0317 | 0.0368 | exp_top.out |
| [15/32, 17/32] | [4.9375, 5.0625] | C2, m = 0 | 0.0056 | 0.0090 | exp_top.out |

Notes on the table:
- The two straddling end intervals avoid δ = ±1/2, where the kernel is logarithmic. Their
  coefficients are optimised off-centre, because the midpoint is the logarithmic point.
- At the top, the alternative split [15/32, 31/64] ∪ [31/64, 33/64] gives 0.0274 and 0.0160 (K = 8),
  at the price of Γ at multiples of 1/32.
- The |F₀(m) − 1/2| bounds are at most 0.341 (bottom interval), so ‖F₀(m)‖ ≤ 0.85 at η → 0.
- The C2 basis also works on [−1/4, −1/8] (0.0173). It fails on [−3/8, −1/4] (−0.026) and below
  (exp_c2_low.out). So the C¹ profiles are needed for s < 3.5, which sobM = 1 allows.
- K = 6 fails on the last interval of the plain eighth grid (exp_eighth.out).

What fails:
- **Quarter-width intervals with elementary endpoints δ ∈ {0, ±1/4, ±1/2}.** All four fail:
  −0.166, −0.061, −0.028 and −0.059 (exp_special.out).
- **The same intervals with log-convex (Hölder) interpolation instead of the endpoint maximum.**
  The best results are −0.0087, +0.0059 and −0.0066, and the bottom interval gives −0.11
  (exp_logconv.out). Even the one positive value would need sup-over-t bounds on sums of
  exponentials in Lean.
- **Integer-order interpolation (exact rational forms only).** This is positive only for
  s ∈ [4, about 4.2], at +0.11, +0.07 and +0.02 for s = 4.04, 4.1 and 4.2. It is negative for
  every s < 4 that was tried, from −0.43 to −0.23 (exp_interp.out).
- **A straddle [7/16, 9/16] of width 1/8 at the top**, at −0.020 (exp_straddle2.out).

### 2.2 Special-function content of the closed forms

At order a, the Lemma C.1 constant is 1/(2 cos(πa) Γ(2a)) for the Riesz kernel |x|^{2a−1}. The
Gagliardo constant a·4^a Γ(1/2 + a)/(√π Γ(1 − a)) reduces to Γ(2a) in the same way, by Mathlib's
duplication `Real.Gamma_mul_Gamma_add_half` and reflection `Real.Gamma_mul_Gamma_one_sub`.

At the grid endpoints above (a = |δ|), 2a runs over {1/4, 1/2, 3/4, 7/8, 9/8, 15/16, 17/16}.
By Γ(z + 1) = zΓ(z) and reflection, every constant is a rational times powers of π, √2, cos(kπ/32), sin(kπ/32) and one of Γ(1/16),
Γ(1/8), Γ(1/4). Mathlib has the needed exact values:
- `Real.cos_pi_over_two_pow`, `sin_pi_over_two_pow_succ`, `cos_pi_div_eight`, `cos_pi_div_sixteen`
- `Real.pi_gt_d6`, `pi_lt_d6`, and finer bounds in the same file
- `Real.Gamma_one_half_eq`

The rational brackets multiply |d|^q, with d ∈ {2, 3, 4} the node differences and q ∈ (1/16)ℤ. These
are bounded by `norm_num` through q-th powers: `3^{1/4} < 1.3161` takes six lines in `Probe1.lean`.
The δ = 0 forms are exact rationals.

### 2.3 Accuracy needed for the Γ constants

To measure this, the forms at every non-elementary endpoint were scaled by (1 ± ε), in all sign
patterns (exp_sens.out, exp_sens_top.out):

| ε | worst LB on the eighth grid (K = 8) | top straddle [15/32, 17/32], K = 8 / K = 12 |
|---|---|---|
| 0 | 0.0038 (old top interval with the log endpoint) / 0.0159 (bottom) | 0.0056 / 0.0090 |
| 1e-3 | bottom interval 0.0145 | 0.0045 / 0.0079 |
| 3e-3 | bottom interval 0.0119 | 0.0022 / 0.0056 |
| 1e-2 | bottom interval 0.0027 | not run |

Relative accuracy 1e-3 is enough everywhere. The Bohr-Mollerup bound at n = 256 has relative
width x·log(257/256), which is 9.7e-4 for x = 1/4, 4.9e-4 for x = 1/8 and 2.4e-4 for x = 1/16.

### 2.4 Lean probes (all sorry-free, each run took under 10 s)

- `ProbeGamma.lean` proves two generic lemmas from `BohrMollerup.ge_logGammaSeq` and
  `le_logGammaSeq` with `convexOn_log_Gamma`:
  `n^x n!/∏_{m≤n}(x+m) ≤ Γ(x) ≤ (n+1)^x n!/∏_{m≤n}(x+m)` for 0 < x ≤ 1.
  It then proves `3.6225 < Γ(1/4) < 3.6293` at n = 256 (true value 3.62561), using
  `set_option maxRecDepth 100000` for the 257-factor product. The axioms are propext,
  Classical.choice and Quot.sound.
- `Probe1.lean` bounds 3^{1/4} and cos(π/8) to five digits with `norm_num`, and checks the
  Mathlib names used above.
- `ProbeQ.lean` checks an exact ℚ double sum of 27 × 27 terms with 53-bit dyadic coefficients
  (a 178-bit result) with `decide +kernel` in about a second, with standard axioms only. The
  elaborator's `rfl` and `decide` cannot unfold ℚ division, and `simp; norm_num` hits the
  recursion limit. This is a question for review (§8): the rule "no `decide` on reals" does not
  cover ℚ, but kernel evaluation of ℚ data is the only practical route found.

## 3. The Lean side of the reduction (shared by routes 1 and 3)

Design: do not extract a 1-D profile of the lift. Every functional is an inner product with an
explicit `stripVec` (`Sec4b_StripSpacing.lean:441`). For any v ∈ W(s), `stripVec_inner` (:458)
gives ⟨stripVec η U, v⟩ = ∫ v·η·conj(U∘L)·d. Here d is the density (1 + τ²)^{s/2}
(`lineSob_density`, `Sec4b_LineSobolev.lean:205`).

Let v = (m − γ)·S_a(x_{z,0}) + i·S_a(x_{z,1}). Then F_v(m) is the defect, F_v(γ) = η,
F_v′(γ) = −1, and all kept jets of v vanish at the other zeros. Also v ⊥ Θ₀.

| step | statement | exists | new | lines |
|---|---|---|---|---|
| S1 | The transform at t and the order-1 jet at t are ⟨R_{t,k}, ·⟩ with R_{t,k} = stripVec of (iτ)^k e^{−itτ}/d (∫ τ^{2k}/d < ∞ since 2k + 1 < s) | `stripVec_inner`, `stripVec_norm_sq` (:452), `lineSob_profile_jet` (:560), `lineSob_integrable_moment` (:106) | glue | 100–200 |
| S2 | v is ⊥ Θ₀, has data (η, −1) at γ and vanishing kept jets at all other zeros | `quotientEquivOrthogonal` (`Sec4b_Isolated.lean:756`), the coordinate argument of `lineSob_lift_norm_sq_le` (:682), `lineSob_coord` (:614) | linear combination of two lifts | 150–250 |
| S3 | Midpoint identity as a vector identity: R_{m,0} = Σ_{i<2} [αᵢ R_{γ,i} + βᵢ R_{γ′,i}] + Y_Ψ, where Y_Ψ is the stripVec whose function is, up to conjugation and normalisation, (iτ)² times the transform of Ψ_η, divided by d (square-integrable against d since s > 3). It follows from one pointwise identity of exponential polynomials, obtained by integrating polynomials × e^{iτt} on [γ, γ′] | none (`pair_hermite` :448 is the s = 4 analogue, exact with no Y) | yes | 300–450 |
| S4 | Test vectors X_χ ∈ Θ₀. The profile is the two-fold primitive of χ_η (χ scaled to [γ − 2η, γ] or [γ, γ + 2η]). It is `FracAdmissible` (C¹ or C²), and all its jets vanish at every zero | `lineSob_exists_profile` (:533), `lineSob_coord`, `hG_eq_zero` (`Sec4b_LineFourMultiple.lean:217`, private) as pattern | generic ContDiff gluing of piecewise polynomials, and orthogonality in moments | 300–450 |
| S5 | Walls competitor V_W, profile η·v_W((t − γ)/η) supported in [γ − 2η, γ + 2η], with the data of v. Then ‖v‖ ≤ ‖V_W‖ | `lineSob_lift_norm_sq_le` (same competitor argument with a bump) | new competitor and its admissibility | 200–350 |
| S6 | Cauchy-Schwarz: Δ − (C − L(p))η = ⟨v, Y_Ψ − X_χ⟩ (normalised), so \|Δ/η − (1/4 − m/2)\| ≤ ‖Y_Ψ − X_χ‖·‖V_W‖/η | Hilbert-space C-S | assembly | 100–200 |
| S7 | Norms as integrals and the scale-free model. ‖Y − X‖² ≤ η^{...}(‖Ψ‖²_{Ḣ^{−δ}} − 2⟨Ψ, χ⟩ + ‖χ‖²_{Ḣ^δ} + E_χ) and ‖V_W‖² ≤ η^{...}(‖f‖²_{Ḣ^δ} + E_f). They use d ≥ \|τ\|^s, the bound (1+τ²)^{s/2} ≤ \|τ\|^s + (s/2)2^{s/2−1}\|τ\|^{s−2} + 2^{s/2}, the bound \|τ\|^{s−2} ≤ \|τ\|^s + 1, scaling τ ↦ τ/η, and exact L² norms (rationals). So no Ḣ^{δ−1} closed form is needed | `stripVec_norm_sq`, `lineSob_profile_norm_sq` (:544), `lineSob_norm_sq` (`Sec4b_LineSobolev.lean:211`) | elementary weight inequalities and change of variables | 300–450 |
| S8 | Convexity in s: on each interval, each of ∫\|Φ\|²/d_s, ∫\|Û_X\|²d_s and ∫\|V̂_W\|²d_s is at most the max of its endpoint values (pointwise convexity of s ↦ d_s^{±1}). The endpoints may lie outside (3, 5] (2.875, 5.0625), where the integrals are still finite | none | yes | 100–200 |
| S9 | Assembly into `LineCapHermiteDefect`: c and η₀ per interval, the reflection γ′ < γ, the quantifiers over `zeros(χ, a, α)` and `Fin (jetCount)`, and the bound on ‖F₀(m)‖ (same argument with data (1, 0)) | the shape of `lineCap_final` (:142) and the consumers' use | yes | 300–450 |

Total for the reduction: about 1,850 to 3,000 lines.

Not needed: the localisation and row machinery (`lineSob_localized` :1194, `lineSob_row_le` :1581),
the closure lemma `lineSob_lift_mem_closure` (:878, since S1 to S6 work for any v ∈ W(s)) and the
exact identity `pair_hermite` (only its architecture).

Private lemmas worth exposing or copying: `hG_eq_zero` (`Sec4b_LineFourMultiple.lean:217`),
`lineSob_moment_hasDerivAt` (:822), `lineSob_jets_vanish_of_orthogonal` (:856) and the slice lemmas
of `BesselEnergy.lean` (:137 to :311).

Identification with the README's 1-D model: v corresponds to η·g, Y_Ψ − X_χ to the Fourier side of
Ψ − W·χ in §3.4, and V_W to the walls competitor. So the numbers of §2 are exactly the numbers S6
needs.

## 4. Route 1: the certificate in Lean

Beyond S1 to S9, the closed forms of the scale-free norms are needed at the 12 grid points of
§2.1, for the specific piecewise polynomials Ψ, χ, f and f00 of each interval. The orders occurring
are ±a with a ∈ (0, 9/16], and at a = 9/16 or 17/32 only for continuous, mean-zero data.

| chunk | content | reuse | lines |
|---|---|---|---|
| C1 | Homogeneous Gagliardo identity: ∫\|τ\|^{2a}\|Û\|² = c_a·½∫∫\|u(x) − u(y)\|²\|x − y\|^{−1−2a}, 0 < a < 1. It uses the Bernstein formula λ^a = a/Γ(1−a)∫(1 − e^{−λr})r^{−1−a}dr and the existing Gaussian slices | `BesselEnergy.lean` key identity (:459) and slices, `BesselKernel.lean` (`integral_gaussian_mul_cexp` :165, `one_add_rpow_sub_one_eq` :299 as template) | 300–450 |
| C2 | Riesz identity at negative order −a, 0 < a < 1/2: ∫\|τ\|^{−2a}\|Û\|² = c′_a∫∫u(x)ū(y)\|x − y\|^{2a−1}. It uses Γ-subordination, the slices and Tonelli/Fubini, and needs no moment conditions. The orders −9/16 and −17/32 need a mean-zero variant with q_r(z) − q_r(0), or are avoided by placing Ψ, χ, f at the other sign (to be decided in Stage 0) | as C1, `inv_one_add_rpow_eq_integral` (:213) as template | 250–400 |
| C3 | Closed forms of ∫∫_{I×J} x^p y^q \|x − y\|^β for adjacent, equal or separated intervals with nodes in {−2, 0, 1, 2} and non-integer β > −2. On diagonal blocks the factor (x − y)² is divided out first, so β + 2 > −1. Then a computable ℚ evaluator returns the bracket coefficients R_d of Σ_d R_d d^β for piecewise-polynomial data, with a correctness proof by induction on monomials (integration by parts on intervals) | `intervalIntegral` IBP, `integral_rpow` | 700–1,100 |
| C4 | Constants: Γ(1/4), Γ(1/8), Γ(1/16) from the probe lemma, κ at each grid point by duplication and reflection, π, cos and sin at kπ/32 (`sqrtTwoAddSeries`), dyadic roots of 2 and 3, and a small hand-made interval-arithmetic layer (products and sums of signed bounds) | `ProbeGamma.lean`, `Probe1.lean` | 300–500 |
| C5 | Certificate data and checks, generated from Python: per interval m, χ, f, f00 coefficients (dyadic rationals), 4 forms × 2 endpoints evaluated by `decide +kernel` on ℚ brackets plus C4 bounds, and the LB and F₀ arithmetic | `ProbeQ.lean` | 400–800 |

Total with S1 to S9: about 4,000 to 6,500 lines.

Probability. I put success at about 0.4: S1 to S9 0.75, C1 and C2 0.8, C3 0.6, C4 0.9 (the
hard part is done), C5 0.85, with some correlation. The main risk is C3. Singular kernels on
touching and diagonal blocks, and a general correctness proof for the evaluator, are the parts
with no pattern in the library. Secondary risks:
- the top-end margin (0.0056 at K = 8, 0.0090 at K = 12)
- ContDiff gluing for S4 and S5
- kernel-evaluation time if K grows

### 4.1 Re-optimisation for Lean (done in this phase, scratchpad only)

| item | published certificate | Lean form |
|---|---|---|
| intervals in s on (3, 5] | 98 of width 0.02 (0.01 in δ) plus 2 end intervals | 11 |
| degree K | 12 (23 or 20 basis functions) | 8 (15 or 12) |
| profiles | C¹ (jumps allowed) up to s ≈ 4.98 | C¹ for s < 3.75, C² from 3.75 (sobM = 2 needs C² at s ≥ 4) |
| end intervals | [−0.52, −0.49] and [0.49, 0.52] | [−9/16, −7/16] and [15/32, 17/32] |
| constants | Γ, cos and rpow at 200+ points | π, Γ(1/16), Γ(1/8), Γ(1/4), cos and sin(kπ/32), 2^{q}, 3^{q} with q ∈ (1/16)ℤ |
| worst LB at η → 0 on (3, 5] | 0.0195 on [4.9, 5] (README §4.1) | 0.0056 (K = 8), 0.0090 (K = 12) |

Still to do before any Lean work (Stage 0 below):
- the K = 12 run for [−1/8, 0]
- a decision on C2 at the orders beyond ±1/2
- the export of exact data
- a finite-η table with the S7 corrections

## 5. Route 2: a less numerical argument

Verdict: I see no way to make this work. P ≤ 0.03.

- **Monotonicity in s.** Nothing is monotone. The adversarial minimum of the defect and the
  certified LB both move non-monotonically across (3, 5]. The table in §2.1 is not monotone either.
  The defect is the value of a minimiser under a constraint set that changes with s. No comparison
  principle in the library, or known to me, orders minimisers across Sobolev orders.
- **Exact walls formula.** The walls configuration (all of (−∞, −2] ∪ [2, ∞) zeros) is the fractional
  polyharmonic Dirichlet problem on (−2, 2). Its minimiser has a Boggio-type closed form (recalled
  from memory, not checked here), a hypergeometric expression with s-dependent parameters. The walls
  configuration is not the worst case for s < 4.5: the adversarial minimum is 0.293 at s = 3.5,
  against 0.358 for walls (attack.md §7). So the exact formula could at best replace the Galerkin
  bound N, and the D part (the χ ∈ 𝒩_c norms) still needs Lemma C.1. Formalising the Boggio
  formula would itself cost more than C3.
- **Interpolation between s = 4 and the ends.** B1 is a lower bound on a coordinate of a minimiser,
  not a norm inequality. Neither complex interpolation nor Hölder in s applies to it directly. What
  does interpolate (the upper bounds D² and N² for fixed test functions) was tested: integer orders
  give s ∈ [4, 4.2] only, and quarter intervals with elementary endpoints fail, also log-convexly
  (§2.1).

By-product: these tests are why route 1 needs Γ at 1/16, 1/8 and 1/4. Nothing coarser that I tried
certifies.

## 6. Route 3: perturbative near s = 4

This is L1 to L4 of attack.md §3.9, recast on S1 to S9. At s = 4 (δ = 0) every form is an exact
rational, so B1 at s = 4 follows from S1 to S9 plus C5-style rational checks, with no C1 to C4.
To move off s = 4 with exact arithmetic only, bound |τ|^{2δ} ≤ (1 − δ) + δτ² (convexity) and use
Ḣ¹ forms, which are also rational.

Correction to round 1: this certifies only s ∈ [4, about 4.2], with LB 0.11, 0.07 and 0.02 at
s = 4.04, 4.1 and 4.2 (exp_interp.out). Below s = 4 it fails at every s tried, since the optimal
Ψ has jumps and its Ḣ¹ norm is infinite. The tent variant with Ψ continuous costs too much:
LB −0.43 to −0.23. The round-1 estimate [3.7, 4.2] used numerically computed fractional norms,
which in Lean means C1 to C4 anyway.

- Lines: S1 to S9 (1,850 to 3,000) plus 300 to 500 for the integer-order interpolation and the
  rational forms, so 2,200 to 3,500.
- P ≈ 0.6.
- Value: low as a final result. It covers [4, 4.2], and `LineCapHermiteDefect` stays a
  hypothesis on (3, 4) ∪ (4.2, 5]. It is valuable as the first milestone of route 1, because it
  validates S1 to S9 against exact numbers.

## 7. Files of this phase (`scratchpad/b1_lean/`)

Experiments (Python, reuse `b1_certificate/certify/`), each with its `.out` file:
- `exp_interp.py` (integer orders)
- `exp_special.py` (quarter intervals)
- `exp_logconv.py` (log-convex interpolation)
- `exp_eighth.py` (eighth grid, K = 12 and 6)
- `exp_eighth_c2.py` (C¹/C² split, K = 12 and 8)
- `exp_c2_low.py` (C² below s = 4)
- `exp_sens.py` and `exp_sens_top.py` (Γ sensitivity)
- `exp_straddle.py`, `exp_straddle2.py` and `exp_top.py` (end intervals)

Lean probes, run with `leanrun.sh`, with `set_option maxSynthPendingDepth 3` after `import Mathlib`
because Lean requires imports first: `Probe1.lean`, `ProbeGamma.lean` and `ProbeQ.lean`.

## 8. Recommendation

Take route 1, in four stages.

**Stage 0 (Python, scratchpad, about a day of agent time).**
- Produce the Lean-form certificate: the grid of §2.1, K = 8, the C¹/C² split, and exact dyadic
  coefficient export.
- Compute closed forms at the exact endpoints, with Γ intervals taken from the Lean lemma rather
  than mpmath.
- Write a finite-η table with the S7 corrections and the exact bracket values that C5 will check.
- Have the referee re-run it independently, as before.

**Stage A (Lean, about 1,850 to 3,000 lines, P ≈ 0.7).**
- Build S1 to S9 in a new file, for example `Ch10_TraceSpectral/Sec4b_LineCapDefect.lean`, with
  the numerical inputs as one explicit structure. The structure has, for each interval, upper
  bounds on the explicit Fourier integrals of S7 at its two endpoints.
- Prove `LineCapHermiteDefect` from that structure.
- Discharge the structure at s = 4 by rational forms, and on [4, 4.2] by integer-order
  interpolation. This is route 3, and it checks the whole chain against known numbers.

**Stage B (Lean, about 2,000 to 3,500 lines, P ≈ 0.5).**
- C1 and C2 go in `ForMathlib/Analysis/Fourier/` (homogeneous Gagliardo and Riesz identities).
- C3 goes in a closed-forms file.
- C4 goes in a Γ-bounds file.
- C5 holds the generated certificate.
- Together they discharge the structure on all 11 intervals.

**Do not pursue route 2.**

Questions for review:
1. Is `decide +kernel` on ℚ acceptable for the bracket checks? It uses no native code and no
   reals, and adds no axioms beyond propext, Classical.choice and Quot.sound. `norm_num` failed on
   the same sum.
2. May private lemmas be made public (`hG_eq_zero`, `lineSob_moment_hasDerivAt`,
   `lineSob_jets_vanish_of_orthogonal`, the BesselEnergy slices), or should they be copied?
3. At the ends, which is preferred: straddling intervals, which need Γ(1/16) and orders slightly
   beyond ±1/2, or logarithmic kernels at s = 5, which need a separate C1/C2 variant and log 2 and
   log 3 bounds? The plan assumes straddling, with the top margin 0.0056 (K = 8) or 0.0090 (K = 12).
