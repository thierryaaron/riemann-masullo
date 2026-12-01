import RiemannMasullo.Ch12_TraceGeometric.Sec5
import RiemannMasullo.Ch01_Introduction.Sec4
import RiemannMasullo.ForMathlib.Analysis.Complex.ExpSumUniqueness

set_option maxSynthPendingDepth 3

open MeasureTheory NumberField Set IsDedekindDomain
open scoped NNReal

namespace RiemannMasullo

set_option quotPrecheck false

attribute [local instance] instIdeleClassMeasurableSpaceSec1 instIdeleClassBorelSpaceSec1
  instIdeleClassT2Sec1 instIdeleClassLocallyCompactSec1 instIdeleClassSecondCountableSec1
  instIdeleClassHaarMeasureSec1 instFiniteCompletionUnitsLocallyCompactSec4b

section
variable {F : Type*} [Field F] [NumberField F]

local notation "V" => HeightOneSpectrum (𝓞 F)
local notation "C𝔽" => IdeleClassGroup (𝓞 F) F
local notation "μ𝔽" => ideleClassTamagawaMeasure F
local notation "m𝔽" => (continuousIdeleClassNorm F : C𝔽 →ₜ* ℝ≥0ˣ)
local notation "hm𝔽" => (⟨isProperMap_ideleClassNorm F, ideleClassNorm_ne_one (F := F)⟩ :
  IsModulation m𝔽)
local notation "M(" φ ", " c ")" =>
  modulatedFourierMellin m𝔽 univ hm𝔽 μ𝔽 (φ : BruhatCompactSupport C𝔽).val c
local notation "twist(" χ ", " s ")" => ideleClassNormTwist (F := F) χ s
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
    lcaConvolution μ𝔽 (g : BruhatCompactSupport C𝔽).val (fun y ↦ star (g.val y⁻¹)) x)

/-- C1 statement shape: Weil positivity of the local terms ↔ the critical-line statement. -/
theorem scope_weilPositivity_iff_criticalLine :
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 := by
  sorry

/-- C1, Weil's local form: tests whose Mellin transform vanishes at the pole parameter. -/
theorem scope_weilLocalPositivity_iff_criticalLine :
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) → M(g, twist(1, -1 / 2)) = 0 →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (-(classVolume * ((∑ w : InfinitePlace F, infiniteConnesWeilPrincipalValue w (a w)) +
            ∑' v : V, finiteTerm(v, b v)))).re) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2 := by
  sorry

end

section Rat
local notation "Cℚ" => IdeleClassGroup (𝓞 ℚ) ℚ
local notation "μℚ" => ideleClassTamagawaMeasure ℚ
local notation "mℚ" => (continuousIdeleClassNorm ℚ : Cℚ →ₜ* ℝ≥0ˣ)
local notation "hmℚ" => (⟨isProperMap_ideleClassNorm ℚ, ideleClassNorm_ne_one (F := ℚ)⟩ :
  IsModulation mℚ)
local notation "Mℚ(" φ ", " c ")" =>
  modulatedFourierMellin mℚ univ hmℚ μℚ (φ : BruhatCompactSupport Cℚ).val c

/-- C2 statement shape (Burnol's small window, poles included). -/
theorem scope_burnol_smallWindow :
    ∃ c : ℝ, 1 < c ∧ ∀ (h : ℝ → ℂ), ContDiff ℝ (⊤ : ℕ∞) h →
      tsupport h ⊆ Icc (-Real.log c) (Real.log c) →
      ∀ g f : BruhatCompactSupport Cℚ,
        (∀ x, g.val x = h (Real.log ((ideleClassNorm ℚ x : ℝ≥0) : ℝ))) →
        (∀ x, f.val x = lcaConvolution μℚ g.val (fun y ↦ star (g.val y⁻¹)) x) →
        ∀ (a : (w : InfinitePlace ℚ) → BruhatCompactSupport w.Completionˣ)
          (b : (v : HeightOneSpectrum (𝓞 ℚ)) → BruhatCompactSupport (v.adicCompletion ℚ)ˣ),
          (∀ (w : InfinitePlace ℚ) (u : w.Completionˣ),
            (a w).val u = f.val (IdeleClassGroup.ofCompletion (𝓞 ℚ) ℚ w u)) →
          (∀ (v : HeightOneSpectrum (𝓞 ℚ)) (u : (v.adicCompletion ℚ)ˣ),
            (b v).val u = f.val (IdeleClassGroup.ofAdicCompletion (𝓞 ℚ) ℚ v u)) →
          0 ≤ (Mℚ(f, ideleClassNormTwist (F := ℚ) 1 (1 / 2)) +
                Mℚ(f, ideleClassNormTwist (F := ℚ) 1 (-1 / 2)) -
            (((normOneIdeleClassTamagawaMeasure ℚ) univ).toReal : ℂ) *
              ((∑ w : InfinitePlace ℚ, infiniteConnesWeilPrincipalValue w (a w)) +
                ∑' v : HeightOneSpectrum (𝓞 ℚ),
                  ((Real.log (v.asIdeal.absNorm : ℝ) /
                    (finiteLocalMultiplicativeTamagawaMeasure ℚ v
                      ((HeightOneSpectrum.adicCompletionIntegers ℚ v).units : Set _)).toReal : ℝ) : ℂ) *
                    finiteConnesWeilPrincipalValue v 1 (b v))).re := by
  sorry
end Rat

#check @traceFormula_of_half_le
#check @hasSum_exteriorZeros_iff_isEmpty
#check @introTrace_cofinal_exterior_cancellation_iff_critical_line
#check @bruhatRegularizedAction_convolution
#check @exists_characterNormTest
#check @normTest_mellin
#check @grh_shift_integral
#check @eq_zero_of_hasSum_exp_eq_zero
#check @realHeckeArchimedean_mellinLogDeriv
#check @idelicExplicitFormula_infiniteMatching_realLocal
#check @finiteConnesWeilPrincipalValue_eq_finitePart
#check @idelicExplicitFormula
#check @heckeL_zero_re_eq_half

end RiemannMasullo
