module

public import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineRowFactor
import RiemannMasullo.Ch10_TraceSpectral.Sec1
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineTwo
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_StripSpacing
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
* `integral_deriv2_mul_cexp`: `∫ f'' e^{-iκτ} = -κ² ∫ f e^{-iκτ}`.
* `lineRowFactor_eq_norm_of_bessel`: on a Bessel approximant `v` (profile `ψ`, Gram system
  `ψ = δ_γ` on the nodes) the vector with spectrum `i U' - γ U` (profile `(ξ - γ) ψ`) has norm
  exactly `Φ(v)`: the cross term with `(ξ - γ)² ψ` vanishes at the nodes.
* `abs_lineRowFactor_sub_le`: `Φ` is Lipschitz.
* `lineRowFactor_lift_eq_lim`: for the lift `S_a x_j`, `Φ_j` is the limit of the norms
  `‖(ξ - γ) ψ_n‖ = Φ(v_n)` along the Bessel approximants. This is equality on every approximant
  and convergence of the norms; it does not give a vector with profile `(ξ - γ) ψ_j` (that needs the
  vectors `w_n` to converge, which is not proved).

Scope of the remaining steps (recorded for the next session). With `Φ = lineRowFactor`:
* The direction "open statement ⇒ `Φ_j ≤ C (1 + |γ_j|)^K` per type" is Theorem R of round 2,
  i.e. step L2 (the gliding hump); the characterisation `blocks_bddAbove_line_mid_iff_polyRowFactor`
  of step L3 needs it.
* The direction "polynomially bounded `Φ` ⇒ open statement", with the row bound
  `row_j ≤ C_N (1 + |γ| + κ)^{-N} Φ_j` for every `N`, needs:
  (a) moment bounds `‖(ξ - γ)^k ψ‖ ≤ C_k Φ` for every order `k ≤ N + 1`, cheapest on the Bessel
  approximants, where every cross term vanishes exactly as in `lineRowFactor_eq_norm_of_bessel`;
  it needs a general-order version of `integral_weight_deriv_sq` (about 800–1200 lines);
  (b) a weighted multiplier bound in the fractional energy, turning the weighted density of
  `fracEnergy_mul_le` into moment norms (about 400–700 lines);
  (c) continuity of the row in `u` (the projection onto the theta subspace kills `M(γ) v_n`) and
  (d) the assembly with the zero counts under the hypotheses of
  `lineFrac_blocks_bddAbove_of_linePolySep` (together about 500–800 lines).
  The bridge `lineRowFactor_lift_eq_lim` is not needed for (a): the moments are proved on the
  approximants directly.

This file does not import `Sec4b_Isolated`.
-/

@[expose] public noncomputable section

open Filter Function MeasureTheory NumberField Set
open scoped Topology ComplexConjugate

namespace RiemannMasullo

set_option quotPrecheck false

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

section Wave

variable {σ : ℝ}

/-- `d/dτ e^{iκτ} = iκ e^{iκτ}`. -/
theorem hasDerivAt_cexp_ofReal_mul_I (κ τ : ℝ) :
    HasDerivAt (fun τ : ℝ ↦ Complex.exp (↑(κ * τ) * Complex.I))
      (Complex.exp (↑(κ * τ) * Complex.I) * (κ * Complex.I)) τ := by
  have h : HasDerivAt (fun τ : ℝ ↦ (↑(κ * τ) : ℂ) * Complex.I) ((κ : ℂ) * Complex.I) τ := by
    have := (((hasDerivAt_id τ).const_mul κ).ofReal_comp).mul_const Complex.I
    simpa using this
  exact h.cexp

/-- The wave `e^{iκτ} (1 + τ²)^{-σ}`. -/
def lineWave (σ κ τ : ℝ) : ℂ :=
  Complex.exp (↑(κ * τ) * Complex.I) * (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ)

/-- The derivative of `lineWave`. -/
def lineWave1 (σ κ τ : ℝ) : ℂ :=
  Complex.exp (↑(κ * τ) * Complex.I) * (κ * Complex.I * (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ) +
    ((2 * (-σ) * τ * (1 + τ ^ 2) ^ (-σ - 1) : ℝ) : ℂ))

/-- The second derivative of `lineWave`. -/
def lineWave2 (σ κ τ : ℝ) : ℂ :=
  Complex.exp (↑(κ * τ) * Complex.I) * (-(κ : ℂ) ^ 2 * (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ) +
    2 * κ * Complex.I * ((2 * (-σ) * τ * (1 + τ ^ 2) ^ (-σ - 1) : ℝ) : ℂ) +
    ((lineRowW2 (-σ) τ : ℝ) : ℂ))

theorem hasDerivAt_lineWave (σ κ τ : ℝ) : HasDerivAt (lineWave σ κ) (lineWave1 σ κ τ) τ := by
  have h := (hasDerivAt_cexp_ofReal_mul_I κ τ).mul (hasDerivAt_one_add_sq_rpow (-σ) τ).ofReal_comp
  refine h.congr_deriv ?_
  unfold lineWave1
  push_cast
  ring

theorem hasDerivAt_lineWave1 (σ κ τ : ℝ) : HasDerivAt (lineWave1 σ κ) (lineWave2 σ κ τ) τ := by
  have h := (hasDerivAt_cexp_ofReal_mul_I κ τ).mul
    ((((hasDerivAt_one_add_sq_rpow (-σ) τ).ofReal_comp).const_mul ((κ : ℂ) * Complex.I)).add
      (hasDerivAt_weight_one (-σ) τ).ofReal_comp)
  refine h.congr_deriv ?_
  unfold lineWave2
  simp only [Pi.add_apply]
  linear_combination (Complex.exp (↑(κ * τ) * Complex.I) * (κ : ℂ) ^ 2 *
    (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ)) * Complex.I_sq

theorem continuous_lineWave2 (σ κ : ℝ) : Continuous (lineWave2 σ κ) := by
  have hb : Continuous fun τ : ℝ ↦ 1 + τ ^ 2 := by fun_prop
  have h0 := hb.rpow_const (p := -σ) fun x ↦ Or.inl (one_add_sq_pos x).ne'
  have h1 := hb.rpow_const (p := -σ - 1) fun x ↦ Or.inl (one_add_sq_pos x).ne'
  have h2 := hb.rpow_const (p := -σ - 1 - 1) fun x ↦ Or.inl (one_add_sq_pos x).ne'
  have h3 := hb.rpow_const (p := -σ - 2) fun x ↦ Or.inl (one_add_sq_pos x).ne'
  unfold lineWave2 lineRowW2
  fun_prop

/-- `(1 + τ²)^{-σ} = ((1 + τ²)^σ)⁻¹`. -/
theorem one_add_sq_rpow_neg (σ τ : ℝ) : (1 + τ ^ 2) ^ (-σ) = ((1 + τ ^ 2) ^ σ)⁻¹ :=
  Real.rpow_neg (one_add_sq_pos τ).le σ

/-- The constant of the wave bounds. -/
def lineWaveConst (σ κ : ℝ) : ℝ := (1 + |κ|) ^ 2 * (1 + 4 * |σ| + 4 * |σ| * |σ + 1|)

theorem lineWaveConst_nonneg (σ κ : ℝ) : 0 ≤ lineWaveConst σ κ := by
  unfold lineWaveConst
  positivity

/-- The wave and its two derivatives are bounded by `K (1 + τ²)^{-σ}`. -/
theorem lineWave_bounds (σ κ τ : ℝ) :
    ‖lineWave σ κ τ‖ ≤ lineWaveConst σ κ * ((1 + τ ^ 2) ^ σ)⁻¹ ∧
      ‖lineWave1 σ κ τ‖ ≤ lineWaveConst σ κ * ((1 + τ ^ 2) ^ σ)⁻¹ ∧
      ‖lineWave2 σ κ τ‖ ≤ lineWaveConst σ κ * ((1 + τ ^ 2) ^ σ)⁻¹ := by
  set G := ((1 + τ ^ 2) ^ σ)⁻¹ with hG
  have hG0 : 0 ≤ G := by positivity
  have hg : ‖((((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ))‖ = G := by
    rw [Complex.norm_real, Real.norm_of_nonneg (by positivity), one_add_sq_rpow_neg]
  have hg1 : ‖(((2 * (-σ) * τ * (1 + τ ^ 2) ^ (-σ - 1) : ℝ) : ℂ))‖ ≤ 2 * |σ| * G := by
    rw [Complex.norm_real, Real.norm_eq_abs, hG, ← one_add_sq_rpow_neg, ← abs_neg σ]
    exact abs_weight_one_le (-σ) τ
  have hg2 : ‖(((lineRowW2 (-σ) τ : ℝ) : ℂ))‖ ≤ (2 * |σ| + 4 * |σ| * |σ + 1|) * G := by
    rw [Complex.norm_real, Real.norm_eq_abs, hG, ← one_add_sq_rpow_neg]
    have h := abs_lineRowW2_le (-σ) τ
    rwa [abs_neg, show -σ - 1 = -(σ + 1) by ring, abs_neg] at h
  have hE : ‖Complex.exp (↑(κ * τ) * Complex.I)‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  have hκI : ‖(κ : ℂ) * Complex.I‖ = |κ| := by
    rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Real.norm_eq_abs]
  set a := |κ|
  set b := |σ|
  set e := |σ + 1|
  have ha : 0 ≤ a := abs_nonneg _
  have hb : 0 ≤ b := abs_nonneg _
  have he : 0 ≤ e := abs_nonneg _
  have hK : lineWaveConst σ κ = (1 + a) ^ 2 * (1 + 4 * b + 4 * b * e) := rfl
  refine ⟨?_, ?_, ?_⟩
  · rw [lineWave, norm_mul, hE, one_mul, hg, hK]
    have : 1 ≤ (1 + a) ^ 2 * (1 + 4 * b + 4 * b * e) := by nlinarith [mul_nonneg hb he]
    nlinarith
  · rw [lineWave1, norm_mul, hE, one_mul]
    calc ‖(κ : ℂ) * Complex.I * (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ) +
          ((2 * (-σ) * τ * (1 + τ ^ 2) ^ (-σ - 1) : ℝ) : ℂ)‖
        ≤ a * G + 2 * b * G := by
          refine (norm_add_le _ _).trans (add_le_add ?_ hg1)
          rw [norm_mul, hκI, hg]
      _ ≤ _ := by
          rw [hK]
          nlinarith [mul_nonneg hb he, mul_nonneg ha hb, mul_nonneg (mul_nonneg ha hb) hG0,
            mul_nonneg (mul_nonneg hb he) hG0, mul_nonneg ha hG0, mul_nonneg hb hG0,
            mul_nonneg (mul_nonneg ha ha) hG0]
  · rw [lineWave2, norm_mul, hE, one_mul]
    calc ‖-(κ : ℂ) ^ 2 * (((1 + τ ^ 2) ^ (-σ) : ℝ) : ℂ) +
          2 * κ * Complex.I * ((2 * (-σ) * τ * (1 + τ ^ 2) ^ (-σ - 1) : ℝ) : ℂ) +
          ((lineRowW2 (-σ) τ : ℝ) : ℂ)‖
        ≤ a ^ 2 * G + 2 * a * (2 * b * G) + (2 * b + 4 * b * e) * G := by
          refine (norm_add_le _ _).trans (add_le_add ((norm_add_le _ _).trans
            (add_le_add ?_ ?_)) hg2)
          · rw [norm_mul, norm_neg, norm_pow, Complex.norm_real, Real.norm_eq_abs, hg]
          · rw [norm_mul, show (2 : ℂ) * κ * Complex.I = 2 * ((κ : ℂ) * Complex.I) by ring,
              norm_mul, hκI, Complex.norm_two]
            exact mul_le_mul_of_nonneg_left hg1 (by positivity)
      _ ≤ _ := by
          rw [hK]
          nlinarith [mul_nonneg hb he, mul_nonneg ha hb, mul_nonneg (mul_nonneg ha hb) hG0,
            mul_nonneg (mul_nonneg hb he) hG0, mul_nonneg ha hG0, mul_nonneg hb hG0,
            mul_nonneg (mul_nonneg ha ha) hG0, mul_nonneg (mul_nonneg (mul_nonneg ha ha) hb) hG0,
            mul_nonneg (mul_nonneg (mul_nonneg ha ha) (mul_nonneg hb he)) hG0,
            mul_nonneg (mul_nonneg (mul_nonneg ha hb) he) hG0]

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero). Two integrations by parts against
`e^{-iκτ}`: for `f` as in `integral_weight_deriv_sq`, `∫ f'' e^{-iκτ} = -κ² ∫ f e^{-iκτ}`.
Reconstruction: The paper does not state this; it is the frequency-side form of multiplying the
profile by `(ξ - γ)²` (round 2 of the notes on #7406, §1.1). -/
theorem integral_deriv2_mul_cexp (hσ : 1 / 2 < σ) {f f1 f2 : ℝ → ℂ} {C : ℝ}
    (hf : ∀ τ, HasDerivAt f (f1 τ) τ) (hf1 : ∀ τ, HasDerivAt f1 (f2 τ) τ)
    (hc2 : Continuous f2)
    (hb0 : ∀ τ, ‖f τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹) (hb1 : ∀ τ, ‖f1 τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹)
    (hb2 : ∀ τ, ‖f2 τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹) (κ : ℝ) :
    ∫ τ, f2 τ * Complex.exp (↑(-κ * τ) * Complex.I) =
      -(κ : ℂ) ^ 2 * ∫ τ, f τ * Complex.exp (↑(-κ * τ) * Complex.I) := by
  have hc0 : Continuous f := continuous_iff_continuousAt.mpr fun τ ↦ (hf τ).continuousAt
  have hc1 : Continuous f1 := continuous_iff_continuousAt.mpr fun τ ↦ (hf1 τ).continuousAt
  set E : ℝ → ℂ := fun τ ↦ Complex.exp (↑(-κ * τ) * Complex.I) with hEdef
  have hEc : Continuous E := by simp only [hEdef]; fun_prop
  have hEn (τ : ℝ) : ‖E τ‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  have hE (τ : ℝ) : HasDerivAt E (E τ * (↑(-κ) * Complex.I)) τ :=
    hasDerivAt_cexp_ofReal_mul_I (-κ) τ
  have hint {a : ℝ → ℂ} (ha : Continuous a) (hab : ∀ τ, ‖a τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹)
      (z : ℂ) : Integrable (fun τ ↦ a τ * (E τ * z)) :=
    integrable_of_le_inv_weight hσ (ha.mul (hEc.mul continuous_const)).aestronglyMeasurable
      (K := C * ‖z‖) fun τ ↦ by
        rw [norm_mul, norm_mul, hEn, one_mul]
        calc ‖a τ‖ * ‖z‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹ * ‖z‖ :=
              mul_le_mul_of_nonneg_right (hab τ) (norm_nonneg _)
          _ = _ := by ring
  have step {a a1 : ℝ → ℂ} (ha : ∀ τ, HasDerivAt a (a1 τ) τ) (hac : Continuous a)
      (ha1c : Continuous a1) (hab : ∀ τ, ‖a τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹)
      (ha1b : ∀ τ, ‖a1 τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹) :
      ∫ τ, a1 τ * E τ = (κ * Complex.I) * ∫ τ, a τ * E τ := by
    have h := integral_mul_deriv_eq_deriv_mul_of_integrable (u := a) (v := E)
      (fun τ _ ↦ ha τ) (fun τ _ ↦ hE τ) (hint hac hab _)
      ((hint ha1c ha1b 1).congr (ae_of_all _ fun τ ↦ by simp))
      ((hint hac hab 1).congr (ae_of_all _ fun τ ↦ by simp))
    have e : ∫ τ, a τ * (E τ * (↑(-κ) * Complex.I)) = (↑(-κ) * Complex.I) * ∫ τ, a τ * E τ := by
      rw [← integral_const_mul]
      congr 1
      funext τ
      ring
    rw [e] at h
    have hk : ((↑(-κ) : ℝ) : ℂ) = -(κ : ℂ) := by push_cast; ring
    rw [hk] at h
    linear_combination h
  rw [step hf1 hc1 hc2 hb1 hb2, step hf hc0 hc1 hb0 hb1]
  have : (κ * Complex.I) * ((κ * Complex.I) * ∫ τ, f τ * E τ) =
      (κ * Complex.I) ^ 2 * ∫ τ, f τ * E τ := by ring
  rw [this, mul_pow, Complex.I_sq]
  ring

end Wave

section Approx

attribute [local instance] instIdeleClassMeasurableSpaceSec1 instIdeleClassBorelSpaceSec1
  instIdeleClassT2Sec1 instIdeleClassLocallyCompactSec1 instIdeleClassSecondCountableSec1
  instIdeleClassHaarMeasureSec1
attribute [local instance] uniformContinuousConstSMul_of_continuousConstSMul

variable {F : Type*} [Field F] [NumberField F]

local notation "C𝔽" => IdeleClassGroup (𝓞 F) F
local notation "μ𝔽" => ideleClassTamagawaMeasure F
local notation "L" => logIdeleClassNorm F
local notation "W(" s ")" => CompactIntervalSobolev μ𝔽 (logIdeleClassNorm F) (-0) 0 s

/-- `W'' = lineRowW2 (s/2)`. -/
theorem lineRowWeight_eq_W2 (s τ : ℝ) : lineRowWeight s τ = lineRowW2 (s / 2) τ := by
  have hp := one_add_sq_pos τ
  have e : (1 + τ ^ 2) ^ (s / 2 - 1) = (1 + τ ^ 2) ^ (s / 2 - 2) * (1 + τ ^ 2) := by
    rw [← Real.rpow_add_one hp.ne']
    ring_nf
  unfold lineRowWeight lineRowW2
  rw [e]
  ring

set_option maxHeartbeats 800000 in
/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s ≤ 3`). The bridge on the Bessel
approximants. Let `v` be the vector `conj η · (U ∘ L)` with `U = lineSobProfile s T c`, the
spectrum of the Bessel combination with profile `ψ = c_F ∑_t c_t k_{s/2}(· - t)`, and let the
coefficients solve the Gram system `ψ(u) = δ_{u γ}` on the nodes `u ∈ T`. Then the vector `w` with
spectrum `i U' - γ U`, the spectrum of the profile `(ξ - γ) ψ`, has `‖w‖ = Φ(v)`
(`lineRowFactor`). The cross term `Re ⟪v, z⟫`, `z` with profile `(ξ - γ)² ψ`, vanishes exactly,
since `(ξ - γ)² ψ` vanishes at every node.
Reconstruction: The paper does not state this; it is the identity (Φ1) of the notes on #7406
(report, §1; round 2, §1.1–1.2) on the approximants of `lineSob_section_approx_le_three`, where
the orthogonality of §1.1 holds exactly. -/
theorem lineRowFactor_eq_norm_of_bessel {s : ℝ} (hs2 : 2 < s) (η : PontryaginDual C𝔽)
    (T : Finset ℝ) (c : ℝ → ℂ) (γ : ℝ)
    (hgram : ∀ u ∈ T, ∑ t ∈ T, c t * ((lineTwoScalar F : ℂ) * (besselKernel (s / 2) (u - t) : ℂ)) =
      if u = γ then 1 else 0)
    {v : W(s)} (hv : (v : C𝔽 → ℂ) =ᵐ[μ𝔽] fun y ↦ star (η y : ℂ) * lineSobProfile s T c (L y)) :
    ∃ w : W(s), LineSobHasSpectrum s η w
        (fun τ ↦ Complex.I * deriv (lineSobProfile s T c) τ - γ * lineSobProfile s T c τ) ∧
      ‖w‖ = lineRowFactor s η v := by
  have hσ : 1 / 2 < s / 2 := by linarith
  have hcF : 0 < (lineTwoScalar F : ℝ) := lineTwoScalar_pos
  set σ := s / 2 with hσdef
  set U := lineSobProfile s T c with hUdef
  set E : ℝ → ℝ → ℂ := fun κ τ ↦ Complex.exp (↑(κ * τ) * Complex.I) with hEdef
  have hEn (κ τ : ℝ) : ‖E κ τ‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  set f : ℝ → ℂ := fun τ ↦ ∑ t ∈ T, c t * lineWave σ (γ - t) τ with hfdef
  set f1 : ℝ → ℂ := fun τ ↦ ∑ t ∈ T, c t * lineWave1 σ (γ - t) τ with hf1def
  set f2 : ℝ → ℂ := fun τ ↦ ∑ t ∈ T, c t * lineWave2 σ (γ - t) τ with hf2def
  set C : ℝ := ∑ t ∈ T, ‖c t‖ * lineWaveConst σ (γ - t) with hCdef
  have hf (τ : ℝ) : HasDerivAt f (f1 τ) τ :=
    HasDerivAt.fun_sum fun t _ ↦ (hasDerivAt_lineWave σ (γ - t) τ).const_mul (c t)
  have hf1 (τ : ℝ) : HasDerivAt f1 (f2 τ) τ :=
    HasDerivAt.fun_sum fun t _ ↦ (hasDerivAt_lineWave1 σ (γ - t) τ).const_mul (c t)
  have hc2 : Continuous f2 :=
    continuous_finsetSum _ fun t _ ↦ continuous_const.mul (continuous_lineWave2 σ (γ - t))
  have hbound {g : ℝ → ℝ → ℂ} (hg : ∀ κ τ, ‖g κ τ‖ ≤ lineWaveConst σ κ * ((1 + τ ^ 2) ^ σ)⁻¹)
      (τ : ℝ) : ‖∑ t ∈ T, c t * g (γ - t) τ‖ ≤ C * ((1 + τ ^ 2) ^ σ)⁻¹ := by
    refine (norm_sum_le _ _).trans ?_
    rw [hCdef, Finset.sum_mul]
    refine Finset.sum_le_sum fun t _ ↦ ?_
    rw [norm_mul, mul_assoc]
    exact mul_le_mul_of_nonneg_left (hg _ _) (norm_nonneg _)
  have hb0 := hbound (g := lineWave σ) fun κ τ ↦ (lineWave_bounds σ κ τ).1
  have hb1 := hbound (g := lineWave1 σ) fun κ τ ↦ (lineWave_bounds σ κ τ).2.1
  have hb2 := hbound (g := lineWave2 σ) fun κ τ ↦ (lineWave_bounds σ κ τ).2.2
  -- `U = e^{-iγτ} f`.
  have hUf (τ : ℝ) : U τ = E (-γ) τ * f τ := by
    simp only [hUdef, lineSobProfile, hfdef, Finset.mul_sum, lineWave, one_add_sq_rpow_neg]
    refine Finset.sum_congr rfl fun t _ ↦ ?_
    have h : Complex.exp (↑(-t * τ) * Complex.I) =
        E (-γ) τ * Complex.exp (↑((γ - t) * τ) * Complex.I) := by
      simp only [hEdef]
      rw [← Complex.exp_add]
      congr 1
      push_cast
      ring
    rw [h]
    ring
  have hUfun : U = fun τ ↦ E (-γ) τ * f τ := funext hUf
  have hUd (τ : ℝ) : HasDerivAt U (E (-γ) τ * (↑(-γ) * Complex.I) * f τ + E (-γ) τ * f1 τ) τ := by
    rw [hUfun]
    exact (hasDerivAt_cexp_ofReal_mul_I (-γ) τ).mul (hf τ)
  set V : ℝ → ℂ := fun τ ↦ Complex.I * E (-γ) τ * f1 τ with hVdef
  have hVeq : (fun τ ↦ Complex.I * deriv U τ - γ * U τ) = V := by
    funext τ
    rw [(hUd τ).deriv, hUf τ, hVdef]
    push_cast
    linear_combination (-(γ : ℂ) * E (-γ) τ * f τ) * Complex.I_sq
  have hc1 : Continuous f1 := continuous_iff_continuousAt.mpr fun τ ↦ (hf1 τ).continuousAt
  have hc0 : Continuous f := continuous_iff_continuousAt.mpr fun τ ↦ (hf τ).continuousAt
  have hEc (κ : ℝ) : Continuous (E κ) :=
    (by fun_prop : Continuous fun τ : ℝ ↦ Complex.exp (↑(κ * τ) * Complex.I))
  have hVc : Continuous V := (continuous_const.mul (hEc _)).mul hc1
  have hVn (τ : ℝ) : ‖V τ‖ = ‖f1 τ‖ := by
    rw [hVdef, norm_mul, norm_mul, Complex.norm_I, hEn, one_mul, one_mul]
  have hWg (τ : ℝ) : (1 + τ ^ 2) ^ σ * ((1 + τ ^ 2) ^ σ)⁻¹ = 1 := weight_mul_inv σ τ
  have hVi : Integrable (fun τ ↦ ‖V τ‖ ^ 2 * intervalSobolevDensity (-0) 0 s τ) := by
    refine integrable_of_le_inv_weight hσ
      ((hVc.measurable.norm.pow_const 2).mul
        (by unfold intervalSobolevDensity; fun_prop)).aestronglyMeasurable
      (K := C ^ 2) fun τ ↦ ?_
    rw [lineSob_density, hVn, Real.norm_of_nonneg (by positivity)]
    have h1 := hb1 τ
    have hG : 0 ≤ ((1 + τ ^ 2) ^ σ)⁻¹ := by positivity
    have hW : 0 ≤ (1 + τ ^ 2) ^ σ := by positivity
    calc ‖f1 τ‖ ^ 2 * (1 + τ ^ 2) ^ σ ≤ (C * ((1 + τ ^ 2) ^ σ)⁻¹) ^ 2 * (1 + τ ^ 2) ^ σ :=
          mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (norm_nonneg _) h1 2) hW
      _ = C ^ 2 * ((1 + τ ^ 2) ^ σ)⁻¹ * ((1 + τ ^ 2) ^ σ * ((1 + τ ^ 2) ^ σ)⁻¹) := by ring
      _ = C ^ 2 * ((1 + τ ^ 2) ^ σ)⁻¹ := by rw [hWg, mul_one]
  set w : W(s) := stripVec (α := 0) η V hVc.measurable hVi with hw
  have hwspec : LineSobHasSpectrum s η w V := ⟨hVc.measurable, stripVec_ae η V hVc.measurable hVi⟩
  refine ⟨w, by rw [hVeq]; exact hwspec, ?_⟩
  -- `‖w‖² = c ∫ |f'|² W`.
  have hw2 : ‖w‖ ^ 2 = (lineTwoScalar F : ℝ) * ∫ τ, ‖f1 τ‖ ^ 2 * (1 + τ ^ 2) ^ σ := by
    rw [hw, stripVec_norm_sq]
    congr 1
    refine integral_congr_ae (ae_of_all _ fun τ ↦ ?_)
    simp only [lineSob_density, hVn, hσdef]
  -- The integration by parts.
  have hIBP := integral_weight_deriv_sq hσ hf hf1 hc2 hb0 hb1 hb2
  -- The cross term vanishes.
  have hcross : ∫ τ, (((1 + τ ^ 2) ^ σ : ℝ) : ℂ) * f2 τ * conj (f τ) = 0 := by
    have hpt (τ : ℝ) : (((1 + τ ^ 2) ^ σ : ℝ) : ℂ) * f2 τ * conj (f τ) =
        ∑ t ∈ T, conj (c t) * (f2 τ * Complex.exp (↑(-(γ - t) * τ) * Complex.I)) := by
      simp only [hfdef, map_sum, map_mul, Finset.mul_sum, lineWave, one_add_sq_rpow_neg]
      refine Finset.sum_congr rfl fun t _ ↦ ?_
      have hconj : conj (Complex.exp (↑((γ - t) * τ) * Complex.I)) =
          Complex.exp (↑(-(γ - t) * τ) * Complex.I) := by
        rw [← Complex.exp_conj]
        congr 1
        simp only [map_mul, Complex.conj_ofReal, Complex.conj_I]
        push_cast
        ring
      rw [hconj, Complex.conj_ofReal]
      have h1 : ((((1 + τ ^ 2) ^ σ : ℝ)) : ℂ) * ((((1 + τ ^ 2) ^ σ)⁻¹ : ℝ) : ℂ) = 1 := by
        rw [← Complex.ofReal_mul, hWg, Complex.ofReal_one]
      linear_combination (f2 τ * conj (c t) * Complex.exp (↑(-(γ - t) * τ) * Complex.I)) * h1
    simp_rw [hpt]
    have hint (t : ℝ) : Integrable fun τ ↦
        conj (c t) * (f2 τ * Complex.exp (↑(-(γ - t) * τ) * Complex.I)) := by
      refine (integrable_of_le_inv_weight hσ (hc2.mul (by fun_prop)).aestronglyMeasurable
        (K := C) fun τ ↦ ?_).const_mul _
      rw [Pi.mul_apply, norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one]
      exact hb2 τ
    rw [integral_finsetSum _ fun t _ ↦ hint t]
    refine Finset.sum_eq_zero fun t ht ↦ ?_
    rw [integral_const_mul, integral_deriv2_mul_cexp hσ hf hf1 hc2 hb0 hb1 hb2]
    -- `∫ f e^{-i(γ - t)τ} = ∫ U e^{itτ} = ∑ c k(t - t')`.
    have hfE : ∫ τ, f τ * Complex.exp (↑(-(γ - t) * τ) * Complex.I) =
        ∑ t' ∈ T, c t' * (besselKernel (s / 2) (t - t') : ℂ) := by
      rw [← lineSobProfile_fourier (by linarith) T c t]
      refine integral_congr_ae (ae_of_all _ fun τ ↦ ?_)
      change f τ * _ = U τ * _
      rw [hUf τ]
      simp only [hEdef]
      rw [mul_comm (Complex.exp _) (f τ), mul_assoc, ← Complex.exp_add]
      congr 2
      push_cast
      ring
    rw [hfE]
    have hg := hgram t ht
    by_cases htγ : t = γ
    · rw [htγ, sub_self]
      simp
    · rw [if_neg htγ] at hg
      have hsum : ∑ t' ∈ T, c t' * (besselKernel (s / 2) (t - t') : ℂ) = 0 := by
        have hc0' : (lineTwoScalar F : ℂ) ≠ 0 := by exact_mod_cast hcF.ne'
        have : (lineTwoScalar F : ℂ) * ∑ t' ∈ T, c t' * (besselKernel (s / 2) (t - t') : ℂ) = 0 := by
          rw [Finset.mul_sum, ← hg]
          refine Finset.sum_congr rfl fun t' _ ↦ ?_
          ring
        exact (mul_eq_zero.mp this).resolve_left hc0'
      rw [hsum]
      simp
  rw [hcross, Complex.zero_re, sub_zero] at hIBP
  -- The row factor of `v`.
  have hvspec : LineSobHasSpectrum s η v U := ⟨(lineSobProfile_continuous s T c).measurable, hv⟩
  obtain ⟨-, hΦ⟩ := lineRowFactor_eq hs2.le hvspec
  have hUn (τ : ℝ) : ‖U τ‖ = ‖f τ‖ := by rw [hUf, norm_mul, hEn, one_mul]
  have hΦ2 : lineRowFactor s η v = Real.sqrt ((lineTwoScalar F : ℝ) / 2 *
      ∫ τ, ‖f τ‖ ^ 2 * lineRowW2 σ τ) := by
    rw [hΦ]
    congr 2
    refine integral_congr_ae (ae_of_all _ fun τ ↦ ?_)
    simp only [hUn, lineRowWeight_eq_W2, hσdef]
  rw [hΦ2, ← Real.sqrt_sq (norm_nonneg w), hw2, hIBP]
  congr 1
  ring

end Approx

section Limit

attribute [local instance] instIdeleClassMeasurableSpaceSec1 instIdeleClassBorelSpaceSec1
  instIdeleClassT2Sec1 instIdeleClassLocallyCompactSec1 instIdeleClassSecondCountableSec1
  instIdeleClassHaarMeasureSec1
attribute [local instance] uniformContinuousConstSMul_of_continuousConstSMul

variable {F : Type*} [Field F] [NumberField F]

local notation "C𝔽" => IdeleClassGroup (𝓞 F) F
local notation "C₁" => (ideleClassNorm F).ker
local notation "μ𝔽" => ideleClassTamagawaMeasure F
local notation "L" => logIdeleClassNorm F
local notation "W(" s ")" => CompactIntervalSobolev μ𝔽 (logIdeleClassNorm F) (-0) 0 s

/-- Minkowski's inequality for a nonnegative weight `ω`. -/
private theorem sqrt_integral_add_le {A B : ℝ → ℂ} {ω : ℝ → ℝ} (hA : Measurable A)
    (hB : Measurable B) (hω : Measurable ω) (hω0 : ∀ τ, 0 ≤ ω τ)
    (hAi : Integrable fun τ ↦ ‖A τ‖ ^ 2 * ω τ) (hBi : Integrable fun τ ↦ ‖B τ‖ ^ 2 * ω τ) :
    Real.sqrt (∫ τ, ‖A τ + B τ‖ ^ 2 * ω τ) ≤
      Real.sqrt (∫ τ, ‖A τ‖ ^ 2 * ω τ) + Real.sqrt (∫ τ, ‖B τ‖ ^ 2 * ω τ) := by
  set a := ∫ τ, ‖A τ‖ ^ 2 * ω τ with haD
  set b := ∫ τ, ‖B τ‖ ^ 2 * ω τ with hbD
  have ha : 0 ≤ a := integral_nonneg fun τ ↦ mul_nonneg (sq_nonneg _) (hω0 τ)
  have hb : 0 ≤ b := integral_nonneg fun τ ↦ mul_nonneg (sq_nonneg _) (hω0 τ)
  -- Cauchy–Schwarz for `∫ |A| |B| ω`.
  have hsq (τ : ℝ) : Real.sqrt (ω τ) ^ 2 = ω τ := Real.sq_sqrt (hω0 τ)
  have hfAm : MemLp (fun τ ↦ ‖A τ‖ * Real.sqrt (ω τ)) 2 :=
    (memLp_two_iff_integrable_sq (hA.norm.mul hω.sqrt).aestronglyMeasurable).2
      (hAi.congr (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply, mul_pow, hsq]))
  have hfBm : MemLp (fun τ ↦ ‖B τ‖ * Real.sqrt (ω τ)) 2 :=
    (memLp_two_iff_integrable_sq (hB.norm.mul hω.sqrt).aestronglyMeasurable).2
      (hBi.congr (ae_of_all _ fun τ ↦ by simp only [Pi.mul_apply, mul_pow, hsq]))
  have hCS := integral_mul_le_Lp_mul_Lq_of_nonneg (μ := volume) Real.HolderConjugate.two_two
    (ae_of_all _ fun τ ↦ show (0 : ℝ) ≤ ‖A τ‖ * Real.sqrt (ω τ) by positivity)
    (ae_of_all _ fun τ ↦ show (0 : ℝ) ≤ ‖B τ‖ * Real.sqrt (ω τ) by positivity)
    (by simpa using hfAm) (by simpa using hfBm)
  have e1 : (∫ τ, (‖A τ‖ * Real.sqrt (ω τ)) ^ (2 : ℝ)) = a :=
    integral_congr_ae (ae_of_all _ fun τ ↦ by
      dsimp only
      rw [Real.rpow_two, mul_pow, hsq])
  have e2 : (∫ τ, (‖B τ‖ * Real.sqrt (ω τ)) ^ (2 : ℝ)) = b :=
    integral_congr_ae (ae_of_all _ fun τ ↦ by
      dsimp only
      rw [Real.rpow_two, mul_pow, hsq])
  have e3 : (∫ τ, ‖A τ‖ * Real.sqrt (ω τ) * (‖B τ‖ * Real.sqrt (ω τ))) =
      ∫ τ, ‖A τ‖ * ‖B τ‖ * ω τ :=
    integral_congr_ae (ae_of_all _ fun τ ↦ by
      dsimp only
      rw [show ‖A τ‖ * Real.sqrt (ω τ) * (‖B τ‖ * Real.sqrt (ω τ)) =
        ‖A τ‖ * ‖B τ‖ * Real.sqrt (ω τ) ^ 2 by ring, hsq])
  rw [e1, e2, e3, ← Real.sqrt_eq_rpow, ← Real.sqrt_eq_rpow] at hCS
  have hABi : Integrable fun τ ↦ ‖A τ‖ * ‖B τ‖ * ω τ := by
    refine ((hAi.add hBi).const_mul 2⁻¹).mono'
      ((hA.norm.mul hB.norm).mul hω).aestronglyMeasurable (ae_of_all _ fun τ ↦ ?_)
    rw [Real.norm_of_nonneg (by have := hω0 τ; positivity)]
    simp only [Pi.add_apply]
    nlinarith [hω0 τ, mul_nonneg (sq_nonneg (‖A τ‖ - ‖B τ‖)) (hω0 τ)]
  have hsum : ∫ τ, ‖A τ + B τ‖ ^ 2 * ω τ ≤ a + 2 * (∫ τ, ‖A τ‖ * ‖B τ‖ * ω τ) + b := by
    have hI : Integrable fun τ ↦ ‖A τ‖ ^ 2 * ω τ + 2 * (‖A τ‖ * ‖B τ‖ * ω τ) + ‖B τ‖ ^ 2 * ω τ :=
      (hAi.add (hABi.const_mul 2)).add hBi
    calc ∫ τ, ‖A τ + B τ‖ ^ 2 * ω τ ≤
          ∫ τ, ‖A τ‖ ^ 2 * ω τ + 2 * (‖A τ‖ * ‖B τ‖ * ω τ) + ‖B τ‖ ^ 2 * ω τ := by
          refine integral_mono_of_nonneg (ae_of_all _ fun τ ↦ mul_nonneg (sq_nonneg _) (hω0 τ))
            hI (ae_of_all _ fun τ ↦ ?_)
          have h := norm_add_le (A τ) (B τ)
          have h2 : ‖A τ + B τ‖ ^ 2 ≤ (‖A τ‖ + ‖B τ‖) ^ 2 :=
            pow_le_pow_left₀ (norm_nonneg _) h 2
          have := mul_le_mul_of_nonneg_right h2 (hω0 τ)
          dsimp only
          nlinarith
      _ = a + 2 * (∫ τ, ‖A τ‖ * ‖B τ‖ * ω τ) + b := by
          have i1 : Integrable fun τ ↦ ‖A τ‖ ^ 2 * ω τ + 2 * (‖A τ‖ * ‖B τ‖ * ω τ) :=
            hAi.add (hABi.const_mul 2)
          have i2 : Integrable fun τ ↦ 2 * (‖A τ‖ * ‖B τ‖ * ω τ) := hABi.const_mul 2
          rw [integral_add i1 hBi, integral_add hAi i2, integral_const_mul]
  rw [Real.sqrt_le_left (by positivity)]
  have hs := Real.sq_sqrt ha
  have hs' := Real.sq_sqrt hb
  calc _ ≤ a + 2 * (∫ τ, ‖A τ‖ * ‖B τ‖ * ω τ) + b := hsum
    _ ≤ a + 2 * (Real.sqrt a * Real.sqrt b) + b := by gcongr
    _ = (Real.sqrt a + Real.sqrt b) ^ 2 := by rw [add_sq, hs, hs']; ring

/-- The spectrum of a difference is the difference of the spectra. -/
theorem lineSob_hasSpectrum_sub {s : ℝ} {η : PontryaginDual C𝔽} {a b : W(s)} {U V : ℝ → ℂ}
    (ha : LineSobHasSpectrum s η a U) (hb : LineSobHasSpectrum s η b V) :
    LineSobHasSpectrum s η (a - b) (fun τ ↦ U τ - V τ) := by
  refine ⟨ha.1.sub hb.1, ?_⟩
  filter_upwards [(lineTwo_ac (F := F) 0 s).ae_le (Lp.coeFn_sub a b), ha.2, hb.2] with y h1 h2 h3
  rw [h1, Pi.sub_apply, h2, h3]
  ring

/-- `‖u‖_{s/2 - 1} ≤ ‖u‖`. -/
theorem lineSobLowNorm_le_norm {s : ℝ} {η : PontryaginDual C𝔽} {u : W(s)} {U : ℝ → ℂ}
    (hU : LineSobHasSpectrum s η u U) : lineSobLowNorm s η u ≤ ‖u‖ := by
  obtain ⟨hi1, e1⟩ := lineSobLowNorm_eq hU
  have hn := lineSob_norm_sq s u (fun y ↦ star (η y : ℂ)) (fun y ↦ by simp) U hU.1 hU.2
  have hi2 := (lineSob_inner_eq_of_hasSpectrum hU hU).1
  have hi2' : Integrable fun τ ↦ ‖U τ‖ ^ 2 * (1 + τ ^ 2) ^ (s / 2) := by
    refine hi2.norm.congr (ae_of_all _ fun τ ↦ ?_)
    have hp : (0 : ℝ) ≤ (1 + τ ^ 2) ^ (s / 2) := by positivity
    simp only [norm_mul, norm_star, Complex.norm_real, Real.norm_of_nonneg hp]
    ring
  rw [e1, ← Real.sqrt_sq (norm_nonneg u), hn]
  refine Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left (integral_mono hi1 hi2' fun τ ↦ ?_)
    (lineTwoScalar_pos (F := F)).le)
  exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le
    (by nlinarith [sq_nonneg τ]) (by linarith)) (sq_nonneg _)

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 ≤ s`). The row factor is Lipschitz on
the vectors of one type with spectra: `|Φ(a) - Φ(b)| ≤ √(s(s - 1)/2) ‖a - b‖`.
Reconstruction: The paper does not state this; Minkowski's inequality for the commutator form and
`lineRowFactor_bounds`. -/
theorem abs_lineRowFactor_sub_le {s : ℝ} (hs : 2 ≤ s) {η : PontryaginDual C𝔽} {a b : W(s)}
    {U V : ℝ → ℂ} (ha : LineSobHasSpectrum s η a U) (hb : LineSobHasSpectrum s η b V) :
    |lineRowFactor s η a - lineRowFactor s η b| ≤ Real.sqrt (s / 2 * (s - 1)) * ‖a - b‖ := by
  have hab := lineSob_hasSpectrum_sub ha hb
  have hc : 0 ≤ (lineTwoScalar F : ℝ) / 2 := by have := lineTwoScalar_pos (F := F); positivity
  set ω : ℝ → ℝ := fun τ ↦ (lineTwoScalar F : ℝ) / 2 * lineRowWeight s τ with hω
  have hω0 (τ : ℝ) : 0 ≤ ω τ :=
    mul_nonneg hc ((by positivity : (0 : ℝ) ≤ s * (1 + τ ^ 2) ^ (s / 2 - 1)).trans
      (lineRowWeight_bounds hs τ).1)
  have hωm : Measurable ω := by simp only [hω]; unfold lineRowWeight; fun_prop
  have hΦ {x : W(s)} {X : ℝ → ℂ} (hx : LineSobHasSpectrum s η x X) :
      Integrable (fun τ ↦ ‖X τ‖ ^ 2 * ω τ) ∧
        lineRowFactor s η x = Real.sqrt (∫ τ, ‖X τ‖ ^ 2 * ω τ) := by
    obtain ⟨hi, e⟩ := lineRowFactor_eq hs hx
    refine ⟨(hi.const_mul ((lineTwoScalar F : ℝ) / 2)).congr (ae_of_all _ fun τ ↦ by
      simp only [hω]; ring), ?_⟩
    rw [e, ← integral_const_mul]
    congr 2
    funext τ
    simp only [hω]
    ring
  obtain ⟨hia, ea⟩ := hΦ ha
  obtain ⟨hib, eb⟩ := hΦ hb
  obtain ⟨hiab, eab⟩ := hΦ hab
  have hd : lineRowFactor s η (a - b) ≤ Real.sqrt (s / 2 * (s - 1)) * ‖a - b‖ :=
    (lineRowFactor_bounds hs η (a - b)).2.trans
      (mul_le_mul_of_nonneg_left (lineSobLowNorm_le_norm hab) (Real.sqrt_nonneg _))
  have h1 : lineRowFactor s η a ≤ lineRowFactor s η b + lineRowFactor s η (a - b) := by
    rw [ea, eb, eab]
    have := sqrt_integral_add_le hb.1 (hab.1) hωm hω0 hib hiab
    simpa only [add_sub_cancel] using this
  have h2 : lineRowFactor s η b ≤ lineRowFactor s η a + lineRowFactor s η (a - b) := by
    rw [ea, eb, eab]
    have := sqrt_integral_add_le ha.1 (hab.1.neg) hωm hω0 hia
      (hiab.congr (ae_of_all _ fun τ ↦ by simp only [Pi.neg_apply, norm_neg]))
    simp only [Pi.neg_apply, neg_sub, add_sub_cancel, norm_neg] at this
    rwa [show (fun τ ↦ ‖V τ - U τ‖ ^ 2 * ω τ) = fun τ ↦ ‖U τ - V τ‖ ^ 2 * ω τ from
      funext fun τ ↦ by rw [norm_sub_rev]] at this
  rw [abs_le]
  constructor <;> linarith

open Classical in
/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s ≤ 3`). The bridge between the two
definitions of the row factor. For the isometric lift `u = S_a x_j` of a basis vector at the
ordinate `γ` there are Bessel combinations `v_n → u`, with spectra `U_n = lineSobProfile s T_n c_n`
(profiles `ψ_n = c_F ∑ c_t k_{s/2}(· - t)`, `ψ_n(t) = δ_{t γ}` on the nodes), and vectors `w_n` with
spectra `i U_n' - γ U_n`, the spectra of the profiles `(ξ - γ) ψ_n`, such that
`‖w_n‖ = Φ(v_n)` for every `n` and `‖w_n‖ → Φ(u) = lineRowFactor s (χ ω) u`.
Reconstruction: The paper does not state this. It is the identity (Φ1) of the notes on #7406
(report, §1; round 2, §1.1–1.2) in the form available without §1.1: the orthogonality is exact on
the approximants (`lineRowFactor_eq_norm_of_bessel`) and `Φ` is continuous
(`abs_lineRowFactor_sub_le`).
Deviation: The notes state `Φ_j = ‖(ξ - γ) ψ_j‖` for the profile `ψ_j` of the lift itself. What is
proved is equality `‖(ξ - γ) ψ_n‖ = Φ(v_n)` on every approximant and the convergence of these norms
to `Φ_j`; it does not give a vector with profile `(ξ - γ) ψ_j`, which would need `w_n` to
converge. -/
theorem lineRowFactor_lift_eq_lim (a : ℝ) {s : ℝ} (hα : (0 : ℝ) ≤ 0) (hI : (-0 : ℝ) ≤ 0)
    (hs : (0 : ℝ) ≤ s) (hs2 : 2 < s) (hs3 : s ≤ 3)
    (χ : PontryaginDual C₁ → PontryaginDual C𝔽) (hχ : IsSpectralBasepointChoice χ)
    (x : SpectralStripJetIndex χ a 0 s → spectralSobolevQuotient F a hI hs)
    (f : SpectralStripJetIndex χ a 0 s → StrongDual ℂ (spectralSobolevQuotient F a hI hs))
    (hb : IsSpectralMarkushevichBasis x f ∧ ∀ j, spectralSobolevDualEmbedding F a hI hs (f j) =
      (spectralStripJet_memLp χ hα hs j).toLp
        (spectralZeroJet (χ j.val.1) j.val.2.1 j.val.2.2.1 j.val.2.2.2))
    (j : SpectralStripJetIndex χ a 0 s) :
    ∃ (v w : ℕ → W(s)) (T : ℕ → Finset ℝ) (c : ℕ → ℝ → ℂ),
      Tendsto v atTop
        (𝓝 ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x j)).val) ∧
      (∀ n, LineSobHasSpectrum s (χ j.val.1) (v n) (lineSobProfile s (T n) (c n))) ∧
      (∀ n, LineSobHasProfile s (χ j.val.1) (v n)
        (fun ξ ↦ ((lineTwoScalar F : ℝ) : ℂ) * besselInterp (s / 2) (T n) (c n) ξ)) ∧
      (∀ n, ∀ u ∈ T n, ∑ t ∈ T n, c n t * ((lineTwoScalar F : ℂ) *
        (besselKernel (s / 2) (u - t) : ℂ)) = if u = j.val.2.2.1 then 1 else 0) ∧
      (∀ n, LineSobHasSpectrum s (χ j.val.1) (w n) (fun τ ↦
        Complex.I * deriv (lineSobProfile s (T n) (c n)) τ -
          j.val.2.2.1 * lineSobProfile s (T n) (c n) τ)) ∧
      (∀ n, ‖w n‖ = lineRowFactor s (χ j.val.1) (v n)) ∧
      Tendsto (fun n ↦ ‖w n‖) atTop (𝓝 (lineRowFactor s (χ j.val.1)
        ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x j)).val)) := by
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
  choose T _ c hgram hae using fun n ↦ hSprof (Sn n)
  have hspec (n : ℕ) : LineSobHasSpectrum s (χ j.val.1) (vS (Sn n)) (lineSobProfile s (T n) (c n)) :=
    ⟨(lineSobProfile_continuous s (T n) (c n)).measurable, hae n⟩
  choose w hw hwn using fun n ↦
    lineRowFactor_eq_norm_of_bessel hs2 (χ j.val.1) (T n) (c n) j.val.2.2.1 (hgram n) (hae n)
  obtain ⟨U, hU⟩ := lineFrac_lift_hasSpectrum a hα hI hs hs2 hs3 χ hχ x f hb j
  refine ⟨fun n ↦ vS (Sn n), w, T, c, hvlim, hspec,
    fun n ↦ (lineFrac_besselInterp_hasProfile hs2 (by linarith) _ (T n) (c n) (hae n)).2,
    hgram, hw, hwn, ?_⟩
  simp_rw [hwn]
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hK := tendsto_iff_norm_sub_tendsto_zero.mp hvlim
  refine squeeze_zero (fun n ↦ norm_nonneg _) (fun n ↦ ?_)
    (by simpa using hK.const_mul (Real.sqrt (s / 2 * (s - 1))))
  rw [Real.norm_eq_abs]
  exact abs_lineRowFactor_sub_le hs2.le (hspec n) hU

end Limit

end RiemannMasullo
