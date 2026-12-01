import Mathlib
set_option maxSynthPendingDepth 3

/-! Probe: two-sided bounds on `Γ(1/4)` from the Bohr–Mollerup sandwich
`logGammaSeq x n ≤ log Γ x ≤ x log (n+1) - x log n + logGammaSeq x n` (`0 < x ≤ 1`, `n ≠ 0`),
read in exponential form `n^x n! / ∏_{m ≤ n} (x + m) ≤ Γ x ≤ (n+1)^x n! / ∏_{m ≤ n} (x + m)`. -/

open Real Finset

namespace Probe

theorem exp_logGammaSeq {x : ℝ} (hx : 0 < x) (n : ℕ) (hn : n ≠ 0) :
    exp (BohrMollerup.logGammaSeq x n) = (n : ℝ) ^ x * n.factorial / ∏ m ∈ range (n + 1), (x + m) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero hn
  have hpos : ∀ m ∈ range (n + 1), 0 < x + (m : ℝ) := fun m _ ↦ by positivity
  unfold BohrMollerup.logGammaSeq
  rw [exp_sub, exp_add, exp_sum, prod_congr rfl fun m hm ↦ exp_log (hpos m hm),
    exp_log (by positivity), mul_comm x, ← rpow_def_of_pos hn']

theorem Gamma_ge {x : ℝ} (hx : 0 < x) (n : ℕ) (hn : n ≠ 0) :
    (n : ℝ) ^ x * n.factorial / ∏ m ∈ range (n + 1), (x + m) ≤ Gamma x := by
  have h := BohrMollerup.ge_logGammaSeq convexOn_log_Gamma
    (fun {y} hy ↦ by simp [Gamma_add_one hy.ne', log_mul hy.ne' (Gamma_pos_of_pos hy).ne', add_comm])
    hx hn
  simp only [Function.comp, Gamma_one, log_one, zero_add] at h
  rw [← exp_logGammaSeq hx n hn, ← exp_log (Gamma_pos_of_pos hx)]
  exact exp_le_exp.mpr h

theorem Gamma_le {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) (n : ℕ) (hn : n ≠ 0) :
    Gamma x ≤ ((n : ℝ) + 1) ^ x * n.factorial / ∏ m ∈ range (n + 1), (x + m) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero hn
  have h := BohrMollerup.le_logGammaSeq convexOn_log_Gamma
    (fun {y} hy ↦ by simp [Gamma_add_one hy.ne', log_mul hy.ne' (Gamma_pos_of_pos hy).ne', add_comm])
    hx hx1 n
  simp only [Function.comp, Gamma_one, log_one, zero_add] at h
  have hP : 0 < ∏ m ∈ range (n + 1), (x + (m : ℝ)) := prod_pos fun m _ ↦ by positivity
  rw [← exp_log (Gamma_pos_of_pos hx)]
  calc exp (log (Gamma x)) ≤ exp (x * log (n + 1) - x * log n + BohrMollerup.logGammaSeq x n) :=
        exp_le_exp.mpr h
    _ = ((n : ℝ) + 1) ^ x * n.factorial / ∏ m ∈ range (n + 1), (x + m) := by
        rw [exp_add, exp_logGammaSeq hx n hn, exp_sub, mul_comm x, mul_comm x,
          ← rpow_def_of_pos (by positivity), ← rpow_def_of_pos hn']
        field_simp

/-- `n = 16`: `16^(1/4) = 2`. -/
theorem gamma_quarter_gt16 : (3.5 : ℝ) < Gamma (1 / 4) := by
  refine lt_of_lt_of_le ?_ (Gamma_ge (x := 1 / 4) (by norm_num) 16 (by norm_num))
  have h16 : ((16 : ℕ) : ℝ) ^ ((1 : ℝ) / 4) = 2 := by
    rw [show ((16 : ℕ) : ℝ) = 2 ^ (4 : ℕ) by norm_num, ← rpow_natCast, ← rpow_mul (by norm_num)]
    norm_num
  rw [h16]
  simp only [prod_range_succ, prod_range_zero, Nat.factorial, Nat.cast_ofNat]
  norm_num

set_option maxRecDepth 100000 in
/-- `n = 256`: `256^(1/4) = 4`; relative width `(1/4) log(257/256) < 1e-3`. -/
theorem gamma_quarter_gt : (3.6225 : ℝ) < Gamma (1 / 4) := by
  refine lt_of_lt_of_le ?_ (Gamma_ge (x := 1 / 4) (by norm_num) 256 (by norm_num))
  have h : ((256 : ℕ) : ℝ) ^ ((1 : ℝ) / 4) = 4 := by
    rw [show ((256 : ℕ) : ℝ) = 4 ^ (4 : ℕ) by norm_num, ← rpow_natCast, ← rpow_mul (by norm_num)]
    norm_num
  rw [h]
  simp only [prod_range_succ, prod_range_zero, Nat.cast_ofNat]
  norm_num [Nat.factorial]

set_option maxRecDepth 100000 in
/-- The matching upper bound at `n = 256`, with `257^(1/4) < 4.004`. -/
theorem gamma_quarter_lt : Gamma (1 / 4) < (3.6293 : ℝ) := by
  refine lt_of_le_of_lt (Gamma_le (x := 1 / 4) (by norm_num) (by norm_num) 256 (by norm_num)) ?_
  have h0 : (0 : ℝ) ≤ ((256 : ℕ) + 1 : ℝ) ^ ((1 : ℝ) / 4) := by positivity
  have h4 : (((256 : ℕ) + 1 : ℝ) ^ ((1 : ℝ) / 4)) ^ (4 : ℕ) = 257 := by
    rw [← rpow_natCast, ← rpow_mul (by positivity)]; norm_num
  have hb : ((256 : ℕ) + 1 : ℝ) ^ ((1 : ℝ) / 4) < 4.004 := by
    by_contra h
    push Not at h
    have : (4.004 : ℝ) ^ 4 ≤ (((256 : ℕ) + 1 : ℝ) ^ ((1 : ℝ) / 4)) ^ 4 := by gcongr
    rw [h4] at this
    norm_num at this
  have hP : (0 : ℝ) < ∏ m ∈ range (256 + 1), ((1 : ℝ) / 4 + m) := prod_pos fun m _ ↦ by positivity
  calc ((256 : ℕ) + 1 : ℝ) ^ ((1 : ℝ) / 4) * (Nat.factorial 256 : ℝ) / ∏ m ∈ range (256 + 1), ((1 : ℝ) / 4 + m)
      ≤ 4.004 * (Nat.factorial 256 : ℝ) / ∏ m ∈ range (256 + 1), ((1 : ℝ) / 4 + m) := by
        gcongr
    _ < 3.6293 := by
        simp only [prod_range_succ, prod_range_zero, Nat.cast_ofNat]
        norm_num [Nat.factorial]

#print axioms gamma_quarter_gt
#print axioms gamma_quarter_lt

end Probe
