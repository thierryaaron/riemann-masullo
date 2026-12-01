# Chunk (c): comparison lemmas (finite gaps and convexity in the order)

Deliverable: one new file `RiemannMasullo/ForMathlib/Analysis/Fourier/WeightComparison.lean`
(namespace `RiemannMasullo`), with the theorems of §2 exactly as stated (names and statements
fixed; you may add private helpers and extra public corollaries). Expected size: 300 to 600 lines.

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

## 1. What the lemmas are for

The certificate bounds, for a profile with "transform" U : ℝ → ℂ (in the application
U = `angularInvFourier` of an explicit compactly supported piecewise polynomial,
`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselInterpolation.lean:40`), the η-weighted
integrals ∫ ‖U τ‖² (η² + τ²)^σ dτ with σ = 2 + δ, by the scale-free ones ∫ ‖U τ‖² |τ|^{2σ} plus
a small correction (§2.1), and it reduces the scale-free ones, which are convex or log-convex in
δ, to their values at the two ends of a δ-interval (§2.2), or bounds them by Hölder between two
orders (§2.3). Everything here is about real functions; no Fourier analysis is needed.

Range of use: 0 < η ≤ 1, δ ∈ [−9/16, 17/32] ⊂ [−1, 1], σ = 2 + δ.

## 2. Theorems to prove (fixed statements)

Notation: `|τ| ^ x` is `Real.rpow`; note `(0 : ℝ) ^ x = 0` for `x ≠ 0` and `= 1` for `x = 0`, so
pointwise statements at τ = 0 need care: state pointwise facts for `τ ≠ 0` and integral facts
everywhere (the point τ = 0 is null).

### 2.1 Finite gaps

```lean
/-- The finite-gap weight bound: for `0 < η ≤ 1`, `-1 ≤ δ ≤ 1` and every `τ`,
`(η² + τ²)^{2+δ} ≤ |τ|^{2(2+δ)} + (2 + δ) 2^{max δ 0} η² (2 + τ⁴)`. -/
theorem finiteGap_weight_le {η δ : ℝ} (hη : 0 < η) (hη1 : η ≤ 1) (hδ : -1 ≤ δ) (hδ1 : δ ≤ 1)
    (τ : ℝ) :
    (η ^ 2 + τ ^ 2) ^ (2 + δ) ≤
      |τ| ^ (2 * (2 + δ)) + (2 + δ) * 2 ^ max δ 0 * η ^ 2 * (2 + τ ^ 4)

/-- The dual weight bound: `τ⁴ / (η² + τ²)^{2+δ} ≤ |τ|^{-2δ}` for `τ ≠ 0`, `δ ≥ -2`. -/
theorem finiteGap_inv_weight_le {η δ : ℝ} (hη : 0 < η) (hδ : -2 ≤ δ) {τ : ℝ} (hτ : τ ≠ 0) :
    τ ^ 4 / (η ^ 2 + τ ^ 2) ^ (2 + δ) ≤ |τ| ^ (-2 * δ)

/-- Integrated form of `finiteGap_weight_le`. -/
theorem finiteGap_integral_le {η δ : ℝ} (hη : 0 < η) (hη1 : η ≤ 1) (hδ : -1 ≤ δ) (hδ1 : δ ≤ 1)
    {U : ℝ → ℂ} (hU : AEStronglyMeasurable U)
    (h₁ : Integrable fun τ ↦ ‖U τ‖ ^ 2 * |τ| ^ (2 * (2 + δ)))
    (h₂ : Integrable fun τ ↦ ‖U τ‖ ^ 2 * (2 + τ ^ 4)) :
    Integrable (fun τ ↦ ‖U τ‖ ^ 2 * (η ^ 2 + τ ^ 2) ^ (2 + δ)) ∧
      ∫ τ, ‖U τ‖ ^ 2 * (η ^ 2 + τ ^ 2) ^ (2 + δ) ≤
        ∫ τ, ‖U τ‖ ^ 2 * |τ| ^ (2 * (2 + δ)) +
          (2 + δ) * 2 ^ max δ 0 * η ^ 2 * ∫ τ, ‖U τ‖ ^ 2 * (2 + τ ^ 4)

/-- Integrated form of `finiteGap_inv_weight_le`. -/
theorem finiteGap_integral_inv_le {η δ : ℝ} (hη : 0 < η) (hδ : -2 ≤ δ)
    {U : ℝ → ℂ} (hU : AEStronglyMeasurable U)
    (h : Integrable fun τ ↦ ‖U τ‖ ^ 2 * |τ| ^ (-2 * δ)) :
    Integrable (fun τ ↦ ‖U τ‖ ^ 2 * (τ ^ 4 / (η ^ 2 + τ ^ 2) ^ (2 + δ))) ∧
      ∫ τ, ‖U τ‖ ^ 2 * (τ ^ 4 / (η ^ 2 + τ ^ 2) ^ (2 + δ)) ≤ ∫ τ, ‖U τ‖ ^ 2 * |τ| ^ (-2 * δ)
```

Proof of the weight bound (σ = 2 + δ ≥ 1):
- mean value theorem for x ↦ x^σ on [τ², η² + τ²]:
  (η² + τ²)^σ − (τ²)^σ ≤ σ η² (η² + τ²)^{σ−1};
- (η² + τ²)^{σ−1} ≤ 2^{max(δ,0)} (|τ|^{2σ−2} + η^{2σ−2}): if σ − 1 ≤ 1 by subadditivity
  (a + b)^p ≤ a^p + b^p for 0 ≤ p ≤ 1 (`Real.add_rpow_le_rpow_add`), if σ − 1 ≥ 1 by convexity
  (a + b)^p ≤ 2^{p−1}(a^p + b^p) (`Real.add_pow_le_pow_mul_pow_of_add_eq_one` or
  `inner_le_nnorm_mul_nnorm`-free: `ConvexOn.map_add_le`… any route);
- η^{2σ−2} ≤ 1 (0 < η ≤ 1, 2σ − 2 = 2 + 2δ ≥ 0) and |τ|^{2σ−2} = |τ|^{2+2δ} ≤ τ⁴ + 1
  (0 ≤ 2 + 2δ ≤ 4: compare with 1 and τ⁴ on |τ| ≤ 1 and |τ| ≥ 1);
- so the difference is ≤ σ 2^{max(δ,0)} η² (τ⁴ + 2).
(τ² = |τ|², and (τ²)^σ = |τ|^{2σ} by `Real.rpow_natCast`/`Real.rpow_mul` with `sq_abs`.)

### 2.2 Convexity in the order

```lean
/-- Convexity of `t ↦ ∫ g |τ|^t`: for `a ≤ t ≤ b` and `g ≥ 0`, with the two end integrals
finite, the middle one is finite and below the chord. -/
theorem integral_mul_abs_rpow_le_chord {g : ℝ → ℝ} (hg : ∀ τ, 0 ≤ g τ)
    (hgm : AEStronglyMeasurable g) {a b t : ℝ} (hab : a < b) (hat : a ≤ t) (htb : t ≤ b)
    (ha : Integrable fun τ ↦ g τ * |τ| ^ a) (hb : Integrable fun τ ↦ g τ * |τ| ^ b) :
    Integrable (fun τ ↦ g τ * |τ| ^ t) ∧
      ∫ τ, g τ * |τ| ^ t ≤
        (b - t) / (b - a) * ∫ τ, g τ * |τ| ^ a + (t - a) / (b - a) * ∫ τ, g τ * |τ| ^ b

/-- The form the certificate uses: two weights of opposite exponent sign and a constant. For
`δa ≤ δ ≤ δb`, `P δ = ∫ gP |τ|^{-2δ}`, `R δ = ∫ gR |τ|^{2δ}`:
`P δ - 2B + R δ ≤ max (P δa - 2B + R δa) (P δb - 2B + R δb)`. -/
theorem integral_pair_le_max {gP gR : ℝ → ℝ} (hP : ∀ τ, 0 ≤ gP τ) (hR : ∀ τ, 0 ≤ gR τ)
    (hPm : AEStronglyMeasurable gP) (hRm : AEStronglyMeasurable gR)
    {δa δb δ : ℝ} (hab : δa < δb) (h1 : δa ≤ δ) (h2 : δ ≤ δb) (B : ℝ)
    (hPa : Integrable fun τ ↦ gP τ * |τ| ^ (-2 * δa)) (hPb : Integrable fun τ ↦ gP τ * |τ| ^ (-2 * δb))
    (hRa : Integrable fun τ ↦ gR τ * |τ| ^ (2 * δa)) (hRb : Integrable fun τ ↦ gR τ * |τ| ^ (2 * δb)) :
    (Integrable fun τ ↦ gP τ * |τ| ^ (-2 * δ)) ∧ (Integrable fun τ ↦ gR τ * |τ| ^ (2 * δ)) ∧
      ∫ τ, gP τ * |τ| ^ (-2 * δ) - 2 * B + ∫ τ, gR τ * |τ| ^ (2 * δ) ≤
        max (∫ τ, gP τ * |τ| ^ (-2 * δa) - 2 * B + ∫ τ, gR τ * |τ| ^ (2 * δa))
            (∫ τ, gP τ * |τ| ^ (-2 * δb) - 2 * B + ∫ τ, gR τ * |τ| ^ (2 * δb))

/-- The one-weight form: `∫ g |τ|^{2δ} ≤ max (∫ g |τ|^{2δa}) (∫ g |τ|^{2δb})`. -/
theorem integral_mul_abs_rpow_le_max {g : ℝ → ℝ} (hg : ∀ τ, 0 ≤ g τ)
    (hgm : AEStronglyMeasurable g) {δa δb δ : ℝ} (hab : δa < δb) (h1 : δa ≤ δ) (h2 : δ ≤ δb)
    (ha : Integrable fun τ ↦ g τ * |τ| ^ (2 * δa)) (hb : Integrable fun τ ↦ g τ * |τ| ^ (2 * δb)) :
    Integrable (fun τ ↦ g τ * |τ| ^ (2 * δ)) ∧
      ∫ τ, g τ * |τ| ^ (2 * δ) ≤ max (∫ τ, g τ * |τ| ^ (2 * δa)) (∫ τ, g τ * |τ| ^ (2 * δb))
```
Pointwise, for τ ≠ 0, t ↦ |τ|^t = exp(t log|τ|) is convex (`convexOn_exp` composed with an affine
map, or `Real.rpow` convexity in the exponent), so |τ|^t ≤ ((b − t)|τ|^a + (t − a)|τ|^b)/(b − a);
multiply by g ≥ 0 and integrate (`integral_mono_ae`, the null set {0}); integrability of the
middle function by domination with g|τ|^a + g|τ|^b.

### 2.3 Hölder interpolation in the order

```lean
/-- Log-convexity: for `0 ≤ θ ≤ 1` and `g ≥ 0`,
`∫ g |τ|^{(1-θ)a + θb} ≤ (∫ g |τ|^a)^{1-θ} (∫ g |τ|^b)^θ`. -/
theorem integral_mul_abs_rpow_le_holder {g : ℝ → ℝ} (hg : ∀ τ, 0 ≤ g τ)
    (hgm : AEStronglyMeasurable g) {a b θ : ℝ} (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ 1)
    (ha : Integrable fun τ ↦ g τ * |τ| ^ a) (hb : Integrable fun τ ↦ g τ * |τ| ^ b) :
    Integrable (fun τ ↦ g τ * |τ| ^ ((1 - θ) * a + θ * b)) ∧
      ∫ τ, g τ * |τ| ^ ((1 - θ) * a + θ * b) ≤
        (∫ τ, g τ * |τ| ^ a) ^ (1 - θ) * (∫ τ, g τ * |τ| ^ b) ^ θ
```
Use Hölder with exponents p = 1/(1−θ), q = 1/θ on f₁ = (g|τ|^a)^{1−θ}, f₂ = (g|τ|^b)^θ
(`MeasureTheory.integral_mul_le_Lp_mul_Lq_of_nonneg`, which takes `p.HolderConjugate q`,
nonnegativity a.e. and `MemLp` in `ENNReal.ofReal p`, `ENNReal.ofReal q`); handle θ = 0 and
θ = 1 separately. Integrability of the middle function: |τ|^{(1−θ)a+θb} ≤ (1−θ)|τ|^a + θ|τ|^b
pointwise (weighted AM-GM, `Real.geom_mean_le_arith_mean2_weighted`) for τ ≠ 0.

Corollaries used near s = 4 (please also state them): for θ ∈ [0, 1],
`∫ g |τ|^{2θ} ≤ (∫ g)^{1-θ} (∫ g τ²)^θ` and `∫ g |τ|^{-2θ} ≤ (∫ g)^{1-θ} (∫ g |τ|^{-2})^θ`
(with `|τ|^0` read as the constant 1 a.e.).

## 3. Definitions you rely on

Only Mathlib. (`angularInvFourier`, `BesselInterpolation.lean:40` at 5c1d0e13, is the intended
U, but the lemmas are for arbitrary measurable U, so you need not import it.)

## 4. Out of scope

Identifying the integrals with Sobolev norms or with L² norms of derivatives (done elsewhere), any
Fourier analysis, any closed form, any numerical constant.
