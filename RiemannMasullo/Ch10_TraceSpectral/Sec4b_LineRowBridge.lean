module

public import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineRowFactor
import RiemannMasullo.ForMathlib.Analysis.Fourier.BesselKernel
import Mathlib.Analysis.Calculus.Deriv.Star

/-! # The row factor as the norm of `(ξ - γ) ψ` on the Bessel approximants

Theorem 10.4.3.5(2), p. 472, at width `α = 0` and `2 < s ≤ 3` (#7406). None of the statements of
this file is a statement of the paper. It continues step L1 of the Lean plan of the notes on the
triple separation of #7406 (round 2, §3): it relates the row factor `lineRowFactor`, defined by the
commutator form `Φ² = (c/2) ∫ |U|² W''`, to the norm of the vector with profile `(ξ - γ) ψ` that
the notes use as the definition of `Φ`.

* `integral_weight_deriv_sq`: the integration by parts on the frequency side,
  `∫ W |f'|² = ½ ∫ W'' |f|² - Re ∫ W f'' conj f`, `W = (1 + τ²)^σ`, for `f, f', f''` bounded by
  `C (1 + τ²)^{-σ}`.

This file does not import `Sec4b_Isolated`.
-/

@[expose] public noncomputable section

open Filter Function MeasureTheory Set
open scoped Topology ComplexConjugate

namespace RiemannMasullo

section WeightIBP

variable {σ : ℝ}

/-- The second derivative of the weight `(1 + τ²)^σ`. -/
def lineRowW2 (σ τ : ℝ) : ℝ :=
  2 * σ * (1 + τ ^ 2) ^ (σ - 1) + 4 * σ * (σ - 1) * τ ^ 2 * (1 + τ ^ 2) ^ (σ - 2)

private theorem one_add_sq_pos (τ : ℝ) : (0 : ℝ) < 1 + τ ^ 2 := by positivity

/-- `d/dτ (1 + τ²)^p = 2 p τ (1 + τ²)^{p - 1}`. -/
theorem hasDerivAt_one_add_sq_rpow (p τ : ℝ) :
    HasDerivAt (fun τ : ℝ ↦ (1 + τ ^ 2) ^ p) (2 * p * τ * (1 + τ ^ 2) ^ (p - 1)) τ := by
  have h := ((hasDerivAt_pow 2 τ).const_add 1).rpow_const (p := p)
    (Or.inl (one_add_sq_pos τ).ne')
  convert h using 1
  push_cast
  ring

/-- `d/dτ (2 σ τ (1 + τ²)^{σ - 1}) = lineRowW2 σ τ`. -/
theorem hasDerivAt_weight_one (σ τ : ℝ) :
    HasDerivAt (fun τ : ℝ ↦ 2 * σ * τ * (1 + τ ^ 2) ^ (σ - 1)) (lineRowW2 σ τ) τ := by
  have h := ((hasDerivAt_id τ).const_mul (2 * σ)).mul (hasDerivAt_one_add_sq_rpow (σ - 1) τ)
  convert h using 1
  · funext x
    simp
  · have e : (1 + τ ^ 2) ^ (σ - 1) = (1 + τ ^ 2) ^ (σ - 1 - 1) * (1 + τ ^ 2) := by
      rw [← Real.rpow_add_one (one_add_sq_pos τ).ne']
      ring_nf
    simp only [lineRowW2, id, mul_one]
    rw [show σ - 2 = σ - 1 - 1 by ring]
    ring

/-- `(1 + τ²)^{σ}` times its inverse is `1`. -/
private theorem weight_mul_inv (σ τ : ℝ) : (1 + τ ^ 2) ^ σ * ((1 + τ ^ 2) ^ σ)⁻¹ = 1 :=
  mul_inv_cancel₀ (Real.rpow_pos_of_pos (one_add_sq_pos τ) σ).ne'

/-- `|2 σ τ (1 + τ²)^{σ - 1}| ≤ 2 |σ| (1 + τ²)^σ`. -/
private theorem abs_weight_one_le (σ τ : ℝ) :
    |2 * σ * τ * (1 + τ ^ 2) ^ (σ - 1)| ≤ 2 * |σ| * (1 + τ ^ 2) ^ σ := by
  have hp := one_add_sq_pos τ
  have e : (1 + τ ^ 2) ^ σ = (1 + τ ^ 2) ^ (σ - 1) * (1 + τ ^ 2) := by
    rw [← Real.rpow_add_one hp.ne']
    ring_nf
  have hτ : |τ| ≤ 1 + τ ^ 2 := by nlinarith [abs_nonneg τ, sq_abs τ, sq_nonneg (|τ| - 1)]
  have h0 : 0 ≤ (1 + τ ^ 2) ^ (σ - 1) := by positivity
  rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg h0, e, abs_two]
  have := mul_le_mul_of_nonneg_left hτ h0
  have h2 : 0 ≤ 2 * |σ| := by positivity
  nlinarith [mul_le_mul_of_nonneg_left this h2]

/-- `|lineRowW2 σ τ| ≤ (2 |σ| + 4 |σ| |σ - 1|) (1 + τ²)^σ`. -/
private theorem abs_lineRowW2_le (σ τ : ℝ) :
    |lineRowW2 σ τ| ≤ (2 * |σ| + 4 * |σ| * |σ - 1|) * (1 + τ ^ 2) ^ σ := by
  have hp := one_add_sq_pos τ
  have e1 : (1 + τ ^ 2) ^ σ = (1 + τ ^ 2) ^ (σ - 1) * (1 + τ ^ 2) := by
    rw [← Real.rpow_add_one hp.ne']
    ring_nf
  have e2 : (1 + τ ^ 2) ^ (σ - 1) = (1 + τ ^ 2) ^ (σ - 2) * (1 + τ ^ 2) := by
    rw [← Real.rpow_add_one hp.ne']
    ring_nf
  have h1 : 0 ≤ (1 + τ ^ 2) ^ (σ - 2) := by positivity
  have h2 : (1 + τ ^ 2) ^ (σ - 1) ≤ (1 + τ ^ 2) ^ σ := by
    rw [e1]
    nlinarith [sq_nonneg τ, (by positivity : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (σ - 1))]
  have h3 : τ ^ 2 * (1 + τ ^ 2) ^ (σ - 2) ≤ (1 + τ ^ 2) ^ σ := by
    refine le_trans ?_ h2
    rw [e2]
    nlinarith [sq_nonneg τ]
  unfold lineRowW2
  calc |2 * σ * (1 + τ ^ 2) ^ (σ - 1) + 4 * σ * (σ - 1) * τ ^ 2 * (1 + τ ^ 2) ^ (σ - 2)|
      ≤ |2 * σ * (1 + τ ^ 2) ^ (σ - 1)| + |4 * σ * (σ - 1) * τ ^ 2 * (1 + τ ^ 2) ^ (σ - 2)| :=
        abs_add_le _ _
    _ = 2 * |σ| * (1 + τ ^ 2) ^ (σ - 1) +
          4 * |σ| * |σ - 1| * (τ ^ 2 * (1 + τ ^ 2) ^ (σ - 2)) := by
        simp only [abs_mul, abs_of_nonneg h1, abs_of_nonneg (sq_nonneg τ),
          abs_of_nonneg (by positivity : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (σ - 1)),
          abs_of_pos (by norm_num : (0 : ℝ) < 2), abs_of_pos (by norm_num : (0 : ℝ) < 4)]
        ring
    _ ≤ 2 * |σ| * (1 + τ ^ 2) ^ σ + 4 * |σ| * |σ - 1| * (1 + τ ^ 2) ^ σ := by
        gcongr
    _ = _ := by ring

/-- A continuous function bounded by `K (1 + τ²)^{-σ}`, `σ > 1/2`, is integrable. -/
private theorem integrable_of_le_inv_weight (hσ : 1 / 2 < σ) {E : Type*} [NormedAddCommGroup E]
    {F : ℝ → E} (hF : AEStronglyMeasurable F) {K : ℝ} (h : ∀ τ, ‖F τ‖ ≤ K * ((1 + τ ^ 2) ^ σ)⁻¹) :
    Integrable F :=
  ((integrable_inv_one_add_sq_rpow hσ).const_mul K).mono' hF (ae_of_all _ h)

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s ≤ 3`). The integration by parts of
the moment lemma on the frequency side: for `f` with derivatives `f'`, `f''` (`f''` continuous),
all bounded by `C (1 + τ²)^{-σ}`, `σ > 1/2`, and `W = (1 + τ²)^σ`,
`∫ W |f'|² = ½ ∫ W'' |f|² - Re ∫ W f'' conj f`.
Reconstruction: The paper does not state this; it is step 6 of the moment lemma in round 2 of the
notes on #7406 (§1.2), with the boundary terms controlled by the decay of `f`. -/
theorem integral_weight_deriv_sq (hσ : 1 / 2 < σ) {f f1 f2 : ℝ → ℂ} {C : ℝ}
    (hf : ∀ τ, HasDerivAt f (f1 τ) τ) (hf1 : ∀ τ, HasDerivAt f1 (f2 τ) τ)
    (hc2 : Continuous f2)
    (hb0 : ∀ τ, ‖f τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹) (hb1 : ∀ τ, ‖f1 τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹)
    (hb2 : ∀ τ, ‖f2 τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹) :
    ∫ τ, ‖f1 τ‖ ^ 2 * (1 + τ ^ 2) ^ σ =
      2⁻¹ * (∫ τ, ‖f τ‖ ^ 2 * lineRowW2 σ τ) -
        (∫ τ, (((1 + τ ^ 2) ^ σ : ℝ) : ℂ) * f2 τ * conj (f τ)).re := by
  have hc0 : Continuous f := continuous_iff_continuousAt.mpr fun τ ↦ (hf τ).continuousAt
  have hc1 : Continuous f1 := continuous_iff_continuousAt.mpr fun τ ↦ (hf1 τ).continuousAt
  have hC : 0 ≤ C := le_trans (norm_nonneg _) ((hb0 0).trans (by simp))
  set g : ℝ → ℝ := fun τ ↦ ((1 + τ ^ 2) ^ σ)⁻¹ with hg
  set W : ℝ → ℝ := fun τ ↦ (1 + τ ^ 2) ^ σ with hW
  set W1 : ℝ → ℝ := fun τ ↦ 2 * σ * τ * (1 + τ ^ 2) ^ (σ - 1) with hW1
  have hWc : Continuous W := by
    simp only [hW]
    exact continuous_iff_continuousAt.mpr fun τ ↦
      (hasDerivAt_one_add_sq_rpow σ τ).continuousAt
  have hW1c : Continuous W1 := continuous_iff_continuousAt.mpr fun τ ↦
    (hasDerivAt_weight_one σ τ).continuousAt
  have hW2c : Continuous (lineRowW2 σ) := by
    have hb : Continuous fun τ : ℝ ↦ 1 + τ ^ 2 := by fun_prop
    have h1 := hb.rpow_const (p := σ - 1) fun x ↦ Or.inl (one_add_sq_pos x).ne'
    have h2 := hb.rpow_const (p := σ - 2) fun x ↦ Or.inl (one_add_sq_pos x).ne'
    unfold lineRowW2
    fun_prop
  have hWg (τ : ℝ) : W τ * g τ = 1 := weight_mul_inv σ τ
  have hg0 (τ : ℝ) : 0 ≤ g τ := by positivity
  have hW0 (τ : ℝ) : 0 ≤ W τ := by positivity
  -- `W a b` with `|a|, |b| ≤ C g` is `≤ C² g`.
  have hprod (τ : ℝ) {a b : ℂ} {K : ℝ} (hK : 0 ≤ K) (h1 : ‖a‖ ≤ C * g τ) (h2 : ‖b‖ ≤ C * g τ)
      {w : ℝ} (hw : |w| ≤ K * W τ) : ‖(w : ℂ) * a * b‖ ≤ K * C ^ 2 * g τ := by
    rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs]
    calc |w| * ‖a‖ * ‖b‖ ≤ (K * W τ) * (C * g τ) * (C * g τ) := by
          gcongr
      _ = K * C ^ 2 * g τ * (W τ * g τ) := by ring
      _ = K * C ^ 2 * g τ := by rw [hWg, mul_one]
  have hWabs (τ : ℝ) : |W τ| ≤ 1 * W τ := by rw [one_mul, abs_of_nonneg (hW0 τ)]
  have hW1abs (τ : ℝ) : |W1 τ| ≤ (2 * |σ|) * W τ := abs_weight_one_le σ τ
  have hW2abs (τ : ℝ) : |lineRowW2 σ τ| ≤ (2 * |σ| + 4 * |σ| * |σ - 1|) * W τ :=
    abs_lineRowW2_le σ τ
  have hstar (τ : ℝ) : ‖conj (f τ)‖ ≤ C * g τ := by rw [RCLike.norm_conj]; exact hb0 τ
  have hstar1 (τ : ℝ) : ‖conj (f1 τ)‖ ≤ C * g τ := by rw [RCLike.norm_conj]; exact hb1 τ
  have hint {a b : ℝ → ℂ} {w : ℝ → ℝ} {K : ℝ} (hK : 0 ≤ K) (ha : Continuous a)
      (hb : Continuous b) (hw : Continuous w) (h1 : ∀ τ, ‖a τ‖ ≤ C * g τ)
      (h2 : ∀ τ, ‖b τ‖ ≤ C * g τ) (h3 : ∀ τ, |w τ| ≤ K * W τ) :
      Integrable (fun τ ↦ (w τ : ℂ) * a τ * b τ) :=
    integrable_of_le_inv_weight hσ
      ((Complex.continuous_ofReal.comp hw).mul ha |>.mul hb).aestronglyMeasurable
      fun τ ↦ (hprod τ hK (h1 τ) (h2 τ) (h3 τ)).trans_eq (by rw [hg])
  have hcc0 : Continuous fun τ ↦ conj (f τ) := Complex.continuous_conj.comp hc0
  have hcc1 : Continuous fun τ ↦ conj (f1 τ) := Complex.continuous_conj.comp hc1
  -- First integration by parts: `u = W f'`, `v = conj f`.
  have I1 : ∫ τ, ((W τ : ℝ) : ℂ) * f1 τ * conj (f1 τ) =
      -(∫ τ, ((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ)) - ∫ τ, ((W τ : ℝ) : ℂ) * f2 τ * conj (f τ) := by
    have hu (τ : ℝ) : HasDerivAt (fun τ ↦ ((W τ : ℝ) : ℂ) * f1 τ)
        (((W1 τ : ℝ) : ℂ) * f1 τ + ((W τ : ℝ) : ℂ) * f2 τ) τ :=
      ((hasDerivAt_one_add_sq_rpow σ τ).ofReal_comp).mul (hf1 τ)
    have hv (τ : ℝ) : HasDerivAt (fun τ ↦ conj (f τ)) (conj (f1 τ)) τ := (hf τ).star
    have h := integral_mul_deriv_eq_deriv_mul_of_integrable (u := fun τ ↦ ((W τ : ℝ) : ℂ) * f1 τ)
      (v := fun τ ↦ conj (f τ)) (fun τ _ ↦ hu τ) (fun τ _ ↦ hv τ)
      (hint zero_le_one hc1 hcc1 hWc hb1 hstar1 hWabs)
      (((hint (by positivity) hc1 hcc0 hW1c hb1 hstar hW1abs).add
          (hint zero_le_one hc2 hcc0 hWc hb2 hstar hWabs)).congr
        (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply, Pi.add_apply]; ring))
      (hint zero_le_one hc1 hcc0 hWc hb1 hstar hWabs)
    have e : (fun τ ↦ (((W1 τ : ℝ) : ℂ) * f1 τ + ((W τ : ℝ) : ℂ) * f2 τ) * conj (f τ)) =
        fun τ ↦ ((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ) + ((W τ : ℝ) : ℂ) * f2 τ * conj (f τ) := by
      funext τ; ring
    simp only [e] at h
    rw [integral_add (hint (by positivity) hc1 hcc0 hW1c hb1 hstar hW1abs)
      (hint zero_le_one hc2 hcc0 hWc hb2 hstar hWabs)] at h
    linear_combination h
  -- Second integration by parts: `u = W'`, `v = f conj f`.
  have I2 : (∫ τ, ((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ)) + ∫ τ, ((W1 τ : ℝ) : ℂ) * f τ * conj (f1 τ) =
      -∫ τ, ((lineRowW2 σ τ : ℝ) : ℂ) * f τ * conj (f τ) := by
    have hu (τ : ℝ) : HasDerivAt (fun τ ↦ ((W1 τ : ℝ) : ℂ)) ((lineRowW2 σ τ : ℝ) : ℂ) τ :=
      (hasDerivAt_weight_one σ τ).ofReal_comp
    have hv (τ : ℝ) : HasDerivAt (fun τ ↦ f τ * conj (f τ))
        (f1 τ * conj (f τ) + f τ * conj (f1 τ)) τ := (hf τ).mul (hf τ).star
    have h := integral_mul_deriv_eq_deriv_mul_of_integrable (u := fun τ ↦ ((W1 τ : ℝ) : ℂ))
      (v := fun τ ↦ f τ * conj (f τ)) (fun τ _ ↦ hu τ) (fun τ _ ↦ hv τ)
      (((hint (by positivity) hc1 hcc0 hW1c hb1 hstar hW1abs).add
          (hint (by positivity) hc0 hcc1 hW1c hb0 hstar1 hW1abs)).congr
        (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply, Pi.add_apply]; ring))
      ((hint (by positivity) hc0 hcc0 hW2c hb0 hstar hW2abs).congr
        (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply]; ring))
      ((hint (by positivity) hc0 hcc0 hW1c hb0 hstar hW1abs).congr
        (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply]; ring))
    have e1 : (fun τ ↦ ((W1 τ : ℝ) : ℂ) * (f1 τ * conj (f τ) + f τ * conj (f1 τ))) =
        fun τ ↦ ((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ) + ((W1 τ : ℝ) : ℂ) * f τ * conj (f1 τ) := by
      funext τ; ring
    have e2 : (fun τ ↦ ((lineRowW2 σ τ : ℝ) : ℂ) * (f τ * conj (f τ))) =
        fun τ ↦ ((lineRowW2 σ τ : ℝ) : ℂ) * f τ * conj (f τ) := by
      funext τ; ring
    simp only [e1, e2] at h
    rw [integral_add (hint (by positivity) hc1 hcc0 hW1c hb1 hstar hW1abs)
      (hint (by positivity) hc0 hcc1 hW1c hb0 hstar1 hW1abs)] at h
    linear_combination h
  -- Real parts.
  have hre_sym : (∫ τ, ((W1 τ : ℝ) : ℂ) * f τ * conj (f1 τ)).re =
      (∫ τ, ((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ)).re := by
    have e : (fun τ ↦ ((W1 τ : ℝ) : ℂ) * f τ * conj (f1 τ)) =
        fun τ ↦ conj (((W1 τ : ℝ) : ℂ) * f1 τ * conj (f τ)) := by
      funext τ
      simp only [map_mul, Complex.conj_ofReal, Complex.conj_conj]
      ring
    rw [e, integral_conj, Complex.conj_re]
  have hsq (a : ℂ) : a * conj a = ((‖a‖ ^ 2 : ℝ) : ℂ) := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
  have L1 : (∫ τ, ((W τ : ℝ) : ℂ) * f1 τ * conj (f1 τ)).re = ∫ τ, ‖f1 τ‖ ^ 2 * W τ := by
    simp_rw [mul_assoc, hsq, ← Complex.ofReal_mul]
    rw [integral_complex_ofReal, Complex.ofReal_re]
    simp_rw [mul_comm (W _)]
  have L2 : (∫ τ, ((lineRowW2 σ τ : ℝ) : ℂ) * f τ * conj (f τ)).re =
      ∫ τ, ‖f τ‖ ^ 2 * lineRowW2 σ τ := by
    simp_rw [mul_assoc, hsq, ← Complex.ofReal_mul]
    rw [integral_complex_ofReal, Complex.ofReal_re]
    simp_rw [mul_comm (lineRowW2 σ _)]
  have R1 := congrArg Complex.re I1
  have R2 := congrArg Complex.re I2
  rw [Complex.sub_re, Complex.neg_re, L1] at R1
  rw [Complex.add_re, hre_sym, Complex.neg_re, L2] at R2
  change ∫ τ, ‖f1 τ‖ ^ 2 * W τ = _
  rw [R1]
  linarith

end WeightIBP

end RiemannMasullo
