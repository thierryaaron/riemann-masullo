module

public import Mathlib.Analysis.Complex.Exponential
public import Mathlib.Topology.Algebra.InfiniteSum.Defs

import Mathlib.Analysis.Calculus.ParametricIntegral
import Mathlib.Analysis.Complex.LocallyUniformLimit
import Mathlib.Analysis.Normed.Group.FunctionSeries
import Mathlib.Analysis.Normed.Module.Connected
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals
import Mathlib.LinearAlgebra.Complex.FiniteDimensional

/-! # Bounded exponential sums on a half-line

Let the frequencies `v i` have no accumulation point in `ℂ` and real parts at most `1/2`, and
let the coefficients `b i` be summable. If `∑ i, b i * exp (v i * y)` stays bounded for `y ≥ 0`,
then for every `v₀` with positive real part the coefficients with frequency `v₀` sum to zero.

This strengthens `eq_zero_of_hasSum_exp_eq_zero` (`ExpSumUniqueness.lean`), where the sum vanishes
for `y ≥ 0`. The proof is the same up to one step. The Laplace transform `L` of the sum is
holomorphic and bounded by `B / Re z` on `Re z > 0`, and equals the resolvent sum
`R z = ∑ i, b i / (z - v i)` for `Re z > 1/2`. The identity theorem, on the right half-plane with
the frequencies removed, gives `L = R` there. Near a frequency `v₀` with `Re v₀ > 0`, `R` has the
polar part `(∑_{v i = v₀} b i) / (z - v₀)` while `L` stays bounded, so that coefficient vanishes.
-/

public section

open Filter Topology Set MeasureTheory

namespace RiemannMasullo

/-- A set without accumulation points in `ℂ` is closed and countable.
Copied from the private `expSum_range_closed_countable` of `ExpSumUniqueness.lean`. -/
private theorem expSumB_range_closed_countable {ι : Type*} (w : ι → ℂ)
    (hdisc : ∀ z : ℂ, ∀ᶠ u in 𝓝[≠] z, u ∉ Set.range w) :
    IsClosed (range w) ∧ (range w).Countable := by
  have h : IsClosed (range w) ∧ IsDiscrete (range w) :=
    isClosed_and_discrete_iff.2 fun x => Filter.disjoint_principal_right.2 (hdisc x)
  exact ⟨h.1, h.1.isLindelof.countable_of_isDiscrete h.2⟩

private theorem expSumB_norm_div_le {a x : ℂ} {ρ : ℝ} (hρ : 0 < ρ) (hx : ρ ≤ ‖x‖) :
    ‖a / x‖ ≤ ‖a‖ * (1 / ρ) := by
  rw [norm_div, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_left (by rw [one_div]; exact inv_anti₀ hρ hx) (norm_nonneg _)

private theorem expSumB_aux_dist {x z w : ℂ} {r : ℝ} (h1 : dist x z < r / 2)
    (h2 : r ≤ dist w z) : r / 2 ≤ ‖x - w‖ := by
  rw [← dist_eq_norm]
  have := dist_triangle w x z
  rw [dist_comm w x] at this
  linarith

/-- The resolvent sum is holomorphic off the (closed) range of the frequencies.
Copied from the private `expSum_resolvent_differentiableOn` of `ExpSumUniqueness.lean`. -/
private theorem expSumB_resolvent_differentiableOn {ι : Type*} (w b : ι → ℂ) (hb : Summable b)
    (hcl : IsClosed (range w)) :
    DifferentiableOn ℂ (fun z => ∑' i, b i / (z - w i)) (range w)ᶜ := by
  intro z hz
  obtain ⟨r, hr, hball⟩ := Metric.isOpen_iff.1 hcl.isOpen_compl z hz
  have hfar : ∀ i, r ≤ dist (w i) z := fun i => by
    by_contra hcon
    exact hball (Metric.mem_ball.2 (not_le.1 hcon)) ⟨i, rfl⟩
  have hd : DifferentiableOn ℂ (fun z => ∑' i, b i / (z - w i)) (Metric.ball z (r / 2)) := by
    refine Complex.differentiableOn_tsum_of_summable_norm
      (F := fun i x => b i / (x - w i)) (u := fun i => ‖b i‖ * (1 / (r / 2)))
      (hb.norm.mul_right _) (fun i => ?_) Metric.isOpen_ball (fun i x hx => ?_)
    · have hne : ∀ x ∈ Metric.ball z (r / 2), x - w i ≠ 0 := fun x hx h0 => by
        have := expSumB_aux_dist (Metric.mem_ball.1 hx) (hfar i)
        rw [h0, norm_zero] at this
        linarith
      exact (differentiableOn_const (b i)).div (differentiableOn_id.sub_const (w i)) hne
    · exact expSumB_norm_div_le (by linarith) (expSumB_aux_dist (Metric.mem_ball.1 hx) (hfar i))
  exact (hd.differentiableAt (Metric.ball_mem_nhds z (by linarith))).differentiableWithinAt

private theorem expSumB_norm_exp_le {v : ℂ} (hv : v.re ≤ 1 / 2) {y : ℝ} (hy : 0 ≤ y) :
    ‖Complex.exp (v * y)‖ ≤ Real.exp (y / 2) := by
  rw [Complex.norm_exp]
  apply Real.exp_le_exp.2
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero]
  nlinarith

/-- The exponential sum is continuous on the open half-line. -/
private theorem expSumB_continuousOn {ι : Type*} (v b : ι → ℂ) (hre : ∀ i, (v i).re ≤ 1 / 2)
    (hb : Summable b) :
    ContinuousOn (fun y : ℝ => ∑' i, b i * Complex.exp (v i * y)) (Ioi 0) := by
  intro y₀ hy₀
  have hT : ContinuousOn (fun y : ℝ => ∑' i, b i * Complex.exp (v i * y)) (Icc 0 (y₀ + 1)) := by
    refine continuousOn_tsum (u := fun i => ‖b i‖ * Real.exp ((y₀ + 1) / 2))
      (fun i => by fun_prop) (hb.norm.mul_right _) (fun i y hy => ?_)
    rw [norm_mul]
    gcongr
    exact (expSumB_norm_exp_le (hre i) hy.1).trans
      (Real.exp_le_exp.2 (by linarith [hy.2]))
  have hmem : Icc 0 (y₀ + 1) ∈ 𝓝 y₀ :=
    Icc_mem_nhds (by simpa using hy₀) (by linarith)
  exact ((hT.continuousAt hmem).continuousWithinAt)

/-- Laplace transform step: for `Re z > 1/2` the Laplace transform of the exponential sum is the
resolvent sum. -/
private theorem expSumB_laplace_eq_resolvent {ι : Type*} [Countable ι] (v b : ι → ℂ)
    (hre : ∀ i, (v i).re ≤ 1 / 2) (hb : Summable b) (z : ℂ) (hz : 1 / 2 < z.re) :
    ∫ y in Ioi (0:ℝ), (∑' i, b i * Complex.exp (v i * y)) * Complex.exp (-(z * y)) =
      ∑' i, b i / (z - v i) := by
  set F : ι → ℝ → ℂ := fun i y => b i * Complex.exp ((v i - z) * y) with hF
  have hlt : ∀ i, (v i - z).re < 0 := fun i => by simp; linarith [hre i]
  have hint : ∀ i, Integrable (F i) (volume.restrict (Ioi 0)) := fun i =>
    (integrableOn_exp_mul_complex_Ioi (hlt i) 0).const_mul (b i)
  have hval : ∀ i, ∫ y in Ioi (0:ℝ), F i y = b i / (z - v i) := by
    intro i
    simp only [F]
    rw [integral_const_mul, integral_exp_mul_complex_Ioi (hlt i)]
    have h1 : v i - z ≠ 0 := fun h0 => by have := hlt i; rw [h0] at this; simp at this
    have h2 : z - v i ≠ 0 := fun h0 => h1 (by rw [← neg_sub, h0, neg_zero])
    field_simp
    simp only [Complex.ofReal_zero, mul_zero, Complex.exp_zero]
    ring
  have hnorm : ∀ i, ∫ y in Ioi (0:ℝ), ‖F i y‖ = ‖b i‖ * (1 / (z.re - (v i).re)) := by
    intro i
    have : ∀ y : ℝ, ‖F i y‖ = ‖b i‖ * Real.exp ((v i - z).re * y) := by
      intro y; simp [F, Complex.norm_exp]
    simp_rw [this]
    rw [integral_const_mul, integral_exp_mul_Ioi (hlt i)]
    congr 1
    simp only [mul_zero, Real.exp_zero, Complex.sub_re]
    rw [neg_div, ← div_neg, neg_sub]
  have hsum : Summable fun i => ∫ y in Ioi (0:ℝ), ‖F i y‖ := by
    simp_rw [hnorm]
    refine (hb.norm.mul_right (1 / (z.re - 1 / 2))).of_nonneg_of_le (fun i => ?_) (fun i => ?_)
    · have := hre i
      exact mul_nonneg (norm_nonneg _) (by rw [one_div]; exact inv_nonneg.2 (by linarith))
    · have := hre i
      gcongr
  have key := integral_tsum_of_summable_integral_norm hint hsum
  simp_rw [hval] at key
  rw [key]
  refine setIntegral_congr_fun measurableSet_Ioi fun y _ => ?_
  rw [← tsum_mul_right]
  congr 1
  funext i
  simp only [F, sub_eq_add_neg, add_mul, Complex.exp_add, neg_mul]
  ring

/-- The Laplace transform of a function bounded by `B` on the half-line, continuous there, is
holomorphic on the right half-plane and bounded by `B / Re z`. -/
private theorem laplace_differentiableOn_of_bounded (E : ℝ → ℂ) (hE : ContinuousOn E (Ioi 0))
    (B : ℝ) (hB : ∀ y : ℝ, 0 < y → ‖E y‖ ≤ B) :
    DifferentiableOn ℂ (fun z : ℂ => ∫ y in Ioi (0:ℝ), E y * Complex.exp (-(z * y)))
      {z | 0 < z.re} ∧
    ∀ z : ℂ, 0 < z.re → ‖∫ y in Ioi (0:ℝ), E y * Complex.exp (-(z * y))‖ ≤ B / z.re := by
  have hmeasE : AEStronglyMeasurable E (volume.restrict (Ioi 0)) :=
    hE.aestronglyMeasurable measurableSet_Ioi
  have hnormexp : ∀ (z : ℂ) (y : ℝ), ‖Complex.exp (-(z * y))‖ = Real.exp (-z.re * y) := by
    intro z y
    rw [Complex.norm_exp]
    simp
  have hint : ∀ z : ℂ, 0 < z.re →
      Integrable (fun y : ℝ => E y * Complex.exp (-(z * y))) (volume.restrict (Ioi 0)) := by
    intro z hz
    refine Integrable.mono' ((integrableOn_exp_mul_Ioi (neg_lt_zero.2 hz) 0).const_mul B)
      (hmeasE.mul (by fun_prop)) ?_
    filter_upwards [ae_restrict_mem measurableSet_Ioi] with y hy
    rw [norm_mul, hnormexp]
    exact mul_le_mul_of_nonneg_right (hB y hy) (Real.exp_pos _).le
  constructor
  · intro z₀ hz₀
    have hσ : 0 < z₀.re := hz₀
    set σ := z₀.re with hσdef
    refine (hasDerivAt_integral_of_dominated_loc_of_deriv_le
      (F := fun z y => E y * Complex.exp (-(z * y)))
      (F' := fun z y => E y * (-(y : ℂ) * Complex.exp (-(z * y))))
      (bound := fun y => B * (y * Real.exp (-(σ / 2) * y)))
      (Metric.ball_mem_nhds z₀ (half_pos hσ)) ?_ (hint z₀ hσ) ?_ ?_ ?_ ?_).2.differentiableAt
      |>.differentiableWithinAt
    · exact Filter.Eventually.of_forall fun z => hmeasE.mul (by fun_prop)
    · exact hmeasE.mul (by fun_prop)
    · filter_upwards [ae_restrict_mem measurableSet_Ioi] with y hy z hz
      have hy' : (0 : ℝ) < y := hy
      have hre : σ / 2 < z.re := by
        have h1 : ‖z - z₀‖ < σ / 2 := by simpa [dist_eq_norm] using Metric.mem_ball.1 hz
        have h2 := Complex.abs_re_le_norm (z - z₀)
        rw [Complex.sub_re] at h2
        have := (abs_le.1 h2).1
        linarith
      rw [norm_mul, norm_mul, norm_neg, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hy',
        hnormexp]
      have hexp : Real.exp (-z.re * y) ≤ Real.exp (-(σ / 2) * y) :=
        Real.exp_le_exp.2 (by nlinarith)
      have hEy := hB y hy'
      have hB0 : 0 ≤ B := (norm_nonneg _).trans hEy
      exact mul_le_mul hEy (mul_le_mul_of_nonneg_left hexp hy'.le) (by positivity) hB0
    · have h := integrableOn_rpow_mul_exp_neg_mul_rpow (s := 1) (p := 1) (b := σ / 2)
        (by norm_num) (by norm_num) (half_pos hσ)
      refine (h.congr_fun (fun y hy => ?_) measurableSet_Ioi).const_mul B
      simp only [Real.rpow_one, neg_mul]
    · filter_upwards with y z _
      have h1 : HasDerivAt (fun z : ℂ => -(z * y)) (-(y : ℂ)) z := by
        have := ((hasDerivAt_id z).mul_const (y : ℂ)).neg
        simp only [id, one_mul] at this
        exact this
      have h2 := (h1.cexp).const_mul (E y)
      simpa [mul_comm, mul_left_comm, mul_assoc] using h2
  · intro z hz
    calc ‖∫ y in Ioi (0:ℝ), E y * Complex.exp (-(z * y))‖
        ≤ ∫ y in Ioi (0:ℝ), B * Real.exp (-z.re * y) := by
          refine norm_integral_le_of_norm_le
            ((integrableOn_exp_mul_Ioi (neg_lt_zero.2 hz) 0).const_mul B) ?_
          filter_upwards [ae_restrict_mem measurableSet_Ioi] with y hy
          rw [norm_mul, hnormexp]
          exact mul_le_mul_of_nonneg_right (hB y hy) (Real.exp_pos _).le
      _ = B / z.re := by
          rw [integral_const_mul, integral_exp_mul_Ioi (neg_lt_zero.2 hz)]
          simp only [mul_zero, Real.exp_zero]
          field_simp

/-- The right half-plane minus a countable set is preconnected: it is the image of the plane
minus a countable set under the homeomorphism `x + iy ↦ eˣ + iy`. -/
private theorem isPreconnected_rightHalfPlane_diff_countable {S : Set ℂ} (hS : S.Countable) :
    IsPreconnected ({z : ℂ | 0 < z.re} \ S) := by
  let f : ℂ → ℂ := fun z => (Real.exp z.re : ℂ) + z.im * Complex.I
  have hf : Continuous f := by fun_prop
  have hre : ∀ z, (f z).re = Real.exp z.re := fun z => by
    simp only [f, Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im]
    ring
  have him : ∀ z, (f z).im = z.im := fun z => by simp [f]
  have hinj : Function.Injective f := by
    intro a b hab
    apply Complex.ext
    · have := congrArg Complex.re hab
      rw [hre, hre] at this
      exact Real.exp_injective this
    · have := congrArg Complex.im hab
      rwa [him, him] at this
  have hT : (f ⁻¹' S).Countable := hS.preimage hinj
  have hconn := (hT.isConnected_compl_of_one_lt_rank
    (by simp [Complex.rank_real_complex])).isPreconnected
  have himage : f '' (f ⁻¹' S)ᶜ = {z : ℂ | 0 < z.re} \ S := by
    ext z
    constructor
    · rintro ⟨x, hx, rfl⟩
      exact ⟨show 0 < (f x).re by rw [hre]; exact Real.exp_pos _, hx⟩
    · rintro ⟨hz, hzS⟩
      refine ⟨(Real.log z.re : ℂ) + z.im * Complex.I, ?_, ?_⟩
      · have : f ((Real.log z.re : ℂ) + z.im * Complex.I) = z := by
          apply Complex.ext
          · rw [hre]; simp [Real.exp_log (show (0:ℝ) < z.re from hz)]
          · rw [him]; simp
        simp only [mem_compl_iff, mem_preimage, this]
        exact hzS
      · apply Complex.ext
        · rw [hre]; simp [Real.exp_log (show (0:ℝ) < z.re from hz)]
        · rw [him]; simp
  rw [← himage]
  exact hconn.image f hf.continuousOn

/-- Bounded exponential sums on a half-line. Let the frequencies `v i` have no accumulation point
in `ℂ` and satisfy `Re (v i) ≤ 1/2`, and let the coefficients `b` be summable. If
`‖∑ i, b i * exp (v i * y)‖ ≤ B` for every `y ≥ 0`, then for every `v₀` with `Re v₀ > 0` the
coefficients with frequency `v₀` sum to zero. The frequencies need not be distinct.

Not a statement of the paper: a general lemma for the converse of Weil's positivity criterion in
`Ch13_ZerosHecke/Sec_WeilCriterion_Isolated.lean`. It strengthens
`eq_zero_of_hasSum_exp_eq_zero`, whose sum vanishes for `y ≥ 0`. -/
theorem tsum_fibre_eq_zero_of_bounded_expSum {ι : Type*} [Countable ι] (v b : ι → ℂ)
    (hdisc : ∀ z : ℂ, ∀ᶠ u in 𝓝[≠] z, u ∉ Set.range v)
    (hre : ∀ i, (v i).re ≤ 1 / 2) (hb : Summable b) (B : ℝ)
    (h : ∀ y : ℝ, 0 ≤ y → ‖∑' i, b i * Complex.exp (v i * y)‖ ≤ B)
    (v₀ : ℂ) (hv₀ : 0 < v₀.re) :
    ∑' i, {i | v i = v₀}.indicator b i = 0 := by
  classical
  obtain ⟨hcl, hcount⟩ := expSumB_range_closed_countable v hdisc
  set E : ℝ → ℂ := fun y => ∑' i, b i * Complex.exp (v i * y) with hE
  set L : ℂ → ℂ := fun z => ∫ y in Ioi (0:ℝ), E y * Complex.exp (-(z * y)) with hL
  set R : ℂ → ℂ := fun z => ∑' i, b i / (z - v i) with hR
  obtain ⟨hLd, hLb⟩ := laplace_differentiableOn_of_bounded E (expSumB_continuousOn v b hre hb) B
    (fun y hy => h y hy.le)
  have hB0 : 0 ≤ B := (norm_nonneg _).trans (h 0 le_rfl)
  set U : Set ℂ := {z : ℂ | 0 < z.re} \ range v with hU
  have hopenH : IsOpen {z : ℂ | 0 < z.re} := isOpen_lt continuous_const Complex.continuous_re
  have hUo : IsOpen U := hopenH.sdiff hcl
  have hUc : IsPreconnected U := isPreconnected_rightHalfPlane_diff_countable hcount
  have hLa : AnalyticOnNhd ℂ L U :=
    (hLd.mono sdiff_subset).analyticOnNhd hUo
  have hRa : AnalyticOnNhd ℂ R U :=
    ((expSumB_resolvent_differentiableOn v b hb hcl).mono
      (fun z (hz : z ∈ U) => hz.2)).analyticOnNhd hUo
  have h1 : (1 : ℂ) ∈ U := by
    refine ⟨by simp, ?_⟩
    rintro ⟨i, hi⟩
    have := hre i
    rw [hi] at this
    norm_num at this
  have hev : L =ᶠ[𝓝 (1 : ℂ)] R := by
    have hopen : IsOpen {z : ℂ | 1 / 2 < z.re} := isOpen_lt continuous_const Complex.continuous_re
    filter_upwards [hopen.mem_nhds (by norm_num : (1 : ℂ) ∈ {z : ℂ | 1 / 2 < z.re})] with z hz
    exact expSumB_laplace_eq_resolvent v b hre hb z hz
  have hLR : EqOn L R U := hLa.eqOn_of_preconnected_of_eventuallyEq hRa hUc h1 hev
  -- the polar part at `v₀`
  set S₀ := ∑' i, {i | v i = v₀}.indicator b i with hS₀
  obtain ⟨ε, hε, hεball⟩ := Metric.eventually_nhds_iff.1
    (eventually_nhdsWithin_iff.1 (hdisc v₀))
  have hfar : ∀ i, v i ≠ v₀ → ε ≤ dist (v i) v₀ := fun i hi => by
    by_contra hcon
    exact hεball (not_le.1 hcon) hi ⟨i, rfl⟩
  set C := (∑' i, ‖b i‖) * (1 / (ε / 2)) + B / v₀.re with hC
  have hbound : ∀ δ : ℝ, δ ∈ Ioo 0 (ε / 2) → ‖S₀‖ ≤ δ * C := by
    rintro δ ⟨hδ0, hδε⟩
    set z : ℂ := v₀ + δ with hz
    have hzw : z - v₀ = δ := by rw [hz]; ring
    have hdist : dist z v₀ = δ := by
      rw [dist_eq_norm, hzw, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hδ0]
    have hzre : v₀.re < z.re := by simp [hz, hδ0]
    have hzU : z ∈ U := by
      refine ⟨show 0 < z.re by linarith, ?_⟩
      exact hεball (by rw [hdist]; linarith) (fun h0 => by
        rw [h0, dist_self] at hdist; linarith)
    have hRz : ‖R z‖ ≤ B / v₀.re := by
      rw [← hLR hzU]
      refine (hLb z (by linarith)).trans ?_
      exact div_le_div_of_nonneg_left hB0 hv₀ hzre.le
    have hfar' : ∀ i, v i ≠ v₀ → ε / 2 ≤ ‖z - v i‖ := fun i hi =>
      expSumB_aux_dist (x := z) (z := v₀) (w := v i) (r := ε) (by rw [hdist]; linarith)
        (hfar i hi)
    set T := {i | v i = v₀} with hTdef
    have hsummT : Summable fun i => Tᶜ.indicator (fun i => b i / (z - v i)) i := by
      refine Summable.of_norm_bounded (g := fun i => ‖b i‖ * (1 / (ε / 2)))
        (hb.norm.mul_right _) fun i => ?_
      by_cases hi : i ∈ T
      · simp only [indicator_of_notMem (show i ∉ Tᶜ from fun h => h hi), norm_zero]
        positivity
      · rw [indicator_of_mem (show i ∈ Tᶜ from hi)]
        exact expSumB_norm_div_le (by linarith) (hfar' i hi)
    have hsumm1 : Summable fun i => T.indicator (fun i => b i / (z - v i)) i := by
      have : (fun i => T.indicator (fun i => b i / (z - v i)) i) =
          fun i => T.indicator b i / δ := by
        funext i
        by_cases hi : i ∈ T
        · rw [indicator_of_mem hi, indicator_of_mem hi]
          have : v i = v₀ := hi
          rw [this, hzw]
        · rw [indicator_of_notMem hi, indicator_of_notMem hi, zero_div]
      rw [this]
      exact (hb.indicator T).div_const _
    have hsplit : R z = S₀ / δ + ∑' i, Tᶜ.indicator (fun i => b i / (z - v i)) i := by
      have hR' : R z = ∑' i, (T.indicator (fun i => b i / (z - v i)) i +
          Tᶜ.indicator (fun i => b i / (z - v i)) i) := by
        simp only [hR, indicator_self_add_compl_apply]
      rw [hR', hsumm1.tsum_add hsummT]
      congr 1
      rw [hS₀, ← tsum_div_const]
      congr 1
      funext i
      by_cases hi : i ∈ T
      · rw [indicator_of_mem hi, indicator_of_mem hi]
        have : v i = v₀ := hi
        rw [this, hzw]
      · rw [indicator_of_notMem hi, indicator_of_notMem hi, zero_div]
    have hS : ‖∑' i, Tᶜ.indicator (fun i => b i / (z - v i)) i‖ ≤
        (∑' i, ‖b i‖) * (1 / (ε / 2)) := by
      rw [← tsum_mul_right]
      refine tsum_of_norm_bounded (hb.norm.mul_right (1 / (ε / 2))).hasSum fun i => ?_
      by_cases hi : i ∈ T
      · simp only [indicator_of_notMem (show i ∉ Tᶜ from fun h => h hi), norm_zero]
        positivity
      · rw [indicator_of_mem (show i ∈ Tᶜ from hi)]
        exact expSumB_norm_div_le (by linarith) (hfar' i hi)
    have hn : ‖S₀‖ / δ ≤ C := by
      have heq : S₀ / δ = R z - ∑' i, Tᶜ.indicator (fun i => b i / (z - v i)) i := by
        rw [hsplit]; ring
      have := congrArg norm heq
      rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hδ0] at this
      rw [this, hC]
      refine (norm_sub_le _ _).trans ?_
      linarith
    rw [div_le_iff₀ hδ0] at hn
    linarith
  have hlim : Tendsto (fun δ : ℝ => δ * C) (𝓝[>] 0) (𝓝 0) := by
    have : Tendsto (fun δ : ℝ => δ * C) (𝓝 0) (𝓝 (0 * C)) :=
      (continuous_id.mul continuous_const).tendsto 0
    rw [zero_mul] at this
    exact this.mono_left nhdsWithin_le_nhds
  have hle : ‖S₀‖ ≤ 0 :=
    ge_of_tendsto hlim (Filter.mem_of_superset (Ioo_mem_nhdsGT (half_pos hε))
      fun δ hδ => hbound δ hδ)
  exact norm_le_zero_iff.1 hle

/-- Bounded exponential sums on a half-line, with distinct frequencies. Let the frequencies `w i`
be distinct, have no accumulation point in `ℂ` and satisfy `Re (w i) ≤ 1/2`, and let the
coefficients `b` be summable. If `‖∑ i, b i * exp (w i * y)‖ ≤ B` for every `y ≥ 0`, then
`b i = 0` whenever `Re (w i) > 0`.

Not a statement of the paper: the form of Lemma B in the scoping note of route C1 (Weil's
positivity criterion). It strengthens `eq_zero_of_hasSum_exp_eq_zero`. -/
theorem eq_zero_of_bounded_expSum {ι : Type*} (w b : ι → ℂ) (hw : Function.Injective w)
    (hdisc : ∀ z : ℂ, ∀ᶠ u in 𝓝[≠] z, u ∉ Set.range w) (hre : ∀ i, (w i).re ≤ 1 / 2)
    (hb : Summable b) (B : ℝ)
    (h : ∀ y : ℝ, 0 ≤ y → ‖∑' i, b i * Complex.exp (w i * y)‖ ≤ B) :
    ∀ i, 0 < (w i).re → b i = 0 := by
  classical
  obtain ⟨_, hcount⟩ := expSumB_range_closed_countable w hdisc
  have : Countable ι := by
    have := hcount.to_subtype
    exact Function.Injective.countable (f := fun i => (⟨w i, i, rfl⟩ : range w))
      fun a b hab => hw (congrArg Subtype.val hab)
  intro i₀ hi₀
  have h0 := tsum_fibre_eq_zero_of_bounded_expSum w b hdisc hre hb B h (w i₀) hi₀
  have hind : {i | w i = w i₀}.indicator b = Pi.single i₀ (b i₀) := by
    funext i
    by_cases hi : i = i₀
    · subst hi; simp
    · rw [indicator_of_notMem (fun h => hi (hw h)), Pi.single_eq_of_ne hi]
  rw [hind, tsum_pi_single] at h0
  exact h0

end RiemannMasullo
