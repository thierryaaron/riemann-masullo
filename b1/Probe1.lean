import Mathlib
set_option maxSynthPendingDepth 3

open Real

/-- A quarter power by norm_num: `3^(1/4) < 1.3161` because `1.3161^4 > 3`. -/
example : (3 : ℝ) ^ ((4 : ℕ)⁻¹ : ℝ) < 1.3161 := by
  have h0 : (0 : ℝ) ≤ 3 ^ ((4 : ℕ)⁻¹ : ℝ) := by positivity
  have h4 : ((3 : ℝ) ^ ((4 : ℕ)⁻¹ : ℝ)) ^ (4 : ℕ) = 3 := Real.rpow_inv_natCast_pow (by norm_num) (by norm_num)
  by_contra h
  push Not at h
  have : (1.3161 : ℝ) ^ 4 ≤ ((3 : ℝ) ^ ((4 : ℕ)⁻¹ : ℝ)) ^ 4 := by gcongr
  rw [h4] at this
  norm_num at this

/-- `cos (π/8)` to five digits. -/
example : 0.92387 < cos (π / 8) ∧ cos (π / 8) < 0.92388 := by
  rw [cos_pi_div_eight]
  have hs2l : (1.41421356 : ℝ) < √2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have hs2u : √2 < (1.41421357 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  constructor
  · rw [lt_div_iff₀ (by norm_num), Real.lt_sqrt (by norm_num)]; nlinarith
  · rw [div_lt_iff₀ (by norm_num), Real.sqrt_lt' (by norm_num)]; nlinarith

-- The constants that the dyadic grid needs, as Mathlib names them.
#check @Real.Gamma_one_half_eq
#check @Real.Gamma_mul_Gamma_one_sub
#check @Real.Gamma_mul_Gamma_add_half
#check @integral_exp_neg_rpow
#check @Real.pi_gt_d6
#check @Real.pi_lt_d6
#check @Real.log_two_gt_d9
#check @Real.BohrMollerup.le_logGammaSeq
#check @Real.convexOn_log_Gamma
#check @intervalIntegral.integral_comp_mul_deriv
#check @MeasureTheory.integral_mul_le_Lp_mul_Lq_of_nonneg
