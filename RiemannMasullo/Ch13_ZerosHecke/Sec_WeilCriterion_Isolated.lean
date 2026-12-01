module

public import RiemannMasullo.Ch12_TraceGeometric.Sec5
public import RiemannMasullo.Ch01_Introduction.Sec4
import RiemannMasullo.Ch09_HardySobolev.Sec3
import RiemannMasullo.ForMathlib.Analysis.Complex.ExpSumBounded
import Mathlib.Analysis.Calculus.BumpFunction.Normed

/-! # Weil's positivity criterion in the language of §12.5 (isolated)

Not statements of the paper. The paper refers to Weil's positivity criterion (§14.1.2,
pp. 528, 533, as "Theorem ??") without stating it, and §1.4.6, p. 30, deduces the critical-line
statement from the trace formula of §12.5. This file proves, for every number field `F`, that the
critical-line statement of `heckeL_zero_re_eq_half` is equivalent to the positivity of the local
terms of the explicit formula (in the normalization of Theorem B.4.4.7 used by
`traceFormula_of_half_le`) on every convolution square `g ⋆ g*` of a compactly supported Bruhat
test, where `g* x = conj (g x⁻¹)`.

Positivity is a new sufficient condition for the target theorems, so by the "new route" rule of
`AGENTS.md` it, and what is equivalent to it, lives in this isolation file, which nothing imports.
It changes the form of what the main line needs (the gap `traceFormula_exteriorZeros`) from a
cancellation to a sign condition. It does not prove that sign condition.

* The easy direction (critical line ⇒ positivity) is the explicit formula: each zero term of a
  convolution square is `ord · |M(g, χ|·|^{s-1/2})|²` when `Re s = 1/2`.
* The converse applies positivity to `h - u · h(· - y)` for a probe profile `h` and all `y`,
  `|u| = 1`. By Cauchy–Schwarz this bounds an exponential sum along the zeros uniformly in `y`,
  and the bounded exponential-sum lemma `tsum_fibre_eq_zero_of_bounded_expSum` then rules out a
  zero off the critical line.
-/

@[expose] public noncomputable section

open Filter Function IsDedekindDomain MeasureTheory NumberField Set
open scoped NNReal Topology ContDiff

namespace RiemannMasullo.Isolated

set_option quotPrecheck false

attribute [local instance] instIdeleClassMeasurableSpaceSec1 instIdeleClassBorelSpaceSec1
  instIdeleClassT2Sec1 instIdeleClassLocallyCompactSec1 instIdeleClassSecondCountableSec1
  instIdeleClassHaarMeasureSec1 instFiniteCompletionUnitsLocallyCompactSec4b

section Group

variable {G : Type*} [CommGroup G] [TopologicalSpace G] [IsTopologicalGroup G] [T2Space G]
  [LocallyCompactSpace G] [MeasurableSpace G] [BorelSpace G] [SecondCountableTopology G]

/-- Haar invariance and Fubini: the pairing of a convolution of two continuous compactly
supported kernels with a continuous multiplicative function is the product of the pairings.
Copied from the private `spectralLineConvolution_trace_false_pairing` of
`Ch10_TraceSpectral/Sec3_TraceMultiplicity_Printed.lean`, which may not be imported. -/
private theorem weil_convolution_pairing (μ : Measure G) [μ.IsHaarMeasure] {f g D : G → ℂ}
    (hf : Continuous f) (hg : Continuous g)
    (hfc : HasCompactSupport f) (hgc : HasCompactSupport g) (hD : Continuous D)
    (hmul : ∀ x y, D (x * y) = D x * D y) :
    (∫ x, lcaConvolution μ f g x * D x ∂μ) = (∫ x, f x * D x ∂μ) * ∫ x, g x * D x ∂μ := by
  let S := (fun p : G × G ↦ p.1 * p.2) '' (tsupport f ×ˢ tsupport g)
  have hS : IsCompact S := (hfc.prod hgc).image (by fun_prop)
  have hs {t x : G} (h : f t * g (t⁻¹ * x) ≠ 0) : t ∈ tsupport f ∧ x ∈ S :=
    ⟨subset_tsupport _ (left_ne_zero_of_mul h), ⟨(t, t⁻¹ * x),
      ⟨subset_tsupport _ (left_ne_zero_of_mul h), subset_tsupport _ (right_ne_zero_of_mul h)⟩,
      mul_inv_cancel_left _ _⟩⟩
  let Q (x t : G) := f t * g (t⁻¹ * x) * D x
  have hQc : Continuous (Function.uncurry Q) :=
    ((hf.comp continuous_snd).mul (hg.comp (continuous_snd.inv.mul continuous_fst))).mul
      (hD.comp continuous_fst)
  have hQk : HasCompactSupport (Function.uncurry Q) := by
    apply HasCompactSupport.of_support_subset_isCompact (hS.prod hfc)
    intro p hp
    have h : f p.2 * g (p.2⁻¹ * p.1) ≠ 0 := left_ne_zero_of_mul hp
    exact ⟨(hs h).2, (hs h).1⟩
  calc
    _ = ∫ x, ∫ t, Q x t ∂μ ∂μ := by simp only [Q, integral_mul_const, lcaConvolution]
    _ = ∫ t, ∫ x, Q x t ∂μ ∂μ := integral_integral_swap (hQc.integrable_of_hasCompactSupport hQk)
    _ = ∫ t, (f t * D t) * (∫ y, g y * D y ∂μ) ∂μ := by
      congr with t
      rw [← integral_mul_left_eq_self (fun x ↦ Q x t) t, ← integral_const_mul]
      congr with y
      simp only [Q, inv_mul_cancel_left, hmul]
      ring
    _ = _ := integral_mul_const _ _

/-- The adjoint `x ↦ conj (g x⁻¹)` of a continuous compactly supported function is continuous
and compactly supported. -/
private theorem weil_adjoint_continuous {g : G → ℂ} (hg : Continuous g)
    (hgc : HasCompactSupport g) :
    Continuous (fun y ↦ star (g y⁻¹)) ∧ HasCompactSupport (fun y ↦ star (g y⁻¹)) :=
  ⟨continuous_star.comp (hg.comp continuous_inv),
    (hgc.comp_homeomorph (Homeomorph.inv G)).comp_left (g := star) (star_zero ℂ)⟩

end Group

variable {F : Type*} [Field F] [NumberField F]

local notation "V" => HeightOneSpectrum (𝓞 F)
local notation "C𝔽" => IdeleClassGroup (𝓞 F) F
local notation "C₁" => (ideleClassNorm F).ker
local notation "μ𝔽" => ideleClassTamagawaMeasure F
local notation "m𝔽" => (continuousIdeleClassNorm F : C𝔽 →ₜ* ℝ≥0ˣ)
local notation "hm𝔽" => (⟨isProperMap_ideleClassNorm F, ideleClassNorm_ne_one (F := F)⟩ :
  IsModulation m𝔽)
local notation "M(" φ ", " c ")" =>
  modulatedFourierMellin m𝔽 univ hm𝔽 μ𝔽 (φ : BruhatCompactSupport C𝔽).val c
local notation "twist(" χ ", " s ")" => ideleClassNormTwist (F := F) χ s
local notation "ord(" χ ", " s ")" =>
  MeromorphicOn.divisor (continuedCompletedHeckeL (F := F) χ) univ s
local notation "interiorZeros(" τ ", " α ")" =>
  {z : {χ : PontryaginDual C𝔽 // ∀ t : ℝ≥0ˣ, χ (τ t) = 1} × ℂ //
    0 < ord(z.1.val, z.2) ∧ |z.2.re - 1 / 2| < α}
local notation "exteriorZeros(" τ ", " α ")" =>
  {z : {χ : PontryaginDual C𝔽 // ∀ t : ℝ≥0ˣ, χ (τ t) = 1} × ℂ //
    0 < ord(z.1.val, z.2) ∧ α ≤ |z.2.re - 1 / 2|}
local notation "zeroTerm(" φ ", " z ")" =>
  ((ord((z).val.1.val, (z).val.2) : ℤ) : ℂ) * M(φ, twist((z).val.1.val, (z).val.2 - 1 / 2))
local notation "classVolume" => (((normOneIdeleClassTamagawaMeasure F) univ).toReal : ℂ)
local notation "archTest" => ((w : InfinitePlace F) → BruhatCompactSupport w.Completionˣ)
local notation "finiteTest" => ((v : V) → BruhatCompactSupport (v.adicCompletion F)ˣ)
local notation "archClass(" w ")" => IdeleClassGroup.ofCompletion (𝓞 F) F w
local notation "finiteClass(" v ")" => IdeleClassGroup.ofAdicCompletion (𝓞 F) F v
local notation "finiteVolume(" v ")" =>
  (finiteLocalMultiplicativeTamagawaMeasure F v
    ((HeightOneSpectrum.adicCompletionIntegers F v).units : Set _)).toReal
local notation "finiteTerm(" v ", " b ")" =>
  ((Real.log ((v : V).asIdeal.absNorm : ℝ) / finiteVolume(v) : ℝ) : ℂ) *
    finiteConnesWeilPrincipalValue v 1 b
local notation "localTerms(" φ ", " a ", " b ")" =>
  (M(φ, twist(1, 1 / 2)) + M(φ, twist(1, -1 / 2)) -
    classVolume * ((∑ w : InfinitePlace F, infiniteConnesWeilPrincipalValue w (a w)) +
      ∑' v : V, finiteTerm(v, b v)))
local notation "archRestricts(" φ ", " a ")" =>
  (∀ (w : InfinitePlace F) (u : w.Completionˣ), (a w).val u = (φ).val (archClass(w) u))
local notation "finiteRestricts(" φ ", " b ")" =>
  (∀ (v : V) (u : (v.adicCompletion F)ˣ), (b v).val u = (φ).val (finiteClass(v) u))
local notation "IsWeilSquare(" g ", " f ")" =>
  (∀ x, (f : BruhatCompactSupport C𝔽).val x =
    lcaConvolution μ𝔽 (g : BruhatCompactSupport C𝔽).val (fun y ↦ star ((g : BruhatCompactSupport C𝔽).val y⁻¹)) x)
local notation "logNorm(" x ")" => Real.log ((ideleClassNorm F x : ℝ≥0) : ℝ)

section Mellin

private theorem weil_norm_pos (x : C𝔽) : (0 : ℝ) < ((ideleClassNorm F x : ℝ≥0) : ℝ) :=
  NNReal.coe_pos.mpr (Units.zero_lt _)

private theorem weil_M_eq (φ : BruhatCompactSupport C𝔽) (c : QuasiCharacter C𝔽) :
    M(φ, c) = ∫ x, φ.val x * c x ∂μ𝔽 := by
  simp only [modulatedFourierMellin, relativeVerticalStrip, preimage_univ, indicator_univ]

/-- The twist `χ |·|^s` in exponential form. -/
private theorem weil_twist_apply (χ : PontryaginDual C𝔽) (s : ℂ) (x : C𝔽) :
    twist(χ, s) x = (χ x : ℂ) * Complex.exp ((logNorm(x) : ℂ) * s) := by
  change (χ x : ℂ) * (((ideleClassNorm F x : ℝ≥0) : ℝ) : ℂ) ^ s = _
  rw [Complex.cpow_def_of_ne_zero (Complex.ofReal_ne_zero.mpr (weil_norm_pos x).ne'),
    ← Complex.ofReal_log (weil_norm_pos x).le]

private theorem weil_logNorm_inv (x : C𝔽) : logNorm(x⁻¹) = -logNorm(x) := by
  simp only [map_inv, Units.val_inv_eq_inv_val, NNReal.coe_inv, Real.log_inv]

/-- Inversion and conjugation turn the twist by `w` into the twist by `-conj w`. -/
private theorem weil_twist_inv_star (χ : PontryaginDual C𝔽) (w : ℂ) (x : C𝔽) :
    star (twist(χ, w) x⁻¹) = twist(χ, -star w) x := by
  rw [weil_twist_apply, weil_twist_apply, weil_logNorm_inv, map_inv, Circle.coe_inv_eq_conj]
  change starRingEnd ℂ ((starRingEnd ℂ) (χ x : ℂ) * Complex.exp (((-logNorm(x) : ℝ) : ℂ) * w)) =
    _
  rw [map_mul, Complex.conj_conj, ← Complex.exp_conj, map_mul, Complex.conj_ofReal]
  congr 2
  push_cast
  change -(logNorm(x) : ℂ) * starRingEnd ℂ w = (logNorm(x) : ℂ) * -starRingEnd ℂ w
  ring

/-- Identity (c) of the scoping note: the Fourier–Mellin transform of a convolution square
`g ⋆ g*` at `χ |·|^w` is `M(g, χ |·|^w) · conj M(g, χ |·|^{-conj w})`. -/
theorem weilSquare_mellin (g f : BruhatCompactSupport C𝔽) (hfg : IsWeilSquare(g, f))
    (χ : PontryaginDual C𝔽) (w : ℂ) :
    M(f, twist(χ, w)) = M(g, twist(χ, w)) * star (M(g, twist(χ, -star w))) := by
  have : (μ𝔽).Regular := (ideleClassTamagawaMeasure_isWeil F).2.1
  have hgc : Continuous g.val :=
    continuous_of_bruhatSmooth ((mem_bruhatSmoothSubmodule_iff _).mp g.property.1)
  obtain ⟨hsc, hss⟩ := weil_adjoint_continuous hgc g.property.2
  rw [weil_M_eq, weil_M_eq, weil_M_eq, show f.val = _ from funext hfg,
    weil_convolution_pairing μ𝔽 hgc hsc g.property.2 hss
      (map_continuous (twist(χ, w))) (fun x y ↦ map_mul (twist(χ, w)) x y)]
  congr 1
  rw [← integral_inv_eq_self _ μ𝔽]
  conv_rhs => rw [Complex.star_def, ← integral_conj]
  refine integral_congr_ae (Filter.Eventually.of_forall fun x ↦ ?_)
  change star (g.val x⁻¹⁻¹) * twist(χ, w) x⁻¹ = star (g.val x * twist(χ, -star w) x)
  rw [inv_inv, star_mul', ← weil_twist_inv_star, star_star]

end Mellin

section Equivalences

/-- For any norm section, emptiness of the exterior zero sets at every positive width is the
critical-line statement. Combines `hasSum_exteriorZeros_iff_isEmpty` with
`introTrace_cofinal_exterior_cancellation_iff_critical_line`. -/
theorem forall_isEmpty_exteriorZeros_iff_criticalLine (τ : ℝ≥0ˣ →ₜ* C𝔽)
    (hτ : RightInverse τ (ideleClassNorm F)) :
    (∀ α : ℝ, 0 < α → IsEmpty exteriorZeros(τ, α)) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 := by
  have key := introTrace_cofinal_exterior_cancellation_iff_critical_line τ hτ (Ioi 0)
    (fun _ h ↦ h) (fun δ hδ ↦ ⟨δ, hδ, le_rfl⟩)
  constructor
  · intro h
    refine key.mp fun a ha φ hφ ↦ ?_
    simpa only [modulatedFourierMellin, relativeVerticalStrip, Set.preimage_univ,
      Set.indicator_univ] using (hasSum_exteriorZeros_iff_isEmpty τ hτ a).mpr (h a ha) φ hφ
  · intro h α hα
    refine isEmpty_exteriorZeros_of_hasSum τ hτ α fun φ hφ ↦ ?_
    simpa only [modulatedFourierMellin, relativeVerticalStrip, Set.preimage_univ,
      Set.indicator_univ] using key.mpr h α hα φ hφ

/-- The canonical norm section exists. -/
private theorem weil_exists_section :
    ∃ τ : ℝ≥0ˣ →ₜ* C𝔽, RightInverse τ (ideleClassNorm F) := by
  let q : (AdeleRing (𝓞 F) F)ˣ →ₜ* C𝔽 := ⟨QuotientGroup.mk' _, continuous_quotient_mk'⟩
  exact ⟨q.comp ⟨canonicalIdeleNormSection F, canonicalIdeleNormSection_continuous F⟩,
    canonicalIdeleNormSection_rightInverse F⟩

end Equivalences

section Easy

/-- Easy direction of Weil's criterion: on the critical line, every zero term of a convolution
square is `ord · |M(g, χ|·|^{s-1/2})|²`, so the local terms have nonnegative real part. -/
theorem weilPositivity_of_criticalLine
    (hline : ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
      0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2)
    (g f : BruhatCompactSupport C𝔽) (hfg : IsWeilSquare(g, f))
    (a : archTest) (b : finiteTest) (ha : archRestricts(f, a)) (hb : finiteRestricts(f, b)) :
    0 ≤ (localTerms(f, a, b)).re := by
  obtain ⟨τ, hτ⟩ := weil_exists_section (F := F)
  have hempty := (forall_isEmpty_exteriorZeros_iff_criticalLine τ hτ).mpr hline
  obtain ⟨a', b', ha', hb', -, hsum⟩ := traceFormula_of_half_le τ hτ f (α := 1) (by norm_num)
  have h1 : a = a' := funext fun w ↦ Subtype.ext (funext fun u ↦ (ha w u).trans (ha' w u).symm)
  have h2 : b = b' := funext fun v ↦ Subtype.ext (funext fun u ↦ (hb v u).trans (hb' v u).symm)
  rw [h1, h2]
  refine (Complex.hasSum_re hsum).nonneg fun z ↦ ?_
  have hre : z.val.2.re = 1 / 2 := by
    by_contra hne
    have hpos : 0 < |z.val.2.re - 1 / 2| := abs_pos.mpr (sub_ne_zero.mpr hne)
    exact (hempty _ hpos).false ⟨z.val, z.property.1, le_rfl⟩
  have hw : -star (z.val.2 - 1 / 2) = z.val.2 - 1 / 2 := by
    apply Complex.ext
    · simp [hre]
    · simp
  change 0 ≤ (((ord(z.val.1.val, z.val.2) : ℤ) : ℂ) *
    M(f, twist(z.val.1.val, z.val.2 - 1 / 2))).re
  rw [weilSquare_mellin g f hfg, hw, show ∀ m : ℂ, star m = starRingEnd ℂ m from fun _ ↦ rfl,
    Complex.mul_conj, ← Complex.ofReal_intCast, ← Complex.ofReal_mul, Complex.ofReal_re]
  exact mul_nonneg (by exact_mod_cast z.property.1.le) (Complex.normSq_nonneg _)

end Easy


section Converse

local notation "σ𝔽" => fun t : ℝ≥0ˣ ↦
  (QuotientGroup.mk (canonicalIdeleNormSection F t) : C𝔽)

private theorem weil_mul_twist (p q a b n : ℂ) (h : p = q * a) :
    p * (b * n) = q * (b * a * n) := by
  rw [h]; ring

open Classical in
/-- Copied from the private `characterNormTest_mellin` of `Ch12_TraceGeometric/Sec5.lean`. -/
private theorem weil_characterNormTest_mellin (g : ℝ → ℂ) (hg : ContDiff ℝ (∞) g)
    (hgc : HasCompactSupport g)
    (ψ : PontryaginDual C𝔽) (φ : BruhatCompactSupport C𝔽)
    (hφ : ∀ x, φ.val x = (ψ x : ℂ) * g (Real.log ((ideleClassNorm F x : ℝ≥0) : ℝ)))
    (χ : PontryaginDual C𝔽) (s : ℂ) :
    modulatedFourierMellin m𝔽 univ hm𝔽 μ𝔽 φ.val (ideleClassNormTwist χ s) =
      (if ∀ u : C₁, (χ * ψ) u.val = 1 then classVolume else 0) *
        ∫ t, g (Real.log ((t : ℝ≥0) : ℝ)) * ((χ * ψ) (σ𝔽 t) : ℂ) * (((t : ℝ≥0) : ℝ) : ℂ) ^ s
          ∂positiveRealHaar := by
  obtain ⟨φr, hφr⟩ := exists_normTest (F := F) g hg hgc
  rw [← normTest_mellin g hg.continuous φr hφr (χ * ψ) s]
  simp only [modulatedFourierMellin, relativeVerticalStrip, preimage_univ, indicator_univ]
  refine integral_congr_ae (Filter.Eventually.of_forall fun x ↦ ?_)
  change φ.val x * ((χ x : ℂ) * (((ideleClassNorm F x : ℝ≥0) : ℝ) : ℂ) ^ s) =
    φr.val x * (((χ * ψ) x : ℂ) * (((ideleClassNorm F x : ℝ≥0) : ℝ) : ℂ) ^ s)
  rw [show (((χ * ψ) x : Circle) : ℂ) = (χ x : ℂ) * (ψ x : ℂ) from Circle.coe_mul _ _]
  exact weil_mul_twist _ _ _ _ _ ((hφ x).trans ((congrArg _ (hφr x)).symm.trans (mul_comm _ _)))

/-- A character trivial on the norm section is determined by its restriction to `C¹`.
Copied from the private `grh_character_eq` of `Ch12_TraceGeometric/Sec5.lean`. -/
private theorem weil_character_eq (τ : ℝ≥0ˣ →ₜ* C𝔽) (hτ : RightInverse τ (ideleClassNorm F))
    {χ χ₀ : PontryaginDual C𝔽} (h1 : ∀ t, χ (τ t) = 1) (h0 : ∀ t, χ₀ (τ t) = 1)
    (hC : ∀ u : C₁, (χ * χ₀⁻¹) u.val = 1) : χ = χ₀ := by
  refine ContinuousMonoidHom.ext fun x ↦ ?_
  let t := ideleClassNorm F x
  have hu : (τ t)⁻¹ * x ∈ C₁ := by
    rw [MonoidHom.mem_ker, map_mul, map_inv, hτ t, inv_mul_cancel]
  have key : ∀ ψ : PontryaginDual C𝔽, (∀ t, ψ (τ t) = 1) → ψ x = ψ ((τ t)⁻¹ * x) :=
    fun ψ hψ ↦ by rw [map_mul, map_inv, hψ, inv_one, one_mul]
  have h := hC ⟨_, hu⟩
  change χ ((τ t)⁻¹ * x) * (χ₀ ((τ t)⁻¹ * x))⁻¹ = 1 at h
  exact (key χ h1).trans ((mul_inv_eq_one.mp h).trans (key χ₀ h0).symm)

/-- Copied from the private `grh_classVolume_ne_zero` of `Ch12_TraceGeometric/Sec5.lean`. -/
private theorem weil_classVolume_ne_zero : classVolume ≠ 0 := by
  have hvol := normOneIdeleClassTamagawaMeasure_volume (F := F)
  have hc0 : normOneIdeleClassTamagawaMeasure F univ ≠ 0 := by
    rw [hvol, ne_eq, ENNReal.ofReal_eq_zero, not_le]
    have := NumberField.Units.regulator_pos F
    have := NumberField.classNumber_pos F
    have := NumberField.Units.torsionOrder_pos F
    have : (0 : ℝ) < Real.sqrt (Int.natAbs (NumberField.discr F) : ℝ) :=
      Real.sqrt_pos.mpr (by exact_mod_cast Int.natAbs_pos.mpr (NumberField.discr_ne_zero F))
    positivity
  have hct : normOneIdeleClassTamagawaMeasure F univ ≠ ⊤ := by
    rw [hvol]; exact ENNReal.ofReal_ne_top
  exact Complex.ofReal_ne_zero.mpr (ENNReal.toReal_ne_zero.mpr ⟨hc0, hct⟩)

/-- The positive part of the divisor of the continued completed Hecke L-function has no
accumulation point. Copied from the private `grh_zeros_discrete` of
`Ch12_TraceGeometric/Sec5.lean`. -/
private theorem weil_zeros_discrete (χ : PontryaginDual C𝔽) (z : ℂ) :
    ∀ᶠ u in 𝓝[≠] z, ¬ 0 < ord(χ, u + 1 / 2) := by
  have hD :=
    (MeromorphicOn.divisor (continuedCompletedHeckeL (F := F) χ) univ).eq_zero_codiscreteWithin
  have h := (mem_codiscreteWithin_iff_forall_mem_nhdsNE.mp hD) (z + 1 / 2) (mem_univ _)
  rw [compl_univ, union_empty] at h
  have ht : Tendsto (fun u : ℂ ↦ u + 1 / 2) (𝓝[≠] z) (𝓝[≠] (z + 1 / 2)) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · exact ((continuous_id.add continuous_const).tendsto z).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with u hu
      exact fun h' ↦ hu (add_right_cancel h')
  filter_upwards [ht.eventually h] with u hu
  change _ = (0 : ℤ) at hu
  rw [hu]; exact lt_irrefl 0

/-- The transform of a profile on the line against `exp (w x)`. -/
private def weilLaplace (h : ℝ → ℂ) (w : ℂ) : ℂ := ∫ x : ℝ, h x * Complex.exp (w * x)

private theorem weil_integrable (h : ℝ → ℂ) (hh : Continuous h) (hhc : HasCompactSupport h)
    (w : ℂ) : Integrable (fun x : ℝ ↦ h x * Complex.exp (w * x)) :=
  (hh.mul (by fun_prop)).integrable_of_hasCompactSupport hhc.mul_right

/-- The transform of `h - u · h(· - y)` is `(1 - u e^{wy}) H(w)`. -/
private theorem weilLaplace_translate (h : ℝ → ℂ) (hh : Continuous h) (hhc : HasCompactSupport h)
    (y : ℝ) (u w : ℂ) :
    weilLaplace (fun x ↦ h x - u * h (x - y)) w =
      weilLaplace h w * (1 - u * Complex.exp (w * y)) := by
  have hshift : ∫ x : ℝ, h (x - y) * Complex.exp (w * x) =
      Complex.exp (w * y) * weilLaplace h w := by
    calc ∫ x : ℝ, h (x - y) * Complex.exp (w * x)
        = ∫ x : ℝ, h (x - y) * Complex.exp (w * (((x - y : ℝ) : ℂ) + y)) := by
          congr 1; funext x; push_cast; ring_nf
      _ = ∫ x : ℝ, h x * Complex.exp (w * (x + y)) :=
          integral_sub_right_eq_self (μ := volume)
            (fun x : ℝ ↦ h x * Complex.exp (w * (x + y))) y
      _ = _ := by
          unfold weilLaplace
          rw [← integral_const_mul]; congr 1; funext x; rw [mul_add, Complex.exp_add]; ring
  have hi1 := weil_integrable h hh hhc w
  have hi2 : Integrable (fun x : ℝ ↦ u * (h (x - y) * Complex.exp (w * x))) := by
    have : Integrable (fun x : ℝ ↦ h (x - y) * Complex.exp (w * x)) :=
      ((hh.comp (continuous_id.sub continuous_const)).mul (by fun_prop)).integrable_of_hasCompactSupport
        (hhc.comp_homeomorph (Homeomorph.subRight y)).mul_right
    exact this.const_mul u
  unfold weilLaplace
  rw [show (fun x : ℝ ↦ (h x - u * h (x - y)) * Complex.exp (w * x)) =
      fun x ↦ h x * Complex.exp (w * x) - u * (h (x - y) * Complex.exp (w * x)) by
    funext x; ring, integral_sub hi1 hi2, integral_const_mul]
  unfold weilLaplace at hshift
  rw [hshift]
  ring

open Classical in
/-- Probes: for a smooth compactly supported profile `p` and a character `χ₀` trivial on the norm
section, the test `g = χ₀⁻¹ · p(log|·|)` has a convolution square `f` among the tests, and its
transform at a character trivial on the section is supported at `χ₀`. -/
private theorem weil_probe (τ : ℝ≥0ˣ →ₜ* C𝔽) (hτ : RightInverse τ (ideleClassNorm F))
    (χ₀ : PontryaginDual C𝔽) (hχ₀ : ∀ t, χ₀ (τ t) = 1)
    (p : ℝ → ℂ) (hp : ContDiff ℝ (∞) p) (hpc : HasCompactSupport p) :
    ∃ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) ∧
      ∀ χ : PontryaginDual C𝔽, (∀ t, χ (τ t) = 1) → ∀ w : ℂ,
        M(g, twist(χ, w)) = if χ = χ₀ then classVolume * weilLaplace p w else 0 := by
  obtain ⟨g, hg⟩ := exists_characterNormTest (F := F) χ₀⁻¹ p hp hpc
  let q : ℝ → ℂ := fun x ↦ star (p (-x))
  have hq : ContDiff ℝ (∞) q :=
    (Complex.conjCLE.contDiff).comp (hp.comp contDiff_neg)
  have hqc : HasCompactSupport q :=
    (hpc.comp_homeomorph (Homeomorph.neg ℝ)).comp_left (g := star) (star_zero ℂ)
  obtain ⟨gs, hgs⟩ := exists_characterNormTest (F := F) χ₀⁻¹ q hq hqc
  have hadj : gs.val = fun y ↦ star (g.val y⁻¹) := by
    funext y
    rw [hgs, hg, weil_logNorm_inv, map_inv, Circle.coe_inv_eq_conj]
    change _ = starRingEnd ℂ ((starRingEnd ℂ) ((χ₀⁻¹ y : Circle) : ℂ) * p (-logNorm(y)))
    rw [map_mul, Complex.conj_conj]
    rfl
  let : PolynormableSpace ℂ ℂ := (norm_withSeminorms ℂ ℂ).toPolynormableSpace
  obtain ⟨f, hf, -⟩ := bruhatRegularizedAction_convolution μ𝔽 (1 : C𝔽 →* (ℂ →L[ℂ] ℂ))
    (show Continuous (fun p : C𝔽 × ℂ ↦ p.2) from continuous_snd) g gs
  refine ⟨g, f, fun x ↦ by rw [hf, hadj], fun χ hχ w ↦ ?_⟩
  rw [weil_characterNormTest_mellin p hp hpc χ₀⁻¹ g hg χ w]
  by_cases hχe : χ = χ₀
  · have hone : χ * χ₀⁻¹ = 1 := by rw [hχe, mul_inv_cancel]
    rw [if_pos hχe, if_pos (fun u ↦ by rw [hone]; rfl)]
    have := grh_shift_integral p hp.continuous (fun t ↦ ((χ * χ₀⁻¹) (σ𝔽 t) : ℂ))
      (fun t ↦ by rw [hone]; rfl) 0 w
    simp only [sub_zero, Complex.ofReal_zero, mul_zero, Complex.exp_zero, one_mul] at this
    rw [this]
    rfl
  · rw [if_neg hχe, if_neg (fun h1 ↦ hχe (weil_character_eq τ hτ hχ hχ₀ h1)), zero_mul]

/-- Cauchy–Schwarz along translates. If the twisted sums are positive for every `|u| = 1` and
every `y`, the coefficients are summable and the exponential sum
`∑ A e^{wy} + conj (∑ A e^{-wy})` is bounded by `2 Re ∑ A`. -/
private theorem weil_bounded_of_positive {ι : Type*} (A w : ι → ℂ)
    (hpos : ∀ (y : ℝ) (u : ℂ), ‖u‖ = 1 → ∃ L : ℂ,
      HasSum (fun i ↦ A i * ((1 - u * Complex.exp (w i * y)) *
        (1 - star u * Complex.exp (-(w i * y))))) L ∧ 0 ≤ L.re) :
    Summable A ∧ (∀ y : ℝ, Summable (fun i ↦ A i * Complex.exp (w i * y))) ∧
      (∀ y : ℝ, Summable (fun i ↦ A i * Complex.exp (-(w i * y)))) ∧
      ∀ y : ℝ, ‖(∑' i, A i * Complex.exp (w i * y)) +
        star (∑' i, A i * Complex.exp (-(w i * y)))‖ ≤ 2 * (∑' i, A i).re := by
  set T : ℝ → ℂ → ι → ℂ := fun y u i ↦ A i * ((1 - u * Complex.exp (w i * y)) *
    (1 - star u * Complex.exp (-(w i * y)))) with hT
  have hsT : ∀ y u, ‖u‖ = 1 → Summable (T y u) := fun y u hu ↦
    (hpos y u hu).choose_spec.1.summable
  have n1 : ‖(1 : ℂ)‖ = 1 := by simp
  have nm1 : ‖(-1 : ℂ)‖ = 1 := by simp
  have nI : ‖Complex.I‖ = 1 := by simp
  have nmI : ‖-Complex.I‖ = 1 := by simp
  have hee : ∀ i (y : ℝ), Complex.exp (w i * y) * Complex.exp (-(w i * y)) = 1 := fun i y ↦ by
    rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  have hA : Summable A := by
    have := ((hsT 0 1 n1).add (hsT 0 (-1) nm1)).div_const 4
    refine this.congr fun i ↦ ?_
    simp only [hT, star_one, star_neg]
    have := hee i 0
    linear_combination (A i / 2) * this
  have s1 : star (1 : ℂ) = 1 := star_one ℂ
  have sm1 : star (-1 : ℂ) = -1 := by simp
  have sI : star Complex.I = -Complex.I := Complex.conj_I
  have smI : star (-Complex.I) = Complex.I := by simp
  have hI : Complex.I * Complex.I = -1 := Complex.I_mul_I
  have hX : ∀ y : ℝ, Summable (fun i ↦ A i * Complex.exp (w i * y)) := fun y ↦ by
    have h := (((hsT y (-1) nm1).sub (hsT y 1 n1)).div_const 4).add
      (((hsT y (-Complex.I) nmI).sub (hsT y Complex.I nI)).mul_left (-Complex.I / 4))
    refine h.congr fun i ↦ ?_
    simp only [hT, s1, sm1, sI, smI]
    linear_combination (-(A i) / 2 * (Complex.exp (w i * y) - Complex.exp (-(w i * y)))) * hI
  have hY : ∀ y : ℝ, Summable (fun i ↦ A i * Complex.exp (-(w i * y))) := fun y ↦ by
    have h := (((hsT y (-1) nm1).sub (hsT y 1 n1)).div_const 4).sub
      (((hsT y (-Complex.I) nmI).sub (hsT y Complex.I nI)).mul_left (-Complex.I / 4))
    refine h.congr fun i ↦ ?_
    simp only [hT, s1, sm1, sI, smI]
    linear_combination (A i / 2 * (Complex.exp (w i * y) - Complex.exp (-(w i * y)))) * hI
  refine ⟨hA, hX, hY, fun y ↦ ?_⟩
  set S := ∑' i, A i with hS
  set X := ∑' i, A i * Complex.exp (w i * y) with hXdef
  set Y := ∑' i, A i * Complex.exp (-(w i * y)) with hYdef
  -- for `|u| = 1`, `Re (u (X + conj Y)) ≤ 2 Re S`
  have key : ∀ u : ℂ, ‖u‖ = 1 → (u * (X + star Y)).re ≤ 2 * S.re := by
    intro u hu
    obtain ⟨L, hL, hLre⟩ := hpos y u hu
    have huu : u * star u = 1 := by
      rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq, hu]; simp
    have hsum : HasSum (fun i ↦ 2 * A i - u * (A i * Complex.exp (w i * y)) -
        star u * (A i * Complex.exp (-(w i * y)))) (2 * S - u * X - star u * Y) :=
      ((hA.hasSum.mul_left 2).sub ((hX y).hasSum.mul_left u)).sub ((hY y).hasSum.mul_left _)
    have hfun : (fun i ↦ A i * ((1 - u * Complex.exp (w i * y)) *
        (1 - star u * Complex.exp (-(w i * y))))) = fun i ↦ 2 * A i -
          u * (A i * Complex.exp (w i * y)) - star u * (A i * Complex.exp (-(w i * y))) := by
      funext i
      have := hee i y
      linear_combination (A i * Complex.exp (w i * y) * Complex.exp (-(w i * y))) * huu +
        A i * this
    rw [hfun] at hL
    have heq : L = 2 * S - u * X - star u * Y := hL.unique hsum
    rw [heq] at hLre
    have : (star u * Y).re = (u * star Y).re := by
      rw [← Complex.conj_re, Complex.star_def, map_mul, Complex.conj_conj]
    simp only [Complex.sub_re, Complex.mul_re, Complex.re_ofNat, Complex.im_ofNat] at hLre this ⊢
    simp only [Complex.add_re, Complex.add_im] at *
    nlinarith [this]
  set G := X + star Y with hG
  by_cases hG0 : G = 0
  · rw [hG0, norm_zero]
    have := key 1 n1
    rw [hG0, mul_zero, Complex.zero_re] at this
    exact this
  · have hn : (0 : ℝ) < ‖G‖ := norm_pos_iff.mpr hG0
    have hu : ‖star G / (‖G‖ : ℂ)‖ = 1 := by
      rw [norm_div, norm_star, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hn,
        div_self hn.ne']
    have := key _ hu
    have hval : (star G / (‖G‖ : ℂ) * G).re = ‖G‖ := by
      rw [div_mul_eq_mul_div, mul_comm, Complex.star_def, Complex.mul_conj,
        Complex.normSq_eq_norm_sq, ← Complex.ofReal_div, Complex.ofReal_re]
      field_simp
    rw [hval] at this
    exact this

/-- A smooth bump times a positive exponential has positive integral. -/
private theorem weil_bump_exp_pos (β : ContDiffBump (0 : ℝ)) (hβ : β.rOut = 1) (c : ℝ) :
    0 < ∫ x : ℝ, β x * Real.exp (c * x) := by
  have hint1 : Integrable (fun x : ℝ ↦ β x * Real.exp (c * x)) :=
    (β.continuous.mul (by fun_prop)).integrable_of_hasCompactSupport β.hasCompactSupport.mul_right
  have hint2 : Integrable (fun x : ℝ ↦ β x * Real.exp (-|c|)) :=
    β.continuous.integrable_of_hasCompactSupport β.hasCompactSupport |>.mul_const _
  have hle : ∫ x : ℝ, β x * Real.exp (-|c|) ≤ ∫ x : ℝ, β x * Real.exp (c * x) := by
    refine integral_mono hint2 hint1 fun x ↦ ?_
    by_cases hx : β x = 0
    · simp only [hx, zero_mul, le_refl]
    · have hmem : x ∈ Function.support β := hx
      rw [β.support_eq, hβ, Metric.mem_ball, Real.dist_eq, sub_zero] at hmem
      refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) (β.nonneg)
      have h1 : -(|c| * |x|) ≤ c * x := by
        rw [← abs_mul]; exact neg_abs_le _
      have h2 : |c| * |x| ≤ |c| := by
        have := abs_nonneg c
        nlinarith [abs_nonneg x]
      linarith
  have hpos : 0 < ∫ x : ℝ, β x * Real.exp (-|c|) := by
    rw [integral_mul_const]
    exact mul_pos β.integral_pos (Real.exp_pos _)
  linarith

/-- The probe has a positive real transform at every point of its ordinate. -/
private theorem weil_probe_value (β : ContDiffBump (0 : ℝ)) (γ : ℝ) (v : ℂ) (hv : v.im = γ) :
    weilLaplace (fun x : ℝ ↦ (β x : ℂ) * Complex.exp (-((γ : ℂ) * Complex.I * x))) v =
      ((∫ x : ℝ, β x * Real.exp (v.re * x) : ℝ) : ℂ) := by
  unfold weilLaplace
  rw [← integral_complex_ofReal]
  refine integral_congr_ae (Filter.Eventually.of_forall fun x ↦ ?_)
  have hexp : -((γ : ℂ) * Complex.I * x) + v * x = ((v.re * x : ℝ) : ℂ) := by
    apply Complex.ext <;> simp [hv]
  change (β x : ℂ) * Complex.exp (-((γ : ℂ) * Complex.I * x)) * Complex.exp (v * x) = _
  rw [mul_assoc, ← Complex.exp_add, hexp]
  push_cast
  rfl

private theorem weil_star_exp (w : ℂ) (y : ℝ) :
    star (Complex.exp (-star w * y)) = Complex.exp (-(w * y)) := by
  rw [Complex.star_def, ← Complex.exp_conj]
  congr 1
  simp [map_mul, Complex.conj_ofReal]

private theorem weil_translate_algebra (o c a b u w : ℂ) (y : ℝ) :
    o * (c * (a * (1 - u * Complex.exp (w * y)))) *
        star (c * (b * (1 - u * Complex.exp (-star w * y)))) =
      o * (c * a) * star (c * b) *
        ((1 - u * Complex.exp (w * y)) * (1 - star u * Complex.exp (-(w * y)))) := by
  rw [star_mul', star_mul', star_mul', star_sub, star_one, star_mul', weil_star_exp]
  ring

/-- The converse of Weil's criterion, at one zero: positivity excludes a zero off the critical
line of a character trivial on the norm section. -/
private theorem weil_no_offline_zero (τ : ℝ≥0ˣ →ₜ* C𝔽) (hτ : RightInverse τ (ideleClassNorm F))
    (hWP : ∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) → M(g, twist(1, -1 / 2)) = 0 →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re)
    (χ₀ : {χ : PontryaginDual C𝔽 // ∀ t : ℝ≥0ˣ, χ (τ t) = 1}) (s₀ : ℂ)
    (hord : 0 < ord(χ₀.val, s₀)) (hre : s₀.re ≠ 1 / 2) : False := by
  classical
  -- every zero lies in the open critical strip
  have hhalf : IsEmpty exteriorZeros(τ, 1 / 2) :=
    (hasSum_exteriorZeros_iff_isEmpty τ hτ (1 / 2)).mp
      (fun φ _ ↦ traceFormula_exteriorZeros_of_half_le τ φ le_rfl)
  have hstrip : ∀ (χ : {χ : PontryaginDual C𝔽 // ∀ t : ℝ≥0ˣ, χ (τ t) = 1}) (s : ℂ),
      0 < ord(χ.val, s) → |s.re - 1 / 2| < 1 / 2 := fun χ s hs ↦ by
    by_contra h
    exact hhalf.false ⟨(χ, s), hs, not_lt.mp h⟩
  -- the probe profile
  set γ : ℝ := s₀.im with hγ
  let β : ContDiffBump (0 : ℝ) := ⟨1 / 2, 1, by norm_num, by norm_num⟩
  let h : ℝ → ℂ := fun x ↦ (β x : ℂ) * Complex.exp (-((γ : ℂ) * Complex.I * x))
  have hh : ContDiff ℝ (∞) h :=
    (Complex.ofRealCLM.contDiff.comp β.contDiff).mul
      (Complex.contDiff_exp.comp (contDiff_const.mul Complex.ofRealCLM.contDiff).neg)
  have hhc : HasCompactSupport h :=
    (β.hasCompactSupport.comp_left Complex.ofReal_zero).mul_right
  -- the probe with transform vanishing at the pole parameter `-1/2`
  let kf : ℂ → ℂ := fun w ↦ 1 - Complex.exp (1 / 2) * Complex.exp (w * ((1 : ℝ) : ℂ))
  let h₁ : ℝ → ℂ := fun x ↦ h x - Complex.exp (1 / 2) * h (x - 1)
  have hh₁ : ContDiff ℝ (∞) h₁ :=
    hh.sub (contDiff_const.mul (hh.comp (contDiff_id.sub contDiff_const)))
  have hh₁c : HasCompactSupport h₁ :=
    hhc.sub (hhc.comp_homeomorph (Homeomorph.subRight 1)).mul_left
  have hk : ∀ w, weilLaplace h₁ w = weilLaplace h w * kf w := fun w ↦
    weilLaplace_translate h hh.continuous hhc 1 _ w
  have hkhalf : kf (-1 / 2) = 0 := by
    simp only [kf, ← Complex.exp_add]
    norm_num
  -- the zeros of `χ₀`
  let ι := {z : interiorZeros(τ, 1) // z.val.1.val = χ₀.val}
  let w : ι → ℂ := fun i ↦ i.val.val.2 - 1 / 2
  let ordι : ι → ℤ := fun i ↦ ord(i.val.val.1.val, i.val.val.2)
  let A : ι → ℂ := fun i ↦ ((ordι i : ℤ) : ℂ) * (classVolume * weilLaplace h₁ (w i)) *
    star (classVolume * weilLaplace h₁ (-star (w i)))
  -- positivity for the translates
  have hpos : ∀ (y : ℝ) (u : ℂ), ‖u‖ = 1 → ∃ L : ℂ,
      HasSum (fun i ↦ A i * ((1 - u * Complex.exp (w i * y)) *
        (1 - star u * Complex.exp (-(w i * y))))) L ∧ 0 ≤ L.re := by
    intro y u _
    let p : ℝ → ℂ := fun x ↦ h₁ x - u * h₁ (x - y)
    have hp : ContDiff ℝ (∞) p :=
      hh₁.sub (contDiff_const.mul (hh₁.comp (contDiff_id.sub contDiff_const)))
    have hpc : HasCompactSupport p :=
      hh₁c.sub (hh₁c.comp_homeomorph (Homeomorph.subRight y)).mul_left
    obtain ⟨g, f, hfg, hM⟩ := weil_probe τ hτ χ₀.val χ₀.property p hp hpc
    obtain ⟨a, b, ha, hb, -, hsum⟩ := traceFormula_of_half_le τ hτ f (α := 1) (by norm_num)
    have hpole : M(g, twist(1, -1 / 2)) = 0 := by
      rw [hM 1 (fun _ ↦ PontryaginDual.one_apply _)]
      split_ifs
      · rw [weilLaplace_translate h₁ hh₁.continuous hh₁c, hk, hkhalf]
        ring
      · rfl
    refine ⟨_, ?_, hWP g f hfg hpole a b ha hb⟩
    have hzt : ∀ z : interiorZeros(τ, 1), zeroTerm(f, z) =
        if z.val.1.val = χ₀.val then ((ord(z.val.1.val, z.val.2) : ℤ) : ℂ) *
          (classVolume * weilLaplace p (z.val.2 - 1 / 2)) *
          star (classVolume * weilLaplace p (-star (z.val.2 - 1 / 2))) else 0 := by
      intro z
      rw [weilSquare_mellin g f hfg, hM _ z.val.1.property, hM _ z.val.1.property]
      split_ifs
      · ring
      · simp
    have hsupp : Function.support (fun z : interiorZeros(τ, 1) ↦ zeroTerm(f, z)) ⊆
        {z | z.val.1.val = χ₀.val} := by
      intro z hz
      by_contra hχ
      exact hz ((hzt z).trans (if_neg hχ))
    have h' := (hasSum_subtype_iff_of_support_subset hsupp).mpr hsum
    refine h'.congr_fun fun i ↦ ?_
    change A i * _ = zeroTerm(f, i.val)
    rw [hzt, if_pos (show i.val.val.1.val = χ₀.val from i.property)]
    simp only [p]
    rw [weilLaplace_translate h₁ hh₁.continuous hh₁c, weilLaplace_translate h₁ hh₁.continuous hh₁c]
    exact (weil_translate_algebra _ _ _ _ _ _ _).symm
  obtain ⟨hA, hX, hY, hbound⟩ := weil_bounded_of_positive A w hpos
  -- the frequencies `w` and `-conj w` with their coefficients
  have hwinj : Function.Injective w := fun i j hij ↦ by
    have hs : i.val.val.2 = j.val.val.2 := sub_left_inj.mp hij
    exact Subtype.ext (Subtype.ext (Prod.ext (Subtype.ext (i.property.trans j.property.symm)) hs))
  have hdiscw : ∀ z : ℂ, ∀ᶠ u in 𝓝[≠] z, u ∉ Set.range w := fun z ↦ by
    filter_upwards [weil_zeros_discrete χ₀.val z] with u hu
    rintro ⟨i, rfl⟩
    apply hu
    have hi := i.val.property.1
    rw [i.property] at hi
    change 0 < ord(χ₀.val, i.val.val.2 - 1 / 2 + 1 / 2)
    rwa [sub_add_cancel]
  have : Countable ι := by
    have hcd : IsClosed (range w) ∧ IsDiscrete (range w) :=
      isClosed_and_discrete_iff.2 fun x ↦ Filter.disjoint_principal_right.2 (hdiscw x)
    have := (hcd.1.isLindelof.countable_of_isDiscrete hcd.2).to_subtype
    exact Function.Injective.countable (f := fun i ↦ (⟨w i, i, rfl⟩ : range w))
      fun a b hab ↦ hwinj (congrArg Subtype.val hab)
  let v : ι ⊕ ι → ℂ := Sum.elim w (fun i ↦ -star (w i))
  let bc : ι ⊕ ι → ℂ := Sum.elim A (fun i ↦ star (A i))
  have hns : ∀ z : ℂ, -star (-star z) = z := fun z ↦ by simp
  have hdiscv : ∀ z : ℂ, ∀ᶠ u in 𝓝[≠] z, u ∉ Set.range v := fun z ↦ by
    have ht : Tendsto (fun u : ℂ ↦ -star u) (𝓝[≠] z) (𝓝[≠] (-star z)) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
      · exact ((continuous_star.neg).tendsto z).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with u hu
        exact fun h' ↦ hu (by simpa using congrArg (fun x ↦ -star x) h')
    filter_upwards [hdiscw z, ht.eventually (hdiscw (-star z))] with u h1 h2
    rintro ⟨j, rfl⟩
    cases j with
    | inl i => exact h1 ⟨i, rfl⟩
    | inr i => exact h2 ⟨i, (hns (w i)).symm⟩
  have hrev : ∀ j, (v j).re ≤ 1 / 2 := by
    intro j
    cases j with
    | inl i =>
      have := abs_lt.mp (hstrip _ _ i.val.property.1)
      change (i.val.val.2 - 1 / 2).re ≤ 1 / 2
      rw [Complex.sub_re]; norm_num; linarith [this.2]
    | inr i =>
      have := abs_lt.mp (hstrip _ _ i.val.property.1)
      change (-star (i.val.val.2 - 1 / 2)).re ≤ 1 / 2
      simp only [Complex.neg_re, Complex.star_def, Complex.conj_re, Complex.sub_re]
      norm_num; linarith [this.1]
  have hbc : Summable bc := Summable.sum bc hA hA.star
  have hboundv : ∀ y : ℝ, 0 ≤ y →
      ‖∑' j, bc j * Complex.exp (v j * y)‖ ≤ 2 * (∑' i, A i).re := by
    intro y _
    have hs : HasSum (fun j ↦ bc j * Complex.exp (v j * y))
        ((∑' i, A i * Complex.exp (w i * y)) + star (∑' i, A i * Complex.exp (-(w i * y)))) := by
      refine HasSum.sum (hX y).hasSum ?_
      have := (hY y).hasSum.star
      refine this.congr_fun fun i ↦ ?_
      have key : ∀ a : ℂ, star a * Complex.exp (-star (w i) * y) =
          star (a * Complex.exp (-(w i * y))) := fun a ↦ by
        rw [star_mul', ← weil_star_exp, star_star]
      exact key (A i)
    rw [hs.tsum_eq]
    exact hbound y
  -- the frequency `v₀` with positive real part
  set w₀ : ℂ := s₀ - 1 / 2 with hw₀
  have hw₀re : w₀.re ≠ 0 := by
    rw [hw₀, Complex.sub_re]; norm_num; exact sub_ne_zero.mpr hre
  set v₀ : ℂ := if 0 < w₀.re then w₀ else -star w₀ with hv₀
  have hv₀re : v₀.re = |w₀.re| := by
    rw [hv₀]; split_ifs with h
    · exact (abs_of_pos h).symm
    · simp only [Complex.neg_re, Complex.star_def, Complex.conj_re]
      exact (abs_of_neg (lt_of_le_of_ne (not_lt.mp h) hw₀re)).symm
  have hv₀im : v₀.im = γ := by
    rw [hv₀]; split_ifs <;> simp [hw₀, hγ]
  have hv₀pos : 0 < v₀.re := by rw [hv₀re]; exact abs_pos.mpr hw₀re
  have hfib := tsum_fibre_eq_zero_of_bounded_expSum v bc hdiscv hrev hbc _ hboundv v₀ hv₀pos
  -- every term of the fibre is a positive multiple of one positive number
  set vol : ℝ := ((normOneIdeleClassTamagawaMeasure F) univ).toReal with hvol
  set P₁ : ℝ := ∫ x : ℝ, β x * Real.exp (v₀.re * x) with hP₁
  set P₂ : ℝ := ∫ x : ℝ, β x * Real.exp ((-star v₀).re * x) with hP₂
  have hP₁pos : 0 < P₁ := weil_bump_exp_pos β rfl _
  have hP₂pos : 0 < P₂ := weil_bump_exp_pos β rfl _
  have hvolne : vol ≠ 0 := fun h0 ↦ weil_classVolume_ne_zero (F := F) (by rw [← hvol, h0]; simp)
  set K : ℝ := vol * P₁ * (vol * P₂) with hK
  have hKpos : 0 < K := by
    have : 0 < vol * vol := mul_self_pos.mpr hvolne
    rw [hK]; nlinarith [mul_pos (mul_pos this hP₁pos) hP₂pos]
  have hkne : ∀ z : ℂ, -1 / 2 < z.re → kf z ≠ 0 := fun z hz h0 ↦ by
    have h1 : Complex.exp (1 / 2 + z * ((1 : ℝ) : ℂ)) = 1 := by
      rw [Complex.exp_add]; simp only [kf] at h0; linear_combination -h0
    have h2 := congrArg norm h1
    rw [Complex.norm_exp, norm_one, Real.exp_eq_one_iff] at h2
    simp at h2
    linarith
  have hv₀lt : v₀.re < 1 / 2 := by
    rw [hv₀re]
    have := hstrip χ₀ s₀ hord
    rwa [hw₀, Complex.sub_re, show ((1 : ℂ) / 2).re = 1 / 2 by norm_num]
  set C : ℂ := (K : ℂ) * (kf v₀ * star (kf (-star v₀))) with hC
  have hCne : C ≠ 0 := by
    refine mul_ne_zero (Complex.ofReal_ne_zero.mpr hKpos.ne') (mul_ne_zero ?_ ?_)
    · exact hkne _ (by linarith)
    · exact (star_ne_zero).mpr (hkne _ (by simp; linarith))
  have hH₁ : weilLaplace h₁ v₀ = (P₁ : ℂ) * kf v₀ := by
    rw [hk, weil_probe_value β γ v₀ hv₀im]
  have hH₂ : weilLaplace h₁ (-star v₀) = (P₂ : ℂ) * kf (-star v₀) := by
    rw [hk, weil_probe_value β γ (-star v₀) (by simp [hv₀im])]
  let r : ι ⊕ ι → ℝ := fun j ↦ if v j = v₀ then ((Sum.elim ordι ordι j : ℤ) : ℝ) else 0
  have hind : {j | v j = v₀}.indicator bc = fun j ↦ ((r j : ℝ) : ℂ) * C := by
    funext j
    by_cases hj : v j = v₀
    · rw [indicator_of_mem (show j ∈ {j | v j = v₀} from hj)]
      simp only [r, if_pos hj]
      cases j with
      | inl i =>
        change w i = v₀ at hj
        change A i = _
        simp only [A, hj, hH₁, hH₂]
        rw [hC, hK]
        simp only [Complex.star_def, map_mul, Complex.conj_ofReal, Sum.elim_inl]
        push_cast
        ring
      | inr i =>
        change -star (w i) = v₀ at hj
        have hwi : w i = -star v₀ := by rw [← hj, hns]
        change star (A i) = _
        simp only [A, hwi, hns, hH₁, hH₂]
        rw [hC, hK]
        simp only [Complex.star_def, map_mul, Complex.conj_ofReal, map_intCast,
          Complex.conj_conj, Sum.elim_inr]
        push_cast
        ring
    · rw [indicator_of_notMem (show j ∉ {j | v j = v₀} from hj)]
      simp only [r, if_neg hj, Complex.ofReal_zero, zero_mul]
  have hsumC : Summable fun j ↦ ((r j : ℝ) : ℂ) * C := by
    have := hbc.indicator {j | v j = v₀}
    rwa [hind] at this
  have hsr : Summable r := by
    have h1 := hsumC.mul_right C⁻¹
    have h2 : (fun j ↦ ((r j : ℝ) : ℂ) * C * C⁻¹) = fun j ↦ ((r j : ℝ) : ℂ) := by
      funext j; field_simp
    rw [h2] at h1
    exact Complex.summable_ofReal.mp h1
  rw [hind, tsum_mul_right, ← Complex.ofReal_tsum] at hfib
  have hr0 : ∑' j, r j = 0 :=
    Complex.ofReal_eq_zero.mp ((mul_eq_zero.mp hfib).resolve_right hCne)
  -- the zero `s₀` itself
  have hs₀ : |s₀.re - 1 / 2| < 1 := (hstrip χ₀ s₀ hord).trans (by norm_num)
  let i₀ : ι := ⟨⟨(χ₀, s₀), hord, hs₀⟩, rfl⟩
  let j₀ : ι ⊕ ι := if 0 < w₀.re then Sum.inl i₀ else Sum.inr i₀
  have hj₀ : v j₀ = v₀ := by
    simp only [j₀, hv₀]; split_ifs <;> rfl
  have hr₀ : 0 < r j₀ := by
    simp only [r, if_pos hj₀, j₀]
    split_ifs <;> exact_mod_cast hord
  have hrnn : ∀ j, 0 ≤ r j := fun j ↦ by
    simp only [r]
    split_ifs
    · cases j with
      | inl i => exact_mod_cast i.val.property.1.le
      | inr i => exact_mod_cast i.val.property.1.le
    · exact le_rfl
  exact (hsr.tsum_pos hrnn j₀ hr₀).ne' hr0

/-- Converse of Weil's criterion: positivity of the local terms on every convolution square
implies the critical-line statement. -/
theorem criticalLine_of_weilPositivity
    (hWP : ∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re) :
    ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
      0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 := by
  obtain ⟨τ, hτ⟩ := weil_exists_section (F := F)
  refine (forall_isEmpty_exteriorZeros_iff_criticalLine τ hτ).mp fun α hα ↦ ⟨fun z ↦ ?_⟩
  refine weil_no_offline_zero τ hτ (fun g f hfg _ ↦ hWP g f hfg) z.val.1 z.val.2 z.property.1
    fun h0 ↦ ?_
  have := z.property.2
  rw [h0, sub_self, abs_zero] at this
  linarith

end Converse

section Criterion

/-- Weil's positivity criterion for the Hecke L-functions of a number field, in the normalization
of §12.5: the local terms of the explicit formula have nonnegative real part on every
convolution square `g ⋆ g*` of a compactly supported Bruhat test exactly when every zero of every
continued completed Hecke L-function in the open critical strip has real part one half.

Paper: §14.1.2, pp. 528, 533 (references to Weil's positivity criterion, printed as
"Theorem ??"), and §1.4.6, p. 30.
Reconstruction: The paper does not state the criterion. The implication "Weil distribution of
positive type ⇒ the Riemann hypothesis for all Hecke L-functions" is attributed to Weil (1972) by
Connes, arXiv:math/9811068, Appendix II. Here it is stated with the local terms of
`traceFormula_of_half_le` (Theorem B.4.4.7). It is not a statement of the paper. It is
here because positivity is a further sufficient condition for the target theorems (a new route,
see `AGENTS.md`), equivalent to the conclusion of the gap `traceFormula_exteriorZeros` at all
positive widths (`exteriorZeros_cancellation_iff_weilPositivity`). Nothing imports this file. -/
theorem weilPositivity_iff_criticalLine :
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 :=
  ⟨criticalLine_of_weilPositivity, fun h g f hfg a b ha hb ↦
    weilPositivity_of_criticalLine h g f hfg a b ha hb⟩

/-- For any norm section, the conclusion of the gap `traceFormula_exteriorZeros` at every positive
width (cancellation of the exterior zero terms of every test vanishing on the norm-one classes)
is equivalent to Weil positivity of the local terms on convolution squares.

Paper: Theorem 12.5.1.1, pp. 519–520, and §1.4.6, p. 30.
Reconstruction: Not a statement of the paper. It chains `hasSum_exteriorZeros_iff_isEmpty`,
`introTrace_cofinal_exterior_cancellation_iff_critical_line` and
`weilPositivity_iff_criticalLine`, so that the main-line gap reads as a sign condition. -/
theorem exteriorZeros_cancellation_iff_weilPositivity (τ : ℝ≥0ˣ →ₜ* C𝔽)
    (hτ : RightInverse τ (ideleClassNorm F)) :
    (∀ α : ℝ, 0 < α → ∀ φ : BruhatCompactSupport C𝔽, (∀ g : C₁, φ.val g = 0) →
      HasSum (fun z : exteriorZeros(τ, α) ↦ zeroTerm(φ, z)) 0) ↔
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re) := by
  rw [weilPositivity_iff_criticalLine, ← forall_isEmpty_exteriorZeros_iff_criticalLine τ hτ]
  exact forall₂_congr fun α _ ↦ hasSum_exteriorZeros_iff_isEmpty τ hτ α

/-- For a convolution square `f = g ⋆ g*` with `M(g, |·|^{-1/2}) = 0`, both pole terms of `f`
vanish. -/
private theorem weil_poles_vanish (g f : BruhatCompactSupport C𝔽) (hfg : IsWeilSquare(g, f))
    (h0 : M(g, twist(1, -1 / 2)) = 0) :
    M(f, twist(1, 1 / 2)) = 0 ∧ M(f, twist(1, -1 / 2)) = 0 := by
  have e1 : -star ((1 : ℂ) / 2) = -1 / 2 := by
    rw [Complex.star_def, map_div₀, map_one, map_ofNat]; ring
  constructor
  · rw [weilSquare_mellin g f hfg, e1, h0, star_zero, mul_zero]
  · rw [weilSquare_mellin g f hfg, h0, zero_mul]

/-- Weil's criterion in local form (C1′ of the scoping note): on convolution squares `g ⋆ g*` with
`M(g, |·|^{-1/2}) = 0`, the pole terms vanish, and positivity of the purely local part
`-vol(C¹) · (∑_w PV_w + ∑'_v finiteTerm_v)` is equivalent to the critical-line statement.

Paper: §14.1.2, pp. 528, 533, and §1.4.6, p. 30.
Reconstruction: Not a statement of the paper. It is the analogue, for the local terms of
`traceFormula_of_half_le`, of the form of Weil's criterion with vanishing conditions at the poles
(Connes–Consani, arXiv:2006.13771, Appendix C, Prop. C.1, for the Riemann zeta function). It is
here, with `weilPositivity_iff_criticalLine`, as an equivalent form of the target critical-line
statement; nothing imports this file. -/
theorem weilLocalPositivity_iff_criticalLine :
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) → M(g, twist(1, -1 / 2)) = 0 →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (-(classVolume * ((∑ w : InfinitePlace F, infiniteConnesWeilPrincipalValue w (a w)) +
            ∑' v : V, finiteTerm(v, b v)))).re) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 := by
  constructor
  · intro hloc
    obtain ⟨τ, hτ⟩ := weil_exists_section (F := F)
    refine (forall_isEmpty_exteriorZeros_iff_criticalLine τ hτ).mp fun α hα ↦ ⟨fun z ↦ ?_⟩
    refine weil_no_offline_zero τ hτ (fun g f hfg h0 a b ha hb ↦ ?_) z.val.1 z.val.2
      z.property.1 fun h0 ↦ ?_
    · obtain ⟨p1, p2⟩ := weil_poles_vanish g f hfg h0
      rw [p1, p2, zero_add, zero_sub]
      exact hloc g f hfg h0 a b ha hb
    · have := z.property.2
      rw [h0, sub_self, abs_zero] at this
      linarith
  · intro hline g f hfg h0 a b ha hb
    have h := weilPositivity_of_criticalLine hline g f hfg a b ha hb
    obtain ⟨p1, p2⟩ := weil_poles_vanish g f hfg h0
    rwa [p1, p2, zero_add, zero_sub] at h

end Criterion

end RiemannMasullo.Isolated
