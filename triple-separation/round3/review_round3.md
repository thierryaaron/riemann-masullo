# Referee report on `round3/round3.md` (#7406, α = 0, 2 < s ≤ 3: uniform hiding in depth, and the synthetic refutation)

**What I read.**
- `round3.md` (565 lines) in full, and every script and output in `round3/`.
- For context: round 1 (`report.md`) with `review_triple.md`, and round 2 (`round2.md`) with `review_round2.md`.
- Lean, read-only with `grep` and `sed`, in `rm-7406f`:
  `ForMathlib/Analysis/Fourier/BesselKernel.lean` (`besselKernel`, `heatKernel`,
  `besselKernel_eq_integral_heatKernel` at l. 387, `exists_besselKernel_le_exp` at l. 478) and
  `BesselKernelBounds.lean` (`besselKernel_zero_sub_le` at l. 59).

**Rules kept.** I modified no file of the round and no repository file, ran no git command, fetched
nothing, and used nothing from any recent proof or formalisation of RH, GRH or ERH. Facts from memory
are marked **[M]**. Every computation was run under `nice -n 10`, with `timeout` below 20 minutes.
One side effect: re-running `certify_grid.py`, which imports `certify_screen`, made Python create
`round3/__pycache__/`. It is a bytecode cache, and no round file changed.

**My files** are in `round3/review/`:
- `rerun_*.out`: re-runs of the round's scripts (driver `run_reruns.sh`);
- `indep_krawczyk.py` → `indep_krawczyk_w30.out`, `indep_krawczyk_w45.out`: an independent
  re-implementation of (C1)–(C3) in a different interval library;
- `centre_compare.py` → `centre_compare.out`: the stored centres against my own 200-digit roots;
- `kernel_check.py` → `kernel_check.out`, and `kernel_check_K1.py` → `kernel_check_K1.out`: Lemmas K1–K3
  against the Lean subordination formula;
- `onescreen_check.py` → `onescreen_check.out`: the dipole after one screen (the §4.3 Remark), and its
  scaling in r at s = 2.75;
- `indep_family.py` (drivers `run_indep*.sh`) → `indep_s26_*.out`, `indep_s295.out`,
  `indep_family_s25_crosscheck.out`: my own Φ code, in ball arithmetic, for the family of Theorem A.

---

## 0. Verdicts at a glance

| claim | verdict |
|---|---|
| §2.1 exact level identities (2.1)–(2.4): block inverse, push-through, Woodbury | **holds**. Re-derived by hand, including (I − δmX)⁻¹δm = δm(I − Xδm)⁻¹, which (2.1) needs |
| §2.2 scale-free form (2.5), change of scale D_r, parity (even/odd block structure) | **holds**. Every conversion Λ, d^β, A checked; the parity argument uses only the evenness of k and the reflection symmetry of I and S |
| **Π = (I − Ŷ)(I − εX̃)⁻¹, with the screen on the left, kills the dipole at first order; there is no r^{2β−3} term** | **holds**, exactly (algebra). Confirmed numerically at s = 2.75 > 5/2: after one screen the dipole scales as r^{β−3} (slopes −1.32, −1.29, −1.25), then turns into the Bessel-defect term (1 − Ŷ₁₁(d))r^{β−1}/2, which is predicted to 3%. A naive r^{2β−3} = r^{0.5} is absent |
| §4.3 Remark, the [N] number at s = 2.75 (residual dipole 1.06) | **fails (F1)**: computed with the s = 2.5 screen. With the s = 2.75 screen it is 4.7·10⁻⁵, so the conclusion becomes stronger |
| §3.1 homogeneous limits, Lemmas 3.1 and 3.2 | **hold** |
| §4.1 exponents (E1)–(E3); "the only condition is ρ > ρ\*" | **holds**. The algebra of e₁, e₂, e₃ and the two implications ρ\* > β − 1 and ρ\* > (β−1)/(3−β) all checked |
| Lemmas 4.1–4.4: invariant bound K, one-level channel maps, two-step contraction 9C₂²τ | **holds**. Constants depend on s, ρ only, so they are uniform in L and in j |
| Lemmas 4.5, 4.6 and §4.7 conclusion, max Φ ≤ C·D^{1−β} | **holds** (Lemma 4.5 re-derived by duality; the H-recursion is not circular) |
| (C1)–(C3): Krawczyk, leading minors, ordering | **hold**. Re-runs are identical. My independent version (mpmath intervals, my own F and Jacobian, PD by interval elimination) passes at all 19 values, and at 10⁻⁴⁵ for s = 9/4, 5/2, 11/4. Analytic Jacobian = finite differences to 10⁻¹²⁰. Krawczyk is applied correctly, and the three checks cover every computer-dependent input of the proof |
| K1–K3, from `besselKernel_eq_integral_heatKernel`; the rate ½ | **hold**. The Lean formula matches round 3. Each lemma re-derived, and checked numerically against the Lean integral (the K1 bound is tight: ratio ≤ 0.99) |
| Theorem B, assembly | **holds given the cited round-2 items**, which `review_round2.md` and `review_triple.md` passed. One inherited caveat is not listed among the round's limits (U1) |
| [N] illustrations of §4.7 | **reproduce digit for digit**. The s = 2.5 rows lie outside the proof's geometry, because the levels interleave (F2) |
| My independent test, s = 2.6, ρ = 0.85, D = 10⁻¹¹, L up to 24 (h = 10⁻⁵⁴⁴) | **confirms Theorem A**: max Φ = 114454.31 at every depth tested, L = 1, 4, 6, 8, 12, 16, 20 and 24 (ball arithmetic). Φ·D^{β−1} → 0.0287466 as D → 0. The control at ρ = 0.7 < ρ\* blows up as expected |
| Limits (§9) | **honest**, apart from F2 and U1 |

**Count.** 2 failures, both minor and both in [N] illustrations; 4 unclear points. I found no error in
any [P] or [P+C] step.

---

## 1. Failures (both minor)

### F1. §4.3 Remark and §2.1: the s = 2.75 "screened" dipole is computed with the s = 2.5 screen (round3.md:331, :163)

`check_identities.py` hard-codes (μ, ν) = (1.91283…, 12.63781…), the **s = 2.5** screen, and uses it
for every s it is given. So at s = 2.75 the level S in `check_identities.out` is not a screen. The
identity checks themselves are unaffected, because (2.1)–(2.3) are algebra and hold for any S. But the
Remark cites these numbers as the screened residual at s > 5/2, which is the case the Remark is about:
"the residual dipole of the triple end zero after one screen is 2.9·10⁻⁶ at s = 2.5 and 1.06 at
s = 2.75, against an unscreened M_1 ≈ h^{1−β} = 10³ and 3·10⁴".

My direct Gram inversion (`onescreen_check.out`, 120 digits, h = 10⁻⁶, d = 10⁻³):

| s | screen used | M₁′ of the end zero | triple alone, M₁ |
|---|---|---|---|
| 2.5 | s = 2.5 | 2.8733·10⁻⁶ (reproduces the round) | 149.71 |
| 2.75 | s = 2.5 (as in the round) | −1.0567 (reproduces the round's 1.06) | 3183.4 |
| 2.75 | **s = 2.75** | **4.714·10⁻⁵** | 3183.4 |

- The unscreened values are h^{1−β}/(2A), i.e. 150 and 3183, not 10³ and 3·10⁴.
- The corrected numbers support the Remark more strongly. The cited evidence should be replaced, for
  example by the scaling test of §3.1 below.

### F2. The s = 2.5 illustrations are outside the geometry of the proof (round3.md:34, :404–405, :556)

The proof needs every ratio r_j ≥ 8ν (§4.7: R(D₀) ≥ max(8ν, R₁)); Lemmas 2.1 and K2 already need
r ≥ 4ν. At s = 2.5, ν\* = 12.64, so 8ν = 101. The family runs give:

| D | top ratio r | regime |
|---|---|---|
| 10⁻², 10⁻³ | 4.6, 10 | r < ν: **the levels interleave** (νd_{L−1} = 1.26·10⁻³ > d_L = 10⁻³ at D = 10⁻³) |
| 10⁻⁴, 10⁻⁵ | 21.5, 46.4 | the multipole expansions of Lemma K2 do not apply |
| 10⁻⁶ | 100 | just below 8ν |
| 10⁻⁸ | 464 | inside |

- So the headline illustration (D = 10⁻³, "max Φ = 1.4812 for every L") is not an instance of the
  configuration that Theorem A describes.
- §9 item 1 infers from it that "D₀ is not very small at s = 2.5". That inference is drawn from
  interleaved configurations.
- A″ mentions interleaving only for the round-1 s = 2.75 runs.

The runs are still good evidence of robustness, and they are labelled [N]. The text should say that
the levels interleave there. The s = 2.25 run (r = 10⁴) and the s = 2.75 run (r = 77 > 8ν = 69) do lie
inside the geometry. (Trivial: at L = 1 the s = 2.5 value is 1.4810, not 1.4812.)

---

## 2. Unclear points

### U1. An inherited caveat is missing from §9 item 5: the moment lemma for the *infinite* synthetic Z

Theorem B(1) uses the converse row bound of round 2 §1.6 for the infinite set Z. That bound needs
‖(x−ζ)^{N+1}ℓ^Z_ζ‖ ≤ C_{N+1}Φ^Z_ζ, i.e. the moment lemma for infinite Z, which in turn needs
p²ℓ^Z_ζ ∈ H (round 2 §1.1).

- For a finite Z this is automatic.
- For an infinite Z, round 2 obtained it from `lineFrac_localized`, which is a Lean lemma about lifts
  of Hecke L-function zeros. For a synthetic set it is "by the same proof" (hole filling), as
  `review_round2.md` U3 says.

That review passed it on paper, so this is not a failure. But it is load-bearing for Theorem B, and
§9 item 5 lists U1 of that review and not U3.

### U2. Some steps of the constant chase are compressed

I checked each of the following and found it correct, but none is written out:
- Lemma 4.1: "(K + 900c_SK²C_Q²ω²r^{β−2}) ≤ 2K once r is large";
- Lemma 4.3: its bound on the coefficients on Z_{k−1} refers forward to an estimate inside the proof
  of Lemma 4.6. This is not circular: the channel bounds of Lemmas 4.1–4.4 do not use H;
- the ∞ × ∞ push-through and Woodbury steps are justified only by "absolute convergence, ratio ≤ ½".
  This is true: every sum is dominated by Σ(2ω/r)^a with r ≥ 4ω;
- the constant 12 in Lemma 4.6. It is a valid but conservative bound: I get ≤ 6·1.55 + O(h^p) ≈ 9.3
  for p = 1 + β/2 > 3/2;
- analyticity of k on the sector (dominated convergence and Morera), in outline, as §9 item 4 says.

A formalisation would have to write these out. None of them is in doubt.

### U3. D₀ is not explicit and can be astronomically small near the ends of the grid

At s = 2.95 and ρ = 0.99, the exponent e₃ is 9.1·10⁻⁴. Then τ(D) ≤ 1/(18C₂²) forces
log₁₀(1/D₀) ≥ 1.4·10³, even with C₂ = 1.
- This is harmless for Theorem B, where D_m ≍ 1/log T_m → 0.
- It means that no numerical run is known to lie inside the proved regime.
- §9 item 1 says that D₀ is not explicit; it does not say how small D₀ may be.

For robustness only: my run at s = 2.95, ρ = 0.99, D = 10⁻¹⁷⁵ gives Φ·D^{β−1} = 0.00282659 at L = 1, 4, 8
and 12 (`indep_s295.out`).

### U4. Reproducibility of two side claims

- The failed continuum attempt `certify_screen_s.py` has no saved output. Nothing depends on it.
- The [S] claim that 60-digit screens fail below h ≈ 10⁻⁸⁸⁰ is the round-1 tolerance formula, whose
  exponent is for the bottom-up family. It is labelled [S], as it should be, and the exact screen
  removes the issue for Theorem A.

---

## 3. What holds

### 3.1 Check 1: the transfer identity, the channel split, and the cancellation

**(2.2) and (2.3).** In the block inverse of [[G_I, B], [Bᵀ, G_S]], put B = T_IQᵀ and
Σ = G_S − QmQᵀ = Σ_pt − QδmQᵀ. Then:
- m′ = m + RᵀΣ⁻¹R and M′(ζ) = (I − RᵀΣ⁻¹Q)M(ζ), with R = T − Qm, because (G_I⁻¹B)_ζ = (QM(ζ))ᵀ;
- for w ∈ S, M′(w) = [Σ⁻¹R]_w.

**Push-through.** Σ·Σ_pt⁻¹Q = Q(I − δmX), so Σ⁻¹Q = Σ_pt⁻¹Q(I − δmX)⁻¹. With R = R_pt − Qδm this gives
RᵀΣ⁻¹Q = (Y − δmX)(I − δmX)⁻¹, hence

> I − RᵀΣ⁻¹Q = (I − Y)(I − δmX)⁻¹. ✓

**(2.1) by Woodbury.** Put W = (I − δmX)⁻¹. Then Σ⁻¹ = Σ_pt⁻¹ + Σ_pt⁻¹QWδmQᵀΣ_pt⁻¹, and
Wδm = δmWᵀ. Expanding RᵀΣ⁻¹R gives Z + YWδmYᵀ − YWδm − WδmYᵀ + δmXWδm. This equals
Z − δm + (I − Y)Wδm(I − Y)ᵀ, because (W − I)δm = δmXWδm. ✓

**(2.5) and the change of scale.** Each conversion checks:
- Λ⁻¹(I − δmX)⁻¹Λ = (I − εX̃)⁻¹, with ε = δm̃;
- Ŷ = AR̂ᵀ𝒮⁻¹Q̂, X̃ = Q̂ᵀ𝒮⁻¹Q̂ and Z̃ = A²R̂ᵀ𝒮⁻¹R̂;
- x′(w) = 𝒮_ε⁻¹(AR̂ − Q̂ε);
- x[rd] = D_r x[d] and δm̃[rd] = r^{−β}D_rδm̃D_r;
- every entry of r^{−β}D_r(·)D_r is ≤ r^{β−2}, using β ≥ 1.

**Parity.** Q̂_{−X,b} = (−1)^bQ̂_{X,b}, because k is even and q_b(−ξ) = (−1)^bq_b(ξ). Likewise
R̂_{−X,a} = (−1)^aR̂_{X,a}, and 𝒮 commutes with the reflection J. So every point-model matrix has
(a, b)-entry 0 when a + b is odd, and so does δm for a symmetric I. Since M_a(−ζ) = (−1)^aM_a(ζ), the
parts E and O carry only even or only odd moments, and (2.2) is linear. ✓

**The cancellation.** By (2.2),
x′₁ = (I − Ŷ)₁₁z₁ − Σ_{a≥3, odd}Ŷ_{1a}z_a, with z = y + εQ̂ᵀ𝒮_ε⁻¹φ.
- The inner cluster's own dipole response, z₁ − y₁ = O(ε₁₁)|φ| = O(r^{β−2}·r^{β−1}v), is multiplied by
  (I − Ŷ)₁₁ = O(d^{2−β}).
- The only unscreened leaks are Ŷ_{1a}z_a for a ≥ 3: the octupole r^{β−3}w and r^{2β−5}v.
- A count that put εX̃ outside (I − Ŷ) would get ε₁₁X̃₁₁y₁ ≍ r^{2β−3}v, which is the count the round
  warns about. The exact factorisation excludes it.

I re-derived the bounds of Lemma 4.2(ii) and (iii) term by term. The terms d^{2−β}r^{2β−3}v and
d^{2−β}r^{2β−5}w are absorbed exactly as stated.

**Numerical confirmation** (mine, `onescreen_check.out` part 2). I used s = 2.75, the s = 2.75
screen, d = 10⁻⁶ fixed, and the hat dipole x₁′ of the end zero (1/2 before screening):

| r | x₁′ | x₁′·r^{3−β} | log-slope |
|---|---|---|---|
| 10² | −1.415·10⁻⁷ | −4.47·10⁻⁵ | |
| 10³ | −6.743·10⁻⁹ | −3.79·10⁻⁵ | −1.32 |
| 10⁴ | −3.422·10⁻¹⁰ | −3.42·10⁻⁵ | −1.29 |
| 10⁵ | 1.941·10⁻¹¹ | | −1.25 |
| 10⁶ | 2.089·10⁻¹⁰ | | +1.03 |

- The octupole law r^{β−3} = r^{−1.25} holds, with constant ≈ −Ŷ₁₃/8 ≈ −3·10⁻⁵ (Ŷ₁₃ = 2.4·10⁻⁴ from
  `check_screen_hat.out`).
- At large r the Bessel-defect term takes over. (1 − Ŷ₁₁(10⁻⁶)) = 1.289·10⁻¹⁴ predicts
  1.289·10⁻¹⁴·10^{4.5}/2 = 2.04·10⁻¹⁰, and the observed value is 2.09·10⁻¹⁰.
- The naive r^{0.5} is absent.

### 3.2 Check 2: the contraction, the exponents, uniformity in L

**Exponents.** With r_j = d_j^{1−1/ρ} and r_{j−1} = d_j^{(1−1/ρ)/ρ}:
- e₁ = β/2 − (β−1)/ρ = (β/2)(1 − ρ\*/ρ);
- e₂ = 1 − (β−1)/ρ;
- e₃ = ((1−ρ)/ρ)[(3−β) − (β−1)/ρ].

Also ρ\* − (β−1) = (β−1)(2−β)/β > 0, and ρ\* − (β−1)/(3−β) = 3(β−1)(2−β)/(β(3−β)) > 0. So ρ > ρ\* is
the only exponent condition. The remaining requirements (r ≥ 8ν, r ≥ R₁, d ≤ d₁, h ≤ h₀, τ small) are
conditions on D alone, through R(D) = D^{−(1−ρ)/ρ} → ∞. ρ = ρ\* would also do (b_j = 1), but the round
does not claim it.

**Two-step contraction.** From Lemma 4.2:
- odd channel: v_{j+1} ≤ 2C₂τs_j and ŵ_{j+1} ≤ C₂(v_j + τŵ_j). The second uses
  r_{j+1}^{−2}r_j^{β−1} ≤ r_{j+1}^{β−3}r_j^{β−1} ≤ τ, which the round does not spell out.
  Two steps give s_{j+2} ≤ (2C₂τ + C₂)2C₂τs_j + 3C₂²τs_j ≤ 9C₂²τs_j for τ ≤ 1;
- even channel: u_{j+1} ≤ 2C₂τt_j and w_{j+1} ≤ C₂(u_j + τw_j). Two steps give t_{j+2} ≤ 9C₂²τt_j.

**Uniformity in L.**
- Lemma 4.1's bound |||δm̃^{(j)}||| ≤ K is an invariant: K/2 + 2K(1 + 5C_Yω)²r^{β−2} ≤ K.
- Every constant (γ, C_Q, C_Y, C_Z, C_scr, c_S, K, C₀ … C₇) depends on s and ρ only.
- No step uses j or L except through τ(D).

So C and D₀ are uniform in L. ✓

**Lemmas 4.5, 4.6 and the conclusion.**
- Lemma 4.5:
  - duality gives ‖ℓ‖_{σ−1} = sup Σc_if(t_i);
  - |f(0)| ≤ √k₊(0)‖f‖ and |f′(0)| ≤ √(k(0) − k₊(0))‖f‖;
  - |f′(x) − f′(y)|² ≤ 2‖f‖²[(k(0) − k(δ)) − (k₊(0) − k₊(δ))] ≤ 2C_σ‖f‖²|δ|^β;
  - then Taylor.
- Lemma 4.6: from (2.4), with the inner sum ≤ C·d^{1−β/2}F·r^{β/2−2}.
- Conclusion: the summands d_{j+1}^{1−β/2}F_{j+1} are bounded by b_{j+1} ≤ 1 (E1) and by τŵ_j (E3),
  and the series Σ(s_j + t_j) converges.

### 3.3 Check 3: (C1)–(C3)

**Re-runs** (`rerun_certify_screen.out`, `rerun_certify_grid.out`). Both are **byte-identical** to
`certify_screen.out` and `certify_grid.out`, apart from timings: 0.3 s and 2.7 s.

**How Krawczyk is applied** (certify_screen.py:52–68).
- **The Jacobian enclosure.** I re-derived the derivative formulas:
  - dŶ₀₀ = dr₀ᵀu − v₀ᵀ(dΓ)u;
  - dŶ₁₁ = dXᵀz + v_xᵀdq − v_xᵀ(dΓ)z;
  - dq_X = β(β−1)|X|^{β−2}dX;
  - the off-diagonal dΓ carries sgn(X_i − X_j), which the script certifies by an assertion on the
    ball.
  
  They are evaluated with μ, ν as balls covering the box. That is an entrywise enclosure of F′ on B,
  which is what the row-wise mean-value form of Krawczyk's theorem needs.
- **The box.** The centre is the exact decimal string. I tested how python-flint handles it:
  `arb(c, w)` *adds* w to the radius of c, and `arb(0, w)` rounds the radius up. So
  B\* = c + [−10⁻⁴⁵, 10⁻⁴⁵]² lies inside the box used for J(B), and B\* − c ⊂ dlt.
- **The inclusion.** |K − c|.upper() < w(1 − 10⁻⁶) is a certain comparison of balls. So
  K(c, B\*) ⊂ int B\*.
- **The preconditioner.** It is built from rational strings, which arb parses correctly (tested). Any
  real preconditioner is admissible.
- **What is concluded.** Exactly one zero of F in B\*, by Krawczyk's theorem [M], with every matrix in
  J(B) nonsingular. The proof uses existence only.

**(C2).** For each point of the box the six leading minors lie in the computed balls, all > 0. By
Sylvester's criterion [M], Γ is positive definite at every point of B, in particular at (μ\*, ν\*).

**(C3).** μ > 1 and ν > μ on B. This gives six distinct points with 1 ≤ |X| ≤ ν, which Lemmas K2 and
3.1 use.

**Do the checks cover what the proof uses?** Yes. The computer-dependent inputs of the proof are:
- F(μ\*, ν\*) = 0 (Lemma 3.2);
- γ > 0 (Lemma 3.1);
- the geometry of P (Lemma K2 and the r ≥ 4ν conditions).

Ŷ^{hom}₀₁ = Ŷ^{hom}₁₀ = 0 is parity, and 1ᵀΦ₀⁻¹1 > 0 is on paper (4a₀ > 1). No other inequality is
computed.

**Independent re-implementation** (`indep_krawczyk.py`).
- **What is different:**
  - mpmath's `iv` interval arithmetic instead of python-flint;
  - my own code for F and J;
  - my own interval Gaussian elimination;
  - my own positive-definiteness test: all pivots of elimination without pivoting are > 0 on the
    box, which by inclusion monotonicity is equivalent to all leading minors > 0 for every point;
  - my own Newton centres at 200 digits;
  - a finite-difference check of the analytic Jacobian at the centre.
- **Result:**
  - **ALL PASS** at the 19 values with box 10⁻³⁰, and at s = 9/4, 5/2, 11/4 with box 10⁻⁴⁵
    (|K − c| ≤ 2.8·10⁻⁷⁰ to 4.1·10⁻⁶⁹);
  - μ\* and ν\* agree with `certify_grid.out` to all 12 printed digits;
  - the least leading minors agree (2.0, …, 0.4599 at 11/4, …, 0.002082 at 2.95);
  - the analytic and finite-difference Jacobians agree to ≤ 1.7·10⁻¹²⁰ (relative);
  - det J > 0 throughout.
- `centre_compare.out`: the 65-digit centres of `screens_hp.txt` lie within 4.3·10⁻⁶⁴ of the exact
  screen, consistent with |K − c| in `certify_screen.out`.

### 3.4 Check 4: the kernel facts

**The Lean.** `besselKernel σ x = ∫((1+τ²)^σ)⁻¹cos(xτ)dτ` (BesselKernel.lean:37), and
`besselKernel_eq_integral_heatKernel` (l. 387) is
k(x) = Γ(σ)⁻¹∫₀^∞ r^{σ−1}e^{−r}√(π/r)e^{−x²/(4r)}dr for σ > ½. Both are exactly as round 3 uses them.
`exists_besselKernel_le_exp` (l. 478) proves k ≤ Ce^{−|x|/2} from e^{−r}e^{−x²/(4r)} ≤ e^{−r/2}e^{−|x|/2}.

**K1.**
- I₁ = w^αΓ(−α): substitute r = w/v, then integrate by parts, ∫v^{−α−1}(e^{−v} − 1) = −Γ(1−α)/α.
- |I₂| ≤ |w|(1/α + 1/(1−α)), from |e^{−w/r} − 1| ≤ |w|/r for Re w ≥ 0 and |e^{−r} − 1| ≤ min(r, 1).
- A = −√πΓ(−α)/(2^βΓ(σ)) gives 3.00126, 3.34217, 3.7386 and 5.10419 at s = 2.25, 2.5, 2.6 and 2.75.

**K2.** The disc |z − ξ| ≤ |ξ|/2 has |arg z| ≤ π/6 < π/4. The Cauchy estimate then uses K1.

**K3.** It is the Lean argument with ∂_x^j applied to the heat kernel. The factor e^{−x²/(8r)} handles
the powers r^{−p}. The bound C_j(1+|x|)^j is weaker than what the argument gives.

**Numerics** (`kernel_check.out`, `kernel_check_K1.out`).
- (1) The Matérn closed form that my Φ code uses agrees with the Lean integral to ≤ 1.4·10⁻²⁸, for
  μ = σ, σ+1, σ+2 at four values of s.
- (2) max|ρ_k(z)|/(C_ρ|z|²) over complex z with |arg z| ≤ 0.78 is 0.897, 0.931, 0.953 and 0.990 at
  s = 2.25, 2.6, 2.75 and 2.95. The bound holds and is nearly sharp. A first quadrature reported 2.58
  at s = 2.25; that was an artifact of the oscillation near r = 0. Subdividing near 0, computing I₂
  directly, and using the complex Bessel form [M] all agree.
- (3) The K2 Cauchy bounds hold with ratio ≤ 0.36.
- (4) |k^{(j)}(x)|e^{x/2}/(1+x)^j decreases in x for j ≤ 3. The true rate is e^{−|x|}.

**Rate ½ suffices.** I checked every use:
- Lemma 5.1, and through it round 2's (b) and the rank-one bound (c);
- the far background: Σ_n(log(T+n))^{1+β/2}(1+n)⁴e^{−n/2} < ∞;
- other clusters: e^{−max(T_m,T_{m′})/3}·exp(βT_{m′}^c/(2ρ)) is summable iff c < 1, uniformly in m.

Round 2's §1.6 converse uses the decay of the test, not of the kernel. Nothing else used e^{−dist}.

### 3.5 Check 5: Theorem B's assembly and its round-2 inputs

The assembly holds. The family Z(D_m, L_m) has D_m = δ_{T_m}/(4ν) and
L_m = ⌈log(T_m^c/log(1/D_m))/log(1/ρ)⌉. This gives exp(−T_m^c/ρ) ≤ h_m ≤ exp(−T_m^c), checked. The
remaining steps:
- Theorem A gives Φ^{Z₀} ≤ C(log T)^{β−1};
- the rank-one bound, split into near background, far background and other clusters, gives
  PolyΦ = (log T)^C;
- the four properties follow.

| round-2 / round-1 item used | where it was passed |
|---|---|
| converse row bound b_ζ ≤ C(1+\|γ\|)^{−N}Φ_ζ (round 2 §1.6) | `review_round2.md` §0 and §3.3: "holds on paper in the 1-D model with A0"; U1 there (Lean hypotheses) and U3 (§1.1 for synthetic sets "by the same proof") apply. See my U1 |
| tool (a), Φ_w, ‖ℓ_w‖ ≤ Ch_w^{−β/2} (round 2 §2.2) | `review_round2.md` §0: "hold" |
| decay lemma (b) (round 2 §2.2) | "hold", with the decay taken from the [M] Matérn form; now replaced by K3 [P] |
| rank-one update (c) (round 2 §2.3) | "holds, given absolute convergence (which holds for c < 1)"; round 3 now states c < 1 |
| first-moment lemma, n = 2 (report §2.1) | `review_triple.md` §3.1, every step; `review_round2.md` §3.3 for PolyΦ ⇒ `LineRelPolySep` |
| moment lemma (1.1) and ‖ℓ‖_{σ−1} ≤ Φ/√σ (round 2 §1.2) | `review_round2.md` §3.1, every step |
| (Φ2) pointwise far field (report §1) | `review_triple.md` §3.2 |

Two small points, neither of which matters:
- the triple's gaps are h/2, so h_w ≥ h_{m′}/2 rather than h_{m′};
- every application of Lemma 5.1 has dist ≥ 2 as required.

Theorem B no longer depends on any [N] input of rounds 1–2, because it uses the new top-down family.

### 3.6 Check 6: [N] re-runs and my own test

**Re-runs**, unmodified scripts run from `round3/` (`run_reruns.sh`):

| re-run | result |
|---|---|
| `family_check.py 2.5 0.75 1e-3 1,…,8` | **identical** to `family_s25.out` (timings aside) |
| `family_check.py 2.75 0.9 1e-17 1,2,4,…,12` | **identical** to `family_s275.out` |
| `check_identities.py 2.5` and `2.75` | **identical** to `check_identities.out` (but see F1) |
| `check_screen_hat.py` | **identical** to `check_screen_hat.out` |
| `certify_screen.py`, `certify_grid.py` | **identical** (§3.3) |

**My independent test** (`indep_family.py`).
- **What it is:** my own code; the Matérn form checked against the Lean integral; Φ² = 4σ²cᵀK₂c − uᵀGu,
  which I derived from (xk)~ = i∂_τk̃; my own screen by Newton to 1000 digits. Everything is in
  python-flint balls, so each Φ is a rigorous enclosure for the stated configuration. The largest
  relative ball radius is ≤ 10⁻¹⁶³.
- **Cross-check** (`indep_family_s25_crosscheck.out`): s = 2.5, ρ = 0.75, D = 10⁻³ reproduces the
  round's 1.4812, 0.04684 and every level maximum, at L = 1, 4 and 8.
- **Main run:** s = 2.6 (not run by the round), ρ = 0.85 ∈ (ρ\* = 0.75, 1), D = 10⁻¹¹. The top ratio is
  87.3 ≥ 8ν = 84.9, so this is inside the proof's geometry.

| L | h | zeros | max Φ (ball) | max Φ·D^{β−1} | level maxima, innermost → top |
|---|---|---|---|---|---|
| 1 | 10⁻¹²·⁹ | 9 | 114454.31 | 0.0287496 | 0.107, 1.14·10⁵ |
| 4 | 10⁻²¹ | 27 | 114454.31 | 0.0287496 | …, 0.189, 54.4, 1.14·10⁵ |
| 8 | 10⁻⁴⁰ | 51 | 114454.31 | 0.0287496 | 6.8·10⁻⁵ … |
| 12 | 10⁻⁷⁷ | 75 | 114454.31 | 0.0287496 | 7.5·10⁻⁸ … |
| 16 | 10⁻¹⁴⁸ | 99 | 114454.31 | 0.0287496 | 1.6·10⁻¹³ … |
| 20 | **10⁻²⁸⁴** | 123 | 114454.31 | 0.0287496 | 2.3·10⁻²⁴, 9.9·10⁻²², …, 0.189, 54.4, 1.14·10⁵ |
| 24 | **10⁻⁵⁴⁴** | 147 | 114454.31 | 0.0287496 | 3.7·10⁻⁴⁵, 2.1·10⁻³⁹, …, 0.189, 54.4, 1.14·10⁵ (10,376 bits; 10 min) |

At L = 24 the relative ball radii fall below the float range: the script prints 0.0, and the displayed
± is the 8-digit display rounding.

This goes beyond every depth reported: rounds 1–3 reach h = 10⁻²⁵⁶ and at most 12 top-down levels.
The maximum always sits at the top level, and the level maxima decrease monotonically inward.

**D-scan** (`indep_s26_Dscan.out`, L = 6): D = 10⁻¹¹, 10⁻¹⁴, 10⁻¹⁷, 10⁻²⁰ and 10⁻²⁶ give
max Φ·D^{β−1} = 0.0287496, 0.0287468, 0.0287466, 0.0287466 and 0.0287466. This is the top-scale law
with a converging constant.

**Control below the threshold** (`indep_s26_control_rho07.out`, ρ = 0.7 < ρ\*, D = 10⁻⁵): max Φ is
29.5 for L ≤ 6, then 341 at L = 8 and 1.39·10⁶ at L = 10. The maximum moves to the triple. The lemma's
scale B ≈ h^{−0.04} ≈ 10⁷ at L = 10 matches within the usual factor ≈ 0.1. So the test does detect
failure.

**Near the end of the grid** (`indep_s295.out`): s = 2.95, ρ = 0.99, D = 10⁻¹⁷⁵, L = 1, 4, 8 and 12
give Φ·D^{β−1} = 0.00282659 in every case (see U3).

### 3.7 Check 7: are the limits honest?

**Stated correctly:**
- D₀ and C are non-explicit (A″, §9.1);
- Theorem A does not cover the round-1/2 numerics as run (A″);
- analyticity is in outline (§9.4);
- Krawczyk and Sylvester are [M] (§9.4);
- s = 3 is not proved, with a precise account of why the proof breaks (§6). I checked Γ = 2XY at β = 2
  and that the coupling r^{β−3}r^{β−1} becomes O(1);
- the continuum is not proved (§7, §9.6);
- 60-digit screens are expected to fail at great depth, labelled [S] (§0, §9.3);
- the result is synthetic, not arithmetic (§5.2, §9.7);
- the absence claims are reworded as statements about our knowledge (§5.3).

**Not stated correctly:** the interleaving in the s = 2.5 illustrations (F2), and the inherited U3 of
`review_round2.md` (my U1).

---

## 4. My probabilities

| claim | round 2 | review 2 | round 3 | **mine** | reason |
|---|---|---|---|---|---|
| Theorem A (uniform hiding and the top-scale law) at the 19 certified s | — | — | [P+C] | **0.95** | Every step re-derived; (C1)–(C3) independently re-certified; numerics to h = 10⁻⁵⁴⁴ agree. The residual risk is in the compressed constant chase (U2) |
| Synthetic refutation at the 19 certified s (statement, zero counting, relative separation, ¬`LineTripleSep`) | 0.9 | 0.85 | [P+C] | **0.92** | Theorem A plus round-2 items that passed review; the inherited U3 (my U1) and the 1-D model remain |
| Synthetic refutation for every s ∈ (2, 3) | — | — | [N] + [S] | **0.88** | The proof is s-uniform in structure; only the certification is pointwise. The branch scan is smooth with γ > 0 and det J > 0 |
| Synthetic refutation at s = 3 | (in 0.9) | (in 0.85) | [N] | **0.75** | Still 10 levels at R₀ = 10⁵; the s < 3 mechanism does not transfer (§6) |
| (R) true | 0.93 | 0.9 | — | **0.9** | Unchanged; not addressed by round 3 |
| weak triple separation follows from the statement (with A0) | 0.88 | 0.85 | — | **0.85** | Unchanged |
| statement + `LineKSep(A)` ⇒ `LineTripleSep` | 0.88 | 0.85 | — | **0.85** | Unchanged |
| `LineKSep(A)` known for Dirichlet L-functions | ≈ 0.02 | ≈ 0.02 | — | **≈ 0.02** | [M]; not checked |
| unconditional proof of statement ⇒ `LineTripleSep` | ≈ 0.02 | ≈ 0.02 | — | **≈ 0.02** | Agree |
| Lean L1–L7 within 1.5× | 0.3 | 0.25 | — | **0.25** | Unchanged; round 3 adds no Lean plan for Theorems A and B |

These are modelled judgements, not results.

---

## 5. Short summary

- **The mathematics of round 3 holds.**
  - I re-derived the exact level identity Π = (I − Ŷ)(I − εX̃)⁻¹, with (2.1)–(2.5), push-through and
    Woodbury, together with the parity split and the scale change.
  - The screen sits on the left, so the inner cluster's dipole response is multiplied by
    (I − Ŷ)₁₁ = O(d^{2−β}). No r^{2β−3} term exists. At s = 2.75 the measured one-screen dipole
    follows r^{β−3}, then the predicted Bessel-defect term.
  - The exponent conditions reduce to ρ > ρ\*, and the two-step contraction factor is 9C₂²τ(D).
  - All constants depend on s and ρ only, so the bound max Φ ≤ C·D^{1−β} is uniform in L.
- **The computer checks are sound.** Krawczyk and Sylvester are applied correctly, the re-runs are
  byte-identical, and an independent re-implementation in a different interval library passes at all
  19 values.
- **The kernel facts follow from the Lean subordination formula**, and rate ½ suffices wherever decay
  is used.
- **Theorem B assembles correctly** from Theorem A and round-2 items that their reviews passed.
- **My independent test agrees.** At s = 2.6 in ball arithmetic: max Φ = 114454.31 at every depth tested from L = 1 to 24
  (h down to 10⁻⁵⁴⁴), D-scan constant 0.0287466, and the below-threshold control fails as it should.
- **Failures, both minor and both in illustrations:**
  - F1: the §4.3 Remark's s = 2.75 number uses the s = 2.5 screen; the true value is 4.7·10⁻⁵, not
    1.06;
  - F2: the s = 2.5 runs have interleaved levels, outside the proof's geometry.
- **Unclear:**
  - U1: the inherited "same proof" caveat for the moment lemma on infinite synthetic sets is not
    listed among the limits;
  - U2: the constant chase is compressed;
  - U3: D₀ can be astronomically small near s = 3;
  - U4: two side claims have no saved output.
- **Verdict.** The synthetic refutation is now proved, with computer-assisted checks, at
  s = 2.05, 2.10, …, 2.95. It remains open at s = 3 and on the continuum.

---

## 6. Second round (after the author's in-place revision of `round3.md`)

**What I re-read.**
- Every passage marked "[revised after review]" in `round3.md` (now 640 lines): A″, Key numbers, §2.1,
  the §4.3 Remark, §4.7, §5.1, §5.2 including the new Lemma 5.2 and the four properties, §8 and §9.1
  and §9.5.
- The revised `check_identities.py` and its output, and the new `certify_screen_s.out`.

**Re-runs**, in `review/`:
- `rerun2_check_identities.out` is `check_identities.py 2.5` and `2.75`, **byte-identical** to the new
  `check_identities.out`.
- `rerun2_certify_screen_s.out` is `certify_screen_s.py 2.2 2.3 0.001 256`. Its output is identical to
  `certify_screen_s.out`, apart from that file's two comment lines. I ran it with
  `PYTHONDONTWRITEBYTECODE=1`, so no `__pycache__` was created this time.

| item | verdict |
|---|---|
| **Lemma 5.2 (infinite synthetic set)** | **holds** (§6.1) |
| Theorem B assembly with Lemma 5.2 | **goes through** (§6.2). It now uses only finite-set results plus Lemma 5.2 |
| U1 (= `review_round2.md` U3) | **resolved** for Theorem B |
| F1 | **fixed**. The script reads the screen for the given s, and the re-run is identical. The Remark now quotes 149.71 → 2.87·10⁻⁶ (s = 2.5) and 3183.4 → 4.71·10⁻⁵ (s = 2.75), which agree with my `onescreen_check.out` (4.714·10⁻⁵, 3183.4). The identity agreements quoted in §2.1 (10⁻⁴⁰, 10⁻³⁰, 10⁻³⁷) match the re-run (≤ 1.7·10⁻⁴¹, ≤ 1.9·10⁻³⁰, ≤ 9.2·10⁻³⁸) |
| F2 | **fixed**. Key numbers, §4.7 and §9.1 now say which rows lie inside the geometry: s = 2.5 only at D = 10⁻⁸, plus s = 2.25 and s = 2.75. The "D₀ not very small" inference is withdrawn. Residue below |
| U3 | **addressed**. A″ and §9.1 now state that D₀ can be astronomically small (log₁₀(1/D₀) ≥ 1.4·10³ at s = 2.95, ρ = 0.99), and that no run is known to lie inside the proved regime |
| U4 | **addressed**. `certify_screen_s.out` is saved and reproduces. The script ends with an `IndexError` when no interval passes. That is cosmetic, and the saved output shows it honestly |

**Residue, all trivial.**
- Key numbers (round3.md:38) says my run "gives max Φ = 114454.31 for every L up to 24". I ran
  L = 1, 4, 6, 8, 12, 16, 20 and 24, so it should read "at every depth tested up to L = 24".
- The §4.7 table row for s = 2.5 still says "1.4812 (all L)", although Key numbers now gives 1.4810 at
  L = 1.
- U2 of this report (the compressed constant chase) was not addressed. It was not a failure.

### 6.1 Lemma 5.2, checked adversarially

**(i) Existence of the lift and convergence of the truncations. Holds.**
- A ≠ ∅: ψ((x−ζ)/η_ζ) vanishes at every other zero, because those have |w − ζ| ≥ η_ζ.
- The A_n are closed affine sets, because point evaluation is continuous on H^σ with σ > ½. They
  decrease, and their intersection is A.
- ℓ_n, the minimal-norm element of A_n, is orthogonal to the direction space Θ_{Z_n}. For m ≥ n,
  ℓ_m − ℓ_n ∈ Θ_{Z_n}, which gives the Pythagoras identity ‖ℓ_m‖² = ‖ℓ_n‖² + ‖ℓ_m − ℓ_n‖².
- Since ‖ℓ_n‖ ≤ inf_A‖·‖, the norms increase and are bounded, so (ℓ_n) is Cauchy.
- The limit lies in every A_n, hence in A, and is minimal there, so it is ℓ^Z_ζ by uniqueness.
- This also settles which object Theorem B's rows refer to. The minimal element of A is orthogonal to
  Θ_Z, so it lies in V, and it is the lift of report §1 for infinite Z.

**(ii) The moment bound. Holds.**
- (x−ζ)^m k(·−t) ∈ H: each τ-derivative of (1+τ²)^{−σ} gains (1+τ²)^{−1/2}, so
  ∫|∂^m k̃|²(1+τ²)^σ ≲ ∫(1+τ²)^{−σ−m} < ∞. So (x−ζ)^{2j}ℓ_n ∈ Θ_{Z_n}, and the finite moment lemma
  applies with its configuration-free C_{σ,j}. The τ-side integrations by parts are justified for
  these smooth, decaying transforms.
- Take a subsequence with Φ_n → Φ̄_ζ, and a further subsequence with (x−ζ)^jℓ_n ⇀ g. The two
  functionals f ↦ ∫f(x−ζ)^jψ and f ↦ ∫fψ are bounded on H, because ‖f‖_{L²} ≤ √(2π)‖f‖_σ in this
  normalisation. So ∫gψ = ∫(x−ζ)^jℓ^Z_ζψ for all ψ ∈ C_c^∞, and g = (x−ζ)^jℓ^Z_ζ.
- Weak lower semicontinuity then gives the bound.
- C_{σ,1} = 1 is correct, because Φ_n is ‖(x−ζ)ℓ_n‖ by definition.

The lemma never uses orthogonality on the infinite set. That is exactly what the old route needed and
lacked.

**(iii) The row bound. Holds.**
- (M − M(ζ))ℓ^Z_ζ lies in H by the C² multiplier bound, and it vanishes on Z. So it lies in Θ_Z, and
  P_V(Mℓ^Z_ζ) = M(ζ)ℓ^Z_ζ holds for any Z.
- In the proof of round 2 §1.6, the near part needs only ‖(x−ζ)ℓ‖ ≤ Φ̄_ζ.
- The far part needs (x−ζ)^{N+1}ℓ ∈ H together with ‖(x−ζ)^{N+1}ℓ‖ ≤ C_{σ,N+1}Φ̄_ζ. Both are (ii).
- The factorisation mχ₂ = [mχ₂(x−ζ)^{−N}]·(x−ζ)^{N} is valid because χ₂ vanishes near ζ.
- The multiplier constants are configuration-free.

**Attacks that fail.**
- *Is Φ̄_ζ < ∞ circular?* No. §5.2 bounds sup_n Φ^{Z_n}_ζ directly, on finite sets.
- *Could Φ̄_ζ be much larger than Φ^Z_ζ?* Possibly, but only upper bounds on Φ̄ are used.
- *Is the truncation centred correctly?* Z_n is centred at ζ, so each zero gets its own truncation.
  That is fine, because Lemma 5.2 is applied one zero at a time.
- *Does the gliding-hump direction (R) also need this?* It concerns actual L-function lifts, where the
  Lean `lineFrac_localized` applies directly. So `review_round2.md` U3 was only ever about synthetic
  sets, which Lemma 5.2 now covers.

### 6.2 Theorem B's assembly with Lemma 5.2

- The rank update on the finite set Z_n is exact: the right side lies in V_{Z_n} and equals δ_ζ on Z₀
  and 0 on Z_n∖Z₀.
- Each factor is bounded uniformly in n:
  - tool (a) on Z_n uses nearest-neighbour distances in Z_n, which are ≥ those in Z;
  - (Φ2) and Lemma 5.1 are applied to the fixed finite cluster Z₀;
  - every partial sum over Z_n∖Z₀ is ≤ the convergent sum over Z∖Z₀, which converges for c < 1.
- Hence sup_n Φ^{Z_n} ≤ C(log T)^C for cluster zeros, and ≤ C(log T)^{β/2} for background zeros.
- So Φ̄ obeys PolyΦ. Lemma 5.2(iii) and the zero count give Σ_z b_z < ∞ for every test.
- Properties 2–4 are unchanged. If the alternative route to property 3 (the first-moment lemma with
  n = 2 on the infinite set) is used, it now has what it needs: Lemma 5.2(ii) gives
  (x−ζ)²ℓ^Z_ζ ∈ Θ_Z, which (Φ1) requires, and Φ^Z_ζ ≤ Φ̄_ζ.

The assembly is complete, given Theorem A and the finite-set round-1/2 results that their reviews
passed.

**Updated probability.** The synthetic refutation at the 19 certified values goes from 0.92 to
**0.94**: U1 is removed, and what remains is U2 and the 1-D model. Every other entry of §4 is
unchanged.
