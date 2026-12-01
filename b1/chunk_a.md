# Chunk (a): closed forms of homogeneous Sobolev norms of piecewise polynomials (Lemma C.1)

Deliverable: new files under `RiemannMasullo/ForMathlib/Analysis/Fourier/HomSob/`, at least
`Defs.lean` (the definitions of §2, verbatim) and a file with the main theorem
`RiemannMasullo.HomSob.homSobForm_pwFunC_eq` of §3, exactly as stated. Expected size 1,500 to
3,000 lines. This is the largest chunk; it can be split internally into (a1) the identity on
−1/2 < s < 0 and (a2) the analytic continuation (§4), each of which can be proved against the
other's statement.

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

## 1. The mathematics

For a compactly supported piecewise polynomial u : ℝ → ℝ and a real order s, put
û(τ) = ∫ u(t) e^{−iτt} dt and

  Q(u, s) = (2π)⁻¹ ∫ |τ|^{2s} |û(τ)|² dτ.

Notation. Breakpoints x_k; Δ_j u(x) = u^{(j)}(x+) − u^{(j)}(x−) the jump of the j-th derivative;
c(b) = 1/(2Γ(b) cos(πb/2)); G_b(x) = c(b)|x|^{b−1}, so for x ≠ 0
G_b^{(n)}(x) = c(b) [b−1]_n |x|^{b−1−n} sgn(x)^n with [q]_n = q(q−1)⋯(q−n+1).

Conditions at the order s:
- (H) high frequency: if Δ_j u(x) ≠ 0 and Δ_{j'} u(x) ≠ 0 at one breakpoint x, then
  2s < j + j' + 1;
- (L) low frequency: ∫ t^k u(t) dt = 0 for k < r(s), r(s) the least r ≥ 0 with 2r + 2s > −1.

**Lemma C.1.** If u has degree ≤ K on each piece, (H) and (L) hold at s and 2s is not an odd
integer, then with b = 2K + 2 − 2s the integral converges absolutely and

  Q(u, s) = Σ_{k,l} Σ_{j,j'≤K} Δ_j u(x_k) Δ_{j'} u(x_l) (−1)^{K−j} G_b^{(2K−j−j')}(x_k − x_l),

where the terms with x_k = x_l are zero.

Since |x|^{b−1−n} = |x|^{b−1}|x|^{−n}, the right side is c(b) Σ_{d>0} R_d d^{b−1} with rational
R_d when s is rational. The definitions of §2 compute exactly this (summing over the endpoints of
the pieces with sign +1 at the left end and −1 at the right end, which gives the same total as
summing jumps over breakpoints, by bilinearity).

**Proof (from the certificate, README §3.5).**

Step 1 (the strip). Integrating by parts piece by piece,
û(τ) = Σ_x Σ_j Δ_j u(x) e^{−iτx} (iτ)^{−j−1} for τ ≠ 0, so |û(τ)| ≤ C|τ|^{−1−j_u} for |τ| ≥ 1,
with j_u the least order of a nonzero jump; and |û(τ)| ≤ C|τ|^{r_u} near 0 with r_u the number
of vanishing moments (Taylor expansion of e^{−iτt}). Hence
LHS(z) = (2π)⁻¹ ∫ |τ|^{2z} |û|² converges absolutely on the strip
S = {−(1 + 2r_u)/2 < Re z < (1 + 2j_u)/2}, and is holomorphic there (dominated convergence for
the derivative on compact subsets). (H) and (L) at s say exactly s ∈ S; and (−1/2, 0) ⊂ S always.

Step 2 (Riesz potentials, 0 < a < 1). For f bounded with compact support,
(2π)⁻¹ ∫ |τ|^{−a} |f̂|² dτ = c(a) ∫∫ f(x) f(y) |x − y|^{a−1} dx dy.
Proof: |τ|^{−a} = Γ(a/2)⁻¹ ∫₀^∞ r^{a/2−1} e^{−rτ²} dr; the Gaussian Plancherel identity
∫ e^{−rτ²} |f̂|² dτ = ∫∫ f(x) f(y) (π/r)^{1/2} e^{−(x−y)²/(4r)} dx dy; Tonelli/Fubini (absolutely
convergent because a − 1 > −1 and |τ|^{−a} is integrable near 0); and
∫₀^∞ r^{a/2−1} (π/r)^{1/2} e^{−x²/(4r)} dr = √π Γ((1−a)/2) (x²/4)^{(a−1)/2}. The constant
Γ((1−a)/2)/(√π 2^a Γ(a/2)) equals c(a) by duplication and reflection.
Lean: the Gaussian identity is the private lemma
`integral_gaussian_mul_angInv` (`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselEnergy.lean:137`
at 5c1d0e13, with `angInv` = `angularInvFourier`, line 64):
`∫ τ, Real.exp (-r * τ ^ 2) * ‖angInv G τ‖ ^ 2 = ((2 * Real.pi) ^ 2)⁻¹ * ∫ p, (G p.1 * conj (G p.2)).re * heatKernel r (p.1 - p.2)`
for G integrable and measurable, r > 0 (`heatKernel r x = √(π/r) e^{-x²/(4r)}`,
`BesselKernel.lean:41`). Make it public in place (with a docstring) or copy it as a private lemma
of your file. Gamma integrals: `Real.Gamma_eq_integral`, `integral_rpow_mul_exp_neg_mul_rpow`,
`BesselKernel.lean:201` `integrableOn_rpow_mul_exp_neg_mul`, `:207` `rpow_mul_sqrt_pi_div`.
Duplication and reflection: `Real.Gamma_mul_Gamma_add_half`, `Real.Gamma_mul_Gamma_one_sub`.

Step 3 (real-space evaluation, z ∈ (−1/2, 0), a = −2z). Expand u = Σ pieces in the absolutely
convergent double integral and evaluate ∫∫ P(x) 1_{[α,β)}(x) P'(y) 1_{[α',β')}(y) |x − y|^{a−1}
for polynomial pieces by repeated integration by parts, in x then in y, against the explicit
antiderivatives H_n(x) = |x|^{a−1+n} sgn(x)^n / (a (a+1) ⋯ (a+n−1)) of the kernel
(H_1 is continuous, H_n is C^{n−1}; split the x-interval at y for the first step). Because the
pieces are polynomials the expansion stops, and the boundary terms are exactly the jump sum with
G_b^{(2K−j−j')} for b = a + 2K + 2 (the kernel's (2K+2)-fold antiderivative, up to the sign
(−1)^{K+1} absorbed in c(b) Γ(b)/Γ(a) = (−1)^{K+1} c(a)). Terms at equal endpoints vanish because
the exponent b − 1 − n > 0 there. This gives Lemma C.1 for z ∈ (−1/2, 0) with no condition.

Step 4 (analytic continuation). The right side is a finite sum of
z ↦ c(b)[b−1]_n |d|^{b−1−n} = |d|^{b−1−n} / (2 Γ(b−n) cos(πb/2)), b = 2K + 2 − 2z, d ≠ 0,
meromorphic in z with poles only where 2z is an odd integer. LHS is holomorphic on S and equals
the right side on (−1/2, 0); S minus the half-odd-integers is connected, so they agree there
(identity theorem). Lean: `DifferentiableOn.analyticOnNhd`,
`AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq`, `Complex.differentiableAt_Gamma`,
`Complex.Gamma_ne_zero`, `hasDerivAt_integral_of_dominated_loc_of_deriv_le` (complex parameter),
`Complex.cpow` with positive real base. Finally specialise to real s (`Complex.ofReal_Gamma`-type
lemmas, `Complex.ofReal_cpow`).

Fallback if Step 4 proves too heavy: the certificate only needs the orders listed in §5, all in
(−1, 1). For 0 < s < 1 one can instead use the homogeneous Gagliardo form
Q(u, s) = C_s · ½ ∫∫ |u(x) − u(y)|² |x − y|^{−1−2s} (the project proves the inhomogeneous
version, `lintegral_weight_eq_besselEnergy`, `BesselEnergy.lean:459`, by Bernstein subordination
and the same Gaussian slices), and for −1 < s ≤ −1/2 (mean zero) the Riesz identity with the
subtraction q_r(x − y) − q_r(0). Report which route you take.

## 2. Definitions (fixed; put them verbatim in `HomSob/Defs.lean`)

These are computable on rational data so that the integration step can evaluate `bracketAt`,
`diffs` and `admissible` by `decide +kernel`; keep them computable (no well-founded recursion, no
`Finset`, no `Polynomial`). The block below was written for this Mathlib, but the shared test
machine was too busy to elaborate it before this brief went out: if a line does not compile,
fix the syntax without changing the meaning, and report it. Keep the kernel tests at the end as
`example`s; they are the expected values (computed independently in exact arithmetic).

```lean
-- header: module / public import RiemannMasullo.ForMathlib.Analysis.Fourier.BesselInterpolation / ...
namespace RiemannMasullo
namespace HomSob

/-- A polynomial piece with rational data: `t ↦ ∑ᵢ c[i] tⁱ` on `[a, b)`, zero elsewhere. -/
structure Piece where
  a : ℚ
  b : ℚ
  c : List ℚ
  deriving DecidableEq

/-- Horner evaluation over `ℚ` (index `i` of `c` is the coefficient of `tⁱ`). -/
def qEval : List ℚ → ℚ → ℚ
  | [], _ => 0
  | c :: cs, x => c + x * qEval cs x

/-- Horner evaluation over `ℝ`. -/
noncomputable def rEval : List ℚ → ℝ → ℝ
  | [], _ => 0
  | c :: cs, x => (c : ℝ) + x * rEval cs x

/-- The real function of a piece. -/
noncomputable def Piece.toFun (P : Piece) (t : ℝ) : ℝ :=
  if (P.a : ℝ) ≤ t ∧ t < (P.b : ℝ) then rEval P.c t else 0

/-- The real function of a list of pieces: the sum of its pieces. -/
noncomputable def pwFun (ps : List Piece) (t : ℝ) : ℝ := (ps.map fun P ↦ P.toFun t).sum

/-- The homogeneous Sobolev form `Q(u, s) = (2π)⁻¹ ∫ |τ|^{2s} |û τ|²`, `û τ = ∫ u t e^{-iτt} dt`,
written with `angularInvFourier u = û / (2π)`. -/
noncomputable def homSobForm (u : ℝ → ℂ) (s : ℝ) : ℝ :=
  2 * Real.pi * ∫ τ : ℝ, |τ| ^ (2 * s) * ‖angularInvFourier u τ‖ ^ 2

/-- `c(b) = 1 / (2 Γ(b) cos(π b / 2))`. -/
noncomputable def cb (b : ℝ) : ℝ := 1 / (2 * Real.Gamma b * Real.cos (Real.pi * b / 2))

/-- Coefficients of the derivative (auxiliary: index shift `n`). -/
def qDerivAux : ℕ → List ℚ → List ℚ
  | _, [] => []
  | n, c :: cs => ((n : ℚ) * c) :: qDerivAux (n + 1) cs

/-- Coefficients of the derivative. -/
def qDeriv (c : List ℚ) : List ℚ := (qDerivAux 0 c).tail

/-- Coefficients of the `j`-th derivative. -/
def qDerivN : ℕ → List ℚ → List ℚ
  | 0, c => c
  | j + 1, c => qDerivN j (qDeriv c)

/-- The endpoints of the pieces with their signs: `(a, +1, c)` and `(b, -1, c)`. -/
def endpoints (ps : List Piece) : List (ℚ × ℚ × List ℚ) :=
  ps.flatMap fun P ↦ [(P.a, 1, P.c), (P.b, -1, P.c)]

/-- Falling factorial `q (q - 1) ⋯ (q - n + 1)`. -/
def fallingQ (q : ℚ) : ℕ → ℚ
  | 0 => 1
  | n + 1 => fallingQ q n * (q - n)

/-- The contribution to the bracket at the distance `d > 0`: the sum over pairs of endpoints at
distance `d` and orders `j, j' ≤ K` of
`(±P^{(j)}(x)) (±P'^{(j')}(x')) (-1)^{K-j} [q]_n sgn(x - x')^n |x - x'|^{-n}`, `n = 2K - j - j'`,
`q = 2K + 1 - 2s`. -/
def bracketAt (ps : List Piece) (K : ℕ) (s d : ℚ) : ℚ :=
  let q := 2 * K + 1 - 2 * s
  let es := endpoints ps
  (es.map fun e ↦ (es.map fun e' ↦
    if |e.1 - e'.1| = d then
      ((List.range (K + 1)).map fun j ↦ ((List.range (K + 1)).map fun j' ↦
        let n := 2 * K - j - j'
        let sg : ℚ := (if e.1 - e'.1 > 0 ∨ n % 2 = 0 then 1 else -1) * (if (K - j) % 2 = 0 then 1 else -1)
        e.2.1 * qEval (qDerivN j e.2.2) e.1 * (e'.2.1 * qEval (qDerivN j' e'.2.2) e'.1) *
          sg * fallingQ q n / d ^ n).sum).sum
    else 0).sum).sum

/-- The distinct positive distances between endpoints. -/
def diffs (ps : List Piece) : List ℚ :=
  let es := endpoints ps
  ((es.flatMap fun e ↦ es.map fun e' ↦ |e.1 - e'.1|).filter (· > 0)).dedup

/-- The closed form `c(b) Σ_d R_d d^q`, `b = 2K + 2 - 2s`, `q = b - 1`. -/
noncomputable def closedForm (ps : List Piece) (K : ℕ) (s : ℚ) : ℝ :=
  cb (2 * K + 2 - 2 * s) *
    ((diffs ps).map fun d ↦ (bracketAt ps K s d : ℝ) * (d : ℝ) ^ ((2 * K + 1 - 2 * s : ℚ) : ℝ)).sum

/-- Total jump of the `j`-th derivative at `x`. -/
def jumpAt (ps : List Piece) (x : ℚ) (j : ℕ) : ℚ :=
  ((endpoints ps).map fun e ↦ if e.1 = x then e.2.1 * qEval (qDerivN j e.2.2) x else 0).sum

/-- `∫ tᵏ u(t) dt`. -/
def momentQ (ps : List Piece) (k : ℕ) : ℚ :=
  (ps.map fun P ↦ ((List.range P.c.length).map fun i ↦
    P.c.getD i 0 * (P.b ^ (i + k + 1) - P.a ^ (i + k + 1)) / (i + k + 1 : ℕ)).sum).sum

/-- The number of moments that must vanish at order `s`: least `r ≥ 0` with `2r + 2s > -1`. -/
def momentsNeeded (s : ℚ) : ℕ := if 2 * s > -1 then 0 else Int.toNat (⌊(-1 - 2 * s) / 2⌋ + 1)

/-- The hypotheses of Lemma C.1, as a computable check: pieces nondegenerate, degree `≤ K`,
(H) at every endpoint, (L), and `2s` not an odd integer. -/
def admissible (ps : List Piece) (K : ℕ) (s : ℚ) : Bool :=
  ps.all (fun P ↦ decide (P.a < P.b) && decide (P.c.length ≤ K + 1)) &&
  ((endpoints ps).all fun e ↦ (List.range (K + 1)).all fun j ↦ (List.range (K + 1)).all fun j' ↦
    decide (jumpAt ps e.1 j = 0 ∨ jumpAt ps e.1 j' = 0 ∨ 2 * s < (j + j' + 1 : ℕ))) &&
  ((List.range (momentsNeeded s)).all fun k ↦ decide (momentQ ps k = 0)) &&
  !(decide ((2 * s).den = 1) && decide ((2 * s).num % 2 = 1))

/-- The function of a list of pieces, as a complex function. -/
noncomputable def pwFunC (ps : List Piece) (t : ℝ) : ℂ := (pwFun ps t : ℂ)

-- tests (kernel evaluation)
def psiPieces (μ : ℚ) : List Piece := [⟨0, 1, [1/2 + μ, -1]⟩, ⟨1, 2, [-3/2 + μ, 1]⟩]

example : diffs (psiPieces 0) = [1, 2] := by decide +kernel
example : bracketAt (psiPieces 0) 1 (1/8) 1 = 3 := by decide +kernel
example : bracketAt (psiPieces 0) 1 (1/8) 2 = -19/128 := by decide +kernel
example : admissible (psiPieces 0) 1 (1/8) = true := by decide +kernel
example : admissible (psiPieces 0) 1 (9/16) = false := by decide +kernel
example : admissible (psiPieces (-1/2)) 1 (9/16) = true := by decide +kernel
example : bracketAt (psiPieces (-1/2)) 1 (9/16) 1 = -8 := by decide +kernel
example : bracketAt (psiPieces (-1/2)) 1 (9/16) 2 = 2 := by decide +kernel
example : bracketAt [⟨0, 1, [1]⟩] 0 (-1/4) 1 = -2 := by decide +kernel
example : admissible [⟨0, 1, [1]⟩] 0 (-1/4) = true := by decide +kernel
example : admissible (psiPieces 0) 1 (-17/32) = true := by decide +kernel
example : admissible (psiPieces (1/4)) 1 (-17/32) = false := by decide +kernel

end HomSob
end RiemannMasullo
```

## 3. The main theorem (fixed statement)

```lean
/-- Lemma C.1 of the B1 certificate: the homogeneous Sobolev form of a piecewise polynomial with
rational data, at a rational order satisfying (H), (L) and `2s ∉ 2ℤ + 1`, is the closed form
`c(b) Σ_d R_d d^{b-1}`, `b = 2K + 2 - 2s`, and the integral converges absolutely. -/
theorem homSobForm_pwFunC_eq (ps : List Piece) (K : ℕ) (s : ℚ) (h : admissible ps K s = true) :
    MeasureTheory.Integrable
        (fun τ : ℝ ↦ |τ| ^ (2 * (s : ℝ)) * ‖angularInvFourier (pwFunC ps) τ‖ ^ 2) ∧
      homSobForm (pwFunC ps) s = closedForm ps K s
```
in namespace `RiemannMasullo.HomSob` (file e.g. `HomSob/ClosedForm.lean`), where
`angularInvFourier` is `RiemannMasullo.angularInvFourier`
(`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselInterpolation.lean:40` at 5c1d0e13):
`angularInvFourier G τ = (2 * Real.pi : ℂ)⁻¹ * ∫ ξ, G ξ * Complex.exp (↑(-(ξ * τ)) * Complex.I)`.
So `homSobForm u s = 2π ∫ |τ|^{2s} ‖angularInvFourier u τ‖² = (2π)⁻¹ ∫ |τ|^{2s} |û τ|²`.

Note `(0 : ℝ) ^ x = 0` for `x ≠ 0`: the value at τ = 0 is irrelevant (null set).

## 4. Suggested internal statements (not fixed)

(a1) For real −1/2 < z < 0, any `ps` with `P.a < P.b` and `P.c.length ≤ K + 1` for every piece:
integrability and `homSobForm (pwFunC ps) z = jumpSum ps K z`, where `jumpSum` is the real-order
version of the right side of Lemma C.1 (the same double sum over `endpoints` as `bracketAt`, with
the real number `cb b * fallingR (b - 1) n * |x - x'| ^ (b - 1 - n) * sgn(x - x')^n`,
`b = 2K + 2 - 2z`, and 0 when `x = x'`).

(a2) For rational `s` with `admissible ps K s = true`: integrability and
`homSobForm (pwFunC ps) s = jumpSum ps K s` (analytic continuation from (a1)), and the algebraic
identity `jumpSum ps K s = closedForm ps K s` (group the terms by `d = |x - x'|`, write
`|x - x'|^(b-1-n) = d^(b-1) / d^n`, push the rational casts).

Useful existing facts (5c1d0e13):
- `RiemannMasullo/ForMathlib/Analysis/Fourier/SecondOrderPlancherel.lean`: `:79`
  `angularInvFourier_deriv` (`angularInvFourier (deriv g) τ = (τ * I) * angularInvFourier g τ` for g
  differentiable with g, g' integrable), `:105` `integral_norm_angularInvFourier_sq` (Plancherel:
  `∫ ‖angularInvFourier g‖² = (2π)⁻¹ ∫ ‖g‖²` for g ∈ L¹ ∩ L²), `:97`
  `integrable_norm_angularInvFourier_sq`.
- `BesselKernel.lean`: `:41` `heatKernel r x = √(π/r) e^{-x²/(4r)}`, `:165`
  `integral_gaussian_mul_cexp` (∫ e^{-rτ²} e^{ixτ} dτ = heatKernel r x), `:201`, `:207` (Gamma
  integrals), `:213` `inv_one_add_rpow_eq_integral` (a subordination formula to imitate).
- `BesselEnergy.lean:137` `integral_gaussian_mul_angInv` (private; see Step 2).
- `BesselInterpolation.lean:47` `measurable_angularInvFourier`.
- Mathlib: `Real.Gamma_mul_Gamma_one_sub`, `Real.Gamma_mul_Gamma_add_half`,
  `Real.Gamma_eq_integral`, `integral_rpow_mul_exp_neg_rpow`, `intervalIntegral.integral_mul_deriv_eq_deriv_mul`,
  `MeasureTheory.integral_prod`, `MeasureTheory.integral_integral_swap`.

## 5. The data the integration step will feed (for testing)

Pieces on [−2, 0), [0, 1), [1, 2) with rational coefficients (multiples of 2⁻²⁰) of degree ≤ 8
(K = 8), and the function Ψ_μ = |t − 1| − 1/2 + μ on [0, 2) (`psiPieces μ` above, K = 1). Orders
s ∈ {0, ±1/8, ±1/4, ±3/8, ±7/16, ±9/16, ±15/32, ±17/32}. About 88 instances, each satisfying
`admissible` (checked by `decide +kernel` in the integration step).

Test values (exact brackets as above; real values from 400-bit ball arithmetic):
- `[⟨0, 1, [1]⟩]`, K = 0, s = −1/4: `diffs = [1]`, R₁ = −2, value √2/Γ(5/2) = 1.0638460...
- `psiPieces 0`, K = 1, s = 1/8: R₁ = 3, R₂ = −19/128, value ∈ [0.2447459, 0.2449848].
- `psiPieces (−1/2)`, K = 1, s = 9/16: R₁ = −8, R₂ = 2, value ∈ [0.9516224, 0.9520867].
- `psiPieces 0`, K = 1, s = −17/32: R₁ = 33/4, R₂ = −1039/2048, value 0.04381104499557...
- The test function χ of the certificate's top interval (K = 8):
  `[⟨-2, 0, [59369/1048576, 1081011/2097152, 2100609/1048576, 19633805/4194304, 54880735/8388608, 693/128, 43497531/16777216, 11099517/16777216, 9298575/134217728]⟩,
    ⟨0, 1, [59369/1048576, 1475459/2097152, -11253279/2097152, 73039955/4194304, -34824825/1048576, 304903809/8388608, -186090597/8388608, 59005089/8388608, -30366765/33554432]⟩,
    ⟨1, 2, [8113/1048576, 1577971/2097152, -11253279/2097152, 73039955/4194304, -34824825/1048576, 304903809/8388608, -186090597/8388608, 59005089/8388608, -30366765/33554432]⟩]`
  at s = 17/32: value 0.04229872496852...; at s = 15/32: value 0.03509774691674...
  (R_d for d = 1, 2, 3, 4 are long rationals; your `bracketAt` computes them.)

## 6. Out of scope

Numerical bounds on Γ, cos and powers (chunk b), the finite-gap and convexity lemmas (chunk c),
the evaluation of the 88 instances (integration step). Bilinear (two different functions)
versions are not needed.
