# Chunk (b): the constants layer (plan C4)

Deliverable: one new file
`RiemannMasullo/ForMathlib/Analysis/SpecialFunctions/CertConstants.lean`
(namespace `RiemannMasullo.CertConstants`), or several files under
`RiemannMasullo/ForMathlib/Analysis/SpecialFunctions/CertConstants/` if that builds faster, with
the theorems of §2 below, exactly as stated (you may add `@[...]` attributes and any private
helpers). Expected size: 400 to 800 lines.

## Common setup (identical in every chunk brief)

**Repository.** Clone https://github.com/thierryaaron/riemann-masullo. Work from branch
`exhaust-7406` at commit 5c1d0e13 ("Ch10 §10.4.3: at width zero and 3 < s ≤ 5, the statement
implies LinePolySep given the Hermite-defect bound ..."). Lean `leanprover/lean4:v4.36.0` and
Mathlib `v4.36.0` (see `lakefile.toml`). Never run `lake update`.

**Context.** This is Stage B of the Lean proof of the hypothesis `LineCapHermiteDefect`
(`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean:111`) for 3 < s ≤ 5. The math is a
certificate (closed forms of homogeneous Sobolev norms of explicit piecewise polynomials, plus
elementary constants and comparison lemmas). Three chunks run in parallel in separate sessions:
(a) closed forms (Lemma C.1), (b) constants, (c) comparison lemmas. A later integration step
(called C5) combines them; it needs exactly the statements fixed in your brief. Do not change a
fixed statement. If one is false or unprovable as written, stop and report the exact reason.

**Files.** Create new files only, at the paths your brief names. Do not edit existing files,
except to remove `private` from a lemma you need (in place, with a descriptive docstring), and
only in `RiemannMasullo/ForMathlib/`. Do not depend on `Sec4b_LineCapPairsHigh.lean` (it is not on
your branch anyway). Every module under `RiemannMasullo/` is built automatically (no import list).

**File header.** The repository uses the Lean module system. Copy the shape of
`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselKernel.lean`:

    module

    public import Mathlib.<...>
    public import RiemannMasullo.<...>

    /-! # Title
    ... a short description of the file ... -/

    @[expose] public noncomputable section

    set_option maxSynthPendingDepth 3

    open MeasureTheory Set
    namespace RiemannMasullo
    ...
    end RiemannMasullo

**Rules** (from `AGENTS.md`, enforced by `scripts/lint.sh` and review):
- no `sorry`, `axiom`, `native_decide`, `decide +native`, `bv_decide`, `ofReduceBool`,
  `implemented_by`, `#eval`, `run_cmd`, `import all`, `open private`, `debug.*` options;
- `#print axioms` of every new public declaration must show only `propext`, `Classical.choice`,
  `Quot.sound`;
- `decide +kernel` on rational (`ℚ`) or natural-number data is allowed; keep each such kernel
  computation small (seconds) and report the time of any heavy one; `norm_num` on rationals is
  allowed; nothing may `decide` on real numbers;
- every new public declaration has a docstring. In `ForMathlib/` say plainly what it states
  (as the neighbouring files do). If a declaration is specific to the paper, add the lines
  `Paper: Theorem 10.4.3.5(2), p. 472 (...)` and `Reconstruction: ...` as the `Sec4b_*` files do;
- keep `private` helpers private; no new `variable` that would rename universes of existing
  declarations (you only add new files, so this is automatic).

**Building.** The machine is shared by the session only, but builds are slow: build only your
modules, `lake build RiemannMasullo.ForMathlib.Analysis.Fourier.<YourFile>` (or `lake lean
<file>`; use `lake lean`, not `lake env lean`, so that `lakefile.toml` options apply). The first
build of the branch compiles the project's dependencies once (Mathlib comes as a cache with
`lake exe cache get` if available; if `lake build` starts compiling Mathlib itself from source,
stop and report). `scripts/lint.sh` must print `lint: ok`. For axioms, put
`#print axioms RiemannMasullo.<name>` in a scratch file under `.agent/` and run
`lake lean .agent/Check.lean`.

**Hand-in.** A short report: the files created, the list of public declarations with their
statements (as in your brief), the `#print axioms` output, the build time of each new module,
`scripts/lint.sh` output, and anything that deviates from the brief. Commit locally on a branch
named after your chunk (`b1-chunk-a`, `b1-chunk-b`, `b1-chunk-c`); the coordinator tells you
whether and where to push. Commit messages end with exactly the line
`Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and no other trailer.

**Do not use** anything from the formalisation of the Riemann hypothesis released in November
2026 (project rule).

## 1. What the constants are for

The certificate evaluates homogeneous Sobolev norms in closed form,
Q(u, s) = c(b) · Σ_d R_d · d^q, with b = 2K + 2 − 2s, q = b − 1, rational R_d, d ∈ {1, 2, 3, 4},
c(b) = 1 / (2 Γ(b) cos(π b / 2)), and s ∈ (1/32)ℤ (so b, q ∈ (1/16)ℤ). To bound these in Lean the
integration step needs rational two-sided bounds on:
- Γ(b₀) for b₀ ∈ {1/16, 1/8, 1/4, 1/2, 3/4, 7/8, 15/16, 1}, and Γ(b) = Γ(b₀) ∏_{i<n} (b₀ + i);
- cos(π b / 2), which reduces (by periodicity and symmetry) to ± one of 1, cos(π/8), cos(π/4),
  sin(π/8), sin(π/16), sin(π/32);
- d^q for d = 2, 3 (and 4 = 2²), via 2^{k/16}, 3^{k/16} (k = 0..15) and integer powers;
- π.
The required relative accuracy is about 1e-3 for Γ and much better for the rest, which is what
the bounds below give. The numbers below are exactly those of the certificate (the integration
step checks its inequalities with these endpoints), so state them exactly as written.

## 2. Theorems to prove (fixed statements)

Write `x ∈ [lo, hi]` as `lo ≤ x ∧ x ≤ hi` with the decimals below as real literals (Lean reads
`(3.141592 : ℝ)` as the exact rational 3141592/10^6, which is what is meant).

### 2.1 Rational enclosures

```lean
/-- `x` lies in the closed interval with rational endpoints `lo`, `hi`. -/
def Encl (x : ℝ) (lo hi : ℚ) : Prop := (lo : ℝ) ≤ x ∧ x ≤ (hi : ℝ)
```
with lemmas (names free, but provide all of these):
- `Encl.of_eq` (a rational constant), `Encl.mono` (widen: `lo' ≤ lo`, `hi ≤ hi'`),
- `Encl.add`, `Encl.neg`, `Encl.sub`, `Encl.mul_nonneg` (both intervals in `[0, ∞)`),
  `Encl.mul` (general sign: endpoints `min`/`max` of the four products, as rational expressions),
  `Encl.inv_pos` (`0 < lo`), `Encl.div_pos`, `Encl.pow` (natural power of a nonnegative
  interval), `Encl.mul_rat`, `Encl.sum` over a `List`,
- `Encl.sqrt` (from rationals `r_lo, r_hi ≥ 0` with `r_lo² ≤ lo`, `hi ≤ r_hi²`).
The endpoints must be computable rational expressions, so that the integration step can close
endpoint goals by `norm_num` or `decide +kernel` on `ℚ`.

### 2.2 π, roots and trigonometric values

```lean
theorem pi_encl : Encl Real.pi 3.141592 3.141593              -- Real.pi_gt_d6, Real.pi_lt_d6
theorem sqrt_two_encl : Encl (√2) 1.414213562373095 1.4142135623730951
theorem sqrt_pi_encl : Encl (√Real.pi) 1.7724536665312298 1.7724539486260285
theorem cos_pi_div_eight_encl : Encl (Real.cos (Real.pi / 8)) 0.9238795325112867 0.9238795325112868
theorem cos_pi_div_four_encl : Encl (Real.cos (Real.pi / 4)) 0.7071067811865475 0.70710678118654755
theorem sin_pi_div_eight_encl : Encl (Real.sin (Real.pi / 8)) 0.38268343236508975 0.3826834323650898
theorem sin_pi_div_sixteen_encl : Encl (Real.sin (Real.pi / 16)) 0.1950903220161282 0.19509032201612835
theorem sin_pi_div_thirtytwo_encl : Encl (Real.sin (Real.pi / 32)) 0.09801714032956045 0.09801714032956075
```
How they were obtained (and how to prove them): √2 by squares; a1 = √(2 + √2) ∈
[1.8477590650225734, 1.8477590650225736] and a2 = √(2 + a1) ∈ [1.9615705608064608,
1.961570560806461] by squares (these are `Real.sqrtTwoAddSeries 0 2` and `… 0 3`);
cos(π/8) = a1/2 (`Real.cos_pi_over_two_pow 2`); cos(π/4) = √2/2 (`Real.cos_pi_div_four`);
sin(π/8) = √(2 − √2)/2, sin(π/16) = √(2 − a1)/2, sin(π/32) = √(2 − a2)/2
(`Real.sin_pi_over_two_pow_succ 1, 2, 3`, which state `sin (π / 2 ^ (n + 2)) = √(2 −
sqrtTwoAddSeries 0 n) / 2`); the square roots are bounded by `Real.lt_sqrt`, `Real.sqrt_lt'`
(or `Real.le_sqrt`, `Real.sqrt_le_left`) and `norm_num`. √π from `pi_encl` by squares.

Also provide the reduction of cos(π b / 2) for b = k / 16 to the table, for example
```lean
theorem cos_pi_mul_div_thirtytwo_periodic (k : ℤ) :
    Real.cos (Real.pi * k / 32) = Real.cos (Real.pi * (k % 64) / 32)
```
and, for the residues that occur, `Real.cos (Real.pi * j / 32)` for
j ∈ {0, 4, 8, 12, 14, 15, 17, 18, 20, 24, 28, 32, 36, 40, 44, 46, 47, 49, 50, 52, 56, 60}
as ± one of the six values above (for example j = 49: cos(49π/32) = sin(17π/32)·... reduce by
cos(π − x) = −cos x, cos(2π − x) = cos x, cos(π/2 − x) = sin x). A single lemma
`cos_pi_mul_div_thirtytwo_eq (j : ℕ) (hj : j < 64) : Real.cos (Real.pi * j / 32) = cosTab j`
with an explicit `cosTab : ℕ → ℝ` written in terms of the six values (and `0` at j = 16, 48)
is the most convenient form; prove it for all j < 64 (by cases).

### 2.3 Gamma

```lean
theorem gamma_one_div_sixteen_encl : Encl (Real.Gamma (1 / 16)) 15.4792747642 15.4830469818
theorem gamma_one_div_eight_encl : Encl (Real.Gamma (1 / 8)) 7.5318743068 7.5355457101
theorem gamma_one_div_four_encl : Encl (Real.Gamma (1 / 4)) 3.6233998446 3.6269331496
theorem gamma_three_div_four_mul : Real.Gamma (3 / 4) * Real.Gamma (1 / 4) = Real.pi * √2
theorem gamma_seven_div_eight_mul :
    Real.Gamma (7 / 8) * Real.Gamma (1 / 8) = Real.pi / Real.sin (Real.pi / 8)
theorem gamma_fifteen_div_sixteen_mul :
    Real.Gamma (15 / 16) * Real.Gamma (1 / 16) = Real.pi / Real.sin (Real.pi / 16)
theorem gamma_add_nat_eq (b₀ : ℝ) (hb₀ : 0 < b₀) (n : ℕ) :
    Real.Gamma (b₀ + n) = Real.Gamma b₀ * ∏ i ∈ Finset.range n, (b₀ + i)
```
(Γ(1/2) = √π is `Real.Gamma_one_half_eq`; Γ(1) = 1 is `Real.Gamma_one`.) Reflection:
`Real.Gamma_mul_Gamma_one_sub (s : ℝ) : Gamma s * Gamma (1 - s) = π / sin (π * s)`, with
sin(π/4) = √2/2.

The three Γ enclosures come from Mathlib's Bohr–Mollerup sandwich at n = 256:
n^x n! / ∏_{m≤n} (x + m) ≤ Γ(x) ≤ (n + 1)^x n! / ∏_{m≤n} (x + m) for 0 < x ≤ 1, with
256^{1/16} = √2 (use the lower bound of √2), 256^{1/8} = 2, 256^{1/4} = 4, and upper bounds for
257^x: 257^{1/16} ≤ 176819774843/125000000000, 257^{1/8} ≤ 1000487448817/500000000000,
257^{1/4} ≤ 2001950270479/500000000000 (check by raising to the 16th, 8th, 4th power). The
two generic lemmas and the Γ(1/4) case are already proved and compile on this Mathlib; here is
the probe file (`ProbeGamma.lean`, run with `set_option maxSynthPendingDepth 3`), to be turned
into proper public lemmas:

```lean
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
```
(The `#print axioms` lines show only propext, Classical.choice, Quot.sound; the whole file
elaborated in under 10 seconds. The n = 256 products need `set_option maxRecDepth 100000 in`.)

Important: the probe proves only the weaker Γ(1/4) ∈ (3.6225, 3.6293). The targets of §2.3 are
the certificate's intervals exactly, [3.6233998446, 3.6269331496] for Γ(1/4) and the stated ones
for Γ(1/8), Γ(1/16), and they still have to be proved, by the same sandwich at n = 256: the
decimal endpoints are the exact sandwich values rounded outward to 10 places (lower: n^x n!/∏
with 256^{1/16} replaced by the lower bound 1.414213562373095 of √2; upper: with the 257^x bounds
above), so the probe's method proves them with the endpoints changed. For Γ(1/4) the sandwich
gives 3.62339984469... ≤ Γ(1/4) ≤ 3.62693314956..., inside the target.

### 2.4 Dyadic roots

```lean
theorem two_rpow_div_sixteen_encl (k : ℕ) (hk : k < 16) :
    Encl ((2 : ℝ) ^ ((k : ℝ) / 16)) (pow2Lo k) (pow2Hi k)
theorem three_rpow_div_sixteen_encl (k : ℕ) (hk : k < 16) :
    Encl ((3 : ℝ) ^ ((k : ℝ) / 16)) (pow3Lo k) (pow3Hi k)
```
with `pow2Lo pow2Hi pow3Lo pow3Hi : ℕ → ℚ` the tables below (index k = 0..15; any value for
k ≥ 16). Each is checked by `r^16 ≤ 2^k ≤ r'^16` (`Real.rpow_natCast`,
`Real.rpow_inv_natCast_pow`, monotonicity of `x ↦ x^16` on `[0, ∞)`, `norm_num`). Also provide
`rpow_add_int`-style glue: for d > 0, q = m + k/16 with m ∈ ℤ,
`d ^ (q : ℝ) = d ^ m * d ^ ((k : ℝ) / 16)` (`Real.rpow_add`, `Real.rpow_intCast`).

| k | 2^{k/16} lower | 2^{k/16} upper | 3^{k/16} lower | 3^{k/16} upper |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 1.0442737824274138 | 1.0442737824274139 | 1.0710754830729144 | 1.0710754830729145 |
| 2 | 1.0905077326652576 | 1.0905077326652577 | 1.147202690439877 | 1.1472026904398771 |
| 3 | 1.1387886347566916 | 1.1387886347566917 | 1.2287406758454385 | 1.2287406758454386 |
| 4 | 1.189207115002721 | 1.1892071150027211 | 1.3160740129524924 | 1.3160740129524925 |
| 5 | 1.241857812073484 | 1.2418578120734841 | 1.4096146091827999 | 1.4096146091828 |
| 6 | 1.2968395546510096 | 1.2968395546510097 | 1.5098036484771049 | 1.509803648477105 |
| 7 | 1.3542555469368927 | 1.3542555469368928 | 1.6171136721378639 | 1.617113672137864 |
| 8 | 1.414213562373095 | 1.4142135623730951 | 1.7320508075688772 | 1.7320508075688773 |
| 9 | 1.4768261459394993 | 1.4768261459394994 | 1.8551571554236668 | 1.8551571554236669 |
| 10 | 1.5422108254079408 | 1.5422108254079409 | 1.9870133464215778 | 1.9870133464215779 |
| 11 | 1.6104903319492543 | 1.6104903319492544 | 2.1282412798908198 | 2.1282412798908199 |
| 12 | 1.681792830507429 | 1.6817928305074291 | 2.2795070569547776 | 2.2795070569547777 |
| 13 | 1.7562521603732994 | 1.7562521603732995 | 2.441524122195956 | 2.4415241221959561 |
| 14 | 1.8340080864093424 | 1.8340080864093425 | 2.615056628615207 | 2.6150566286152071 |
| 15 | 1.9152065613971472 | 1.9152065613971473 | 2.8009230417570599 | 2.80092304175706 |

## 3. Out of scope

The closed forms themselves (chunk a), the analytic comparison lemmas (chunk c), and the
combination of constants into bounds on c(b) and on Q (integration step C5). Do not try to
improve the decimals: the certificate uses exactly these.

## 4. Suggested order

2.2 and 2.4 first (pure `norm_num` work, quick), then 2.3 (the probe gives the method), then the
`Encl` layer 2.1 with tests: from the lemmas above derive, as examples, an enclosure of
`Real.Gamma (3 / 4)` (from `gamma_three_div_four_mul`, `gamma_one_div_four_encl`, `pi_encl`,
`sqrt_two_encl`) and of `1 / (2 * Real.Gamma (35 / 2) * Real.cos (Real.pi * 35 / 4))`
(b = 35/2 = 1/2 + 17, cos(35π/4) = cos(3π/4) = −√2/2), to show the layer is usable.
