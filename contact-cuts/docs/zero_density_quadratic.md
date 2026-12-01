# BS12: Carlson's zero-density theorem for Hecke L-functions of quadratic fields

A note on the zero-density estimate (D) for quadratic fields (BS12 in the list of ideas this came from)

**Issue #7406, idea BS12** of `ideas.md` (not included). 1 December 2026.

The brief asks whether Carlson's mean-value method gives hypothesis (D) of round 8 for the Hecke L-functions of a quadratic field at every δ > 0, and, if not, exactly where it breaks. **It does.** The proof is in §§2–6. §7 says what the same method gives in degree n ≥ 3 and where it stops. §8 says which rows of round 9's status table change.

**Markers.**
- [P]: proved here on paper, every step written out. For an *input*, [P] means the statement was read in the project's Lean source or in Mathlib's source at the place named. Those files contain no `sorry` and the repository declares no `axiom` (both checked with `git grep`). Nothing was compiled.
- [O]: an observation or short argument of mine, written in less detail than [P]. Numerical checks are [O] and name their script.
- [S]: a sketch; the gap is named.
- [M]: from memory. §9 lists every [M] item with a source that would settle it.

**Rules followed.** No web access. No recent proof of RH, GRH or ERH was searched for or read. The checkout `rm-7406f` (HEAD `e35b3574`) and its Mathlib (`.lake/packages/mathlib`) were read with `git grep`, `grep` and `sed` only. No Lean was run. The numerical checks (`num/zdq_bs12_checks.py`) ran under `nice -n 10` in about a minute.

**Revision [revised after review].** The referee's report is `reviews/review_zero_density_quadratic.md`. It finds every step correct, with one write-up gap (F1, in Prop. R) and seven unclear points (U1–U7). The changes are marked "[revised after review]":
- F1: Prop. R, steps 2–4 (§5).
- U1: §0 row A and the remarks after Prop. A (§3).
- U2: §0 row R9 and §8.
- U3: (N) in §2.1 and §8.
- U4: §0 row n ≥ 3, short answer 3, §7.3.
- U5: §0 row U and the remark after Corollary 2 (§6).
- U7: (L7) in §2.1, the cap on X and Y in Prop. R and in Prop. 7.3(a), and the script's labels (§10).

The checkout has moved to HEAD `ee37ecb1`. `git diff --name-only e35b3574 HEAD` touches none of the four cited project files (`Ch03_IdelicZeta/Sec2.lean`, `AppB_AnalyticNT/Sec1.lean`, `ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean`, `ForMathlib/NumberTheory/NumberField/HeckeLFunction.lean`), so every line number below still holds.

---

## 0. Results

| # | item | result | tag |
|---|---|---|---|
| **T1** | **Carlson's bound in degree 2** (§6) | Let F be a quadratic field and χ any unitary Hecke character of F: finite order or Größencharakter, any infinity type. For ½ < σ < 1 and ε > 0, #{ρ : β ≥ σ, T ≤ \|γ\| ≤ 2T} ≪_{χ,σ,ε} T^{4σ(1−σ)+ε}. This is Carlson's exponent for ζ | [P] |
| **D** | **Hypothesis (D) for quadratic fields** (Cor. 2) | For every δ > 0: #{ρ : \|β − ½\| > δ, T ≤ γ ≤ 2T} ≪_{χ,δ} T^{1−2δ²}. So c(δ) = 2δ² works (any c < 4δ² does), with no log factor. Zeros with β < ½ − δ are handled by T1 for χ⁻¹ through the functional equation | [P] |
| MS | **the input the method needs**, proved in degree 2 (Prop. 4.1) | ∫_I \|L(σ + it)\|² dt ≪_ε T^{1+ε} for every σ ∈ [½, 1) and every interval I ⊂ ±[T/2, 3T]. The proof uses Prop. A and Lemma 2.7 only. **No outside source is needed** | [P] |
| A | smoothed approximate functional equation (Prop. A) | An exact identity L(s) = Σλ(m)W(m/Z)m^{−s} + Φ(s)Σ_{m≤N}λ\*(m)m^{s−1} − E₁ − E₂ − E₃, for any degree. Its inputs are: the Lean functional equation; Lean's bound \|Φ(σ+it)\| ≪ \|t\|^{n(½−σ)}; Lean's polynomial growth; and holomorphy of Φ on Re s < 1. The last comes from the definition of the Γ-factor (L5) together with Mathlib's facts that Γ is holomorphic and zero-free off the non-positive integers [revised after review]. No Stirling formula is used | [P]; numerical check to 10⁻¹³ [O] |
| R | the reduction (Prop. R) | Suppose ∫\|L(σ\*+it)\|² ≪ T^{1+θ} on dyadic ranges. Then for σ₀ > σ\*: ∫\|L M_X − 1\|²(σ₀) ≪ T^ε(TX^{1−2σ₀} + Y^{2−2σ₀} + T^{1+θ}X^{2−2σ\*}Y^{−2(σ₀−σ\*)}) + O(1), for 1 ≤ X, Y ≤ T^P with any fixed P. The integration gap in the O(1) terms is repaired [revised after review]. This isolates exactly what Carlson's method needs | [P] |
| MV | mean values (Lemma 2.7) | ∫ over an interval of length H of \|Σ_{M≤m<2M}a_m m^{it}\|² is ≤ (2H + 48M)Σ\|a_m\|². With dyadic splitting this is Montgomery–Vaughan up to a factor log N. Replaces MV [M] by a proof | [P]; numerical [O] |
| L | Littlewood's lemma and the argument bound (Lemmas 2.8, 2.9) | Full proofs. Jensen's inequality is Mathlib's `AnalyticOnNhd.sum_divisor_le` | [P] |
| n ≥ 3 | **degree n = [F:ℚ] ≥ 3** (§7) | The same proof gives (D) **exactly for δ > ½ − 1/n**, for every unitary χ (Thm. 7.2). Hinz has δ > ½ − 1/(2n), finite order only. Below that threshold, **within this reduction**, the mean square is what fails. AFE + MV gives only ∫\|L(σ+it)\|² ≪ T^{max(1, n(1−σ))+ε}, and Prop. 7.3 shows this can never feed Prop. R when σ₀ ≤ 1 − 1/n. Precisely, Prop. R yields (D) at δ iff ∫\|L(σ\*+it)\|² ≪ T^{1+θ} at some σ\* < ½ + δ with θ < (½ + δ − σ\*)/(½ − δ). **This is relative to Prop. R**, which bounds M_X pointwise on Re s = σ\*. It says nothing about reductions that take the mean value of L·M_X as a whole, or about large-values methods (Halász–Montgomery–Huxley, as in Hinz) [revised after review]. Within that scope the scout's diagnosis is confirmed | [P] for Prop. R; [M] that nothing stronger is known by other methods |
| (S) | Selberg's (S) in degree 2 | Not addressed. This method cannot give it (§7.4) | [O] |
| R9 | round 9's status table (§8) | **Closes the row "Gap O, edge case \|a − ½\| = α" for quadratic fields, every type**, through Prop. B5 with Lemma B4 and the upper count (N). It remains pending, as for ζ and Dirichlet, on the #7871 port, the formalisation and C5. (N) comes from the generic Lean theorem `sum_divisor_le_log_height_window`, whose hypotheses follow at once for Hecke L (§2.1). That theorem is not yet applied to Hecke L anywhere in the checkout. This note also rewrites the (D) entry of "Gap O, Hecke deg ≥ 2" and of the sources table. It does **not** close "Gap O, Hecke deg ≥ 2" at a = ½ or the Gap-B-range row, which still need (S) [revised after review] | [P] given B5 and B4 (round 9, refereed in `review_r9.md` §3.3: hold) [revised after review] |
| U | uniformity in χ | Not addressed. The constants come from the Lean O-bounds (L2) and (L4) and are ineffective in χ. That is enough for B5, which works one character at a time. Uniformity over infinitely many types would need explicit versions of (L2) and (L4) [revised after review] | [O] |
| M | memory items | 12 items (§9). **None is used in a proof**; they are attributions and context | [M] |

**Short answers to the brief.**
1. *(D) for quadratic fields:* proved, at every δ > 0 and for every type (Corollary 2).
2. *What Carlson's method needs:* a mean-square bound ∫_T^{2T}|L(σ\* + it)|² dt ≪ T^{1+θ} at some σ\* below the target σ₀. Proposition R gives the exact trade-off. For (D) at every δ it is needed with σ\* → ½ and θ → 0, i.e. Lindelöf on average in mean square. In degree 2 it holds with θ = ε at every σ\* ≥ ½ (Proposition 4.1). The proof is the approximate functional equation plus a mean-value theorem, and every analytic input comes from the project's Lean.
3. *Degree ≥ 3:* this method stops at δ = ½ − 1/n. Within the reduction of Prop. R, the reason is the mean square, as the scout thought (§7). Other reductions or large-values methods are not covered by this statement [revised after review].

---

## 1. Setting and statements

**Notation.**
- F is a number field of degree n. The main case is n = 2.
- χ ∈ U[F] = `PontryaginDual (IdeleClassGroup (𝓞 F) F)` (Lean notation). These are all unitary Hecke characters, finite order or not. The archimedean parameters are arbitrary: an imaginary radial exponent and a parity or angular weight at each infinite place.
- λ(m) := `χ₀(χ).LFunction m`, Mathlib's Dirichlet coefficient. So `finiteHeckeL χ s` = Σ_m λ(m)m^{−s} for Re s > 1.
- L is the meromorphic continuation in normal form (L1). λ\*, L\* are the same objects for χ⁻¹.
- Φ is the reflection factor of the functional equation (L3).
- ρ = β + iγ runs over the zeros of L, with multiplicity.
- N_χ^±(σ; T) := #{ρ : β ≥ σ, T ≤ ±γ ≤ 2T}.
- s = σ + it throughout. "Height" means |Im s|. "≪" constants may depend on χ and on the fixed real parameters, never on T, X, Y, Z or N.

**Theorem 1 [P].** Let [F:ℚ] = 2 and χ ∈ U[F]. For every σ ∈ (½, 1) and ε > 0 there is C such that for T ≥ 2:
  N_χ^±(σ; T) ≤ C T^{4σ(1−σ)+ε}.

**Corollary 2 ((D)) [P].** Let [F:ℚ] = 2 and χ ∈ U[F]. For every δ > 0 there is C such that for T ≥ 2:
  #{ρ : |β − ½| > δ, T ≤ γ ≤ 2T} ≤ C T^{1−2δ²},
and the same for −2T ≤ γ ≤ −T.

The proof runs: Proposition A (an approximate functional equation, §3) ⇒ Proposition 4.1 (the mean square, §4); then Proposition R (§5) ⇒ the mollified mean square; then Littlewood's lemma (§6).

---

## 2. Inputs and elementary lemmas

### 2.1 From the project's Lean and Mathlib [P, read in the source]

| label | statement used | where |
|---|---|---|
| (L1) | There is L : ℂ → ℂ, meromorphic in normal form on ℂ, with L(s) = `finiteHeckeL χ s` = Σλ(m)m^{−s} for Re s > 1 | `finiteHeckeL_exists_continuation`, `RiemannMasullo/Ch03_IdelicZeta/Sec2.lean:3746` |
| (L2) | For every a < b there is M > 0 with L(s) = O(\|Im s\|^M) as \|Im s\| → ∞ with a ≤ Re s ≤ b | `finiteHeckeL_continuation_isBigO_rpow`, `RiemannMasullo/AppB_AnalyticNT/Sec1.lean:2511` |
| (L3) | With L\* the continuation for χ⁻¹, there is ε : ℂ → ℂ entire and nowhere zero with L = Φ · L\*(1 − ·) off a discrete set. Here Φ := `finiteHeckeReflectionFactor χ ε` is the meromorphic normal form of s ↦ ε(s)⁻¹ γ_{χ⁻¹}(1 − s)/γ_χ(s), and γ_χ := `heckeGammaFactor χ` | `finiteHeckeL_continuation_functionalEquation`, `Ch03_IdelicZeta/Sec2.lean:4474`; definitions at `:687` and `:190` |
| (L4) | For every a < b: Φ(s) = O(\|Im s\|^{n(½ − Re s)}) as \|Im s\| → ∞ with a ≤ Re s ≤ b. Lean proves this without Stirling, by interpolation between the lines Re s ∈ ½ + ℤ | `finiteHeckeReflectionFactor_isBigO_on_strip`, `AppB_AnalyticNT/Sec1.lean:2989` |
| (L5) | γ_χ(s) = ∏_{v real} Γ_ℝ(s + a_v + m_v) · ∏_{v complex} Γ_ℂ(s + a_v + \|m_v\|/2)/2, with Re a_v = 0, m_v ∈ {0, 1} at real v and m_v ∈ ℤ at complex v. 1/γ_χ is entire. In Mathlib, Γ_ℝ(s) = π^{−s/2}Γ(s/2) and Γ_ℂ(s) = 2(2π)^{−s}Γ(s) | `realHeckeCharacter_parameters` (`Sec2.lean:151`), `complexHeckeCharacter_parameters` (`:169`), `heckeGammaFactor` (`:190`), `differentiable_inv_heckeGammaFactor` (`:369`); Mathlib `Analysis/SpecialFunctions/Gamma/Deligne.lean:46, 54` |
| (L6) | `LFunction` is the Euler product of the `localEulerFactor v`. The factor at v is `ofPowerSeries (N v)` of (1 − a_vX)⁻¹: the arithmetic function N(v)^k ↦ a_v^k, zero off the powers of N(v). Here a_v is `localValue` if χ is unramified at v and 0 otherwise, and \|`localValue`\| = 1. Coefficients stabilise along finite products | Mathlib `NumberTheory/NumberField/HeckeLFunction.lean:105–126`, `NumberTheory/ArithmeticFunction/LFunction.lean:64`; `norm_ideleClassNormTwist_zero_localValue` (`Sec2.lean:228`); `heckeLocalEulerFactor_eventually_prod_eq` (`ForMathlib/NumberTheory/NumberField/HeckeLFunction.lean`) |
| (L7) | Σ_{𝔭\|p} e_𝔭 f_𝔭 = n, and N𝔭 = p^{f_𝔭} | Mathlib `Ideal.sum_ramification_inertia` (`NumberTheory/RamificationInertia/Basic.lean:606`) and `Ideal.absNorm_eq_pow_inertiaDeg'` (`…/Inertia.lean:210`). **Both are now `@[deprecated]`** [revised after review]: the first since 2026-07-01 ("Use results of RingTheory.RamificationInertia.Basic", e.g. `sum_ramification_inertia_eq_finrank`, `RingTheory/RamificationInertia/Basic.lean:72`), the second since 2026-08-14 ("Use `Ideal.natAbs_pow_inertiaDeg`", `…/Inertia.lean:208`). The statements are unchanged, so nothing on paper depends on which name is used |
| (L8) | Jensen's inequality: if f is analytic on the closed disc of radius R about c, f(c) ≠ 0 and \|f\| ≤ M (M ≥ 1) on the circle of radius R, then the number of zeros in the closed disc of radius r < R, with multiplicity, is ≤ log(M/\|f(c)\|)/log(R/r) | Mathlib `AnalyticOnNhd.sum_divisor_le` (`Analysis/Complex/JensenFormula.lean:384`) |
| (N) | Upper count (used only in §8). The Lean theorem is **generic**, and `git grep` finds no application of it to Hecke L in the checkout [revised after review]. Its hypotheses are: `MeromorphicOn Λ univ`, `MeromorphicNFOn L univ`, ord Λ ≤ ord L everywhere, `StripGrowth(L)`, L(σ + it) ≠ 0 for large \|t\|, and `InverseGrowth(L, σ, k)`, i.e. t ↦ L(σ + it)⁻¹ = O(\|t\|^k). For Hecke L they follow at once (instantiation below the table) | `sum_divisor_le_log_height_window` (`ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean:313`; the notations are at `:26`, `:30`) |

**Instantiating (N) for Hecke L [P] [revised after review].** Take L from (L1), and Λ := L or Λ := γ_χL (the completed function).
- `StripGrowth(L)` is the statement ∀ a < b, ∃ M > 0, L = O(|Im s|^M) on the strip at large height. That is exactly (L2), `finiteHeckeL_continuation_isBigO_rpow χ L hL hSeries`, taken for all a < b.
- At σ = 2, Lemma 2.5 gives L(2 + it) · Σ_m μ_L(m)m^{−2−it} = 1. So L(2 + it) ≠ 0 for every t, and |L(2 + it)⁻¹| ≤ Σ_m d_n(m)m^{−2} < ∞. That is `InverseGrowth(L, 2, 0)`.
- For Λ = L, ord Λ ≤ ord L is trivial. For Λ = γ_χL it holds because γ_χ has no zeros: Γ has none (Mathlib `Complex.Gamma_ne_zero`, `Gamma/Beta.lean:427`), so ord_z γ_χ ≤ 0 everywhere. Λ is meromorphic as a product of meromorphic functions (`meromorphic_heckeGammaFactor`, `Ch03_IdelicZeta/Sec2.lean:691`).

The conclusion is the round-9 form of (N): every window of height 2 at height |t| ≥ T₀ in a strip of fixed width carries at most K(1 + log(1 + |t|)) zeros of Λ, with multiplicity.

### 2.2 Consequences

**Lemma 2.1 (poles of L) [P].** (i) L is holomorphic on Re s > 1 and on Re s < 0. On Re s < 0, L(s) = Φ(s)L\*(1 − s) holds pointwise. (ii) For every a < b there is H such that L is holomorphic on {a ≤ Re s ≤ b, |Im s| ≥ H}. L has only finitely many poles in {a ≤ Re s ≤ b}.

*Proof.*
1. On Re s > 1, L equals an absolutely and locally uniformly convergent Dirichlet series (L1, Lemma 2.5). A normal-form meromorphic function that equals a holomorphic one on an open set is holomorphic there.
2. On Re s < 0, the right side Φ(s)L\*(1 − s) is holomorphic: Φ by Lemma 2.2, and L\*(1 − s) by step 1 for χ⁻¹. L equals it off a discrete set (L3). So near any point z₀ with Re z₀ < 0, L is bounded on a punctured neighbourhood. A function in normal form then has a removable singularity at z₀, with the limiting value. This gives (i).
3. For (ii), apply (L2) on the strip [a − 1, b + 1]: |L(s)| ≤ C|Im s|^M for |Im s| ≥ H₀ there. A pole z₀ with a ≤ Re z₀ ≤ b and |Im z₀| > H₀ + 1 would make L unbounded on a punctured disc of radius ½ about z₀. That disc lies in the region where the bound holds, a contradiction. Take H = H₀ + 1. The poles in the compact set {a ≤ Re ≤ b, |Im| ≤ H} form a discrete set, hence a finite one. ∎

**Lemma 2.2 (the factor Φ) [P].**
(i) Φ is holomorphic on {Re s < 1}.
(ii) There is H_χ such that Φ is holomorphic and zero-free on {|Im s| > H_χ}.
(iii) For every a < b < 1 there is C with |Φ(s)| ≤ C(1 + |Im s|)^{n(½ − a)} on the whole strip a ≤ Re s ≤ b. If moreover a > ½, then |Φ| ≤ C on the strip.
(iv) For every a < b there are C and H with |Φ(s)| ≤ C|Im s|^{n(½ − Re s)} on {a ≤ Re s ≤ b, |Im s| ≥ H}.

*Proof.*
1. (iv) is (L4).
2. For (i), consider the raw function ε(s)⁻¹γ_{χ⁻¹}(1 − s)/γ_χ(s). Here ε⁻¹ is entire (ε is entire and zero-free), and 1/γ_χ is entire (L5). Each factor of γ_{χ⁻¹}(1 − s) is Γ_ℝ(1 − s + a′ + m′) or Γ_ℂ(1 − s + a′ + |m′|/2), with Re a′ = 0 and m′ ≥ 0. Its argument has real part ≥ 1 − Re s > 0, and Γ_ℝ, Γ_ℂ are holomorphic on Re w > 0. So the raw function is holomorphic on Re s < 1, and its normal form equals it there.
3. For (ii): Γ has no zeros and its poles are real. So 1/γ_χ(s) vanishes only on the lines Im s = −Im a_v(χ), and γ_{χ⁻¹}(1 − s) has poles only on the lines Im s = Im a_v(χ⁻¹). Take H_χ = 1 + max over v of |Im a_v(χ)| and |Im a_v(χ⁻¹)|.
4. (iii) follows from (i), by continuity on the compact part |Im s| ≤ H, and from (iv) above height H. The exponent n(½ − Re s) is at most n(½ − a), and it is negative when a > ½. ∎

**Lemma 2.3 (zeros) [P].**
(i) L has no zeros on Re s > 1.
(ii) There is H′ such that L has no zeros with Re s < 0 and |Im s| ≥ H′.
(iii) For |Im ρ| ≥ H′: ord_ρ L = ord_{1−ρ} L\*.
(iv) For |Im s| > H_χ the completed function γ_χ L has the same zeros as L, with the same multiplicities.

*Proof.*
1. (i): by Lemma 2.5, L(s) · Σ_m μ_L(m)m^{−s} = 1 on Re s > 1.
2. (ii): on Re s < 0, L = Φ · L\*(1 − ·) (Lemma 2.1). Here L\*(1 − s) ≠ 0 by (i) for χ⁻¹, and Φ(s) ≠ 0 at height > H_χ.
3. (iii): take H′ ≥ H_χ and at least the H of Lemma 2.1 for L and for L\* on the strip [−1, 2]. On the region of height > H′ in that strip, L, Φ and L\*(1 − ·) are holomorphic, so (L3) holds there as an identity of holomorphic functions. Since Φ is zero-free there, orders agree.
4. (iv): γ_χ is holomorphic and zero-free at height > H_χ (Lemma 2.2, step 3). ∎

So the zero sets of L, of the completed L and of `explicitFormulaCompletedHeckeL χ` (definitionally the completed one, round 9 U1) agree with multiplicity at large height. (D) for any of them is (D) for L [O].

**Lemma 2.4 (divisor bound) [P].** For k ≥ 2 and ε > 0, d_k(m) ≤ C(k, ε)m^ε.

*Proof.* d_k(p^a) = C(a + k − 1, k − 1) ≤ (a + 1)^{k−1}, so d_k(m) ≤ d(m)^{k−1}. It suffices to show d(m) ≤ C(ε)m^ε. Write d(m)m^{−ε} = ∏_{p^a ∥ m}(a + 1)p^{−aε}. For p ≥ 2^{1/ε} each factor is ≤ (a + 1)2^{−a} ≤ 1. For each of the finitely many p < 2^{1/ε} the factor is ≤ sup_a (a + 1)2^{−aε} ≤ 1 + 1/(ε log 2). ∎

**Lemma 2.5 (coefficients) [P].**
(i) λ is multiplicative and |λ(m)| ≤ d_n(m).
(ii) The Dirichlet inverse μ_L of λ, which exists since λ(1) = 1, is multiplicative with |μ_L(m)| ≤ d_n(m).
(iii) L(s) Σ_m μ_L(m)m^{−s} = 1 on Re s > 1.
The same holds for λ\*. For n = 2, |λ(m)|, |μ_L(m)| ≤ d(m).

*Proof.*
1. By (L6), λ(m) is the m-th coefficient of the Dirichlet convolution of the local factors over any large enough finite set of places. So λ(m) = Σ ∏_v a_v^{j_v}, summed over the families (j_v) with ∏_v N(v)^{j_v} = m.
2. By (L7), N(v) = p^{f_v} for v | p, and Σ_{v|p} f_v ≤ n. The families therefore factor over the rational primes, so λ is multiplicative.
3. Fix p and write g for the number of places over p. A family with ∏_{v|p}N(v)^{j_v} = p^k gives the vector (f_v j_v)_{v|p}. This is a composition of k into g ≤ n non-negative parts, and the map is injective because f_v ≥ 1.
4. So the number of such families is at most C(k + n − 1, n − 1) = d_n(p^k). Since |a_v| ≤ 1, this proves (i).
5. Define μ_L by the formal Euler product ∏_v(1 − a_v N(v)^{−s}). Then μ_L is multiplicative, and μ_L(p^k) is a sum of ±∏ a_v over subsets S ⊂ {v | p} with Σ_S f_v = k. The same injection bounds the number of such subsets by d_n(p^k).
6. For each m, the coefficient of λ ∗ μ_L at m only involves the finitely many v with N(v) ≤ m, and there the local factors are mutually inverse power series. So λ ∗ μ_L = δ₁, and μ_L is the Dirichlet inverse.
7. (iii): the product of two absolutely convergent Dirichlet series is the series of the convolution. For n = 2, d_2 = d. ∎

**Lemma 2.6 (the weight) [P].** Put H(u) := e^{u²}; on Re u = c we have |H(c + iv)| = e^{c² − v²}. For y > 0 put W(y) := (1/2πi)∫_{(1)} y^{−u}H(u)du/u. Then for every B > 0:
  |W(y)| ≤ C_B y^{−B},  |W(y) − 1| ≤ C_B y^{B},  |W(y)| ≤ C₀ for all y.
If G(z) = Σ g(m)m^{−z} converges absolutely on Re z = Re s + 1, then (1/2πi)∫_{(1)} G(s + u)H(u)Y^u du/u = Σ g(m)W(m/Y)m^{−s}.

*Proof.* The integrand is holomorphic except for a simple pole at u = 0 with residue 1, and it decays like e^{−v²} on horizontal segments.
1. Moving the line to Re u = B crosses no pole and gives |W| ≤ (1/2π)∫e^{B²−v²}dv/B · y^{−B}.
2. Moving it to Re u = −B crosses u = 0 and gives |W − 1| ≤ (1/2π)∫e^{B²−v²}dv/B · y^{B}.
3. The two bounds with B = 1 give |W| ≤ C₀.
4. The last identity is Fubini, since Σ|g(m)|m^{−Re s−1}∫|H(u)||du|/|u| < ∞. ∎

(In fact W(y) = ½ erfc(½ log y); this is used only in the numerical check [O].)

**Lemma 2.7 (mean values) [P].**
(i) Let c ∈ ℝ, H > 0, M ≥ 1, and let a_m ∈ ℂ for M ≤ m < 2M. Then
  ∫_{c−H/2}^{c+H/2} |Σ_m a_m m^{it}|² dt ≤ (2H + 48M) Σ_m |a_m|².
(ii) For a_m supported on 1 ≤ m ≤ N, and any interval I of length H:
  ∫_I |Σ_{m≤N} a_m m^{±it}|² dt ≤ (log₂N + 1) Σ_{m≤N} (2H + 48m)|a_m|².

*Proof.*
1. Let w(t) := 2 max(0, 1 − |t − c|/H). Then w ≥ 1 on |t − c| ≤ H/2 and w ≥ 0.
2. Its transform is ŵ(ξ) := ∫w(t)e^{iξt}dt = 2e^{iξc}H(sin(ξH/2)/(ξH/2))², by ∫_{−H}^{H}(1 − |x|/H)e^{iξx}dx = H^{−1}|∫_{−H/2}^{H/2}e^{iξx}dx|². Hence |ŵ(ξ)| ≤ 2H min(1, 4/(ξH)²).
3. Expanding the square, ∫w|D|² = Σ_{m,k} a_m ā_k ŵ(log(m/k)) ≤ Σ_{m,k}|a_m||a_k||ŵ(log(m/k))| ≤ Σ_m |a_m|² Σ_k |ŵ(log(m/k))|. The last step uses |a_m a_k| ≤ ½(|a_m|² + |a_k|²) and |ŵ(−ξ)| = |ŵ(ξ)|.
4. For m ≠ k in [M, 2M), |log(m/k)| ≥ |m − k|/max(m, k) ≥ |m − k|/(2M). With K := 4M/H, we get Σ_k |ŵ(log(m/k))| ≤ 2H + 2H · 2 Σ_{h≥1} min(1, K²/h²).
5. Σ_{h≥1} min(1, K²/h²) ≤ 3K. For K < 1 the sum is K²π²/6 ≤ 3K. For K ≥ 1 it is ≤ K + K²/⌊K⌋ ≤ 3K.
6. So the inner sum is ≤ 2H + 12HK = 2H + 48M. This gives (i).
7. For (ii), split m into the blocks [2^j, 2^{j+1}), 0 ≤ j ≤ ⌊log₂N⌋. Cauchy–Schwarz gives |Σ_j D_j|² ≤ (log₂N + 1)Σ_j|D_j|². Apply (i) to each block, with 2^j ≤ m. The sign of the exponent does not matter, since |Σa_m m^{−it}| = |Σā_m m^{it}|. ∎

[O, numerical] `num/zdq_bs12_checks.py` part (a): on 18 random cases with M ≤ 2000 and H ≤ 1000, the ratio of the two sides of (i) is at most 0.16.

**Lemma 2.8 (Littlewood's lemma) [P].** Let R = [σ₀, σ₁] × [T₁, T₂] and let h be holomorphic on a neighbourhood of R with no zeros on ∂R. Let arg h be a continuous determination of arg h along the path P made of the bottom edge (σ₀ → σ₁), the right edge and the top edge (σ₁ → σ₀). Then, with the zeros ρ_j = β_j + iγ_j of h in R counted with multiplicity,
  2π Σ_j (β_j − σ₀) = ∫_{T₁}^{T₂} log|h(σ₀ + it)|dt − ∫_{T₁}^{T₂} log|h(σ₁ + it)|dt + ∫_{σ₀}^{σ₁} arg h(σ + iT₂)dσ − ∫_{σ₀}^{σ₁} arg h(σ + iT₁)dσ.
(The attribution to Littlewood, and the form in Titchmarsh §9.9, are [M]. The proof below is complete.)

*Proof.*
1. **Reduction.** h has finitely many zeros in R, and none on ∂R. So there is an open rectangle U ⊃ R containing no other zeros. g := h/∏_j(s − ρ_j) is holomorphic and zero-free on U, which is simply connected. So log g exists on U and ∮_{∂R} log g ds = 0.
2. **One zero.** Let Log(s − ρ_j) be the principal logarithm. It is continuous off the ray {ρ_j − x : x ≥ 0}, which meets ∂R only at σ₀ + iγ_j on the left edge. Apply Cauchy's theorem to R minus a thin neighbourhood of the slit [σ₀ + iγ_j, ρ_j] and a small disc about ρ_j.
   - The upper side of the slit is run eastward and the lower side westward. The small circle contributes O(r log(1/r)) → 0.
   - Above the slit Log takes the value +iπ in its imaginary part, below it −iπ. So 0 = ∮_{∂R} Log(s − ρ_j)ds + ∫_{σ₀}^{β_j} 2πi dx, i.e. ∮_{∂R} Log(s − ρ_j)ds = −2πi(β_j − σ₀).
3. **Assembly.** F := log g + Σ_j Log(s − ρ_j) is a branch of log h on R minus the slits. Its real part is log|h| everywhere. It is continuous along P, because the slits meet ∂R only on the left edge. Summing, ∮_{∂R} F ds = −2πi Σ_j(β_j − σ₀).
4. **Imaginary parts.** Write ∮_{∂R} F ds = ∫_{σ₀}^{σ₁}F(σ + iT₁)dσ + i∫F(σ₁ + it)dt − ∫_{σ₀}^{σ₁}F(σ + iT₂)dσ − i∫F(σ₀ + it)dt. Its imaginary part is ∫arg h(σ + iT₁)dσ + ∫log|h(σ₁ + it)|dt − ∫arg h(σ + iT₂)dσ − ∫log|h(σ₀ + it)|dt, and this equals −2πΣ(β_j − σ₀).
5. **Branches.** Im F is one continuous determination of arg h along P. Any other differs by a constant 2πk, which changes the two horizontal integrals by the same amount 2πk(σ₁ − σ₀). These cancel. ∎

**Lemma 2.9 (the argument bound) [P].** Let x₁ ∈ ℝ, r > 0 and T′ ∈ ℝ. Let h be holomorphic on the closed disc of radius 2r about x₁ + iT′, with |h| ≤ B there (B ≥ 1), Re h(x₁ + iT′) ≥ ½, and h ≠ 0 on the segment [x₁ − r, x₁] + iT′. Let arg h be continuous on that segment with |arg h(x₁ + iT′)| < π/2. Then for x ∈ [x₁ − r, x₁]:
  |arg h(x + iT′)| ≤ π(log(2B)/log 2 + 3/2).

*Proof.*
1. Put G(z) := ½[h(z + iT′) + conj h(conj z + iT′)]. G is holomorphic on the closed disc of radius 2r about x₁, since that disc is symmetric under conjugation. On the real axis G(x) = Re h(x + iT′). Also G(x₁) ≥ ½ and |G| ≤ B.
2. By (L8) with radii r and 2r, G has at most k := log(2B)/log 2 zeros in the disc of radius r about x₁. So x ↦ Re h(x + iT′) has at most k zeros on [x₁ − r, x₁].
3. These zeros cut the segment into at most k + 1 closed pieces. On each piece h lies in a closed half-plane minus 0, so the continuous argument varies by at most π.
4. Starting from |arg h(x₁ + iT′)| < π/2 gives the bound. ∎

---

## 3. Proposition A: a smoothed approximate functional equation (any degree)

**Proposition A [P].** Let [F:ℚ] = n, χ ∈ U[F], 0 < σ < 1, ε₀ ∈ (0, 1 − σ) and A ≥ 1. There are H_A and C_A such that for every s = σ + it with |t| ≥ H_A, every Z > 0 and every integer N ≥ 1:
  L(s) = Σ_{m≥1} λ(m)W(m/Z)m^{−s} + Φ(s)P_N(s) − E₁(s) − E₂(s) − E₃(s),
where:
- P_N(z) := Σ_{m≤N} λ\*(m)m^{z−1}, a Dirichlet polynomial;
- R_N(z) := Σ_{m>N} λ\*(m)m^{z−1}, absolutely convergent for Re z < 0;
- E₁(s) := (1/2πi)∫_{(ε₀)} Φ(s+u)P_N(s+u)H(u)Z^u du/u;
- E₂(s) := (1/2πi)∫_{(−A)} Φ(s+u)R_N(s+u)H(u)Z^u du/u;
- |E₃(s)| ≤ C_A(Z² + Z^{−A−1})e^{−t²/4}.

*Proof.*
1. **The contour.** Let g(u) := L(s+u)H(u)Z^u/u on the strip −A ≤ Re u ≤ 1, i.e. σ − A ≤ Re(s+u) ≤ σ + 1. Let H be as in Lemma 2.1 for the strip [σ − A, σ + 1], and take H_A ≥ 4(H + 1).
   - On horizontal segments of height |Im u| = V, (L2) gives |L(s+u)| ≤ C(|t| + V)^M once |t ± V| ≥ H, while |H(u)| ≤ e^{A²+1−V²} and |Z^u| ≤ Z + Z^{−A}. So the horizontal integrals tend to 0.
   - There are no poles on the two vertical lines. On Re(s+u) = σ + 1 > 1 and on Re(s+u) = σ − A < 0, L is holomorphic (Lemma 2.1(i)).
   - Inside the strip the poles of g are: u = 0, with residue L(s), since L is holomorphic at s (|t| ≥ H); and u = z₀ − s for the finitely many poles z₀ of L in the strip, all with |Im z₀| ≤ H.
   - Hence (1/2πi)∫_{(1)}g − (1/2πi)∫_{(−A)}g = L(s) + E₃(s), where E₃(s) := Σ_{z₀} Res_{u=z₀−s} g.
2. **E₃.** For each z₀, fix r(z₀) ∈ (0, ½) such that the closed disc D(z₀, r) contains no other pole. Then Res = (1/2πi)∮_{|z−z₀|=r} L(z)H(z − s)Z^{z−s}dz/(z − s). On the circle:
   - |L| is bounded by a constant depending on z₀ only;
   - |H(z − s)| = e^{(Re z − σ)² − (Im z − t)²} ≤ e^{(A+2)²}e^{−t²/4}, because |Im z − t| ≥ |t| − H − 1 ≥ |t|/2;
   - |Z^{z−s}| ≤ Z² + Z^{−A−1}, and |z − s| ≥ 1.
   Summing over the finitely many z₀ gives the bound on E₃.
3. **The right line.** By Lemma 2.6 with G = L, using Σ|λ(m)|m^{−σ−1} < ∞ (Lemma 2.5): (1/2πi)∫_{(1)}g = Σλ(m)W(m/Z)m^{−s}.
4. **The left line.** On Re u = −A we have Re(s+u) = σ − A < 0. There L(s+u) = Φ(s+u)L\*(1 − s − u) (Lemma 2.1), and L\*(1 − s − u) = Σλ\*(m)m^{s+u−1} = P_N(s+u) + R_N(s+u), absolutely, since Re(1 − s − u) = 1 − σ + A > 1. So (1/2πi)∫_{(−A)}g = J_N(s) + E₂(s), with J_N(s) := (1/2πi)∫_{(−A)}Φ(s+u)P_N(s+u)H(u)Z^u du/u. Both integrals converge: |Φ(s+u)| ≤ C(1 + |t + v|)^{n(½−σ+A)} on the line (Lemma 2.2(iii)), P_N and R_N are bounded on it, and |H| = e^{A²−v²}.
5. **Moving J_N.** Shift J_N to Re u = ε₀. On −A ≤ Re u ≤ ε₀ we have Re(s+u) ≤ σ + ε₀ < 1, so Φ(s+u) is holomorphic (Lemma 2.2(i)). P_N is entire. So the only pole is u = 0, with residue Φ(s)P_N(s). On horizontal segments, Φ(s+u) grows at most polynomially (Lemma 2.2(iii)), P_N is bounded, and H decays like e^{−V²}. Hence J_N = E₁ − Φ(s)P_N(s).
6. **Combining.** L(s) = Σλ(m)W(m/Z)m^{−s} − (J_N + E₂) − E₃ = Σλ(m)W(m/Z)m^{−s} + Φ(s)P_N(s) − E₁ − E₂ − E₃. ∎

**Remarks.**
- The weight W in the first sum does not depend on s. Each term is therefore a genuine Dirichlet polynomial in t, or a function of bounded size times one. That is all the mean-value lemma needs.
- The Γ-information used is the *upper* bound (L4). No Stirling formula and no lower bound for |Γ| enter.
- **The full list of inputs [revised after review].** Besides the three named Lean theorems — the functional equation (L3), the bound on Φ (L4) and the growth bound (L2) — Prop. A also uses that **Φ is holomorphic on Re s < 1** (Lemma 2.2(i)). This is used in step 4, where Lemma 2.1(i) needs it for Re < 0, and in step 5, to move J_N. It does not follow from the three theorems. It follows from the *definition* of the Γ-factor (L5) together with two Mathlib facts:
  - Γ is holomorphic off the non-positive integers (`Complex.differentiableAt_Gamma`, `Analysis/SpecialFunctions/Gamma/Deriv.lean:75`);
  - Γ never vanishes there (`Complex.Gamma_ne_zero`, `Gamma/Beta.lean:427`).
  Together with `differentiable_inv_heckeGammaFactor` and the zero-freeness of ε, these give Lemma 2.2(i) as proved there. There is no circularity: Lemma 2.1(i) uses Lemma 2.2(i), and not conversely.

[O, numerical] `num/zdq_bs12_checks.py` part (b). For ζ_{ℚ(i)} = ζ · L(·, χ₋₄), with Φ(z) = π^{2z−1}Γ(1 − z)/Γ(z), the identity holds to 6·10⁻¹⁵, 1.0·10⁻¹³ and 5·10⁻¹⁵ at s = 0.6 + 30i, 0.5 + 50i and 0.75 + 40i. All four pieces were computed, with E₂ ≈ 3·10⁻⁴, so the signs are confirmed. The check also confirms |Φ(σ+it)| ≍ t^{1−2σ}.

---

## 4. The mean square

**Proposition 4.1 (degree 2) [P].** Let [F:ℚ] = 2, χ ∈ U[F], ½ ≤ σ < 1 and ε > 0. There are T₀ and C such that for T ≥ T₀ and every interval I ⊂ [T/2, 3T] or I ⊂ [−3T, −T/2]:
  ∫_I |L(σ + it)|² dt ≤ C T^{1+ε}.

*Proof.* Fix ε₁ ∈ (0, 1) small (fixed in step 7). Apply Proposition A with:
- Z := T, N := ⌊T^{1+ε₁}⌋, ε₀ := (1 − σ)/2;
- A ≥ 2 large, depending on ε₁ (fixed in step 4).

Since |L|² ≤ 5(|S₁|² + |ΦP_N|² + |E₁|² + |E₂|² + |E₃|²), with S₁ the first sum, it suffices to bound the five mean squares. Fix η > 0 (step 7). For n = 2, |λ|, |λ\*| ≤ d ≤ C m^{η} (Lemmas 2.4, 2.5). Note |I| ≤ 3T, all lengths below are ≤ T², and so the factor log₂ + 1 of Lemma 2.7(ii) and every m^{2η} with m ≤ T² are ≤ C T^{η} and ≤ T^{4η}. Together they give the factor T^{5η} below.

1. **S₁.** Let K := ⌊T^{1+ε₁}⌋.
   - The tail m > K is pointwise at most Σ_{m>K}C m^{η}C_B(m/T)^{−B}m^{−σ} ≤ C T^{B}K^{1+η−σ−B} ≤ T^{−1} once B ≥ 4/ε₁.
   - For the head, Lemma 2.7(ii) gives ∫_I|Σ_{m≤K}|² ≤ (log₂K + 1)Σ_{m≤K}(6T + 48m)C m^{2η}m^{−2σ} ≤ C T^{5η}(T + K^{2−2σ}) ≤ C T^{1+ε₁+5η}.
2. **ΦP_N.** For |t| ≥ T/2, |Φ(σ + it)| ≤ C T^{1−2σ}, by Lemma 2.2(iv) and 1 − 2σ ≤ 0. By Lemma 2.7(ii) with a_m = λ\*(m)m^{σ−1}:
   ∫_I|P_N|² ≤ C T^{5η}(T N^{2σ−1} + N^{2σ}).
   So ∫_I|ΦP_N|² ≤ C T^{5η}T^{2−4σ}(T·T^{(1+ε₁)(2σ−1)} + T^{(1+ε₁)2σ}) ≤ C T^{2−2σ+2ε₁+5η} ≤ C T^{1+2ε₁+5η}.
3. **E₁.** By Cauchy–Schwarz with the weight |H(u)|/|u|, and |u| ≥ ε₀ on the line:
   |E₁(s)|² ≤ c(ε₀)∫_ℝ |Φ(s+u)|²|P_N(s+u)|²e^{ε₀²−v²}Z^{2ε₀}dv, u = ε₀ + iv.
   Integrate over t ∈ I and use Fubini.
   - *|v| ≤ T/4.* Then |t + v| ≥ T/4, so |Φ(s+u)| ≤ C T^{1−2σ−2ε₀} (Lemma 2.2(iv)). By Lemma 2.7(ii) on I + v, ∫_I|P_N(σ + ε₀ + i(t+v))|²dt ≤ C T^{5η}(T N^{2σ+2ε₀−1} + N^{2σ+2ε₀}). The contribution is ≤ C T^{5η}T^{2−4σ−4ε₀}T^{2ε₀}·T^{(1+ε₁)(2σ+2ε₀)} ≤ C T^{2−2σ+4ε₁+5η}.
   - *|v| > T/4.* |Φ| ≤ C on the line Re = σ + ε₀ > ½ (Lemma 2.2(iii)), and |P_N| ≤ N^{2}. The contribution is ≤ C T N^{4}T^{2}e^{−T²/16} ≤ 1.
4. **E₂.** On Re u = −A: |R_N(s+u)| ≤ Σ_{m>N}C m^{η}m^{σ−A−1} ≤ C N^{σ−A+η}, and |Φ(s+u)| ≤ C(1 + |t+v|)^{1−2σ+2A} ≤ C T^{1−2σ+2A}(1 + |v|)^{1+2A}. Hence
   |E₂(s)| ≤ C T^{1−2σ+2A}N^{σ−A+η}T^{−A} ≤ C T^{1−σ+η+ε₁(σ+η−A)} ≤ T^{−1}
   once A ≥ 2 + 3/ε₁.
5. **E₃.** |E₃| ≤ C(T² + 1)e^{−T²/16} ≤ T^{−1}.
6. **Sum.** All five mean squares are ≤ C T^{1+4ε₁+5η}.
7. **Choice.** Take ε₁ = η = ε/9. ∎

**Remarks.**
- At σ = ½ this is ∫_T^{2T}|L(½ + it)|² ≪ T^{1+ε}. For a dihedral GL(2) L-function this is the expected order up to T^ε. The sharper T log T-type asymptotics in the literature (Good 1982 for cusp forms) are [M] and not needed.
- The single place where n = 2 enters is step 2. There T^{n(1−2σ)} · N^{2σ} with N ≈ T^{n}/Z has to be ≤ T^{1+ε} simultaneously with Z^{2−2σ} ≤ T. See §7.

---

## 5. Proposition R: the reduction to a mean square (any degree)

**Proposition R [P].** Let F, χ be arbitrary and n = [F:ℚ]. Let ½ < σ\* < σ₋ < σ₊ < 1, and assume no pole of L lies on Re s = σ\*. Let θ ≥ 0, and assume:
  (MS_θ) there are T₀ and C with ∫_I|L(σ\* + it)|²dt ≤ C T^{1+θ} for every T ≥ T₀ and every interval I ⊂ ±[T/2, 3T].
Put M_X(s) := Σ_{m≤X} μ_L(m)m^{−s} and f_X := L M_X − 1. Fix P ≥ 10. Then for every ε > 0 there are T₁ and C′, depending also on P, such that, uniformly for:
- σ₀ ∈ [σ₋, σ₊];
- T ≥ T₁ and 1 ≤ X, Y ≤ T^{P};
- every interval J ⊂ [T − 1, 2T + 1] or ⊂ [−2T − 1, −T + 1],
  ∫_J |f_X(σ₀ + it)|² dt ≤ C′T^{ε}(T X^{1−2σ₀} + Y^{2−2σ₀} + T^{1+θ}X^{2−2σ\*}Y^{−2(σ₀−σ\*)}) + C′.

[revised after review] The first version fixed the cap at P = 10. The cap is now any fixed power, for Prop. 7.3(a) (U7). Theorem 1 and Theorem 7.2 use P = 10.

*Proof.* [revised after review: F1, and the cap P.]
- We may assume ε ≤ 2σ₋ − 1, since a smaller ε gives a stronger bound. Put η := ε/(6P). Then 2η < (2σ₋ − 1)/2, and η(2P + 3) ≤ ε/2 because P ≥ 3.
- All Dirichlet polynomials below have length ≤ T^{P+1}. So the factor log₂ + 1 of Lemma 2.7(ii) is ≤ C T^{η}, and k^{2η} ≤ T^{2η(P+1)} for k ≤ T^{P+1}.

Let a_X(k) := Σ_{m|k, m≤X} μ_L(m)λ(k/m). By Lemmas 2.4 and 2.5:
- |a_X(k)| ≤ d_{2n}(k) ≤ C k^{η};
- a_X(1) = 1 and a_X(k) = 0 for 1 < k ≤ X, because every divisor of such k is ≤ X and λ ∗ μ_L = δ₁;
- L(z)M_X(z) = Σ_k a_X(k)k^{−z} for Re z > 1.

Fix s = σ₀ + it with t ∈ J, and put κ′ := σ₀ − σ\* ≥ σ₋ − σ\* > 0.

1. **Shift.** Let g(u) := L(s+u)M_X(s+u)H(u)Y^u/u on −κ′ ≤ Re u ≤ 1, i.e. σ\* ≤ Re(s+u) ≤ σ₀ + 1.
   - On Re u = 1, Lemma 2.6 gives (1/2πi)∫_{(1)}g = Σ_k a_X(k)W(k/Y)k^{−s}.
   - On Re u = −κ′ there are no poles, by hypothesis.
   - The poles inside are u = 0, with residue L(s)M_X(s), and the finitely many u = z₀ − s, with z₀ poles of L at bounded height.
   - The horizontal segments vanish by (L2), the bound |M_X(z)| ≤ Σ_{m≤X}d_n(m) ≤ C X² for Re z ≥ 0, and the decay of H.
   - Estimating the residues as in Prop. A step 2 gives
     L(s)M_X(s) = Σ_k a_X(k)W(k/Y)k^{−s} − 𝒥(s) − E₃′(s), where 𝒥(s) := (1/2πi)∫_{(−κ′)}g(u)du.
     The residue bound carries two extra factors: |M_X| ≤ C X² ≤ C T^{2P} on the small circles (Re z ≥ 0), and |Y^{z−s}| ≤ 2T^{2P}. So **|E₃′(s)| ≤ C T^{4P}e^{−T²/16} ≤ T^{−1}** for T ≥ T₁. Integrated over J (|J| ≤ T + 2) this is ≤ 3 [revised after review].
2. **The first sum.** Σ_k a_X(k)W(k/Y)k^{−s} − 1 = (W(1/Y) − 1) + Σ_{k>X} a_X(k)W(k/Y)k^{−s}. Let K := ⌊Y T^{ε/2}⌋ ≤ T^{P+1}.
   - **The constant term [revised after review].** Lemma 2.6 with B = 1 gives |W(1/Y) − 1| ≤ C₁Y^{−1}. Integrated over J:
     ∫_J|W(1/Y) − 1|²dt ≤ (T + 2)C₁²Y^{−2} ≤ C T Y^{−2κ′} ≤ C T^{1+θ}X^{2−2σ\*}Y^{−2κ′},
     because Y ≥ 1, κ′ < 1, X ≥ 1, θ ≥ 0 and 2 − 2σ\* > 0. So it is absorbed in the third main term. (The first version wrote only |W(1/Y) − 1| ≤ C₁, which integrates to O(T) and is not covered by the right side in general.)
   - **The tail k > max(X, K) [revised after review].** Pointwise it is
     ≤ C Σ_{k>K} k^{η−σ₀}C_B(k/Y)^{−B} ≤ C Y^{1+η−σ₀}T^{(ε/2)(1+η−σ₀−B)} ≤ C T^{P−(ε/2)(B−2)} ≤ T^{−1}
     for B ≥ 2 + 2(P + 2)/ε. Integrated over J this is ≤ 3. (The first version wrote "≤ 1" pointwise, which integrates to O(T).)
   - The range X < k ≤ K, empty if X ≥ K, contributes by Lemma 2.7(ii) at most
     (log₂K + 1)Σ_{X<k≤K}(2|J| + 48k)C k^{2η−2σ₀}C₀² ≤ C T^{η+2η(P+1)}(T X^{1−2σ₀+2η}/(2σ₀ − 1 − 2η) + K^{2−2σ₀}) ≤ C T^{η(2P+3)+ε/2}(T X^{1−2σ₀} + Y^{2−2σ₀}).
     Here X^{2η} ≤ T^{2Pη}, 2η < (2σ₋ − 1)/2, and the constant is uniform in σ₀ ∈ [σ₋, σ₊].
3. **𝒥.** By Cauchy–Schwarz with the weight |H(u)|/|u|, and ∫_{(−κ′)}|H(u)||du|/|u| ≤ e^{κ′²}√π/κ′:
   ∫_J|𝒥|² dt ≤ c(κ′)Y^{−2κ′}∫_ℝ e^{−v²}[∫_J|L(σ\* + i(t+v))|²|M_X(σ\* + i(t+v))|²dt]dv.
   - *|v| ≤ T/4.* J + v ⊂ ±[T/2, 3T] for T ≥ 8, and |M_X(σ\* + iτ)| ≤ Σ_{m≤X}C m^{η−σ\*} ≤ C X^{1−σ\*+η}. By (MS_θ) the bracket is ≤ C X^{2−2σ\*}T^{2Pη}T^{1+θ}, with T^{2Pη} = T^{ε/3}.
   - *|v| > T/4.* There are no poles on Re s = σ\*, so |L(σ\* + iτ)| ≤ C(1 + |τ|)^{M} for all τ: by (L2) at large height and by continuity below. The bracket, already integrated over J, is ≤ C T^{C}(1 + |v|)^{2M}. The e^{−v²} weight makes this part of ∫_J|𝒥|² at most 1.
4. **Sum [revised after review].** Split Σ_{k>X} into the range X < k ≤ K (the "head") and the tail. Then
   |f_X|² ≤ 5(|W(1/Y) − 1|² + |head|² + |tail|² + |𝒥|² + |E₃′|²).
   Integrate each term over J:
   - the main terms carry factors ≤ T^{η(2P+3)+ε/2} ≤ T^{ε};
   - the W-constant term is ≤ C T^{1+θ}X^{2−2σ\*}Y^{−2κ′};
   - the tail, E₃′ and the |v| > T/4 part of 𝒥 are each O(1) **after integration**.
   This is the stated bound. ∎

**Remarks.**
- Prop. R uses about L only (L1)–(L2), the coefficient bounds, and the one hypothesis (MS_θ). **That hypothesis is exactly what Carlson's method needs**, together with the trade-off between θ, σ\* and the gain. It is the answer to the brief's second question.
- By §4, (MS_θ) holds in degree 2 for every θ > 0 at every σ\* ∈ [½, 1).

---

## 6. Proof of Theorem 1 and Corollary 2

*Proof of Theorem 1.* Fix σ ∈ (½, 1) and ε ∈ (0, 2σ − 1). Put η := ε/16 and σ₀ := σ − η. Then σ₀ > ½ + η, and κ := 2σ₀ − 1 ∈ (0, 1).
- Choose σ\* ∈ (½, ½ + η] with no pole of L on Re s = σ\*. This is possible because the strip has finitely many poles (Lemma 2.1).
- By Prop. 4.1, (MS_θ) holds at σ\* with θ := η.
- Apply Prop. R with P := 10, σ₋ := σ₀ − η, σ₊ := σ₀, ε := η, X := T^{κ}, Y := T^{1+κ}. Here X, Y ≤ T² ≤ T^{P}. Since Y = T^{1+κ}, the repaired constant term of Prop. R step 2 is O(T·T^{−2(1+κ)}) = o(1) anyway [revised after review].

We treat positive heights; negative heights are identical with the rectangle reflected.

1. **The rectangle.** Let σ₁ := 2 and R := [σ₀′, σ₁] × [T₁, T₂], with T₁ ∈ [T − 1, T), T₂ ∈ (2T, 2T + 1] and σ₀′ ∈ [σ₀ − η, σ₀], chosen so that h := 1 − f_X² = L M_X(2 − L M_X) has no zeros on ∂R.
   - h is holomorphic near R for T large (Lemma 2.1), and it has finitely many zeros in a compact neighbourhood of R, so such choices exist.
   - The bounds of Prop. R are uniform in σ₀′ ∈ [σ₋, σ₊].
   - Every zero of L in R is a zero of h with at least the same multiplicity.
2. **The right edge.** |f_X(2 + it)| ≤ Σ_{k>X}|a_X(k)|k^{−2} ≤ C X^{−1+η} ≤ ½ for T large. So Re h ≥ ¾ there, and we may take the branch of arg h on the right edge with values in (−π/2, π/2). Also −log|h| ≤ −log(1 − |f_X|²) ≤ 2|f_X|².
3. **The left edge.** log|h| ≤ log(1 + |f_X|²) ≤ |f_X|².
4. **The horizontal edges.** Apply Lemma 2.9 with x₁ = 2, r = 2 − σ₀′ ≤ 3/2 and T′ = T_j. The disc of radius 2r ≤ 3 lies in {−1 ≤ Re ≤ 5, |Im − T_j| ≤ 3}. There |L| ≤ C T^{M} by (L2), and |M_X| ≤ Σ_{m≤X}d(m)m ≤ X³ ≤ T³, so B ≤ T^{C}. Hence |arg h| ≤ C log T on both horizontal edges.
5. **Littlewood.** Lemma 2.8 and steps 2–4 give
   2π Σ_{ρ∈R, h(ρ)=0}(β − σ₀′) ≤ ∫_{T₁}^{T₂}|f_X(σ₀′ + it)|²dt + 2∫_{T₁}^{T₂}|f_X(2 + it)|²dt + C log T.
   Every term on the left is ≥ 0. Each zero of L with β ≥ σ and T ≤ γ ≤ 2T contributes ≥ σ − σ₀′ ≥ η. So
   2πη N_χ^+(σ; T) ≤ (right side).
6. **Exponents.** At σ₀′ ∈ [σ₀ − η, σ₀], with σ₀′ − σ\* ≥ κ/2 − 2η and 2 − 2σ\* < 1:
   - T X^{1−2σ₀′} ≤ T^{1−κ(κ−2η)} ≤ T^{1−κ²+2η};
   - Y^{2−2σ₀′} ≤ T^{(1+κ)(1−κ+2η)} ≤ T^{1−κ²+4η};
   - T^{1+θ}X^{2−2σ\*}Y^{−2(σ₀′−σ\*)} ≤ T^{1+η+κ−(1+κ)(κ−4η)} ≤ T^{1−κ²+9η}.
   The right edge contributes ≤ C T X^{−2+2η} ≤ C T^{1−κ}, which is smaller. So the right side of step 5 is ≤ C T^{1−κ²+10η}.
7. **Conclusion.** 1 − κ² = 4σ₀(1 − σ₀) ≤ 4σ(1 − σ) + 4η, since |d/dx 4x(1 − x)| ≤ 4. Hence N_χ^+(σ; T) ≤ C T^{4σ(1−σ)+14η} ≤ C T^{4σ(1−σ)+ε} for T ≥ T₃. For 2 ≤ T < T₃ the count is bounded, because L ≢ 0 has finitely many zeros in a compact set. ∎

*Proof of Corollary 2.*
1. **δ ≥ ½.** A zero with |β − ½| > δ ≥ ½ has β > 1 or β < 0. There are none at height ≥ H′ (Lemma 2.3(i), (ii)).
2. **δ < ½, right side.** Zeros with β > ½ + δ: Theorem 1 with σ = ½ + δ and ε = 2δ², where 4σ(1 − σ) = 1 − 4δ².
3. **δ < ½, left side.** At height ≥ H′, a zero ρ of L with β < ½ − δ and T ≤ γ ≤ 2T gives a zero 1 − ρ of L\* of the same multiplicity (Lemma 2.3(iii)). It has real part 1 − β > ½ + δ and height −γ ∈ [−2T, −T]. Theorem 1 for χ⁻¹ at negative heights bounds these.
4. Heights below H′ add O(1). ∎

**Remark [O] [revised after review].** The constant in Corollary 2 depends on χ and δ through T₀ and the constants of (L2) and (L4). It also depends on χ through the pole set of L and through H_χ. The Lean statements give these as unspecified O-constants, so **the constants are ineffective in χ**.
- This is enough for Prop. B5. B5 works one character, i.e. one type, at a time: it assumes (D) and (N) for the given L-function and lets T → ∞ (round 9 §2.5; review_r9 §3.3).
- Uniformity over infinitely many types, if #7406 ever needs it, would require explicit versions of (L2) and (L4) in the analytic conductor. The proof above is otherwise uniform.

---

## 7. Degree n ≥ 3: what the method gives and what fails

### 7.1 The mean square in degree n

**Proposition 7.1 [P].** For any n, χ ∈ U[F], ½ ≤ σ < 1 and ε > 0, and every interval I ⊂ ±[T/2, 3T]:
  ∫_I |L(σ + it)|²dt ≤ C T^{max(1, n(1−σ))+ε}.

*Proof.* As for Prop. 4.1, with Z := T^{n/2} and N := ⌊T^{n/2+ε₁}⌋, using |λ|, |λ\*| ≤ d_n. The terms are:
- S₁: T^{η}(T + Z^{2−2σ}) = T^{η}(T + T^{n(1−σ)}).
- ΦP_N: T^{n(1−2σ)}·T^{η}(T N^{2σ−1} + N^{2σ}) ≤ T^{O(ε₁+η)}(T^{1+(n/2)(1−2σ)} + T^{n(1−σ)}).
- E₁: the same bound. The factors Z^{2ε₀} and T^{−2nε₀} cancel against N^{2ε₀}.
- E₂: ≤ C T^{(n/2)(1−σ)+η+ε₁(σ+η−A)} ≤ T^{−1} for A large.
Since (n/2)(1 − 2σ) ≤ 0 for σ ≥ ½, the sum is ≤ C T^{max(1, n(1−σ))+ε}. ∎

So the mean square is ≪ T^{1+ε} exactly for σ ≥ 1 − 1/n. For n = 2 that is every σ ≥ ½.

### 7.2 The density theorem in degree n

**Theorem 7.2 [P].** For any n, χ ∈ U[F] and σ ∈ (1 − 1/n, 1) there is c = c(n, σ) > 0 with N_χ^±(σ; T) ≪ T^{1−c}. Hence (D) holds in degree n for every δ > ½ − 1/n: δ > 1/6 for n = 3, δ > ¼ for n = 4.

*Proof.* Choose 1 − 1/n < σ\* < σ₀ < σ, with no pole of L on Re s = σ\*. By Prop. 7.1, (MS_η) holds at σ\* for every η > 0, since n(1 − σ\*) < 1. In Prop. R take P := 10, Y := T and X := T^{a} with a := (σ₀ − σ\*)/2. The three terms are T^{1−a(2σ₀−1)}, T^{2−2σ₀} and T^{1+η+2a(1−σ\*)−2(σ₀−σ\*)} ≤ T^{1+η−(σ₀−σ\*)}. All three exponents are < 1 for η small. Then argue as in §6, with σ₀′ ∈ [σ₀ − η, σ₀]. ∎

Comparison with the checked source, Hinz 1976 Satz A(b) (sources_SD §2.4 [C there]): Hinz has δ > ½ − 1/(2n) for finite-order characters only. Theorem 7.2 has δ > ½ − 1/n for every unitary χ, Größencharaktere included.

### 7.3 Where this reduction stops, and why: the mean square

**Scope [revised after review].** Everything in this subsection is about **Prop. R**: the mollifier M_X, the shift to the line Re s = σ\*, and the *pointwise* bound |M_X(σ\* + iτ)| ≤ C X^{1−σ\*+η} there, fed by a mean square of L alone.
- It says nothing about reductions that take the mean value of L·M_X as a whole.
- It says nothing about large-values methods (Halász–Montgomery–Huxley; Hinz's density theorems are of this kind [M]).
- "The obstruction is the mean square" is therefore a statement about this reduction, not about (D) in degree ≥ 3.

**Proposition 7.3 [P].** Let n ≥ 3 and ½ < σ₀ < 1.
(a) Suppose ∫_I|L(σ\* + it)|² ≪ T^{1+θ} on dyadic ranges, for some σ\* ∈ (½, σ₀) and some θ < (σ₀ − σ\*)/(1 − σ₀). Then Prop. R and §6 give N_χ^±(σ; T) ≪ T^{1−c} for every σ > σ₀.
(b) The exponent from the approximate functional equation and the mean-value theorem, θ = n(1 − σ\*) − 1 (Prop. 7.1), satisfies the condition in (a) for some σ\* < σ₀ if and only if σ₀ > 1 − 1/n.

*Proof.*
(a) In Prop. R take Y = T^{y} with y < 1/(2 − 2σ₀), so that Y^{2−2σ₀} saves a power, and X = T^{a} with a small. The third term saves a power iff θ + a(2 − 2σ\*) < 2y(σ₀ − σ\*). As y ↑ 1/(2 − 2σ₀) the right side tends to (σ₀ − σ\*)/(1 − σ₀) > θ, so a small a > 0 works.
   **The cap [revised after review].** The y needed here can exceed 10: 1/(2 − 2σ₀) > 10 exactly when σ₀ > 0.95. Under the first version's cap X, Y ≤ T^{10}, part (a) as stated was therefore proved only for σ₀ ≤ 0.95, or for θ small enough that some y ≤ 10 works. Prop. R now allows any fixed cap T^{P}. Take P := max(10, ⌈y⌉), and (a) holds for every σ₀ < 1. Part (b) and Theorems 1 and 7.2 are unaffected: they use y ≤ 2.
(b) Put u = 1 − σ\* and w = 1 − σ₀, so u > w > 0. The condition nu − 1 < u/w − 1 is nu < u/w, i.e. w < 1/n. It does not depend on σ\*. ∎

**Reading.**
- In Carlson's method the degree enters only through the mean square at some σ\* < ½ + δ. For (D) at small δ one needs θ < (½ + δ − σ\*)/(½ − δ) at some σ\* ∈ (½, ½ + δ), so roughly θ ≲ 2δ near σ\* = ½. As δ → 0 this is Lindelöf on average, ∫_T^{2T}|L(½ + η + it)|² ≪ T^{1+o(1)}.
- The approximate functional equation has length T^{n/2}, and the mean-value theorem then gives θ = n(1 − σ\*) − 1 ≈ n/2 − 1 near ½: θ = ½ for n = 3.
- **So, within this reduction, the scout is right: what fails for n ≥ 3 is the mean square** [revised after review: qualified]. Prop. 7.3(b) shows that the threshold 1 − 1/n of Theorem 7.2 is exactly where AFE + MV stops feeding Prop. R. The other ingredients of this reduction (mollifier, Littlewood) are degree-free. Whether a different reduction, or a large-values argument, could get below 1 − 1/n in degree n is not decided here.
- I do not know an unconditional mean-square bound of the needed strength for any degree-n Hecke L-function with n ≥ 3 that does not factor into lower-degree pieces [M]. Nor do I know an unconditional (D) near ½ for such L by another method [M].
- The cases that factor are BS13's list. Examples are ζ_F with all Galois constituents of dimension ≤ 2 and monomial, and χ = ψ ∘ N_{F/ℚ} for abelian F. There the factors have degree ≤ 2. The factorisations are [M], and Theorem 1 applies only once each factor is identified with a Hecke L-function of a field of degree ≤ 2 or a Dirichlet L-function [O].

### 7.4 Selberg's (S) is out of reach of this method [O]

- Theorem 1 saves T^{4δ²−ε}: quadratic in δ, with T^ε losses (from d(m) ≪ m^ε and the log in Lemma 2.7) and a mollifier of length X = T^{2δ} → 1 as δ → 0.
- Selberg's route to (S) needs a saving linear in σ − ½ down to σ − ½ ≍ 1/log T, with a mollifier of fixed length T^{θ}. That requires the mean square of L·M_X on the critical line with no T^ε loss.
- In degree 2 the product has length T^{1+θ} > T. The off-diagonal terms of the mean-value theorem are then not negligible, and need shifted convolution sums (Good, Luo; [M], §9). This agrees with the BS12 entry. Nothing here bears on (S).

---

## 8. What this changes in round 9's status table

Round 9 §5 status table, with the row names quoted.

| row (round 9 §5) | before | after this note | why |
|---|---|---|---|
| **Gap O, edge case \|a − ½\| = α** | "exponent o(1); Prop B5: (D) + upper count. So ζ [C] and Dirichlet [C]; not degree ≥ 2" | **Closes for quadratic fields through B5: every Hecke L-function of a quadratic field, every type (finite order and Größencharakter). Still pending, as for ζ and Dirichlet, on the #7871 port, the formalisation and C5** [revised after review] | [revised after review] Prop. B5 needs three things: (D) at arbitrarily small δ, the upper count (N), and Lemma B4. (D) is Corollary 2 [P]. (N) comes from the generic Lean theorem `sum_divisor_le_log_height_window`, instantiated for Hecke L in §2.1: (L2) gives `StripGrowth`, Lemma 2.5 at σ = 2 gives `InverseGrowth(L, 2, 0)` and non-vanishing, and ord Λ ≤ ord L for Λ = L or γ_χL. That instantiation is [P] on paper and is not yet in the checkout. B5 and B4 are round 9 [P], **refereed in `review_r9.md` §3.3 and found to hold** (B5 "given (D) and the upper count"). B5 is per type, so ineffective constants in χ do no harm (§6 remark) |
| Gap O, Hecke deg ≥ 2 | "only α < 2/d … no (S); (D) only for δ > ½ − 1/(2n) [C, Hinz]" | Status **unchanged** (only α < 2/d at a = ½). The (D) entry becomes: n = 2, every δ (Cor. 2); n ≥ 3, δ > ½ − 1/n, every unitary χ (Thm. 7.2) | At a = ½ in degree 2, Prop. O12 needs (S) alone and O13 needs (S) + (D). (S) is still missing |
| Gap O, Gap B range \|c\| < α < \|c\| + ½ | "O13 (→ 0) with (S) + (D)" | Unchanged. For n = 2 the (D) half is now supplied | (S) missing |
| Sources table, row "Hecke, field of degree n ≥ 2", column (D) | "only δ > ½ − 1/(2n) [Hinz] … nothing near δ = 0" | n = 2: every δ > 0, c(δ) = 2δ² (this note, [P]); n ≥ 3: δ > ½ − 1/n (this note, [P]); Hinz kept as the only *source* | §§6–7 |
| formalisation | "(S), (D) would enter as `Classical input:` hypotheses" | For quadratic fields, (D) can be proved from Lean's (L1)–(L8) instead of assumed | see below |

**Formalisation [O].** Missing pieces:
- Littlewood's lemma (Lemma 2.8). It is not in Mathlib: the referee found no occurrence of "Littlewood" in Mathlib's source at `fc4f59e5` (review §3.7) [revised after review];
- contour shifts for the e^{u²} kernel on vertical strips;
- Lemma 2.7;
- Props. A, 4.1, R and §6;
- the instantiation of (N) for Hecke L described in §2.1 (short) [revised after review];
- switching the two deprecated Mathlib names in (L7) to their replacements [revised after review].
Everything else is in the checkout: (L1)–(L8), the normal-form API and Jensen. One caveat: (L4) and the Lean functional equation are public theorems, but the gamma-ratio bound underneath (L4), `heckeGammaRatio_isBigO_on_strip`, is `private`. This does not matter, since only the public (L4) is used. I make no line-count estimate.

---

## 9. Items from memory [M], and sources that would settle them

None of these is used in a proof above.

| # | item | where it is mentioned | Google Scholar search |
|---|---|---|---|
| M1 | Carlson (1920) proved N(σ, T) ≪ T^{4σ(1−σ)+ε} for ζ. Titchmarsh's book gives it in §§9.15–9.17 (section numbers from memory) | §0, T1 | https://scholar.google.com/scholar?q=Carlson+1920+%22Nullstellen+der+Dirichletschen+Reihen%22 ; https://scholar.google.com/scholar?q=Titchmarsh+%22The+Theory+of+the+Riemann+Zeta-Function%22+Carlson+density |
| M2 | Littlewood's lemma is due to Littlewood and is in Titchmarsh §9.9 | Lemma 2.8 (proof given) | https://scholar.google.com/scholar?q=Littlewood+1924+zeros+Riemann+zeta+function+rectangle+lemma |
| M3 | Montgomery–Vaughan, "Hilbert's inequality", J. London Math. Soc. (2) 8 (1974): ∫₀^T\|Σa_m m^{−it}\|² = Σ\|a_m\|²(T + O(m)) | Lemma 2.7 (replaced by a proof) | https://scholar.google.com/scholar?q=Montgomery+Vaughan+%22Hilbert%27s+inequality%22+1974 |
| M4 | The smoothed AFE in the form of Iwaniec–Kowalski, *Analytic Number Theory*, Thm. 5.3 | Prop. A (proved independently) | https://scholar.google.com/scholar?q=Iwaniec+Kowalski+%22Analytic+Number+Theory%22+approximate+functional+equation |
| M5 | Hecke L-functions of quadratic fields are L-functions of dihedral GL(2) forms (Hecke's theta series; Maass 1949 for real quadratic fields) | BS12 entry; context only | https://scholar.google.com/scholar?q=Maass+1949+%22nichtanalytische+automorphe+Funktionen%22 ; https://scholar.google.com/scholar?q=Hecke+Grossencharaktere+theta+series+imaginary+quadratic+cusp+form |
| M6 | For n ≥ 3, no unconditional bound ∫_T^{2T}\|L(½ + it)\|² ≪ T^{1+o(1)} is known for a non-factoring degree-n L-function. For GL(3) only small savings over T^{3/2} are known | §7.3 | https://scholar.google.com/scholar?q=second+moment+GL(3)+L-functions+t-aspect+critical+line ; https://scholar.google.com/scholar?q=mean+square+Dedekind+zeta+function+cubic+field+critical+line |
| M7 | No unconditional (D) near ½ is known in degree ≥ 3. The Selberg-class density theorems (Kaczorowski–Perelli) save a power only near σ = 1 | §7.3 | https://scholar.google.com/scholar?q=Kaczorowski+Perelli+zero+density+estimate+Selberg+class |
| M8 | A Carlson-type theorem for Hecke L-functions of quadratic fields, or for GL(2) cusp forms, is probably already in print (Ivić? Fogels? Ramachandra?) — unchecked; a source would replace §§3–6 as a citation | §0 | https://scholar.google.com/scholar?q=zero+density+estimate+Hecke+L-functions+quadratic+field+near+critical+line ; https://scholar.google.com/scholar?q=Ivi%C4%87+zero+density+Hecke+series+cusp+forms |
| M9 | (S) in degree 2: Luo, Acta Arith. 71 (1995); Good, Mathematika 29 (1982); Selberg, Amalfi 1989 | §7.4 | https://scholar.google.com/scholar?q=Luo+1995+%22Zeros+of+Hecke+L-functions+associated+with+cusp+forms%22 ; https://scholar.google.com/scholar?q=Good+1982+%22square+mean+of+Dirichlet+series+associated+with+cusp+forms%22 ; https://scholar.google.com/scholar?q=Selberg+%22Old+and+new+conjectures+and+results+about+a+class+of+Dirichlet+series%22 |
| M10 | Factorisation of ζ_F into Artin L-functions, and automorphy of 2-dimensional monomial constituents | §7.3 (BS13 list) | https://scholar.google.com/scholar?q=Dedekind+zeta+function+factorization+Artin+L-functions+monomial+representations+automorphic |
| M11 | Littlewood's lemma is not in Mathlib. **Settled locally [revised after review]:** the referee found no occurrence of "Littlewood" in Mathlib's source at `fc4f59e5` (review §3.7) | §8 | (none needed) |
| M12 | Montgomery's density Theorem 1 and Hinz's Satz A(b) are as quoted. Both were checked in `sources_SD.md`. **Re-read by the referee [revised after review]:** Montgomery p. 346 from the text layer, and Hinz p. 168 from the page image (finite-order characters of the narrow ideal class group only) (review §3.7) | §7.2 | https://scholar.google.com/scholar?q=Hinz+1976+Acta+Arithmetica+Nullstellendichte+Heckesche+L-Funktionen |

---

## 10. Files

| file | content |
|---|---|
| `docs/zero_density_quadratic.md` | this note |
| `num/zdq_bs12_checks.py` → `num/zdq_out_bs12_checks.txt` | (a) Lemma 2.7 on random polynomials; (b) Prop. A for ζ_{ℚ(i)} at three points, all pieces computed; (c) the exponent algebra of §6 (all three terms equal 4σ₀(1 − σ₀) at the chosen X, Y) and the thresholds of §7. Run with `nice -n 10 python3 -I`, under a minute. [revised after review] The docstring and the two printed labels now use this note's names ("Lemma 2.7(i)", "Prop. A"; E₂ computed, only E₃ omitted). After a rerun the output differs from the reviewed one only in those two label lines; every number is unchanged (checked with `diff`) |
| `reviews/review_zero_density_quadratic.md` | the referee's report (not modified) |

Nothing was committed, pushed or posted. No checkout was modified. No Lean was run.
