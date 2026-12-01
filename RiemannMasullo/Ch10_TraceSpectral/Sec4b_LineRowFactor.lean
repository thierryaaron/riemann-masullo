module

public import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineFracSufficient
import RiemannMasullo.Ch10_TraceSpectral.Sec1
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineTwo
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineMid
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_StripSpacing
import RiemannMasullo.Ch11_ShellStructure.Sec2a

/-! # The row factor of the lifts at width zero and `2 < s ≤ 3`

Theorem 10.4.3.5(2), p. 472 (`Isolated.spectralStripGeometricKernel_blocks_bddAbove`), at width
`α = 0` and Sobolev order `2 < s ≤ 3` (#7406). None of the statements of this file is a statement
of the paper: they are the first step (L1) of the Lean plan of the notes on the triple separation
of #7406 (round 2, §3), and they are used by the first-moment lemma of
`Sec4b_LineClusterMoment`.

A vector of `W(s)` of one angular type `η` is `conj η · (U ∘ L)` for a function `U` on the
frequency line (its *spectrum*, `LineSobHasSpectrum`); a profile `ψ` in the sense of
`LineSobHasProfile` is the angular Fourier transform of `c U`, `c = lineTwoScalar F`.
* `lineSob_inner_eq_of_hasSpectrum`: `⟪v, w⟫ = c ∫ conj U · V · (1 + τ²)^{s/2}`.
* `lineSob_hasSpectrum_of_tendsto`: a limit of vectors with spectra has a spectrum.
* `lineFrac_lift_hasSpectrum`: the isometric lift `S_a x_j` of every basis vector has a spectrum
  (the representation lemma: the lift is a limit of Bessel combinations,
  `lineSob_section_approx_le_three`).
* `lineRowFactor`: the row factor `Φ`, defined by the commutator form
  `Φ² = (c/2) ∫ |U|² W''`, `W(τ) = (1 + τ²)^{s/2}`, and `lineSobLowNorm`, the norm of order
  `s/2 - 1`; `lineRowFactor_le_lowNorm`, `lowNorm_le_lineRowFactor`: the two-sided comparison
  `√σ ‖·‖_{σ-1} ≤ Φ ≤ √(σ(2σ - 1)) ‖·‖_{σ-1}`, `σ = s/2`.
* `lineSob_inner_le_lowNorm_mul`: the duality `|⟪v, w⟫| ≤ ‖v‖_{σ-1} ‖w‖_{σ+1}` on the frequency
  side, with `‖w‖_{σ+1}` the energy of order `s + 2` of an admissible profile of `w`.

This file does not import `Sec4b_Isolated`.
-/

@[expose] public noncomputable section

open Filter Function MeasureTheory NumberField Set UniformSpace
open scoped NNReal ENNReal NumberField.AdeleRing TensorProduct Topology InnerProductSpace

namespace RiemannMasullo

set_option quotPrecheck false

section RowFactor

attribute [local instance] instIdeleClassMeasurableSpaceSec1 instIdeleClassBorelSpaceSec1
  instIdeleClassT2Sec1 instIdeleClassLocallyCompactSec1 instIdeleClassSecondCountableSec1
  instIdeleClassHaarMeasureSec1
attribute [local instance] uniformContinuousConstSMul_of_continuousConstSMul

variable {F : Type*} [Field F] [NumberField F]

local notation "C𝔽" => IdeleClassGroup (𝓞 F) F
local notation "C₁" => (ideleClassNorm F).ker
local notation "μ𝔽" => ideleClassTamagawaMeasure F
local notation "ν𝔽" => canonicalModulatedHaar (G := IdeleClassGroup (𝓞 F) F)
  (continuousIdeleClassNorm F) ⟨isProperMap_ideleClassNorm F, ideleClassNorm_ne_one (F := F)⟩
local notation "L" => logIdeleClassNorm F
local notation "W(" s ")" => CompactIntervalSobolev μ𝔽 (logIdeleClassNorm F) (-0) 0 s

local instance lineRowCanonicalHaar : (ν𝔽).IsHaarMeasure :=
  (existsUnique_canonicalModulatedHaar (G := IdeleClassGroup (𝓞 F) F) (continuousIdeleClassNorm F)
    ⟨isProperMap_ideleClassNorm F, ideleClassNorm_ne_one (F := F)⟩).exists.choose_spec.1

/-- `logNorm` sends `μ𝔽` to `c • volume` (a copy of the private `lineSob_log_preserving` of
`Sec4b_LineSobolev`, itself a copy of `lineTwo_log_preserving` of `Sec4b_LineTwo`; it is copied
and not made public so that the files below are not rebuilt). At integration the original is to
be made public in place and this copy removed. -/
private theorem lineRow_log_preserving :
    MeasurePreserving (logIdeleClassNorm F) μ𝔽 (lineTwoScalar F • volume) := by
  conv_lhs => rw [Measure.isMulLeftInvariant_eq_smul μ𝔽 ν𝔽]
  exact (orbitalJet_logNorm_measurePreserving (F := F)).smul_measure _

/-- `conj η · η = 1` for a unitary character. -/
private theorem lineRow_star_mul_self (η : PontryaginDual C𝔽) (y : C𝔽) :
    star (η y : ℂ) * (η y : ℂ) = 1 := by
  rw [Complex.star_def, ← Circle.coe_inv_eq_conj, ← Circle.coe_mul, inv_mul_cancel,
    Circle.coe_one]

/-- Reconstruction: The paper does not use this; it is the frequency-side form of the vectors of
one angular type at width zero (round 2 of the notes on #7406, §1). A vector `v` of `W(s)` has
spectrum `U` for the character `η` when `U` is measurable and `v = conj η · (U ∘ L)` almost
everywhere. A vector with profile `ψ` (`LineSobHasProfile`) has spectrum
`c⁻¹ angularInvFourier ψ`. -/
def LineSobHasSpectrum (s : ℝ) (η : PontryaginDual C𝔽) (v : W(s)) (U : ℝ → ℂ) : Prop :=
  Measurable U ∧ (v : C𝔽 → ℂ) =ᵐ[μ𝔽] fun y ↦ star (η y : ℂ) * U (L y)

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1). The inner
product of two vectors of one angular type with spectra `U`, `V`: the function
`conj U · V · (1 + τ²)^{s/2}` is integrable and `⟪v, w⟫ = c ∫ conj U · V · (1 + τ²)^{s/2}`. -/
theorem lineSob_inner_eq_of_hasSpectrum {s : ℝ} {η : PontryaginDual C𝔽} {v w : W(s)}
    {U V : ℝ → ℂ} (hv : LineSobHasSpectrum s η v U) (hw : LineSobHasSpectrum s η w V) :
    Integrable (fun τ ↦ star (U τ) * V τ * (((1 + τ ^ 2) ^ (s / 2) : ℝ) : ℂ)) ∧
      ⟪v, w⟫_ℂ = (lineTwoScalar F : ℂ) *
        ∫ τ, star (U τ) * V τ * (((1 + τ ^ 2) ^ (s / 2) : ℝ) : ℂ) := by
  have hLm : Measurable (logIdeleClassNorm F) := lineTwo_measurable_logNorm
  set G : ℝ → ℂ := fun τ ↦ star (U τ) * V τ * (((1 + τ ^ 2) ^ (s / 2) : ℝ) : ℂ) with hG
  have hGm : Measurable G := by
    simp only [hG]
    exact ((continuous_star.measurable.comp hv.1).mul hw.1).mul (by fun_prop)
  set ρ : C𝔽 → ℝ≥0∞ := fun y ↦ ENNReal.ofReal (intervalSobolevDensity (-0) 0 s (L y)) with hρ
  have hρm : Measurable ρ := (lineTwo_measurable_density 0 s).ennreal_ofReal
  have hρlt : ∀ᵐ y ∂μ𝔽, ρ y < ⊤ := ae_of_all _ fun _ ↦ ENNReal.ofReal_lt_top
  -- The pointwise inner product is `G ∘ L` up to the weight.
  have hpt : (fun y ↦ (ρ y).toReal • ⟪(v : C𝔽 → ℂ) y, (w : C𝔽 → ℂ) y⟫_ℂ) =ᵐ[μ𝔽] fun y ↦ G (L y) := by
    filter_upwards [hv.2, hw.2] with y h1 h2
    have hp : (0 : ℝ) ≤ (1 + L y ^ 2) ^ (s / 2) := by positivity
    simp only [hρ, hG, lineSob_density, ENNReal.toReal_ofReal hp, RCLike.inner_apply, h1, h2,
      Complex.real_smul, Complex.star_def, map_mul, Complex.conj_conj]
    have h := lineRow_star_mul_self η y
    rw [Complex.star_def] at h
    linear_combination ((((1 + L y ^ 2) ^ (s / 2) : ℝ)) : ℂ) * (starRingEnd ℂ) (U (L y)) * V (L y) * h
  have hI0 := L2.integrable_inner (𝕜 := ℂ) v w
  have hI : Integrable (fun y ↦ ⟪(v : C𝔽 → ℂ) y, (w : C𝔽 → ℂ) y⟫_ℂ) ((μ𝔽).withDensity ρ) := by
    exact hI0
  rw [integrable_withDensity_iff_integrable_smul' hρm hρlt] at hI
  have hIG : Integrable (fun y ↦ G (L y)) μ𝔽 := hI.congr hpt
  have hpres := lineRow_log_preserving (F := F)
  have hGc : Integrable G ((lineTwoScalar F : ℝ≥0∞) • volume) := by
    have := (hpres.integrable_comp hGm.aestronglyMeasurable).mp hIG
    exact this
  have hc0 : (lineTwoScalar F : ℝ≥0∞) ≠ 0 := by
    have := lineTwoScalar_pos (F := F)
    exact_mod_cast this.ne'
  refine ⟨(integrable_smul_measure hc0 ENNReal.coe_ne_top).mp hGc, ?_⟩
  rw [L2.inner_def]
  change ∫ y, ⟪(v : C𝔽 → ℂ) y, (w : C𝔽 → ℂ) y⟫_ℂ ∂((μ𝔽).withDensity ρ) = _
  rw [integral_withDensity_eq_integral_toReal_smul hρm hρlt, integral_congr_ae hpt,
    lineTwo_integral_comp_log G hGm.aestronglyMeasurable, Complex.real_smul]

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1). A limit of
vectors with spectra for `η` has a spectrum for `η`: a subsequence converges almost everywhere,
so the spectra converge almost everywhere on the image of `L`, and their pointwise limit is a
spectrum of the limit. -/
theorem lineSob_hasSpectrum_of_tendsto {s : ℝ} {η : PontryaginDual C𝔽} {v : ℕ → W(s)} {u : W(s)}
    {U : ℕ → ℝ → ℂ} (hv : Tendsto v atTop (𝓝 u)) (hU : ∀ n, LineSobHasSpectrum s η (v n) (U n)) :
    ∃ V, LineSobHasSpectrum s η u V := by
  obtain ⟨ns, -, hns⟩ := (tendstoInMeasure_of_tendsto_Lp hv).exists_seq_tendsto_ae
  have hns' := (lineTwo_ac (F := F) 0 s).ae_le hns
  have hall : ∀ᵐ y ∂μ𝔽, ∀ i, (v (ns i) : C𝔽 → ℂ) y = star (η y : ℂ) * U (ns i) (L y) :=
    ae_all_iff.mpr fun i ↦ (hU (ns i)).2
  set V : ℝ → ℂ := fun τ ↦ limUnder atTop (fun i ↦ U (ns i) τ) with hVdef
  have hVm : Measurable V :=
    (StronglyMeasurable.limUnder fun i ↦ (hU (ns i)).1.stronglyMeasurable).measurable
  refine ⟨V, hVm, ?_⟩
  filter_upwards [hns', hall] with y h1 h2
  have h3 : Tendsto (fun i ↦ U (ns i) (L y)) atTop (𝓝 ((η y : ℂ) * (u : C𝔽 → ℂ) y)) := by
    refine (h1.const_mul (η y : ℂ)).congr fun i ↦ ?_
    rw [h2 i, ← mul_assoc, mul_comm (η y : ℂ), lineRow_star_mul_self, one_mul]
  have hV : V (L y) = (η y : ℂ) * (u : C𝔽 → ℂ) y := h3.limUnder_eq
  rw [hV, ← mul_assoc, lineRow_star_mul_self, one_mul]

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1). Two spectra
of one vector agree almost everywhere: `L` sends `μ𝔽` to `c • volume`. -/
theorem lineSob_hasSpectrum_unique {s : ℝ} {η : PontryaginDual C𝔽} {u : W(s)} {U V : ℝ → ℂ}
    (hU : LineSobHasSpectrum s η u U) (hV : LineSobHasSpectrum s η u V) : U =ᵐ[volume] V := by
  have hpres := lineRow_log_preserving (F := F)
  have hS : MeasurableSet {τ | U τ ≠ V τ} := (measurableSet_eq_fun hU.1 hV.1).compl
  have h0 : μ𝔽 (logIdeleClassNorm F ⁻¹' {τ | U τ ≠ V τ}) = 0 := by
    have : ∀ᵐ y ∂μ𝔽, U (L y) = V (L y) := by
      filter_upwards [hU.2, hV.2] with y h1 h2
      have h := h1.symm.trans h2
      have hs := lineRow_star_mul_self η y
      linear_combination (η y : ℂ) * h + (V (L y) - U (L y)) * hs
    exact ae_iff.mp this
  rw [hpres.measure_preimage hS.nullMeasurableSet] at h0
  have hc0 : (lineTwoScalar F : ℝ≥0∞) ≠ 0 := by
    have := lineTwoScalar_pos (F := F)
    exact_mod_cast this.ne'
  rw [Measure.smul_apply, ENNReal.smul_def, smul_eq_mul, mul_eq_zero] at h0
  rw [Filter.EventuallyEq, ae_iff]
  rcases h0 with h | h
  · exact absurd (by exact_mod_cast h) hc0
  · simpa using h

/-- Paper: Theorem 10.4.3.5(2), p. 472 (the isometric lifts at width zero and `2 < s ≤ 3`).
The representation lemma: the isometric lift `S_a x_j` of every basis vector has a spectrum for
the character of its type. It is the limit of Bessel combinations
(`lineSob_section_approx_le_three`), whose spectra are `lineSobProfile`, and spectra pass to
limits (`lineSob_hasSpectrum_of_tendsto`).
Reconstruction: The paper does not state this. It is step L1 of the Lean plan in round 2 of the
notes on #7406 (§3): the profile `ψ_j` of the lift is the transform of `c` times this spectrum. -/
theorem lineFrac_lift_hasSpectrum (a : ℝ) {s : ℝ} (hα : (0 : ℝ) ≤ 0) (hI : (-0 : ℝ) ≤ 0)
    (hs : (0 : ℝ) ≤ s) (hs2 : 2 < s) (hs3 : s ≤ 3)
    (χ : PontryaginDual C₁ → PontryaginDual C𝔽) (hχ : IsSpectralBasepointChoice χ)
    (x : SpectralStripJetIndex χ a 0 s → spectralSobolevQuotient F a hI hs)
    (f : SpectralStripJetIndex χ a 0 s → StrongDual ℂ (spectralSobolevQuotient F a hI hs))
    (hb : IsSpectralMarkushevichBasis x f ∧ ∀ j, spectralSobolevDualEmbedding F a hI hs (f j) =
      (spectralStripJet_memLp χ hα hs j).toLp
        (spectralZeroJet (χ j.val.1) j.val.2.1 j.val.2.2.1 j.val.2.2.2))
    (j : SpectralStripJetIndex χ a 0 s) :
    ∃ U, LineSobHasSpectrum s (χ j.val.1)
      ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x j)).val U := by
  set u := ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x j)).val with hu
  obtain ⟨vS, hvS, hSprof⟩ := lineSob_section_approx_le_three a hα hI hs χ hχ x f hb j
    (by linarith) hs3
  have hseq (n : ℕ) : ∃ S, ‖vS S - u‖ ≤ 1 / ((n : ℝ) + 1) := by
    obtain ⟨S, hS⟩ := (hvS.eventually
      (Metric.closedBall_mem_nhds u (by positivity : (0 : ℝ) < 1 / ((n : ℝ) + 1)))).exists
    have h := Metric.mem_closedBall.mp hS
    exact ⟨S, by rwa [dist_eq_norm] at h⟩
  choose Sn hSn using hseq
  have hvlim : Tendsto (fun n ↦ vS (Sn n)) atTop (𝓝 u) := tendsto_iff_norm_sub_tendsto_zero.mpr
    (squeeze_zero (fun n ↦ norm_nonneg _) hSn tendsto_one_div_add_atTop_nhds_zero_nat)
  have hrep (n : ℕ) : ∃ U, LineSobHasSpectrum s (χ j.val.1) (vS (Sn n)) U := by
    obtain ⟨T, -, c, -, hae⟩ := hSprof (Sn n)
    refine ⟨lineSobProfile s T c, ?_, hae⟩
    unfold lineSobProfile
    exact Finset.measurable_sum _ fun t _ ↦ by fun_prop
  choose U hU using hrep
  exact lineSob_hasSpectrum_of_tendsto hvlim hU

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1.2). The
second derivative of the weight `W(τ) = (1 + τ²)^{s/2}`:
`W''(τ) = s (1 + τ²)^{s/2 - 2} (1 + (s - 1) τ²)`. -/
def lineRowWeight (s τ : ℝ) : ℝ := s * (1 + τ ^ 2) ^ (s / 2 - 2) * (1 + (s - 1) * τ ^ 2)

open Classical in
/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1.2). The norm
of order `s/2 - 1` of a vector with a spectrum `U` for `η`: `(c ∫ |U|² (1 + τ²)^{s/2 - 1})^{1/2}`,
and `0` for a vector with no spectrum. -/
def lineSobLowNorm (s : ℝ) (η : PontryaginDual C𝔽) (u : W(s)) : ℝ :=
  if h : ∃ U, LineSobHasSpectrum s η u U then
    Real.sqrt ((lineTwoScalar F : ℝ) * ∫ τ, ‖h.choose τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 - 1))
  else 0

open Classical in
/-- Paper: Theorem 10.4.3.5(2), p. 472 (the rows of the open statement at width zero and
`2 < s ≤ 3`). The row factor `Φ` of a vector `u` with a spectrum `U` for `η`:
`Φ² = (c/2) ∫ |U|² W''`, with `W'' = lineRowWeight s`; it is `0` for a vector with no spectrum.
For the isometric lift `u = S_a x_j` of a basis vector of type `ω`, `lineRowFactor s (χ ω) u` is
the row factor `Φ_j` of the notes on #7406.
Reconstruction: The paper does not use this; it is the row factor of round 2 of the notes on
#7406 (§1.2, step 6, and §3, L1).
Deviation: The notes define `Φ_j` as the norm of the vector with profile `ξ ↦ (ξ - γ_j) ψ_j`.
Here it is defined by the commutator form `Φ_j² = ½ ∫ |ψ̂_j|² W''` of their identity (Φ1), which
is finite for every vector; the two agree by the orthogonality of the lift to the vector with
profile `(ξ - γ_j)² ψ_j` (notes, §1.1), which is not proved in this file. -/
def lineRowFactor (s : ℝ) (η : PontryaginDual C𝔽) (u : W(s)) : ℝ :=
  if h : ∃ U, LineSobHasSpectrum s η u U then
    Real.sqrt ((lineTwoScalar F : ℝ) / 2 * ∫ τ, ‖h.choose τ‖ ^ 2 * lineRowWeight s τ)
  else 0

/-- The weight of order `s/2` is integrable against `|U|²` for a spectrum `U`. -/
private theorem lineRow_integrable_weight {s : ℝ} {η : PontryaginDual C𝔽} {u : W(s)} {U : ℝ → ℂ}
    (hU : LineSobHasSpectrum s η u U) :
    Integrable (fun τ ↦ ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2)) := by
  have h := (lineSob_inner_eq_of_hasSpectrum hU hU).1
  refine h.norm.congr (ae_of_all _ fun τ ↦ ?_)
  have hp : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (s / 2) := by positivity
  simp only [norm_mul, norm_star, Complex.norm_real, Real.norm_of_nonneg hp]
  ring

/-- `(1 + τ²)^{s/2 - 1} ≤ (1 + τ²)^{s/2}`. -/
private theorem lineRow_rpow_le (s τ : ℝ) : (1 + τ ^ 2) ^ (s / 2 - 1) ≤ (1 + τ ^ 2) ^ (s / 2) :=
  Real.rpow_le_rpow_of_exponent_le (by nlinarith [sq_nonneg τ]) (by linarith)

/-- `(1 + τ²)^{s/2 - 1} = (1 + τ²)^{s/2 - 2} (1 + τ²)`. -/
private theorem lineRow_rpow_eq (s τ : ℝ) :
    (1 + τ ^ 2) ^ (s / 2 - 1) = (1 + τ ^ 2) ^ (s / 2 - 2) * (1 + τ ^ 2) := by
  have hp : (0 : ℝ) < 1 + τ ^ 2 := by positivity
  rw [show s / 2 - 1 = (s / 2 - 2) + 1 by ring, Real.rpow_add hp, Real.rpow_one]

/-- For `s ≥ 2`, `s (1 + τ²)^{s/2 - 1} ≤ W'' ≤ s (s - 1) (1 + τ²)^{s/2 - 1}`. -/
theorem lineRowWeight_bounds {s : ℝ} (hs : 2 ≤ s) (τ : ℝ) :
    s * (1 + τ ^ 2) ^ (s / 2 - 1) ≤ lineRowWeight s τ ∧
      lineRowWeight s τ ≤ s * (s - 1) * (1 + τ ^ 2) ^ (s / 2 - 1) := by
  have hp : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (s / 2 - 2) := by positivity
  have hτ := sq_nonneg τ
  rw [lineRow_rpow_eq, lineRowWeight]
  constructor
  · have : 1 + τ ^ 2 ≤ 1 + (s - 1) * τ ^ 2 := by nlinarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg (by linarith : (0 : ℝ) ≤ s) hp)
    linarith
  · have : 1 + (s - 1) * τ ^ 2 ≤ (s - 1) * (1 + τ ^ 2) := by nlinarith
    have := mul_le_mul_of_nonneg_left this (mul_nonneg (by linarith : (0 : ℝ) ≤ s) hp)
    nlinarith

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1.2). For any
spectrum `U` of `u`, `lineSobLowNorm s η u = (c ∫ |U|² (1 + τ²)^{s/2 - 1})^{1/2}`; the integrand
is integrable. -/
theorem lineSobLowNorm_eq {s : ℝ} {η : PontryaginDual C𝔽} {u : W(s)} {U : ℝ → ℂ}
    (hU : LineSobHasSpectrum s η u U) :
    Integrable (fun τ ↦ ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 - 1)) ∧
      lineSobLowNorm s η u =
        Real.sqrt ((lineTwoScalar F : ℝ) * ∫ τ, ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 - 1)) := by
  have hex : ∃ U, LineSobHasSpectrum s η u U := ⟨U, hU⟩
  have hi := lineRow_integrable_weight hU
  refine ⟨hi.mono' ((hU.1.norm.pow_const 2).mul (by fun_prop)).aestronglyMeasurable
    (ae_of_all _ fun τ ↦ ?_), ?_⟩
  · rw [Real.norm_of_nonneg (by positivity)]
    exact mul_le_mul_of_nonneg_left (lineRow_rpow_le s τ) (by positivity)
  · rw [lineSobLowNorm, dif_pos hex]
    congr 2
    refine integral_congr_ae ?_
    filter_upwards [lineSob_hasSpectrum_unique hex.choose_spec hU] with τ hτ
    rw [hτ]

/-- Reconstruction: The paper does not use this (round 2 of the notes on #7406, §1.2). For any
spectrum `U` of `u` and `s ≥ 2`, `lineRowFactor s η u = ((c/2) ∫ |U|² W'')^{1/2}`; the integrand is
integrable. -/
theorem lineRowFactor_eq {s : ℝ} (hs : 2 ≤ s) {η : PontryaginDual C𝔽} {u : W(s)} {U : ℝ → ℂ}
    (hU : LineSobHasSpectrum s η u U) :
    Integrable (fun τ ↦ ‖U τ‖ ^ 2 * lineRowWeight s τ) ∧
      lineRowFactor s η u =
        Real.sqrt ((lineTwoScalar F : ℝ) / 2 * ∫ τ, ‖U τ‖ ^ 2 * lineRowWeight s τ) := by
  have hex : ∃ U, LineSobHasSpectrum s η u U := ⟨U, hU⟩
  have hi := ((lineSobLowNorm_eq hU).1).const_mul (s * (s - 1))
  refine ⟨hi.mono' ?_ (ae_of_all _ fun τ ↦ ?_), ?_⟩
  · exact ((hU.1.norm.pow_const 2).mul (by unfold lineRowWeight; fun_prop)).aestronglyMeasurable
  · have hb := lineRowWeight_bounds hs τ
    have h0 : 0 ≤ lineRowWeight s τ := (by positivity : (0 : ℝ) ≤ s * (1 + τ ^ 2) ^ (s / 2 - 1)).trans hb.1
    rw [Real.norm_of_nonneg (mul_nonneg (sq_nonneg _) h0)]
    nlinarith [mul_le_mul_of_nonneg_left hb.2 (sq_nonneg ‖U τ‖)]
  · rw [lineRowFactor, dif_pos hex]
    congr 2
    refine integral_congr_ae ?_
    filter_upwards [lineSob_hasSpectrum_unique hex.choose_spec hU] with τ hτ
    rw [hτ]

/-- Paper: Theorem 10.4.3.5(2), p. 472 (the rows at width zero and `2 < s ≤ 3`). The two-sided
comparison of the row factor with the norm of order `σ - 1`, `σ = s/2 ≥ 1`:
`√σ ‖u‖_{σ-1} ≤ Φ ≤ √(σ (2σ - 1)) ‖u‖_{σ-1}`.
Reconstruction: The paper does not state this; it is step 6 of the moment lemma in round 2 of the
notes on #7406 (§1.2): `2σ (1 + τ²)^{σ-1} ≤ W'' ≤ 2σ (2σ - 1) (1 + τ²)^{σ-1}`. -/
theorem lineRowFactor_bounds {s : ℝ} (hs : 2 ≤ s) (η : PontryaginDual C𝔽) (u : W(s)) :
    Real.sqrt (s / 2) * lineSobLowNorm s η u ≤ lineRowFactor s η u ∧
      lineRowFactor s η u ≤ Real.sqrt (s / 2 * (s - 1)) * lineSobLowNorm s η u := by
  by_cases hex : ∃ U, LineSobHasSpectrum s η u U
  · obtain ⟨U, hU⟩ := hex
    obtain ⟨hi1, e1⟩ := lineSobLowNorm_eq hU
    obtain ⟨hi2, e2⟩ := lineRowFactor_eq hs hU
    have hc : (0 : ℝ) ≤ lineTwoScalar F := (lineTwoScalar_pos (F := F)).le
    set A := ∫ τ, ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 - 1)
    set B := ∫ τ, ‖U τ‖ ^ 2 * lineRowWeight s τ
    have hlo : s * A ≤ B := by
      rw [← integral_const_mul]
      refine integral_mono (hi1.const_mul s) hi2 fun τ ↦ ?_
      have := mul_le_mul_of_nonneg_left (lineRowWeight_bounds hs τ).1 (sq_nonneg ‖U τ‖)
      dsimp only
      linarith
    have hhi : B ≤ s * (s - 1) * A := by
      rw [← integral_const_mul]
      refine integral_mono hi2 (hi1.const_mul _) fun τ ↦ ?_
      have := mul_le_mul_of_nonneg_left (lineRowWeight_bounds hs τ).2 (sq_nonneg ‖U τ‖)
      dsimp only
      linarith
    rw [e1, e2, ← Real.sqrt_mul (by linarith), ← Real.sqrt_mul (by nlinarith)]
    constructor
    · exact Real.sqrt_le_sqrt (by nlinarith)
    · exact Real.sqrt_le_sqrt (by nlinarith)
  · simp [lineSobLowNorm, lineRowFactor, hex]

/-- Cauchy–Schwarz with split weights:
`∫ |U| |V| (1 + τ²)^{(a + b)/2} ≤ (∫ |U|² (1 + τ²)^a)^{1/2} (∫ |V|² (1 + τ²)^b)^{1/2}`. -/
private theorem lineRow_cauchySchwarz {U V : ℝ → ℂ} (hU : Measurable U) (hV : Measurable V)
    {a b : ℝ} (hA : Integrable (fun τ ↦ ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ a))
    (hB : Integrable (fun τ ↦ ‖V τ‖ ^ 2 * (1 + τ ^ 2) ^ b)) :
    ∫ τ, ‖U τ‖ * ‖V τ‖ * (1 + τ ^ 2) ^ ((a + b) / 2) ≤
      Real.sqrt (∫ τ, ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ a) *
        Real.sqrt (∫ τ, ‖V τ‖ ^ 2 * (1 + τ ^ 2) ^ b) := by
  set f : ℝ → ℝ := fun τ ↦ ‖U τ‖ * (1 + τ ^ 2) ^ (a / 2) with hf
  set g : ℝ → ℝ := fun τ ↦ ‖V τ‖ * (1 + τ ^ 2) ^ (b / 2) with hg
  have hsq (c : ℝ) (τ : ℝ) : ((1 + τ ^ 2) ^ (c / 2)) ^ 2 = (1 + τ ^ 2) ^ c := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  have hf2 (τ : ℝ) : f τ ^ 2 = ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ a := by
    simp only [hf, mul_pow, hsq]
  have hg2 (τ : ℝ) : g τ ^ 2 = ‖V τ‖ ^ 2 * (1 + τ ^ 2) ^ b := by
    simp only [hg, mul_pow, hsq]
  have hfg (τ : ℝ) : f τ * g τ = ‖U τ‖ * ‖V τ‖ * (1 + τ ^ 2) ^ ((a + b) / 2) := by
    simp only [hf, hg]
    rw [show (a + b) / 2 = a / 2 + b / 2 by ring, Real.rpow_add (by positivity)]
    ring
  have hfm : MemLp f 2 := by
    refine (memLp_two_iff_integrable_sq (by simp only [hf]; fun_prop)).2 ?_
    simp_rw [hf2]
    exact hA
  have hgm : MemLp g 2 := by
    refine (memLp_two_iff_integrable_sq (by simp only [hg]; fun_prop)).2 ?_
    simp_rw [hg2]
    exact hB
  have h := integral_mul_le_Lp_mul_Lq_of_nonneg (μ := volume) Real.HolderConjugate.two_two
    (ae_of_all _ fun τ ↦ show (0 : ℝ) ≤ ‖U τ‖ * (1 + τ ^ 2) ^ (a / 2) by positivity)
    (ae_of_all _ fun τ ↦ show (0 : ℝ) ≤ ‖V τ‖ * (1 + τ ^ 2) ^ (b / 2) by positivity)
    (by simpa using hfm) (by simpa using hgm)
  rw [show (∫ τ, ‖U τ‖ * ‖V τ‖ * (1 + τ ^ 2) ^ ((a + b) / 2)) = ∫ τ, f τ * g τ from
    integral_congr_ae (ae_of_all _ fun τ ↦ (hfg τ).symm)]
  refine h.trans (le_of_eq ?_)
  rw [Real.sqrt_eq_rpow, Real.sqrt_eq_rpow]
  congr 2
  · exact integral_congr_ae (ae_of_all _ fun τ ↦ by
      show f τ ^ (2 : ℝ) = _
      rw [Real.rpow_two, hf2])
  · exact integral_congr_ae (ae_of_all _ fun τ ↦ by
      show g τ ^ (2 : ℝ) = _
      rw [Real.rpow_two, hg2])

/-- The frequency-side identity at order `s + 2`: for an admissible profile `φ` at order
`2(2 + (s/2 - 1))`, `|U_φ|² (1 + τ²)^{s/2 + 1}` is integrable with integral
`(2π)⁻¹ fracEnergy 2 (s/2 - 1) φ` (`lintegral_weight_eq_fracEnergy` with `m = 2`). -/
theorem lineRow_angularInvFourier_two {s : ℝ} (hs2 : 2 < s) (hs4 : s < 4) {φ : ℝ → ℂ}
    (hφ : FracAdmissible 2 (s / 2 - 1) φ) :
    Integrable (fun τ ↦ ‖angularInvFourier φ τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1)) ∧
      ∫ τ, ‖angularInvFourier φ τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1) =
        (2 * Real.pi)⁻¹ * (fracEnergy 2 (s / 2 - 1) φ).toReal := by
  obtain ⟨hc, hi, hl, hE⟩ := hφ
  have hU : Measurable (angularInvFourier φ) := measurable_angularInvFourier hc.continuous.measurable
  have hG := lintegral_weight_eq_fracEnergy (m := 2) (δ := s / 2 - 1) (by linarith) (by linarith)
    hc hi hl
  have hexp : ((2 : ℕ) : ℝ) + (s / 2 - 1) = s / 2 + 1 := by push_cast; ring
  rw [hexp] at hG
  have hw : ∫⁻ τ, ENNReal.ofReal ((1 + τ ^ 2) ^ (s / 2 + 1)) * ‖angularInvFourier φ τ‖ₑ ^ 2 < ⊤ := by
    rw [hG]
    exact ENNReal.mul_lt_top ENNReal.ofReal_lt_top hE.lt_top
  have hpt (τ : ℝ) : ENNReal.ofReal (‖angularInvFourier φ τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1)) =
      ENNReal.ofReal ((1 + τ ^ 2) ^ (s / 2 + 1)) * ‖angularInvFourier φ τ‖ₑ ^ 2 := by
    rw [mul_comm, ENNReal.ofReal_mul (by positivity), ofReal_norm_sq_eq_enorm_sq]
  have hmeas : Measurable (fun τ : ℝ ↦ ‖angularInvFourier φ τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1)) :=
    (hU.norm.pow_const 2).mul (by fun_prop)
  refine ⟨⟨hmeas.aestronglyMeasurable, ?_⟩, ?_⟩
  · rw [hasFiniteIntegral_iff_ofReal (ae_of_all _ fun τ ↦ by positivity)]
    simp_rw [hpt]
    exact hw
  · rw [integral_eq_lintegral_of_nonneg_ae (ae_of_all _ fun τ ↦ by positivity)
      hmeas.aestronglyMeasurable]
    simp_rw [hpt]
    rw [hG, ENNReal.toReal_mul, ENNReal.toReal_ofReal (by positivity)]

/-- A vector with profile `φ` has spectrum `c⁻¹ angularInvFourier φ` when `φ` is continuous. -/
theorem lineSob_hasSpectrum_of_hasProfile {s : ℝ} {η : PontryaginDual C𝔽} {w : W(s)}
    {φ : ℝ → ℂ} (hφ : Continuous φ) (hw : LineSobHasProfile s η w φ) :
    LineSobHasSpectrum s η w (lineFourLogProfile F φ) :=
  ⟨measurable_const.mul (measurable_angularInvFourier hφ.measurable), hw⟩

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s ≤ 3`). Duality on the frequency side:
for a vector `v` with a spectrum and a vector `w` with an admissible profile `φ` at order `s + 2`,
`|⟪v, w⟫| ≤ ‖v‖_{s/2-1} ‖w‖_{s/2+1}`, where `‖w‖²_{s/2+1} = (2π c)⁻¹ fracEnergy 2 (s/2 - 1) φ`.
Reconstruction: The paper does not state this; it is step 1 of the proof of the first-moment
lemma in the notes on #7406 (report, §2.1): Cauchy–Schwarz with the weights
`(1 + τ²)^{(σ ∓ 1)/2}`. -/
theorem lineSob_inner_le_lowNorm_mul {s : ℝ} (hs2 : 2 < s) (hs4 : s < 4)
    {η : PontryaginDual C𝔽} {v w : W(s)} {U : ℝ → ℂ} {φ : ℝ → ℂ}
    (hv : LineSobHasSpectrum s η v U) (hφ : FracAdmissible 2 (s / 2 - 1) φ)
    (hw : LineSobHasProfile s η w φ) :
    ‖⟪v, w⟫_ℂ‖ ≤ lineSobLowNorm s η v *
      Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * (fracEnergy 2 (s / 2 - 1) φ).toReal) := by
  have hc : 0 < (lineTwoScalar F : ℝ) := lineTwoScalar_pos
  set V := lineFourLogProfile F φ with hVdef
  have hV : LineSobHasSpectrum s η w V := lineSob_hasSpectrum_of_hasProfile hφ.1.continuous hw
  obtain ⟨hint, heq⟩ := lineSob_inner_eq_of_hasSpectrum hv hV
  obtain ⟨hA, hlow⟩ := lineSobLowNorm_eq hv
  obtain ⟨hB0, hBe⟩ := lineRow_angularInvFourier_two hs2 hs4 hφ
  have hVn (τ : ℝ) : ‖V τ‖ = (lineTwoScalar F : ℝ)⁻¹ * ‖angularInvFourier φ τ‖ := by
    rw [hVdef, lineFourLogProfile, norm_mul, Complex.norm_real,
      Real.norm_of_nonneg (inv_nonneg.mpr hc.le)]
  have hB : Integrable (fun τ ↦ ‖V τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1)) := by
    have := hB0.const_mul (((lineTwoScalar F : ℝ)⁻¹) ^ 2)
    refine this.congr (ae_of_all _ fun τ ↦ ?_)
    dsimp only
    rw [hVn, mul_pow]
    ring
  have hBv : ∫ τ, ‖V τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 + 1) =
      ((lineTwoScalar F : ℝ)⁻¹) ^ 2 * ((2 * Real.pi)⁻¹ * (fracEnergy 2 (s / 2 - 1) φ).toReal) := by
    rw [← hBe, ← integral_const_mul]
    refine integral_congr_ae (ae_of_all _ fun τ ↦ ?_)
    dsimp only
    rw [hVn, mul_pow]
    ring
  have hCS := lineRow_cauchySchwarz hv.1 hV.1 hA hB
  have hexp : ((s / 2 - 1) + (s / 2 + 1)) / 2 = s / 2 := by ring
  rw [hexp] at hCS
  have hnorm : ‖∫ τ, star (U τ) * V τ * (((1 + τ ^ 2) ^ (s / 2) : ℝ) : ℂ)‖ ≤
      ∫ τ, ‖U τ‖ * ‖V τ‖ * (1 + τ ^ 2) ^ (s / 2) := by
    refine (norm_integral_le_integral_norm _).trans (le_of_eq ?_)
    refine integral_congr_ae (ae_of_all _ fun τ ↦ ?_)
    have hp : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (s / 2) := by positivity
    simp only [norm_mul, norm_star, Complex.norm_real, Real.norm_of_nonneg hp]
  rw [hBv] at hCS
  rw [heq, norm_mul, Complex.norm_real, Real.norm_of_nonneg hc.le, hlow]
  set A := ∫ τ, ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2 - 1)
  set E := (fracEnergy 2 (s / 2 - 1) φ).toReal
  have hA0 : 0 ≤ A := integral_nonneg fun τ ↦ by positivity
  have hE0 : 0 ≤ E := ENNReal.toReal_nonneg
  calc (lineTwoScalar F : ℝ) * ‖∫ τ, star (U τ) * V τ * (((1 + τ ^ 2) ^ (s / 2) : ℝ) : ℂ)‖ ≤
        (lineTwoScalar F : ℝ) * (Real.sqrt A *
          Real.sqrt (((lineTwoScalar F : ℝ)⁻¹) ^ 2 * ((2 * Real.pi)⁻¹ * E))) :=
        mul_le_mul_of_nonneg_left (hnorm.trans hCS) hc.le
    _ = Real.sqrt ((lineTwoScalar F : ℝ) ^ 2 *
          (A * (((lineTwoScalar F : ℝ)⁻¹) ^ 2 * ((2 * Real.pi)⁻¹ * E)))) := by
        rw [Real.sqrt_mul (sq_nonneg (lineTwoScalar F : ℝ)), Real.sqrt_sq hc.le, Real.sqrt_mul hA0]
    _ = Real.sqrt ((lineTwoScalar F : ℝ) * A *
          ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * E)) := by
        congr 1
        field_simp
    _ = Real.sqrt ((lineTwoScalar F : ℝ) * A) *
          Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * E) :=
        Real.sqrt_mul (by positivity) _

end RowFactor

end RiemannMasullo
