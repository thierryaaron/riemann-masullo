module

public import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineRowFactor
import RiemannMasullo.Ch10_TraceSpectral.Sec1
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineTwo
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineMid
import RiemannMasullo.Ch10_TraceSpectral.Sec4b_StripSpacing
import RiemannMasullo.ForMathlib.Analysis.Fourier.BesselKernelBounds
import Mathlib.Algebra.Order.Chebyshev

/-! # The first-moment lemma for clusters of zeros at width zero and `2 < s ≤ 3`

Theorem 10.4.3.5(2), p. 472 (`Isolated.spectralStripGeometricKernel_blocks_bddAbove`), at width
`α = 0` and Sobolev order `2 < s ≤ 3` (#7406). None of the statements of this file is a statement
of the paper: they are step L4 of the Lean plan of the notes on the triple separation of #7406
(round 2, §3; report, §2.1). The lemma says that a cluster of `n` zeros of one type, of diameter
`d`, isolated from the other zeros of its type at scale `r`, forces a large row factor
`lineRowFactor` at one of its zeros; with the converse row bound of the notes (§1.6) it bounds
how tight a cluster the open statement allows (weak triple separation, step L5).

* `lineFrac_cluster_moment_core`: for every modulus `ρ` of the Bessel kernel on the cluster,
  `K(0) - K(γ - γ') ≤ ρ`, some zero `ζ` of the cluster has
  `d ≤ P ρ n^{3/2} (4r)^{(1-s)/2} ‖S_a x_ζ‖_{s/2-1}`, with `P` depending on `s` and `F` only.
* `lineFrac_cluster_firstMoment` (`2 < s < 3`):
  `Φ_ζ ≥ c n^{-3/2} r^{(s-1)/2} d^{2-s}`.
* `lineFrac_cluster_firstMoment_three` (`s = 3`): `Φ_ζ ≥ c n^{-3/2} r d^{-1} / (1 + log(1/d))`.

The proof (report, §2.1, with the corrections of the referee report, §3.1): let `u_w = γ_w - t̄`
on the cluster `C`, `t̄` its mean, and `g = ∑ u_w S_a x_w`, the lift of the coordinates `u`.
* The test vector `w` with profile `(ξ - t̄) χ((ξ - t̄)/(4r))` has the coordinates of `g`, so
  `‖g‖² = ⟪g, w⟫ ≤ ∑ |u_w| ‖S_a x_w‖_{σ-1} ‖w‖_{σ+1}` (duality, `lineSob_inner_le_lowNorm_mul`),
  and `‖w‖²_{σ+1} = O(r^{1-s})` (`fracEnergy_scaled_bump` at `m = 2`).
* The Riesz combination `k = ∑ u_w R_w` has `⟪k, g⟫ = ∑ u_w²` and, since `∑ u_w = 0`,
  `‖k‖² = c ∑ u_v u_w K(γ_v - γ_w) ≤ c ρ (∑ |u_w|)²`. Cauchy–Schwarz `(∑ u²)² ≤ ‖k‖² ‖g‖²` replaces
  the Schur complement of the notes.
* `∑ u² ≥ d²/2` and `(∑ |u|)² ≤ n ∑ u²`.

This file does not import `Sec4b_Isolated`.
-/

@[expose] public noncomputable section

open Filter Function MeasureTheory NumberField Set UniformSpace
open scoped NNReal ENNReal NumberField.AdeleRing TensorProduct Topology InnerProductSpace

namespace RiemannMasullo

set_option quotPrecheck false

section ClusterMoment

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

/-- The bump `ϑ` with `ϑ = 1` on `[-1/4, 1/4]` and support in `(-1/2, 1/2)`. -/
private def clusterBump : ContDiffBump (0 : ℝ) := ⟨1 / 4, 1 / 2, by norm_num, by norm_num⟩

/-- The test profile `y ↦ y ϑ(y)`. -/
private def clusterTest (y : ℝ) : ℂ := (y : ℂ) * (clusterBump y : ℂ)

private theorem clusterTest_contDiff (k : ℕ) : ContDiff ℝ k clusterTest := by
  unfold clusterTest
  exact Complex.ofRealCLM.contDiff.mul
    (Complex.ofRealCLM.contDiff.comp clusterBump.contDiff)

private theorem clusterTest_eq {y : ℝ} (hy : |y| ≤ 1 / 4) : clusterTest y = y := by
  have h : clusterBump y = 1 := clusterBump.one_of_mem_closedBall (by
    rw [Metric.mem_closedBall, dist_zero_right, Real.norm_eq_abs]
    exact hy)
  simp [clusterTest, h]

private theorem clusterTest_zero {y : ℝ} (hy : 1 / 2 ≤ |y|) : clusterTest y = 0 := by
  have h : clusterBump y = 0 := by
    rw [← Function.notMem_support, clusterBump.support_eq, Metric.mem_ball, dist_zero_right,
      Real.norm_eq_abs, not_lt]
    exact hy
  simp [clusterTest, h]

/-- The quotient map sends the isometric lift back to the basis vector. -/
private theorem cluster_mkQ_lift {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (N : Submodule ℂ E) [N.HasOrthogonalProjection] (v : E ⧸ N) :
    N.mkQ (N.quotientEquivOrthogonal v).val = v := by
  rw [Submodule.mkQ_apply, ← N.quotientEquivOrthogonal_symm_eq_mk _
    (N.quotientEquivOrthogonal v).property]
  exact N.quotientEquivOrthogonal.symm_apply_apply v

/-- A point of a finite set of reals lies within the diameter of the mean. -/
private theorem abs_sub_mean_le {ι : Type*} (C : Finset ι) (γ : ι → ℝ) {d : ℝ}
    (hd : ∀ l ∈ C, ∀ l' ∈ C, |γ l - γ l'| ≤ d) {l : ι} (hl : l ∈ C) :
    |γ l - (∑ k ∈ C, γ k) / C.card| ≤ d := by
  have hn : (0 : ℝ) < C.card := by exact_mod_cast Finset.card_pos.mpr ⟨l, hl⟩
  have he : γ l - (∑ k ∈ C, γ k) / C.card = (∑ k ∈ C, (γ l - γ k)) / C.card := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul]
    field_simp
  rw [he, abs_div, abs_of_pos hn, div_le_iff₀ hn]
  calc |∑ k ∈ C, (γ l - γ k)| ≤ ∑ k ∈ C, |γ l - γ k| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _k ∈ C, d := Finset.sum_le_sum fun k hk ↦ hd l hl k hk
    _ = d * C.card := by rw [Finset.sum_const, nsmul_eq_mul, mul_comm]

/-- With `∑ u = 0`, `0 ≤ K₀ - K l m ≤ ρ` on the cluster:
`∑ ∑ u_l u_m K l m ≤ ρ (∑ |u|)²`. -/
private theorem cluster_quad_le {ι : Type*} (C : Finset ι) (u : ι → ℝ) (K : ι → ι → ℝ)
    (K₀ ρ : ℝ) (hsum : ∑ l ∈ C, u l = 0) (h0 : ∀ l ∈ C, ∀ m ∈ C, 0 ≤ K₀ - K l m)
    (hρ : ∀ l ∈ C, ∀ m ∈ C, K₀ - K l m ≤ ρ) :
    ∑ l ∈ C, ∑ m ∈ C, u l * u m * K l m ≤ ρ * (∑ l ∈ C, |u l|) ^ 2 := by
  have e : ∑ l ∈ C, ∑ m ∈ C, u l * u m * K l m =
      ∑ l ∈ C, ∑ m ∈ C, u l * u m * (K l m - K₀) := by
    have h2 : ∑ l ∈ C, ∑ m ∈ C, u l * u m * K₀ = 0 := by
      simp_rw [mul_assoc, ← Finset.mul_sum, ← Finset.sum_mul, hsum, zero_mul]
    simp_rw [mul_sub, Finset.sum_sub_distrib, h2, sub_zero]
  rw [e, sq, Finset.sum_mul_sum, Finset.mul_sum]
  refine Finset.sum_le_sum fun l hl ↦ ?_
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun m hm ↦ ?_
  have ha := h0 l hl m hm
  have hb := hρ l hl m hm
  have h1 : u l * u m * (K l m - K₀) ≤ |u l| * |u m| * (K₀ - K l m) := by
    rw [← abs_mul]
    nlinarith [neg_abs_le (u l * u m), le_abs_self (u l * u m)]
  have h2 : |u l| * |u m| * (K₀ - K l m) ≤ |u l| * |u m| * ρ :=
    mul_le_mul_of_nonneg_left hb (by positivity)
  linarith

set_option maxHeartbeats 1600000 in
/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s ≤ 3`). The core of the first-moment
lemma. Let `C` be a finite set of jets of one type `ω`, with ordinates of diameter at most `d`,
two of them at distance at least `d > 0`, mean `t̄`, and no other jet of type `ω` within `2r` of
`t̄`, `d ≤ r ≤ 1/4`. If `K(0) - K(γ - γ') ≤ ρ` for the Bessel kernel `K = k_{s/2}` and the
ordinates `γ, γ'` of the cluster, then some `ζ ∈ C` has
`d ≤ P ρ n^{3/2} (4r)^{(1-s)/2} ‖S_a x_ζ‖_{s/2-1}`, `n = |C|`, with `P` depending on `s` and `F`
only.
Reconstruction: The paper does not state this; it is the first-moment lemma of the notes on
#7406 (report, §2.1; round 2, §3, L4), with the Schur complement replaced by Cauchy–Schwarz
against the Riesz combination `∑ u_w R_w` (see the module docstring). -/
theorem lineFrac_cluster_moment_core (a : ℝ) {s : ℝ} (hα : (0 : ℝ) ≤ 0) (hI : (-0 : ℝ) ≤ 0)
    (hs : (0 : ℝ) ≤ s) (hs2 : 2 < s) (hs3 : s ≤ 3)
    (χ : PontryaginDual C₁ → PontryaginDual C𝔽) (hχ : IsSpectralBasepointChoice χ) :
    ∃ P : ℝ, 0 < P ∧ ∀ (x : SpectralStripJetIndex χ a 0 s → spectralSobolevQuotient F a hI hs)
      (f : SpectralStripJetIndex χ a 0 s → StrongDual ℂ (spectralSobolevQuotient F a hI hs)),
      (IsSpectralMarkushevichBasis x f ∧ ∀ j, spectralSobolevDualEmbedding F a hI hs (f j) =
        (spectralStripJet_memLp χ hα hs j).toLp
          (spectralZeroJet (χ j.val.1) j.val.2.1 j.val.2.2.1 j.val.2.2.2)) →
      ∀ (C : Finset (SpectralStripJetIndex χ a 0 s)) (ω : PontryaginDual C₁) (d r ρ : ℝ),
      (∀ l ∈ C, l.val.1 = ω) → 0 < d → d ≤ r → r ≤ 1 / 4 →
      (∀ l ∈ C, ∀ l' ∈ C, |l.val.2.2.1 - l'.val.2.2.1| ≤ d) →
      (∃ l ∈ C, ∃ l' ∈ C, d ≤ |l.val.2.2.1 - l'.val.2.2.1|) →
      (∀ l : SpectralStripJetIndex χ a 0 s, l.val.1 = ω → l ∉ C →
        2 * r ≤ |l.val.2.2.1 - (∑ k ∈ C, k.val.2.2.1) / C.card|) →
      (∀ l ∈ C, ∀ l' ∈ C,
        besselKernel (s / 2) 0 - besselKernel (s / 2) (l.val.2.2.1 - l'.val.2.2.1) ≤ ρ) →
      ∃ ζ ∈ C, d ≤ P * ρ * ((C.card : ℝ) * Real.sqrt C.card) * (4 * r) ^ ((1 - s) / 2) *
        lineSobLowNorm s (χ ω)
          ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x ζ)).val := by
  classical
  have hs1 : 1 < s := by linarith
  have hσ : 1 / 2 < s / 2 := by linarith
  have hc : 0 < (lineTwoScalar F : ℝ) := lineTwoScalar_pos
  obtain ⟨D, hD, hbump⟩ := fracEnergy_scaled_bump (m := 2) (δ := s / 2 - 1) (by linarith)
    (by linarith) (clusterTest_contDiff 3) (fun y hy ↦ clusterTest_zero hy.le)
  obtain ⟨D₁, -, hbump₁⟩ := fracEnergy_scaled_bump (m := 1) (δ := s / 2 - 1) (by linarith)
    (by linarith) (clusterTest_contDiff 2) (fun y hy ↦ clusterTest_zero hy.le)
  set K₀ : ℝ := Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * D) + 1 with hK₀
  have hK₀pos : 0 < K₀ := by positivity
  refine ⟨Real.sqrt 2 * (lineTwoScalar F : ℝ) * K₀, by positivity, ?_⟩
  intro x f hb C ω d r ρ hCω hd hdr hr hdiam hpair hwin hρ
  set N := globalThetaSobolev F a hI hs with hN
  set lift : SpectralStripJetIndex χ a 0 s → W(s) := fun l ↦ (N.quotientEquivOrthogonal (x l)).val
    with hlift
  set γ : SpectralStripJetIndex χ a 0 s → ℝ := fun l ↦ l.val.2.2.1 with hγ
  set tb : ℝ := (∑ k ∈ C, γ k) / C.card with htb
  set u : SpectralStripJetIndex χ a 0 s → ℝ := fun l ↦ γ l - tb with hu
  obtain ⟨l₁, hl₁, l₂, hl₂, hd12⟩ := hpair
  have hCne : C.Nonempty := ⟨l₁, hl₁⟩
  have hn : (0 : ℝ) < C.card := by exact_mod_cast Finset.card_pos.mpr hCne
  have hr0 : 0 < r := hd.trans_le hdr
  have hu_sum : ∑ l ∈ C, u l = 0 := by
    simp only [hu, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, htb]
    field_simp
    ring
  have hu_le (l : SpectralStripJetIndex χ a 0 s) (hl : l ∈ C) : |u l| ≤ d :=
    abs_sub_mean_le C γ hdiam hl
  -- The lift of the coordinates `u`.
  set g : W(s) := ∑ l ∈ C, (u l : ℂ) • lift l with hg
  have hgN : g ∈ Nᗮ := Submodule.sum_mem _ fun l _ ↦
    Submodule.smul_mem _ _ (N.quotientEquivOrthogonal (x l)).property
  have hcoord_g (l : SpectralStripJetIndex χ a 0 s) :
      f l (N.mkQ g) = if l ∈ C then (u l : ℂ) else 0 := by
    simp only [hg, hlift, map_sum, map_smul, cluster_mkQ_lift, smul_eq_mul]
    by_cases hl : l ∈ C
    · rw [if_pos hl, Finset.sum_eq_single_of_mem l hl fun k _ hkl ↦ by
        rw [hb.1.2.1 k l hkl, mul_zero], hb.1.1 l, mul_one]
    · rw [if_neg hl]
      exact Finset.sum_eq_zero fun k hk ↦ by
        rw [hb.1.2.1 k l (fun h ↦ hl (h ▸ hk)), mul_zero]
  -- The test vector.
  set h : ℝ := 4 * r with hh
  have hh0 : 0 < h := by positivity
  have hh1 : h ≤ 1 := by linarith
  obtain ⟨had2, hE2⟩ := hbump (h : ℂ) h tb hh0 hh1
  obtain ⟨had1, -⟩ := hbump₁ (h : ℂ) h tb hh0 hh1
  set φ : ℝ → ℂ := fun ξ ↦ (h : ℂ) * clusterTest ((ξ - tb) / h) with hφ
  obtain ⟨w, hw⟩ := lineFrac_exists_profile hs2 (by linarith) (χ ω) had1
  have hcoord_w (l : SpectralStripJetIndex χ a 0 s) :
      f l (N.mkQ w) = if l ∈ C then (u l : ℂ) else 0 := by
    rw [lineFrac_coord a hα hI hs hs2 hs3 χ hχ f hb.2 l had1 hw]
    by_cases hl : l ∈ C
    · rw [if_pos (hCω l hl), if_pos hl]
      have hy : |(l.val.2.2.1 - tb) / h| ≤ 1 / 4 := by
        rw [abs_div, abs_of_pos hh0, div_le_iff₀ hh0]
        have := hu_le l hl
        simp only [hu, hγ] at this
        linarith
      show (h : ℂ) * clusterTest ((l.val.2.2.1 - tb) / h) = ((l.val.2.2.1 - tb : ℝ) : ℂ)
      rw [clusterTest_eq hy]
      have hh0' : (h : ℂ) ≠ 0 := by exact_mod_cast hh0.ne'
      push_cast
      field_simp
    · rw [if_neg hl]
      split_ifs with hω
      · have hy : 1 / 2 ≤ |(l.val.2.2.1 - tb) / h| := by
          rw [abs_div, abs_of_pos hh0, le_div_iff₀ hh0]
          have := hwin l hω hl
          linarith
        show (h : ℂ) * clusterTest ((l.val.2.2.1 - tb) / h) = 0
        rw [clusterTest_zero hy, mul_zero]
      · rfl
  have hmk : N.mkQ w = N.mkQ g :=
    lineMid_eq_of_coords x f hb.1 fun l ↦ by rw [hcoord_w, hcoord_g]
  have hwg : w - g ∈ N := by
    rw [Submodule.mkQ_apply, Submodule.mkQ_apply] at hmk
    exact (Submodule.Quotient.eq N).mp hmk
  have hgw : ⟪g, w⟫_ℂ = ⟪g, g⟫_ℂ := by
    have h0 : ⟪g, w - g⟫_ℂ = 0 := Submodule.inner_left_of_mem_orthogonal hwg hgN
    rwa [inner_sub_right, sub_eq_zero] at h0
  -- The spectra of the lifts and the largest norm of order `s/2 - 1` on the cluster.
  have hspec (l : SpectralStripJetIndex χ a 0 s) (hl : l ∈ C) :
      ∃ U, LineSobHasSpectrum s (χ ω) (lift l) U := by
    have := lineFrac_lift_hasSpectrum a hα hI hs hs2 hs3 χ hχ x f hb l
    rwa [hCω l hl] at this
  obtain ⟨ζ, hζ, hmax⟩ := C.exists_max_image (fun l ↦ lineSobLowNorm s (χ ω) (lift l)) hCne
  set M := lineSobLowNorm s (χ ω) (lift ζ) with hM
  have hM0 : 0 ≤ M := by
    rw [hM, lineSobLowNorm]
    split_ifs <;> positivity
  refine ⟨ζ, hζ, ?_⟩
  set H : ℝ := h ^ ((1 - s) / 2) with hH
  have hH0 : 0 < H := Real.rpow_pos_of_pos hh0 _
  -- The norm of the test vector at order `s/2 + 1`.
  have hKw : Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ *
      (fracEnergy 2 (s / 2 - 1) φ).toReal) ≤ K₀ * H := by
    have hE : (fracEnergy 2 (s / 2 - 1) φ).toReal ≤ D * H ^ 2 := by
      refine hE2.trans (le_of_eq ?_)
      rw [hH, Complex.norm_real, Real.norm_of_nonneg hh0.le, ← Real.rpow_natCast H 2,
        ← Real.rpow_mul hh0.le, ← Real.rpow_natCast h 2, mul_comm (h ^ ((2 : ℕ) : ℝ)) D,
        mul_assoc, ← Real.rpow_add hh0]
      congr 2
      push_cast
      ring
    calc Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ *
          (fracEnergy 2 (s / 2 - 1) φ).toReal) ≤
          Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * (D * H ^ 2)) :=
          Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left hE (by positivity))
      _ = Real.sqrt ((2 * Real.pi * (lineTwoScalar F : ℝ))⁻¹ * D) * H := by
          rw [← mul_assoc, Real.sqrt_mul (by positivity), Real.sqrt_sq hH0.le]
      _ ≤ K₀ * H := mul_le_mul_of_nonneg_right (by rw [hK₀]; linarith) hH0.le
  -- `‖g‖² ≤ (∑ |u|) M K₀ H`.
  set S1 : ℝ := ∑ l ∈ C, |u l| with hS1
  have hS10 : 0 ≤ S1 := Finset.sum_nonneg fun l _ ↦ abs_nonneg _
  have hg2 : ‖g‖ ^ 2 ≤ S1 * M * (K₀ * H) := by
    have h1 : ‖g‖ ^ 2 ≤ ‖⟪g, w⟫_ℂ‖ := by
      rw [hgw, @norm_sq_eq_re_inner ℂ]
      exact RCLike.re_le_norm _
    have h2 : ⟪g, w⟫_ℂ = ∑ l ∈ C, (u l : ℂ) * ⟪lift l, w⟫_ℂ := by
      rw [hg, sum_inner]
      refine Finset.sum_congr rfl fun l _ ↦ ?_
      rw [inner_smul_left, Complex.conj_ofReal]
    have h3 : ‖⟪g, w⟫_ℂ‖ ≤ ∑ l ∈ C, |u l| * (M * (K₀ * H)) := by
      rw [h2]
      refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun l hl ↦ ?_)
      rw [norm_mul, Complex.norm_real, Real.norm_eq_abs]
      refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
      obtain ⟨U, hU⟩ := hspec l hl
      refine (lineSob_inner_le_lowNorm_mul hs2 (by linarith) hU had2 hw).trans ?_
      refine mul_le_mul (hmax l hl) hKw (Real.sqrt_nonneg _) hM0
    rw [← Finset.sum_mul] at h3
    linarith
  -- The Riesz combination.
  set R : SpectralStripJetIndex χ a 0 s → W(s) := fun l ↦ lineSobRiesz hs1 (χ ω) (γ l) with hR
  set k : W(s) := ∑ l ∈ C, (u l : ℂ) • R l with hk
  have hRg (l : SpectralStripJetIndex χ a 0 s) (hl : l ∈ C) : ⟪R l, g⟫_ℂ = u l := by
    have h1 := lineSob_functional_apply a hα hI hs hs3 χ l (f l) (hb.2 l) g
    rw [hcoord_g l, if_pos hl, hCω l hl] at h1
    rw [hR, lineSobRiesz_inner, ← h1]
  set S2 : ℝ := ∑ l ∈ C, u l ^ 2 with hS2
  have hkg : ⟪k, g⟫_ℂ = (S2 : ℂ) := by
    rw [hk, sum_inner, hS2]
    push_cast
    refine Finset.sum_congr rfl fun l hl ↦ ?_
    rw [inner_smul_left, Complex.conj_ofReal, hRg l hl, sq]
  have hkk : ‖k‖ ^ 2 = (lineTwoScalar F : ℝ) *
      ∑ l ∈ C, ∑ m ∈ C, u l * u m * besselKernel (s / 2) (γ l - γ m) := by
    have e : ⟪k, k⟫_ℂ = (((lineTwoScalar F : ℝ) *
        ∑ l ∈ C, ∑ m ∈ C, u l * u m * besselKernel (s / 2) (γ l - γ m) : ℝ) : ℂ) := by
      rw [hk, sum_inner]
      push_cast
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ ↦ ?_
      rw [inner_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun m _ ↦ ?_
      rw [inner_smul_left, inner_smul_right, Complex.conj_ofReal, hR, lineSobRiesz_inner_self,
        besselKernel_fourier hσ]
      push_cast
      ring
    rw [@norm_sq_eq_re_inner ℂ, e, RCLike.re_to_complex, Complex.ofReal_re]
  have hρ0 : 0 ≤ ρ := by
    have := hρ l₁ hl₁ l₁ hl₁
    simpa using this
  have hk2 : ‖k‖ ^ 2 ≤ (lineTwoScalar F : ℝ) * (ρ * S1 ^ 2) := by
    rw [hkk]
    refine mul_le_mul_of_nonneg_left ?_ hc.le
    exact cluster_quad_le C u (fun l m ↦ besselKernel (s / 2) (γ l - γ m))
      (besselKernel (s / 2) 0) ρ hu_sum
      (fun l _ m _ ↦ sub_nonneg.mpr (besselKernel_le_besselKernel_zero hσ _))
      (fun l hl m hm ↦ hρ l hl m hm)
  have hS20 : 0 ≤ S2 := Finset.sum_nonneg fun l _ ↦ sq_nonneg _
  -- Cauchy–Schwarz.
  have hCS : S2 ^ 2 ≤ ((lineTwoScalar F : ℝ) * ρ * M * K₀ * H) * S1 ^ 3 := by
    have h1 : S2 ≤ ‖k‖ * ‖g‖ := by
      have := norm_inner_le_norm (𝕜 := ℂ) k g
      rwa [hkg, Complex.norm_real, Real.norm_of_nonneg hS20] at this
    have h2 : S2 ^ 2 ≤ ‖k‖ ^ 2 * ‖g‖ ^ 2 := by
      rw [← mul_pow]
      exact pow_le_pow_left₀ hS20 h1 2
    have h3 : ‖k‖ ^ 2 * ‖g‖ ^ 2 ≤ ((lineTwoScalar F : ℝ) * (ρ * S1 ^ 2)) * (S1 * M * (K₀ * H)) :=
      mul_le_mul hk2 hg2 (sq_nonneg _) (by positivity)
    nlinarith
  -- `(∑ |u|)² ≤ n ∑ u²` and `∑ u² ≥ d²/2`.
  have hS1n : S1 ^ 2 ≤ C.card * S2 := by
    have := sq_sum_le_card_mul_sum_sq (s := C) (f := fun l ↦ |u l|)
    simpa [hS1, hS2, sq_abs] using this
  have hne : l₁ ≠ l₂ := by
    rintro rfl
    rw [sub_self, abs_zero] at hd12
    linarith
  have hS2d : d ^ 2 ≤ 2 * S2 := by
    have hsub : ({l₁, l₂} : Finset _) ⊆ C := by
      intro l hl
      rcases Finset.mem_insert.mp hl with rfl | hl
      · exact hl₁
      · rw [Finset.mem_singleton.mp hl]
        exact hl₂
    have h1 : u l₁ ^ 2 + u l₂ ^ 2 ≤ S2 := by
      calc u l₁ ^ 2 + u l₂ ^ 2 = ∑ l ∈ {l₁, l₂}, u l ^ 2 := (Finset.sum_pair (f := fun l ↦ u l ^ 2) hne).symm
        _ ≤ S2 := Finset.sum_le_sum_of_subset_of_nonneg hsub fun l _ _ ↦ sq_nonneg _
    have h2 : u l₁ - u l₂ = l₁.val.2.2.1 - l₂.val.2.2.1 := by
      simp only [hu, hγ]
      ring
    have h3 : d ^ 2 ≤ (u l₁ - u l₂) ^ 2 := by
      have := pow_le_pow_left₀ hd.le hd12 2
      rwa [h2, ← sq_abs (l₁.val.2.2.1 - l₂.val.2.2.1)]
    nlinarith [sq_nonneg (u l₁ + u l₂)]
  -- Conclusion.
  set q := Real.sqrt S2 with hq
  set sn := Real.sqrt (C.card : ℝ) with hsn
  have hS2q : S2 = q ^ 2 := (Real.sq_sqrt hS20).symm
  have hq0 : 0 < q := by
    rw [hq, Real.sqrt_pos]
    nlinarith
  have hsn2 : (C.card : ℝ) = sn ^ 2 := (Real.sq_sqrt hn.le).symm
  have hsn0 : 0 ≤ sn := Real.sqrt_nonneg _
  have hS1q : S1 ≤ sn * q := by
    have : S1 ^ 2 ≤ (sn * q) ^ 2 := by
      rw [mul_pow, ← hsn2, ← hS2q]
      exact hS1n
    exact (pow_le_pow_iff_left₀ hS10 (mul_nonneg hsn0 hq0.le) two_ne_zero).mp this
  set A := (lineTwoScalar F : ℝ) * ρ * M * K₀ * H with hA
  have hA0 : 0 ≤ A := by positivity
  have h4 : q * q ^ 3 ≤ (A * sn ^ 3) * q ^ 3 := by
    have h5 : S1 ^ 3 ≤ (sn * q) ^ 3 := pow_le_pow_left₀ hS10 hS1q 3
    have h6 := hCS.trans (mul_le_mul_of_nonneg_left h5 hA0)
    rw [hS2q] at h6
    calc q * q ^ 3 = (q ^ 2) ^ 2 := by ring
      _ ≤ A * (sn * q) ^ 3 := h6
      _ = (A * sn ^ 3) * q ^ 3 := by ring
  have h7 : q ≤ A * sn ^ 3 := le_of_mul_le_mul_right h4 (by positivity)
  have h8 : d ≤ Real.sqrt 2 * q := by
    have : d ^ 2 ≤ (Real.sqrt 2 * q) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num), ← hS2q]
      exact hS2d
    exact (pow_le_pow_iff_left₀ hd.le (by positivity) two_ne_zero).mp this
  calc d ≤ Real.sqrt 2 * q := h8
    _ ≤ Real.sqrt 2 * (A * sn ^ 3) := mul_le_mul_of_nonneg_left h7 (by positivity)
    _ = Real.sqrt 2 * (lineTwoScalar F : ℝ) * K₀ * ρ * ((C.card : ℝ) * sn) * H * M := by
        rw [hA, hsn2]
        ring

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `2 < s < 3`). The first-moment lemma. Let
`C` be a finite set of `n` jets of one type `ω` whose ordinates have diameter `d > 0` (all
pairwise distances at most `d`, one at least `d`), with mean `t̄`, and let `d ≤ r ≤ 1/4` with no
other jet of type `ω` within `2r` of `t̄`. Then some `ζ ∈ C` has row factor
`Φ_ζ ≥ c n^{-3/2} r^{(s-1)/2} d^{2-s}`, with `c > 0` depending on `s` and `F` only (not on the
basis or the cluster). It is used to bound how tight a cluster of zeros the open statement allows
(weak triple separation).
Reconstruction: The paper does not state this; it is the first-moment lemma of the notes on
#7406 (report, §2.1; round 2, §3, L4), from `lineFrac_cluster_moment_core` with the modulus
`K(0) - K(x) ≤ C |x|^{s-1}` (`besselKernel_zero_sub_le`) and `Φ ≥ √(s/2) ‖·‖_{s/2-1}`
(`lineRowFactor_bounds`).
Deviation: The notes allow `r ≤ 1`; here `r ≤ 1/4`, so that the test profile at scale `4r` is a
bump of width at most `1` (`fracEnergy_scaled_bump`). -/
theorem lineFrac_cluster_firstMoment (a : ℝ) {s : ℝ} (hα : (0 : ℝ) ≤ 0) (hI : (-0 : ℝ) ≤ 0)
    (hs : (0 : ℝ) ≤ s) (hs2 : 2 < s) (hs3 : s < 3)
    (χ : PontryaginDual C₁ → PontryaginDual C𝔽) (hχ : IsSpectralBasepointChoice χ) :
    ∃ c : ℝ, 0 < c ∧ ∀ (x : SpectralStripJetIndex χ a 0 s → spectralSobolevQuotient F a hI hs)
      (f : SpectralStripJetIndex χ a 0 s → StrongDual ℂ (spectralSobolevQuotient F a hI hs)),
      (IsSpectralMarkushevichBasis x f ∧ ∀ j, spectralSobolevDualEmbedding F a hI hs (f j) =
        (spectralStripJet_memLp χ hα hs j).toLp
          (spectralZeroJet (χ j.val.1) j.val.2.1 j.val.2.2.1 j.val.2.2.2)) →
      ∀ (C : Finset (SpectralStripJetIndex χ a 0 s)) (ω : PontryaginDual C₁) (d r : ℝ),
      (∀ l ∈ C, l.val.1 = ω) → 0 < d → d ≤ r → r ≤ 1 / 4 →
      (∀ l ∈ C, ∀ l' ∈ C, |l.val.2.2.1 - l'.val.2.2.1| ≤ d) →
      (∃ l ∈ C, ∃ l' ∈ C, d ≤ |l.val.2.2.1 - l'.val.2.2.1|) →
      (∀ l : SpectralStripJetIndex χ a 0 s, l.val.1 = ω → l ∉ C →
        2 * r ≤ |l.val.2.2.1 - (∑ k ∈ C, k.val.2.2.1) / C.card|) →
      ∃ ζ ∈ C, c * (C.card : ℝ) ^ (-(3 / 2 : ℝ)) * r ^ ((s - 1) / 2) * d ^ (2 - s) ≤
        lineRowFactor s (χ ω)
          ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x ζ)).val := by
  obtain ⟨P, hP, hcore⟩ := lineFrac_cluster_moment_core a hα hI hs hs2 hs3.le χ hχ
  obtain ⟨Cσ, hCσ, hK⟩ := besselKernel_zero_sub_le (σ := s / 2) (by linarith) (by linarith)
  have h4 : (0 : ℝ) < (4 : ℝ) ^ ((1 - s) / 2) := by positivity
  refine ⟨Real.sqrt (s / 2) / (P * Cσ * (4 : ℝ) ^ ((1 - s) / 2)), by positivity, ?_⟩
  intro x f hb C ω d r hCω hd hdr hr hdiam hpair hwin
  have hr0 : 0 < r := hd.trans_le hdr
  have hρ : ∀ l ∈ C, ∀ l' ∈ C, besselKernel (s / 2) 0 -
      besselKernel (s / 2) (l.val.2.2.1 - l'.val.2.2.1) ≤ Cσ * d ^ (s - 1) := by
    intro l hl l' hl'
    refine (hK _).trans ?_
    rw [show 2 * (s / 2) - 1 = s - 1 by ring]
    exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (abs_nonneg _) (hdiam l hl l' hl')
      (by linarith)) hCσ.le
  obtain ⟨ζ, hζ, hle⟩ := hcore x f hb C ω d r (Cσ * d ^ (s - 1)) hCω hd hdr hr hdiam hpair hwin hρ
  refine ⟨ζ, hζ, ?_⟩
  set u := ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x ζ)).val
  have hΦ := (lineRowFactor_bounds (by linarith) (χ ω) u).1
  set M := lineSobLowNorm s (χ ω) u
  obtain ⟨l₁, hl₁, -⟩ := hpair
  have hn : (0 : ℝ) < C.card := by exact_mod_cast Finset.card_pos.mpr ⟨l₁, hl₁⟩
  set n : ℝ := (C.card : ℝ) with hndef
  set X : ℝ := P * (Cσ * d ^ (s - 1)) * (n * Real.sqrt n) * (4 * r) ^ ((1 - s) / 2) with hX
  have hX0 : 0 < X := by positivity
  -- `target · X = √(s/2) · d`.
  have hkey : Real.sqrt (s / 2) / (P * Cσ * (4 : ℝ) ^ ((1 - s) / 2)) * n ^ (-(3 / 2 : ℝ)) *
      r ^ ((s - 1) / 2) * d ^ (2 - s) * X = Real.sqrt (s / 2) * d := by
    have e1 : (4 * r) ^ ((1 - s) / 2) = (4 : ℝ) ^ ((1 - s) / 2) * r ^ ((1 - s) / 2) :=
      Real.mul_rpow (by norm_num) hr0.le
    have e2 : r ^ ((s - 1) / 2) * r ^ ((1 - s) / 2) = 1 := by
      rw [← Real.rpow_add hr0, show (s - 1) / 2 + (1 - s) / 2 = 0 by ring, Real.rpow_zero]
    have e3 : d ^ (2 - s) * d ^ (s - 1) = d := by
      rw [← Real.rpow_add hd, show 2 - s + (s - 1) = 1 by ring, Real.rpow_one]
    have e4 : n ^ (-(3 / 2 : ℝ)) * (n * Real.sqrt n) = 1 := by
      rw [Real.sqrt_eq_rpow, ← Real.rpow_one_add' hn.le (by norm_num), ← Real.rpow_add hn,
        show -(3 / 2 : ℝ) + (1 + 1 / 2) = 0 by norm_num, Real.rpow_zero]
    have hne : P * Cσ * (4 : ℝ) ^ ((1 - s) / 2) ≠ 0 := by positivity
    calc _ = Real.sqrt (s / 2) * (n ^ (-(3 / 2 : ℝ)) * (n * Real.sqrt n)) *
          (r ^ ((s - 1) / 2) * r ^ ((1 - s) / 2)) * (d ^ (2 - s) * d ^ (s - 1)) *
          ((P * Cσ * (4 : ℝ) ^ ((1 - s) / 2)) * (P * Cσ * (4 : ℝ) ^ ((1 - s) / 2))⁻¹) := by
          rw [hX, e1]
          ring
      _ = Real.sqrt (s / 2) * d := by
          rw [e4, e2, e3, mul_inv_cancel₀ hne]
          ring
  calc _ = Real.sqrt (s / 2) * d / X := eq_div_of_mul_eq hX0.ne' hkey
    _ ≤ Real.sqrt (s / 2) * (X * M) / X := by gcongr
    _ = Real.sqrt (s / 2) * M := by field_simp
    _ ≤ _ := hΦ

/-- `t² (1 + log t⁻¹)` is monotone on `(0, 1]`. -/
private theorem sq_mul_one_add_log_inv_le {t d : ℝ} (ht : 0 < t) (htd : t ≤ d) (hd1 : d ≤ 1) :
    t ^ 2 * (1 + Real.log t⁻¹) ≤ d ^ 2 * (1 + Real.log d⁻¹) := by
  have hd : 0 < d := ht.trans_le htd
  have hlogd : 0 ≤ Real.log d⁻¹ := Real.log_nonneg (one_le_inv_iff₀.mpr ⟨hd, hd1⟩)
  have hlog : Real.log t⁻¹ = Real.log d⁻¹ + Real.log (d / t) := by
    rw [← Real.log_mul (by positivity) (by positivity)]
    congr 1
    field_simp
  have hle : Real.log (d / t) ≤ d / t - 1 := Real.log_le_sub_one_of_pos (by positivity)
  have h1 : t ^ 2 * Real.log (d / t) ≤ t * (d - t) := by
    have := mul_le_mul_of_nonneg_left hle (sq_nonneg t)
    have e : t ^ 2 * (d / t - 1) = t * (d - t) := by field_simp
    linarith
  rw [hlog]
  nlinarith [mul_nonneg (sub_nonneg.mpr htd) hlogd, mul_nonneg ht.le (sub_nonneg.mpr htd)]

/-- Paper: Theorem 10.4.3.5(2), p. 472 (width zero, `s = 3`). The first-moment lemma at `s = 3`.
Under the hypotheses of `lineFrac_cluster_firstMoment`, some `ζ ∈ C` has row factor
`Φ_ζ ≥ c n^{-3/2} r / (d (1 + log d⁻¹))`, with `c > 0` depending on `F` only.
Reconstruction: The paper does not state this; it is the case `s = 3` of the first-moment lemma
of the notes on #7406 (report, §2.1), from `lineFrac_cluster_moment_core` with the modulus
`K(0) - K(x) ≤ C x² (1 + log |x|⁻¹)` (`besselKernel_zero_sub_le_log`).
Deviation: The notes allow `r ≤ 1`; here `r ≤ 1/4` (see `lineFrac_cluster_firstMoment`). The
brief states the bound without the factor `n^{-3/2}`; the proof gives it with that factor, as at
`s < 3`. -/
theorem lineFrac_cluster_firstMoment_three (a : ℝ) (hα : (0 : ℝ) ≤ 0) (hI : (-0 : ℝ) ≤ 0)
    (hs : (0 : ℝ) ≤ 3) (χ : PontryaginDual C₁ → PontryaginDual C𝔽)
    (hχ : IsSpectralBasepointChoice χ) :
    ∃ c : ℝ, 0 < c ∧ ∀ (x : SpectralStripJetIndex χ a 0 3 → spectralSobolevQuotient F a hI hs)
      (f : SpectralStripJetIndex χ a 0 3 → StrongDual ℂ (spectralSobolevQuotient F a hI hs)),
      (IsSpectralMarkushevichBasis x f ∧ ∀ j, spectralSobolevDualEmbedding F a hI hs (f j) =
        (spectralStripJet_memLp χ hα hs j).toLp
          (spectralZeroJet (χ j.val.1) j.val.2.1 j.val.2.2.1 j.val.2.2.2)) →
      ∀ (C : Finset (SpectralStripJetIndex χ a 0 3)) (ω : PontryaginDual C₁) (d r : ℝ),
      (∀ l ∈ C, l.val.1 = ω) → 0 < d → d ≤ r → r ≤ 1 / 4 →
      (∀ l ∈ C, ∀ l' ∈ C, |l.val.2.2.1 - l'.val.2.2.1| ≤ d) →
      (∃ l ∈ C, ∃ l' ∈ C, d ≤ |l.val.2.2.1 - l'.val.2.2.1|) →
      (∀ l : SpectralStripJetIndex χ a 0 3, l.val.1 = ω → l ∉ C →
        2 * r ≤ |l.val.2.2.1 - (∑ k ∈ C, k.val.2.2.1) / C.card|) →
      ∃ ζ ∈ C, c * (C.card : ℝ) ^ (-(3 / 2 : ℝ)) * r / (d * (1 + Real.log d⁻¹)) ≤
        lineRowFactor 3 (χ ω)
          ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x ζ)).val := by
  obtain ⟨P, hP, hcore⟩ := lineFrac_cluster_moment_core a hα hI hs (by norm_num) le_rfl χ hχ
  obtain ⟨C₂, hC₂, hK⟩ := besselKernel_zero_sub_le_log
  refine ⟨Real.sqrt (3 / 2) * 4 / (P * C₂), by positivity, ?_⟩
  intro x f hb C ω d r hCω hd hdr hr hdiam hpair hwin
  have hr0 : 0 < r := hd.trans_le hdr
  have hd1 : d ≤ 1 := by linarith
  have hlogd : 0 ≤ Real.log d⁻¹ := Real.log_nonneg (one_le_inv_iff₀.mpr ⟨hd, hd1⟩)
  have hρ : ∀ l ∈ C, ∀ l' ∈ C, besselKernel (3 / 2) 0 -
      besselKernel (3 / 2) (l.val.2.2.1 - l'.val.2.2.1) ≤ C₂ * (d ^ 2 * (1 + Real.log d⁻¹)) := by
    intro l hl l' hl'
    set t := l.val.2.2.1 - l'.val.2.2.1
    have htd : |t| ≤ d := hdiam l hl l' hl'
    rcases eq_or_ne t 0 with ht | ht
    · rw [ht, sub_self]
      positivity
    · refine (hK t ht (htd.trans hd1)).trans ?_
      rw [mul_assoc, ← sq_abs t]
      exact mul_le_mul_of_nonneg_left
        (sq_mul_one_add_log_inv_le (abs_pos.mpr ht) htd hd1) hC₂.le
  have hcore' := hcore x f hb C ω d r (C₂ * (d ^ 2 * (1 + Real.log d⁻¹))) hCω hd hdr hr hdiam
    hpair hwin (by simpa using hρ)
  obtain ⟨ζ, hζ, hle⟩ := hcore'
  refine ⟨ζ, hζ, ?_⟩
  set u := ((globalThetaSobolev F a hI hs).quotientEquivOrthogonal (x ζ)).val
  have hΦ := (lineRowFactor_bounds (by norm_num) (χ ω) u).1
  set M := lineSobLowNorm 3 (χ ω) u
  obtain ⟨l₁, hl₁, -⟩ := hpair
  have hn : (0 : ℝ) < C.card := by exact_mod_cast Finset.card_pos.mpr ⟨l₁, hl₁⟩
  set n : ℝ := (C.card : ℝ) with hndef
  have e0 : (4 * r) ^ ((1 - 3 : ℝ) / 2) = (4 * r)⁻¹ := by
    rw [show (1 - 3 : ℝ) / 2 = -1 by norm_num, Real.rpow_neg_one]
  rw [e0] at hle
  set X : ℝ := P * (C₂ * (d ^ 2 * (1 + Real.log d⁻¹))) * (n * Real.sqrt n) * (4 * r)⁻¹ with hX
  have hX0 : 0 < X := by positivity
  have e4 : n ^ (-(3 / 2 : ℝ)) * (n * Real.sqrt n) = 1 := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_one_add' hn.le (by norm_num), ← Real.rpow_add hn,
      show -(3 / 2 : ℝ) + (1 + 1 / 2) = 0 by norm_num, Real.rpow_zero]
  have hkey : Real.sqrt (3 / 2) * 4 / (P * C₂) * n ^ (-(3 / 2 : ℝ)) * r /
      (d * (1 + Real.log d⁻¹)) * X = Real.sqrt (3 / 2) * d := by
    have h1 : 0 < 1 + Real.log d⁻¹ := by linarith
    calc _ = Real.sqrt (3 / 2) * (n ^ (-(3 / 2 : ℝ)) * (n * Real.sqrt n)) * d *
          ((4 * r) * (4 * r)⁻¹) * ((P * C₂) * (P * C₂)⁻¹) *
          ((d * (1 + Real.log d⁻¹)) * (d * (1 + Real.log d⁻¹))⁻¹) := by
          rw [hX]
          ring
      _ = Real.sqrt (3 / 2) * d := by
          rw [e4, mul_inv_cancel₀ (by positivity), mul_inv_cancel₀ (by positivity),
            mul_inv_cancel₀ (by positivity)]
          ring
  calc _ = Real.sqrt (3 / 2) * d / X := eq_div_of_mul_eq hX0.ne' hkey
    _ ≤ Real.sqrt (3 / 2) * (X * M) / X := by gcongr
    _ = Real.sqrt (3 / 2) * M := by field_simp
    _ ≤ _ := hΦ

end ClusterMoment

end RiemannMasullo
