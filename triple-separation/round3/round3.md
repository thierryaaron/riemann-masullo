# #7406, α = 0, 2 < s ≤ 3: round 3 — uniform hiding in depth

Inputs read in full: `report.md`, `review_triple.md`, `round2.md`, `review_round2.md`, and the
scripts they use (`triple_screens.py`, `screen_hp.py`, `s3_screens3.py`, `round2/decay_scale_check.py`,
`research_7406_mid/mpconf.py`, `lib.py`, `run_kappa2.py`). Lean was opened read-only, only
`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselKernel.lean` and `BesselKernelBounds.lean` in `rm-7406f`
(for `besselKernel`, `besselKernel_eq_integral_heatKernel`, `exists_besselKernel_le_exp`,
`besselKernel_zero_sub_le`). No repository was written, no git command was run, nothing was fetched, and
nothing from the November 2026 formalisation of RH was used. All new files are in `round3/`.

**Erratum (round 4, added after review).** Round 4 (`../round4/round4.md`) and its referee (`../round4/review_round4.md` §4) amend §0 row S3 and §6 of this round, and add one remark to §7. The amendments concern s = 3 only. Theorems A and B at the 19 certified values of s are unaffected. (1) At s = 3 the family of round 1 §3.4 (ν = 4, one tuned μ_k per level) does not hide uniformly in depth. Its maximum of Φ, at the triple's ends, stays ≈ R₀/(2.6 ln R₀). Φ of the triple's middle zero grows by a factor c(R₀) per level, where c(R₀) ≈ 0.057 ln(R₀/40) is the per-level transfer factor of the even (value and quadrupole) sector [N]. Once R₀ exceeds R_crit ≈ 1.6·10⁹, where c = 1, the middle zero's Φ is unbounded in L [N]. So uniform hiding at s = 3 is numerically false for this family once R₀ > R_crit. The obstruction is in the even channel. The odd two-level factor is ≈ 5.5·10⁻⁵/ln R₀, which is small. (2) The dipole screen condition at s = 3 is the single scale-free equation q(μ, ν) = 1 (round 4 Lemmas 3.2 and 3.3, [P] in the dipole truncation). Its root at ν = 4, μ_∞ = 2.989358760739…, is certified, and the per-level tuning of §6 item 3 is unnecessary. (3) Uniform hiding at s = 3 holds numerically for the perfect s = 3 screen (μ\*, ν\*) ≈ (1.4478, 6.7111), which solves both q = 1 and the value equation e = 0 of round 4. This is Conjecture A₃ of round 4, and it is [N]. (4) Theorem B at s = 3 does not need uniform hiding. Round 4 §6.1 proves it with L_m → ∞ slowly, given the fixed-depth hypothesis FD, which says that for each number L of levels, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and outer scale D ≤ D_L, with a independent of L. So Theorem B holds at s = 3 given FD, and FD is open. The text below is left as it was reviewed, with notes where these corrections apply.

Markers. **[P]** proved on paper here. **[P+C]** proved, with a finite list of inequalities checked by the
computer in ball arithmetic (python-flint `arb`); the inequalities are listed in §3.4. **[N]** numerical
(plain floating or mpmath, not part of any proof). **[S]** sketch. **[M]** from memory, not checked here.
"Round 2 [P]" means a claim proved in `round2.md` and passed by `review_round2.md`; it is used, not re-proved.

## 0. Results

| # | claim | status |
|---|---|---|
| A | **Theorem A (uniform hiding, and the top-scale law).** s ∈ {2.05, 2.10, …, 2.95} (19 values, including 9/4, 5/2, 11/4), β = s − 1, symmetric triple h·{−½, 0, ½}, exact perfect screen P = {±1, ±μ\*, ±ν\*}, any ρ ∈ (ρ\*, 1) with ρ\* = 2(β−1)/β, top-down scales d_L = D, d_{k−1} = d_k^{1/ρ}, h = d_0. There are D_0 > 0 and C < ∞ (depending on s, ρ only) such that for **every L ≥ 1 and every D ∈ (0, D_0]**: max_ζ Φ_ζ ≤ C·D^{1−β} | **[P+C]** (§2–§4) |
| A′ | Both inputs of `review_round2.md` U2, in the form the assembly needs: (1) uniformity in L, (2) Φ^{Z₀} ≲ (outer scale)^{1−β} | **[P+C]** at the 19 values of s, as Theorem A |
| A″ | D_0 and C are **not explicit**; [revised after review] D_0 can be astronomically small near the ends of the grid (§9.1), and no numerical run is known to lie inside the proved regime. Theorem A does not cover the round-1/2 numerics as run (outer level at ≈ 0.05/ν, built bottom-up; asymmetric triple; 60-digit screens; at s = 2.75, ρ = 0.9 with interleaved top levels) | those stay **[N]** |
| B | **Theorem B (synthetic refutation)** at the same 19 values of s: a synthetic zero set satisfies the statement for every test, zero counting and relative separation, and fails `LineTripleSep` | **[P+C]**, given the round-2 [P] items it cites (§5) |
| K | Bessel kernel facts used: small-z expansion with explicit remainder, Cauchy bounds, derivative decay at rate ½ | **[P]** from the Lean-proved subordination formula (§1.2); no Bessel-function formula from memory is used |
| R | Coordinator item 1: the decay `e^{−dist}` of round 2 §2.2(b) is replaced by `e^{−dist/2}` (Lemma K3, the derivative version of `exists_besselKernel_le_exp`); rate ½ suffices in (b), in the rank-one bound (c), for the far background and for other clusters | **[P]** (§5.2) |
| S3 | s = 3 | **not proved**. Still [N] (10 levels, R₀ = 10⁵). The s < 3 proof does not transfer, and §6 says exactly why: the per-level coupling that is small for s < 3 is O(1) at s = 3 [Erratum (round 4): the odd two-level factor at s = 3 is ≈ 5.5·10⁻⁵/ln R₀, which is small. The obstruction is the even transfer c(R₀), which grows like 0.057 ln R₀. See the erratum at the top.] |
| S | All s ∈ (2, 3) | [P+C] at every s where the checks (C1)–(C3) of §3.4 pass. Certified at s = 2.05, 2.10, …, 2.95 (`certify_grid.out`). The continuum is [N] (branch scan) and [S] (§7) |

**Key numbers.**
- Checks (C1)–(C3) pass at s = 9/4, 5/2, 11/4 with Krawczyk boxes of radius 10⁻⁴⁵ (`certify_screen.out`): the exact screen lies within 10⁻⁴⁵ of the 60-digit values of `screens_hp.txt`.
- They also pass at all 19 values s = 2.05, …, 2.95, with radius 10⁻³⁰ (`certify_grid.out`).
- The only exponent condition the proof needs is ρ > ρ\*. Its other conditions (ρ > β − 1 and
  ρ > (β−1)/(3−β)) follow from it for every β ∈ (1, 2) (§4.1).
- [N] illustration (`family_s25.out`): at s = 2.5, ρ = 0.75, D = 10⁻³, max Φ = 1.4810 at L = 1 and 1.4812 for L = 2, …, 8 (h down to 10⁻³⁰).
  The maximum always sits at the top level, and the level maxima decrease inward.
  [revised after review] This run is **outside the geometry of the proof**: r = 10 < ν\* = 12.6, so the levels interleave.
  - Inside the geometry (all r ≥ 8ν): the runs at s = 2.25 (r = 10⁴) and s = 2.75 (r = 77 > 8ν = 69) of §4.7.
  - Also inside: the referee's independent run at s = 2.6, ρ = 0.85, D = 10⁻¹¹ in ball arithmetic. It gives max Φ = 114454.31 at every depth tested, L = 1, 4, 6, 8, 12, 16, 20 and 24 (h down to 10⁻⁵⁴⁴) [corrected after the second review] (`review_round3.md` §3.6).
  - Whether any run lies inside the *proved* regime D ≤ D_0 is unknown (§9.1).

**What is new in the mathematics** (each [P]):
1. **An exact level identity** (§2.1–§2.2). When a level S is added around an inner cluster I, the far-field
   moments of every inner lift transform by **Π = (I − Ŷ)(I − ε X̃)⁻¹**.
   - Ŷ and X̃ depend only on the level's own shape and scale (they are "point-model" matrices).
   - ε is the inner cluster's moment deviation from a single point, rescaled to the level's scale. It is O(r^{β−2}).
   - The screen acts on the **left**. So the inner cluster's dipole mode cannot leak through the screen at
     first order. A naive perturbation count gives a leak of relative size r^{β−2}, which would break hiding
     for s > 5/2 near ρ\*. The identity shows the leak is only (I − Ŷ)_{11}·O(ε) + O(r^{β−4}).
2. **Parity.** For the symmetric triple all point-model matrices are exactly block-diagonal (even/odd).
   - The even (value) channel never grows.
   - The odd (dipole) channel grows by r^{β−1} per level and is killed by the screen.
   - What leaks is the octupole, damped by r^{β−3}. The product r_{j+1}^{β−3}r_j^{β−1} → 0 exactly when ρ > (β−1)/(3−β).
3. **The 60-digit screens of rounds 1–2 do not suffice at every depth.** [S, order of magnitude]
   - Their dipole-channel defect is η = |1 − Ŷ^{hom}_{11}| ≈ 4·10⁻⁶⁹, 7·10⁻⁷⁰ and 5·10⁻⁶⁸ at s = 2.25, 2.5 and 2.75 (`certify_screen.out`).
   - A defect η leaves a raw residual dipole η·M_1 after the first screen. Its Φ-contribution is ≈ η·h^{1−β}d_2^{β/2}.
   - This is the round-1 tolerance analysis: hiding needs η ≲ h^{(β−1)−ρ²β/2}. `review_triple.md` U2 confirmed that threshold by perturbation.
   - At s = 2.5 and ρ = 0.75 the exponent is 0.078, so the 60-digit screen is expected to fail below h ≈ 10⁻⁸⁸⁰.
   - "Every L" therefore needs the **exact** screen. (C1) shows it exists.
   - The round-1 numerics (h ≥ 10⁻²⁵⁶) are not affected.

---

## 1. Setting, kernel facts, the family

### 1.1 Notation

- σ = s/2 ∈ (1, 3/2) and β = s − 1 = 2σ − 1 ∈ (1, 2).
- k = k_σ is the Lean `besselKernel`, k(x) = ∫(1+τ²)^{−σ}cos(xτ)dτ. Also k_+ := k_{σ+1}.
- H = H^σ with ‖u‖²_μ = ∫|ũ|²(1+τ²)^μdτ for u(x) = ∫ũ(τ)e^{ixτ}dτ. Then ⟨u, k(·−t)⟩_σ = u(t) (round 2 §0).
- For a finite zero set Z with Gram matrix G = (k(t_i − t_j)), the lift of ζ is ℓ_ζ = Σ_i c_i(ζ)k(· − t_i), with c(ζ) = G⁻¹e_ζ.
- Moments: M_a(ζ) := Σ_i c_i(ζ)t_i^a. Since G⁻¹ is symmetric, M_a(ζ) = (G⁻¹t^a)_ζ.
- Φ_ζ := ‖(x − ζ)ℓ_ζ‖_σ and N_ζ := ‖ℓ_ζ‖_{σ−1}.
- By the moment lemma of round 2 §1.2 (round 2 [P]; for finite Z the needed (x−ζ)²ℓ_ζ ∈ H is automatic,
  `review_triple.md` §3.2): **Φ_ζ ≤ √(σ(2σ−1))·N_ζ**. (1.1)

### 1.2 Kernel facts, all from the Lean subordination formula [P]

Lean proves `besselKernel_eq_integral_heatKernel`: k(x) = Γ(σ)⁻¹∫₀^∞ r^{σ−1}e^{−r}√(π/r)e^{−x²/(4r)}dr.

- Put α = β/2 = σ − ½ ∈ (½, 1).
- For z in the sector Ω = {|arg z| < π/4} we have Re z² > 0. So **k(z) := Γ(σ)⁻¹√π∫₀^∞ r^{α−1}e^{−r−z²/(4r)}dr**
  converges absolutely and is analytic on Ω. On Ω, |e^{−z²/(4r)}| ≤ 1, so r^{α−1}e^{−r} dominates the integrand (dominated convergence, Morera). On ℝ it is the Lean k.
- k(0) = √πΓ(α)/Γ(σ).

**Lemma K1 (small z).** For z ∈ Ω: k(z) = k(0) − A z^β + ρ_k(z), with principal powers and

> A = −√π Γ(−α)/(2^β Γ(σ)) > 0,  |ρ_k(z)| ≤ C_ρ|z|²,  C_ρ = √π(1/α + 1/(1−α))/(4Γ(σ)).

*Proof.* Let w = z²/4, so Re w > 0. Then k(z) − k(0) = Γ(σ)⁻¹√π[I₁ + I₂], with:
- I₁ = ∫₀^∞ r^{α−1}(e^{−w/r} − 1)dr;
- I₂ = ∫₀^∞ r^{α−1}(e^{−r} − 1)(e^{−w/r} − 1)dr.

The term I₁:
- For w > 0, substitute r = w/v and integrate by parts once (0 < α < 1, boundary terms vanish). This gives I₁ = w^α∫₀^∞v^{−α−1}(e^{−v} − 1)dv = w^αΓ(−α).
- Both sides are analytic in Re w > 0, because |e^{−w/r} − 1| ≤ min(2, |w|/r) gives dominated convergence. So the identity holds on Re w > 0.
- w^α = 2^{−β}z^β on Ω.

The term I₂: |e^{−r} − 1| ≤ min(r, 1) and |e^{−w/r} − 1| ≤ |w|/r give |I₂| ≤ |w|(1/α + 1/(1−α)).

Finally, Γ(−α) < 0 for α ∈ (0, 1). ∎

Check [N]: A = 3.00126, 3.34217, 5.10419 at s = 2.25, 2.5, 2.75 (`check_screen_hat.py`). These agree with
the constant of the Bessel-function formula used by `lib.py`.

**Lemma K2 (multipole coefficients).** Let ξ ∈ ℝ∖{0}. Since k is even, for ξ < 0 use k(z) = k(−z).
- The disc |z − ξ| ≤ |ξ|/2 lies in ±Ω.
- So for |t| < |ξ|/2: k(ξ − t) = Σ_{b≥0} q_b(ξ)t^b, with q_b(ξ) := (−1)^b k^{(b)}(ξ)/b!, absolutely convergent.
- Split q_b = q_b^{hom} + q_b^{ρ}, where q_b^{hom}(ξ) = −A(−1)^b binom(β, b)|ξ|^{β−b}sgn(ξ)^b (b ≥ 1).
- Cauchy's estimate on that disc, with Lemma K1, gives for b ≥ 1:

> |q_b(ξ)| ≤ (A(3/2)^β|ξ|^β + C_ρ(9/4)|ξ|²)·(2/|ξ|)^b,  |q_b^{ρ}(ξ)| ≤ (9/4)C_ρ|ξ|²(2/|ξ|)^b.  [P]

**Lemma K3 (decay with derivatives, rate ½).** For every j ≥ 0 there is C_j with |k^{(j)}(x)| ≤ C_j(1+|x|)^j e^{−|x|/2} for |x| ≥ 1.

*Proof.* This is the method of the Lean lemma `exists_besselKernel_le_exp`, with derivatives.
1. By induction, ∂_x^j e^{−x²/(4r)} = (4r)^{−j/2}H̃_j(x/√(4r))e^{−x²/(4r)}, where H̃_j is a polynomial of degree j.
2. By AM–GM, r + x²/(4r) ≥ |x|. So e^{−r−x²/(4r)} ≤ e^{−|x|/2}e^{−r/2−x²/(8r)}.
3. For |x| ≥ ½, the factor e^{−x²/(8r)} ≤ e^{−1/(32r)} makes every r^{−p} integrable at 0.
4. So differentiation under the integral is justified, and the integral is ≤ C_j(1+|x|)^j. ∎

The case j = 0 is the Lean lemma.

### 1.3 The family Z(D, L)

Fix s, so β, and fix ρ ∈ (ρ\*, 1) with ρ\* = 2(β−1)/β. Let (μ\*, ν\*) be the exact screen of §3.4, with
1 < μ\* < ν\*, and P := {±1, ±μ\*, ±ν\*}. For D ∈ (0, 1) and L ≥ 1:
- d_L := D and d_{k−1} := d_k^{1/ρ}; h := d_0 = D^{ρ^{−L}};
- S_k := d_k·P for 1 ≤ k ≤ L, and Z_0 := h·{−½, 0, ½};
- Z_j := Z_0 ∪ S_1 ∪ … ∪ S_j, and Z(D, L) := Z_L, which has 6L + 3 zeros;
- r_j := d_j/d_{j−1} = d_j^{1−1/ρ} ≥ R(D) := D^{−(1−ρ)/ρ}, which tends to ∞ as D → 0.

Every zero of Z_j lies in [−νd_j, νd_j] (ν := ν\*). Lifts in Z_j are written ℓ^{(j)}.

Compared with round 1:
- This is the "sym" triple of `triple_screens.py`.
- The scales are built top-down, so the top levels are the same for every L.
- The screen is exact, not 60-digit.

## 2. Exact identities [P]

### 2.1 One level

Let I be a finite cluster in [−ρ_I, ρ_I] with Gram matrix G_I, and S a set of 6 points with |w| ≥ 4ρ_I. Write:
- T = (w^a)_{w∈S, a≥0} and Q = (q_a(w))_{w∈S, a≥0}. These are 6 × ∞ matrices.
- m_{ab} := (t^a)ᵀG_I⁻¹t^b, the moments of G_I⁻¹; m_pt := e₀e₀ᵀ/k(0); δm := m − m_pt.
- Σ_pt := (k(w − w′) − k(w)k(w′)/k(0))_{w,w′} and R_pt := T − Q m_pt.
- Y := R_ptᵀΣ_pt⁻¹Q, X := QᵀΣ_pt⁻¹Q, Z := R_ptᵀΣ_pt⁻¹R_pt.

By Lemma K2, B := (k(w − t_i)) = T_I Qᵀ with absolutely convergent sums (ratio ≤ ½), and every product
below converges absolutely. Define (I − δm X)⁻¹ := I + δm QᵀΣ⁻¹Q, where Σ := G_S − BᵀG_I⁻¹B.
- Σ is the Schur complement in the Gram matrix of I ∪ S, which is positive definite. So Σ is positive definite.
- Σ = Σ_pt − Q δm Qᵀ.
- A direct multiplication shows that this is a two-sided inverse (push-through identity).

**Lemma 2.1.** In Z′ = I ∪ S:
1. (moments of the new Gram inverse) m′ = m_pt + Z + (I − Y)(I − δmX)⁻¹ δm (I − Y)ᵀ.  (2.1)
2. (inner zero ζ ∈ I) M′(ζ) = (I − Y)(I − δmX)⁻¹ M(ζ).  (2.2)
3. (new zero w ∈ S) M′(w) = [Σ⁻¹(R_pt − Qδm)]_w.  (2.3)
4. (coefficients) ℓ′_ζ = ℓ_ζ − Σ_{w∈S} ℓ_ζ(w)ℓ′_w. The coefficients of ℓ′_ζ are −Σ⁻¹f on S, with f = (ℓ_ζ(w))_w = Q M(ζ). On I they are c(ζ) + κ, with |κ_i| ≤ 6·max_{w∈S}|ℓ_i(w)|·|Σ⁻¹f|_∞.  (2.4)

*Proof.*
1. Block inversion of the Gram matrix of I ∪ S gives m′ = m + RᵀΣ⁻¹R and M′(ζ) = (I − RᵀΣ⁻¹Q)M(ζ), with R := T − Qm = R_pt − Qδm. This also gives (2.3).
2. Push-through gives Σ⁻¹Q = Σ_pt⁻¹Q(I − δmX)⁻¹. So RᵀΣ⁻¹Q = (Y − δmX)(I − δmX)⁻¹, hence I − RᵀΣ⁻¹Q = (I − Y)(I − δmX)⁻¹, which is (2.2).
3. Woodbury gives RᵀΣ⁻¹R = Z − δm + (I − Y)(I − δmX)⁻¹δm(I − Y)ᵀ, which gives (2.1).
4. (2.4) is the rank update of round 2 §2.3(c). The coefficient of ℓ′_w at i ∈ I is −Σ_{w′}ℓ_i(w′)(Σ⁻¹)_{w′w}, because ℓ_i(w′) = (G_I⁻¹B)_{iw′}. ∎

Check [N] (`check_identities.py` → `check_identities.out`). The setup is a symmetric triple at h = 10⁻⁶ inside a screen at d = 10⁻³, at s = 2.5 and 2.75, with 80 digits and moment order ≤ 10. [revised after review] The script now reads the screen for the given s. Before, it used the s = 2.5 screen at every s, so its s = 2.75 level was not a screen. The identities are algebra and hold for any S, so the agreements below were unaffected; they are quoted from the re-run.
- (2.1): agreement to 10⁻⁴⁰ in scaled error.
- (2.2): agreement to 10⁻³⁰.
- (2.3): agreement to 10⁻³⁷.
- The "1.0" printed for the middle zero compares numbers that vanish by symmetry (≈ 10⁻⁷⁵), so it is not an error.

### 2.2 Scale-free form

At scale d, put λ₀ := 1/k(0) and λ_a := d^{a−β}/A for a ≥ 1, and Λ := diag(λ_a). Define:
- hat vectors x := Λ⁻¹M;
- tilde matrices δm̃ := d^{−β}Λ⁻¹δmΛ⁻¹;
- for a level S = dP: Q̂ := QΛ, R̂ := (Ad^β)⁻¹R_ptΛ⁻¹, 𝒮 := d^{−β}Σ_pt.

Then Ŷ := Λ⁻¹YΛ = A R̂ᵀ𝒮⁻¹Q̂, X̃ := d^βΛXΛ = Q̂ᵀ𝒮⁻¹Q̂ and Z̃ := d^{−β}Λ⁻¹ZΛ⁻¹ = A²R̂ᵀ𝒮⁻¹R̂. In these coordinates,
with ε the inner tilde matrix taken at the scale d of the new level:

> x′ = (I − Ŷ)(I − εX̃)⁻¹x,  δm̃′ = Z̃ + (I − Ŷ)(I − εX̃)⁻¹ε(I − Ŷ)ᵀ,  x′(w) = [𝒮_ε⁻¹(AR̂ − Q̂ε)]_w,  (2.5)

with 𝒮_ε := 𝒮 − Q̂εQ̂ᵀ = d^{−β}Σ. The raw far-field values are f = QM = Q̂x.

**Change of scale.** If d′ = rd, then x[d′] = D_r x[d] and δm̃[d′] = r^{−β}D_r δm̃[d] D_r. Here
D_r := diag(δ_a), with δ₀ = 1 and δ_a = r^{β−a} for a ≥ 1.
- The dipole component grows by r^{β−1}. Components a ≥ 2 are damped.
- Every entry r^{−β}δ_aδ_b of r^{−β}D_r(·)D_r is ≤ r^{β−2}, because β ≥ 1; the entry (1, 1) is the largest. So the old cluster is forgotten at rate r^{β−2} per level.

**Parity.** If I and S are symmetric under t ↦ −t, then Q̂_{−w,a} = (−1)^aQ̂_{w,a} (and likewise for R̂), and
𝒮 commutes with the reflection.
- Hence Ŷ_{ab} = X̃_{ab} = Z̃_{ab} = δm̃_{ab} = 0 whenever a + b is odd.
- Each lift splits as ℓ_ζ = E_ζ + O_ζ, with E_ζ := (ℓ_ζ + ℓ_{−ζ})/2 even and O_ζ odd. E has only even moments, O only odd ones.
- Both parts update by (2.2).

In (2.5) every vector and matrix is in the coordinates of the new scale d: x is the old hat vector
rescaled, D_r x_old, and ε = r^{−β}D_r δm̃_old D_r.

## 3. The level matrices

### 3.1 The homogeneous limit [P]

For X, Y ∈ P put **Γ(X, Y) := |X|^β + |Y|^β − |X − Y|^β**, so the diagonal entries are 2|X|^β. Define:
- R̂^{hom}_{X,0} := |X|^β, and R̂^{hom}_{X,a} := X^a for a ≥ 1;
- Q̂^{hom}_{X,0} := 1, and Q̂^{hom}_{X,b} := −(−1)^b binom(β, b)|X|^{β−b}sgn(X)^b for b ≥ 1;
- Ŷ^{hom} := R̂^{hom,ᵀ}Γ⁻¹Q̂^{hom}.

Let d ∈ (0, 1] and X ∈ P (so 1 ≤ |X| ≤ ν). Lemmas K1 and K2 give the following.
1. R̂_{X,a} = X^a exactly for a ≥ 1, and |R̂_{X,0} − |X|^β| = |ρ_k(dX)|/(Ad^β) ≤ (C_ρν²/A)d^{2−β}.
2. Q̂_{X,0} = k(dX)/k(0) ∈ (0, 1], and |Q̂_{X,0} − 1| ≤ C d^β ≤ C d^{2−β}.
3. For b ≥ 1, Q̂_{X,b} = q_b(dX)d^{b−β}/A. So |Q̂_{X,b}| ≤ C_Q 2^b and |Q̂_{X,b} − Q̂^{hom}_{X,b}| ≤ C d^{2−β}2^b.
4. 𝒮 = A(Γ + E(d)), with E(d) = [ρ_k(dX−dY) − ρ_k(dX) − ρ_k(dY) − a(dX)a(dY)/k(0)]/(Ad^β), where
   a(u) := k(0) − k(u) ≥ 0. Hence |E(d)| ≤ C_E d^{2−β}, using d^β ≤ d^{2−β} because β > 1.

**Lemma 3.1.** Suppose Γ is positive definite with least eigenvalue γ > 0, which is (C2). Then for
d ≤ d₁(s): ‖(Γ + E)⁻¹‖ ≤ 2/γ, and for all a, b:

> |Ŷ_{ab}| ≤ C_Y ν^a 2^b,  |X̃_{ab}| ≤ C_X 2^{a+b},  |Z̃_{ab}| ≤ C_Z ν^{a+b},  |Ŷ_{ab} − Ŷ^{hom}_{ab}| ≤ C d^{2−β}ν^a2^b.

Here row a = 0 uses |R̂_{X,0}| ≤ ν^β + 1. [P]

**Lemma 3.2 (the screen equations).** Suppose (μ, ν) satisfies F(μ, ν) := (1 − Ŷ^{hom}_{00}, 1 − Ŷ^{hom}_{11}) = 0.
Then Ŷ^{hom}_{01} = Ŷ^{hom}_{10} = 0 (parity), and there is C_scr with

> |(I − Ŷ(d))_{00}| + |(I − Ŷ(d))_{11}| ≤ C_scr d^{2−β}  for d ≤ d₁. [P]

What the equations mean:
- Ŷ^{hom}_{00} = 1 says that the value source (lift of the point 0 in the 7-point model {0} ∪ P) has no plateau left.
- Ŷ^{hom}_{11} = 1 says that the dipole source has no dipole left.
- So these are run_kappa2's λ_V = 0 and κ_D = 0.
- Check [N] (`check_screen_hat.out`): at the 60-digit screens, 1 − Ŷ^{hom}_{00} and 1 − Ŷ^{hom}_{11} are ≤ 2·10⁻⁵⁹. The Bessel defects scale as stated:
  - (1 − Ŷ(d))_{00}/d^{2−β} → 0.081, 0.059, 0.044;
  - (1 − Ŷ(d))_{11} is in fact O(d²), which is better than needed.

### 3.2 Two facts about the triple [P]

Let Φ₀ := (|X_i − X_j|^β) on P₀ = {−½, 0, ½}. With a₀ := 2^{−β} ∈ (¼, ½), Φ₀ = [[0, a₀, 1], [a₀, 0, a₀], [1, a₀, 0]].
- det Φ₀ = 2a₀² > 0.
- Φ₀⁻¹1 = (p, q, p) with p = 1/(2a₀) and q = (1 − p)/a₀. So 1ᵀΦ₀⁻¹1 = (4a₀ − 1)/(2a₀²) > 0.
- G₀ = k(0)11ᵀ − Ah^β(Φ₀ − E₀(h)), with |E₀| ≤ Ch^{2−β}.
- By Sherman–Morrison, the tilde moment matrix of Z₀ at scale h satisfies |δm̃^{(0)}_{ab}| ≤ K₀ω^{a+b} for h ≤ h₀. Here ω := 2ν.
- The entries of G₀⁻¹ are ≤ C h^{−β}.

### 3.3 Weighted norms

Put ω := 2ν ≥ 2. For an infinite matrix M put |||M||| := sup_{a,b}|M_{ab}|/ω^{a+b}.
For r ≥ 4ω, with δ_a the entries of D_r, we have Σ_{a≥0}(2ω)^aδ_a ≤ 1 + 4ωr^{β−1} ≤ 5ωr^{β−1}. (3.1)

### 3.4 The computer-assisted checks [P+C] (`certify_screen.py` → `certify_screen.out`)

The script uses ball arithmetic throughout (python-flint 0.9.0 `arb`, 800 bits). The derivatives of F are
exact formulas evaluated in balls. For each s ∈ {9/4, 5/2, 11/4} (exact rationals) and the box
B = c + [−10⁻⁴⁵, 10⁻⁴⁵]², where c is the 65-digit centre in `screens_hp.txt`, it checks:

- **(C1) Krawczyk test** for F on B.
  - K := c − Pre·F(c) + (I − Pre·J(B))(B − c). Here J(B) is a ball enclosure of the Jacobian of F on B, and Pre is a fixed rational matrix (≈ J(c)⁻¹).
  - Checked: K − c lies strictly inside (−10⁻⁴⁵, 10⁻⁴⁵)². Result: |K − c| ≤ 3.3·10⁻⁶⁴, 4.3·10⁻⁶⁴ and 4.1·10⁻⁶⁵. **PASS** for all three.
  - By Krawczyk's theorem **[M]** (Krawczyk 1969; Moore, *Interval Analysis*), F has exactly one zero (μ\*, ν\*) in B.
- **(C2)** The six leading principal minors of Γ, evaluated on the whole box, are > 0. So Γ is positive definite on B (Sylvester's criterion).
  - The smallest minor is 2.0 at s = 9/4 and at s = 5/2, and 0.4599 (the fourth) at s = 11/4. **PASS**.
- **(C3)** 1 < μ < ν on B, so P has six distinct points, none at 0. **PASS**.

These are the only inequalities the computer checks. |F(c)| ≤ 2·10⁻⁶⁵ at all three s, so the 60-digit
screens of rounds 1–2 are within 10⁻⁴⁵ of the exact ones.

## 4. Proof of Theorem A [P, using (C1)–(C3)]

In this section C, C₀, C₁, … denote constants that depend only on s and ρ (through γ, C_Q, C_Y, C_scr,
C_ρ, K, ω). They never depend on D, L, j or ζ.

### 4.1 Exponents

For j ≥ 1 we have d_j ≤ D and r_j = d_j^{1−1/ρ} ≥ R(D). For j ≥ 2, r_{j−1} = d_j^{(1−1/ρ)/ρ}. Elementary algebra gives three exponents.

- **(E1)** b_j := d_{j−1}^{1−β}d_j^{β/2} = d_j^{e₁}, with e₁ = β/2 − (β−1)/ρ = (β/2)(1 − ρ\*/ρ) > 0. So **b_j ≤ 1**. This is the lemma's "bump"; it holds for j = 1 too, since h = d_1^{1/ρ}.
- **(E2)** d_j^{2−β}r_j^{β−1} = d_j^{e₂}, with e₂ = 1 − (β−1)/ρ. This is > 0 because ρ > ρ\* and ρ\* − (β − 1) = (β−1)(2−β)/β > 0.
- **(E3)** r_j^{β−3}r_{j−1}^{β−1} = d_j^{e₃}, with e₃ = ((1−ρ)/ρ)·[(3−β) − (β−1)/ρ]. This is > 0 because ρ > ρ\* and ρ\* − (β−1)/(3−β) = 3(β−1)(2−β)/(β(3−β)) > 0.

Put **τ(D) := max{D^{e₂}, D^{e₃}, D^{2−β}, R(D)^{β−2}}**, which tends to 0 as D → 0. Then for every j:
- d_j^{2−β}r_j^{β−1} ≤ τ;
- r_j^{β−3}r_{j−1}^{β−1} ≤ τ for j ≥ 2;
- d_j^{2−β}, r_j^{β−2}, r_j^{β−3}, r_j^{2β−5} ≤ τ.

These are the only places where ρ > ρ\* is used. The conditions ρ > β − 1 and ρ > (β−1)/(3−β) behind (E2) and (E3) both follow from ρ > ρ\*.

### 4.2 Lemma 4.1 (the inner cluster stays near a point)

Let K := max(K₀, 2·sup_{d≤d₁}|||Z̃(d)|||), with K₀ from §3.2. There is R₁ such that if R(D) ≥ R₁,
D ≤ d₁ and h ≤ h₀, then for every j ≤ L the tilde moment matrix of Z_j at scale d_j satisfies
|||δm̃^{(j)}||| ≤ K. Moreover, ε := r^{−β}D_rδm̃^{(j−1)}D_r (with r = r_j) satisfies:

- (a) |ε_{ab}| ≤ Kω^{a+b}r^{−β}δ_aδ_b;
- (b) |(Q̂ε)_{w,b}| ≤ 5KC_Qω·ω^bδ_b r^{−1};
- (c) ‖Q̂εQ̂ᵀ‖ ≤ 150KC_Q²ω²r^{β−2} ≤ Aγ/4, hence ‖𝒮_ε⁻¹‖ ≤ c_S := 4/(Aγ).

*Proof.* Induction on j. For j = 0 the bound is §3.2.

(a) is the change of scale. For (b), sum over a and use (3.1). (c) follows from (b) and |Q̂_{w,b}| ≤ C_Q2^b. Since 𝒮 = A(Γ + E) ≥ Aγ/2, we get 𝒮_ε ≥ Aγ/4.

Push-through gives (I − εX̃)⁻¹ε = ε + εQ̂ᵀ𝒮_ε⁻¹Q̂ε. By (b) and (c) its entries are
≤ ω^{a+b}δ_aδ_b r^{−β}(K + 900c_SK²C_Q²ω²r^{β−2}) ≤ 2Kω^{a+b}δ_aδ_b r^{−β} once r is large.

Next, Σ_c|(I − Ŷ)_{ac}|ω^cδ_c ≤ (1 + 5C_Yω)ω^a r^{β−1}, by Lemma 3.1 and (3.1), since δ_a ≤ r^{β−1} for all a. By (2.5) this gives

> |||δm̃^{(j)}||| ≤ |||Z̃||| + 2K(1 + 5C_Yω)² r^{β−2} ≤ K/2 + K/2

for r ≥ R₁. ∎

### 4.3 Lemma 4.2 (one level, one parity channel)

Let ζ ∈ Z_j. Let x be the hat vector at scale d_j of the even part E^{(j)}_ζ or the odd part O^{(j)}_ζ of its lift. Put r := r_{j+1}, d := d_{j+1}, y := D_r x, and φ := Q̂y ∈ ℝ⁶; φ is the vector of raw values of that part on S_{j+1}. Let x′ be the hat vector at scale d after S_{j+1} is added. Then:

- (i) x′ = (I − Ŷ)z with z = y + εQ̂ᵀ𝒮_ε⁻¹φ, and |z_a − y_a| ≤ C_z ω^aδ_a r^{−1}|φ|_∞, where C_z := 74KC_Qωc_S.
- (ii) **Odd channel.** Put v := |x_1| and w := sup_{a≥3}|x_a|/ω^a. Then |φ|_∞ ≤ C₁(r^{β−1}v + r^{β−3}w) and
  > v′ ≤ C₂(d^{2−β}r^{β−1} + r^{2β−5})v + C₂r^{β−3}w,  w′ ≤ C₂(r^{β−1}v + r^{β−3}w).
- (iii) **Even channel.** Put u := |x_0| and w := sup_{a≥2}|x_a|/ω^a. Then |φ|_∞ ≤ C₁(u + r^{β−2}w) and
  > u′ ≤ C₂(d^{2−β} + r^{β−3})u + C₂r^{β−2}w,  w′ ≤ C₂(u + r^{β−2}w).
- (iv) The far-field amplitude F_{j+1}(ζ) := max_{w∈S_{j+1}}|ℓ^{(j)}_ζ(w)| is ≤ C₁(u + r^{β−2}w^E + r^{β−1}v + r^{β−3}w^O), with the obvious labels for the two channels.

*Proof.* (i) is (2.5) with push-through, together with Lemma 4.1(b), (c) and |·|_∞ ≤ |·|₂ ≤ √6|·|_∞.

For (ii), parity gives Ŷ_{1a} = 0 for a even, so v′ = |(I − Ŷ)_{11}z_1 − Σ_{a≥3}Ŷ_{1a}z_a|. Use:
- |(I − Ŷ)_{11}| ≤ C_scr d^{2−β} (Lemma 3.2), which is where the screen enters;
- |Ŷ_{1a}| ≤ C_Yν2^a;
- |z_1| ≤ r^{β−1}v + C_zωr^{β−2}|φ|;
- |z_a| ≤ r^{β−a}ω^a w + C_zω^a r^{β−a−1}|φ|;
- Σ_{a≥3}(2ω/r)^a ≤ 2(2ω/r)³ for r ≥ 4ω.

Inserting the bound on |φ| and using r^{2β−3} ≤ r^{β−1} and r^{2β−5} ≤ r^{β−3} gives v′. For w′, use |Ŷ_{ac}| ≤ C_Yν^a2^c and ν^a/ω^a = 2^{−a}.

(iii) is the same computation with δ₀ = 1 and |(I − Ŷ)_{00}| ≤ C_scr d^{2−β}. (iv) is Lemma K2 term by term. ∎

**Remark (why the screen must be on the left).** The dipole-to-dipole factor in (ii) is d^{2−β}r^{β−1} + r^{2β−5}. It contains no term r^{β−2}·r^{β−1} = r^{2β−3}. Such a term would come from the inner cluster's own dipole mode ε_{11} ≈ r^{β−2}, and (2.2) puts it inside (I − εX̃)⁻¹, to the right of (I − Ŷ). A count that ignores this gets v′ ≈ r^{2β−3}v. Since 2β − 3 > 0 for s > 5/2, that count would wrongly predict that hiding fails near ρ\*.

[revised after review] **[N]** (`check_identities.out`, re-run with the correct screen for each s; h = 10⁻⁶, d = 10⁻³). The raw dipole moment of the triple's end zero is:
- s = 2.5: 149.71 for the triple alone, 2.87·10⁻⁶ after one screen;
- s = 2.75: 3183.4 for the triple alone, **4.71·10⁻⁵** after one screen.

The unscreened values are ≈ h^{1−β}/(2A).

The earlier text gave 1.06 at s = 2.75, against "10³ and 3·10⁴". The 1.06 was computed with the s = 2.5 screen; this is the referee's F1.

The referee also tested the scaling at s = 2.75 (`review/onescreen_check.out`, `review_round3.md` §3.1):
- The one-screen dipole follows the octupole law r^{β−3}, with log-slopes −1.32, −1.29 and −1.25 for r from 10² to 10⁵.
- It then turns into the Bessel-defect term (1 − Ŷ₁₁(d))r^{β−1}/2, predicted to 3%.
- The naive r^{2β−3} is absent.

### 4.4 Lemma 4.3 (creation)

If ζ is created at stage k (ζ ∈ S_k with k ≥ 1, or ζ ∈ Z_0 with k = 0), then:
- all four channel quantities of ζ at stage k are ≤ C₀;
- H^{(k)}(ζ) := Σ_i|c^{(k)}_i(ζ)||t_i|^{1+β/2} ≤ C₀ d_k^{1−β/2}.

*Proof.* For k ≥ 1, (2.5) gives |x_a(w)| ≤ √6c_S(6A(ν^a + ν^β + 1) + 30KC_Qωω^aδ_a r^{−1}) ≤ C₀ω^a, because δ_a r^{−1} ≤ 1. The parts E and O are half-sums of ℓ_{±w}.

The coefficients of ℓ_w are d_k^{−β}𝒮_ε⁻¹e_w on S_k, which is ≤ √6c_S d_k^{−β} in size. On Z_{k−1} they are −Σ_{w′}ℓ^{(k−1)}_i(w′)(Σ⁻¹)_{w′w}, which is bounded through the estimate Σ_iF_k(i)|t_i|^{1+β/2} ≤ C r_k^{β−1}d_{k−1}^{1+β/2} of the proof of Lemma 4.6 (applied at stage k − 1, by induction on the stage).

For k = 0 use §3.2: |M_a| ≤ 3Ch^{−β}(h/2)^a and |M_0| ≤ C. ∎

### 4.5 Lemma 4.4 (iteration)

Let ζ be created at stage k. For j ≥ k+1 put ŵ_j := w^O_j/r_j^{β−1}, s_j := v_j + ŵ_j and t_j := u_j + w^E_j. Then:
- v_{k+1} ≤ 3C₂C₀τ, ŵ_{k+1} ≤ 2C₂C₀ and t_{k+1} ≤ 3C₂C₀;
- for j ≥ k+1, s_{j+2} ≤ 9C₂²τ s_j and t_{j+2} ≤ 9C₂²τ t_j.

So if τ ≤ 1/(18C₂²): s_j, t_j ≤ C₃ for all j ≥ k, w^O_j ≤ C₃ max(1, r_j^{β−1}), and Σ_{j≥k+1}(s_j + t_j) ≤ 4C₃.

*Proof.* Lemma 4.2 with the bounds of §4.1.
- Odd channel: v_{j+1} ≤ 2C₂τ(v_j + ŵ_j) and ŵ_{j+1} ≤ C₂(v_j + τŵ_j). Here (E3) enters through r_{j+1}^{β−3}w^O_j = r_{j+1}^{β−3}r_j^{β−1}ŵ_j ≤ τŵ_j.
- Even channel: u_{j+1} ≤ 2C₂τ t_j and w^E_{j+1} ≤ C₂t_j.
- Two steps of each give the stated contraction. ∎

### 4.6 Lemma 4.5 (the coefficient-sum bound) and Lemma 4.6

**Lemma 4.5 [P].** For real c_i on finitely many points t_i, put ℓ = Σc_ik(· − t_i). Then

> ‖ℓ‖_{σ−1} ≤ √k_+(0)·|M_0| + √(k(0) − k_+(0))·|M_1| + (√(2C_σ)/(1+β/2))·Σ_i|c_i||t_i|^{1+β/2},

where C_σ := sup_{x≠0}(k(0) − k(x))/|x|^β < ∞ (Lean `besselKernel_zero_sub_le`).

*Proof.*
1. **Duality.** For f ∈ H^{σ+1}, ⟨ℓ, f⟩_σ = Σc_if(t_i). Equality in |⟨ℓ, f⟩_σ| ≤ ‖ℓ‖_{σ−1}‖f‖_{σ+1} is attained at f̃ = ℓ̃(1+τ²)^{−1}. So ‖ℓ‖_{σ−1} = sup_{‖f‖_{σ+1}≤1}|Σc_if(t_i)|.
2. **Point values.** |f(0)|² ≤ ‖f‖²k_+(0) and |f′(0)|² ≤ ‖f‖²∫τ²(1+τ²)^{−σ−1} = ‖f‖²(k(0) − k_+(0)).
3. **Hölder bound on f′.** |f′(x) − f′(y)|² ≤ 2‖f‖²[(k(0) − k(δ)) − (k_+(0) − k_+(δ))] ≤ 2C_σ‖f‖²|δ|^β, with δ = x − y. Here k_+(0) ≥ k_+(δ).
4. **Taylor.** Write Σc_if(t_i) = M_0f(0) + M_1f′(0) + Σc_i∫₀^{t_i}(f′ − f′(0)). ∎

**Lemma 4.6.** Let ζ be created at stage k and j ≥ k. Then H^{(j+1)}(ζ) ≤ H^{(j)}(ζ) + C₅ d_{j+1}^{1−β/2}F_{j+1}(ζ).

*Proof.* By (2.4), the new coefficients on S_{j+1} are bounded by √6c_S d^{−β}F_{j+1}(ζ). So their contribution to H is ≤ 6√6c_S ν^{1+β/2}d^{1−β/2}F_{j+1}(ζ).

The inner corrections satisfy |κ_i| ≤ 6√6c_S d^{−β}F_{j+1}(ζ)F_{j+1}(i). By Lemmas 4.2(iv), 4.3 and 4.4 and (E3), every i ∈ Z_j has F_{j+1}(i) ≤ 4C₁ max(C₀, C₃)r^{β−1}. Also Σ_{i∈Z_j}|t_i|^{1+β/2} ≤ 12(νd_j)^{1+β/2}, because d_{l−1} ≤ d_l/2. Together the inner corrections add

> ≤ C·d^{−β}F_{j+1}(ζ)r^{β−1}d_j^{1+β/2} = C·d^{1−β/2}F_{j+1}(ζ)·r^{β/2−2}. ∎

### 4.7 Conclusion

Choose D_0 so small that R(D_0) ≥ max(8ν, R₁), D_0 ≤ d₁, D_0^{1/ρ} ≤ h₀ and τ(D_0) ≤ 1/(18C₂²). Let D ≤ D_0, L ≥ 1, and let ζ ∈ Z(D, L) be created at stage k.

**The coefficient sum.** By Lemmas 4.3 and 4.6, H^{(L)}(ζ) ≤ C₀d_k^{1−β/2} + C₅Σ_{j=k}^{L−1}d_{j+1}^{1−β/2}F_{j+1}(ζ). By Lemma 4.2(iv), each summand is bounded as follows:
- d_{j+1}^{1−β/2}r_{j+1}^{β−1} = b_{j+1} ≤ 1, by (E1);
- d_{j+1}^{1−β/2}r_{j+1}^{β−3}w^O_j ≤ τŵ_j for j ≥ k+1, by (E3);
- hence the j-th summand is ≤ 4C₁C₀ for j = k, and ≤ 2C₁(s_j + t_j) for j ≥ k+1.

Lemma 4.4 then gives **H^{(L)}(ζ) ≤ C₆**.

**The moments.** At stage L, M_0(ℓ_ζ) = M_0(E_ζ) = ±u_L/k(0), and |M_1(ℓ_ζ)| = |M_1(O_ζ)| = v_L·λ_1(D) = v_L D^{1−β}/A, with u_L, v_L ≤ max(C₀, C₃).

**Conclusion.** Lemma 4.5 gives N_ζ ≤ C₇(1 + D^{1−β}) ≤ 2C₇D^{1−β}, and (1.1) turns this into **Φ_ζ ≤ 2√(σ(2σ−1))·C₇·D^{1−β}**. This holds for every ζ, every L ≥ 1 and every D ≤ D_0. ∎

**What the proof also shows** [P]:
1. For ζ created at level k < L, everything except the final M_1 term is O(1). The large Φ sits on the top level only.
2. The bump b_{k+1} = d_k^{1−β}d_{k+1}^{β/2} is exactly the scale of the first-moment lemma. That lemma (report §2.1, window radius ≍ d_{k+1}) gives the matching lower bound, so the threshold ρ\* is the only real constraint.
3. In this regime the hiding is a contraction, not a fine-tuned cancellation over many levels. The 2-step contraction factor is O(τ(D)), and the only exact cancellation used is the screen equation of each single level.

[N] illustration (`family_check.py`; outputs `family_s25.out`, `family_s25_Dscan.out`, `family_s225.out`, `family_s275.out`):

| s, ρ | D | L | max Φ | max Φ·D^{β−1} | where |
|---|---|---|---|---|---|
| 2.5, 0.75 | 10⁻³ | 1, …, 8 (h ≥ 10⁻³⁰) | 1.4810 at L = 1; 1.4812 for L = 2, …, 8 | 0.0468 | top level; level maxima decrease inward |
| 2.5, 0.75 | 10⁻², 10⁻³, …, 10⁻⁸ | 4 | 0.725, 1.48, 4.11, 12.6, 39.4, 393 | 0.072, 0.047, 0.041, 0.0398, 0.0394, 0.0393 | top level |
| 2.25, 0.5 | 10⁻⁴ | 5, 6 (h = 10⁻¹²⁸, 10⁻²⁵⁶) | 0.85484 | 0.0855 | top level |
| 2.75, 0.9 | 10⁻¹⁷ | 1, 2, 4, …, 12 (h ≥ 10⁻⁶⁰) | 9.0114·10¹⁰ (all L) | 0.0160 | top level; level maxima 9·10¹⁰, 1.1·10⁸, 5·10⁵, 6·10², 1.7, then < 10⁻² |

The second row shows the top-scale law D^{1−β} with a converging constant (≈ 0.039 at s = 2.5).

[revised after review] **Which rows lie inside the geometry of the proof.** The proof needs every ratio r_j ≥ 8ν, and Lemmas 2.1 and K2 already need r ≥ 4ν.
- At s = 2.5, ν\* = 12.64 and 8ν = 101.
  - At D = 10⁻² and 10⁻³ the top ratio is 4.6 and 10, both below ν, so **the levels interleave**: νd_{L−1} > d_L.
  - At D = 10⁻⁴, 10⁻⁵ and 10⁻⁶ the top ratio is 21.5, 46.4 and 100, between ν and 8ν.
  - Only D = 10⁻⁸ (r = 464) is inside.
  - So the s = 2.5 rows, apart from D = 10⁻⁸, show robustness beyond the proof's geometry, not instances of Theorem A.
- The s = 2.25 row (r = 10⁴ ≥ 8ν = 210) is inside.
- The s = 2.75 row (r = 77 ≥ 8ν = 69) is inside.
- "Inside the geometry" does not mean "inside the proved regime": D_0 is not explicit (§9.1).

The s = 2.75 run uses ρ = 0.9, the round-1 value, and D = 10⁻¹⁷, which makes r ≥ 77 > 8ν. It is stable in L up to 12.

## 5. Theorem B (the synthetic refutation) and the coordinator's items

### 5.1 Statement

**Theorem B.** Let s be one of the certified values: s ∈ {2.05, 2.10, …, 2.95}, by §3.4 and §7. Fix ρ ∈ (ρ\*, 1) and c ∈ (0, 1). Then there is a synthetic zero set Z ⊂ ℝ, one angular type, such that:

1. **(statement)** for every test, Σ_{z∈Z} b_z < ∞. So the trace norms of all block sums are bounded, and the statement holds in the synthetic sense of `review_triple.md` F5;
2. **(zero counting)** #(Z ∩ [t, t+1]) ≤ A₀ log(2 + |t|) for some A₀;
3. **(relative separation)** `LineRelPolySep` holds;
4. **(failure)** `LineTripleSep` fails. There are three zeros of Z near height T_m with diameter ≤ exp(−T_m^c), for a sequence T_m → ∞.

**Status: [P+C].** It rests on Theorem A and on these round-2 [P] items, which `review_round2.md` passed:
- the converse row bound b_ζ ≤ C_{φ,N}(1+|γ_ζ|)^{−N}Φ_ζ (§1.6). Its proof is used here only for the finite truncations Z_n, and extended to the infinite set by **Lemma 5.2 [P]** below. [revised after review]
- tool (a), Φ_w ≤ C h_w^{−β/2} (§2.2);
- the decay lemma (b), with Lemma K3 in place of the Matérn form (§5.2 below);
- the rank-one update (c) (round 2 §2.3), used here only for finite sets (§5.2), where it is exact algebra;
- the first-moment lemma with n = 2 (report §2.1), for relative separation.

### 5.2 Proof

**The set.**
- **Background.** Zeros of spacing δ_t = 2π/log(2 + |t|), removed within δ_{T_m} of each T_m.
- **Clusters.** At heights T_m with T_{m+1} ≥ 3T_m, put the translate T_m + Z(D_m, L_m), where:
  - D_m := δ_{T_m}/(4ν), so the cluster hull radius νD_m is δ_{T_m}/4;
  - L_m := ⌈log(T_m^c/log(1/D_m))/log(1/ρ)⌉.
  - Then exp(−T_m^c/ρ) ≤ h_m = D_m^{ρ^{−L_m}} ≤ exp(−T_m^c).
  - Take T_1 so large that D_m ≤ D_0, the constant of Theorem A.

**Φ of cluster zeros.** Theorem A gives Φ^{Z₀}_ζ ≤ C D_m^{1−β} ≤ C′(log T_m)^{β−1}, where Z₀ is the cluster alone.

**Φ in the finite truncations.** [revised after review: the argument now runs on the finite sets Z_n := Z ∩ [ζ − n, ζ + n], for n large enough that Z_n ⊇ Z₀, and Lemma 5.2 passes to Z.]
- The rank update of round 2 §2.3(c) is exact for the finite set Z_n: ℓ^{Z_n}_ζ = ℓ^{Z₀}_ζ − Σ_{w∈Z_n∖Z₀}ℓ^{Z₀}_ζ(w)ℓ^{Z_n}_w. Indeed, the right side lies in V_{Z_n} and interpolates δ_ζ on Z_n.
- Hence Φ^{Z_n}_ζ ≤ Φ^{Z₀}_ζ + Σ_{w∈Z_n∖Z₀}|ℓ^{Z₀}_ζ(w)|(Φ^{Z_n}_w + |w − ζ|‖ℓ^{Z_n}_w‖).
- The factors are bounded as follows, **uniformly in n**.
- (Φ^{Z_n}_w and ‖ℓ^{Z_n}_w‖.) Round 2 tool (a) gives both ≤ C h_w^{−β/2}, where h_w is the distance from w to its nearest other zero in Z. Tool (a) is configuration-free: it uses the bump competitor of width h_w/2 and the finite-set bound Φ_w ≤ √(σ(2σ−1))‖ℓ_w‖_σ. The nearest-neighbour distance in Z_n is ≥ h_w.
  - For background zeros h_w ≥ δ_T·¾, which is polylogarithmic.
  - For zeros of another cluster m′, h_w ≥ h_{m′} ≥ exp(−T_{m′}^c/ρ).
- (|ℓ^{Z₀}_ζ(t)| near the cluster.) The pointwise bound |ℓ(t)| ≤ √k(0)Φ/|t − ζ| (report (Φ2), [P]).
- (|ℓ^{Z₀}_ζ(t)| for dist(t, hull) ≥ 2.) **Lemma 5.1 [P]**: |ℓ^{Z₀}_ζ(t)| ≤ C·Φ^{Z₀}_ζ·(1 + dist)³e^{−dist/2}.

*Proof of Lemma 5.1.*
1. As in round 2 (b): ℓ(t) = ⟨ℓ, χ_Hk_t⟩_σ, with χ_H = 1 on the hull and supported in hull + [−1, 1]. So |ℓ(t)| ≤ ‖ℓ‖_{σ−1}‖χ_Hk_t‖_{σ+1}.
2. ‖ℓ‖_{σ−1} ≤ Φ/√σ (round 2 §1.2).
3. In this normalisation ‖g‖²_{σ+1} ≤ ‖g‖²₃ = (2π)⁻¹Σ_{j≤3}binom(3, j)‖g^{(j)}‖²_{L²}.
4. On the support of χ_H, |t − x| ≥ dist − 1 ≥ 1. So Lemma K3 with j ≤ 3 bounds every derivative of χ_Hk_t by C(1 + dist)³e^{−(dist−1)/2}. ∎

**The coordinator's item 1 [P].**
- Round 2 (b) used e^{−dist}(1+dist)^c, with the decay of the kernel taken from memory (the Matérn form).
- Lemma 5.1 replaces it with e^{−dist/2}(1+dist)³. Lemma K3 is the derivative version of the Lean lemma `exists_besselKernel_le_exp` (rate ½), proved the same way.
- Rate ½ suffices at each place where round 2 used e^{−dist}:
  1. **Near background** (dist < 2): unchanged, since it uses (Φ2), not the decay.
  2. **Far background.** In the window dist ∈ [n, n+1] there are ≤ C log(T + n) zeros, each contributing ≤ C(1+n)(log(T+n))^{β/2} through (a). So the sum is ≤ CΦ^{Z₀}Σ_n log(T+n)^{1+β/2}(1+n)⁴e^{−n/2} ≤ CΦ^{Z₀}(log T)^{1+β/2}.
  3. **Other clusters.** Since T_{m+1} ≥ 3T_m, the distance to cluster m′ is ≥ (2/3)max(T_m, T_{m′}). That cluster has 6L_{m′} + 3 = O(log T_{m′}) zeros, each contributing ≤ C T·exp(βT_{m′}^c/(2ρ)) through (a). The factor e^{−dist/2} ≤ e^{−max(T_m,T_{m′})/3}. So the sum over m′ is ≤ Σ_{m′}exp(−T_{m′}/3 + βT_{m′}^c/(2ρ) + O(log T_{m′})) < ∞ for c < 1, uniformly in m. (Round 2 used e^{−T_{m′}/2}; the rate halves, which needs only c < 1.)
- So sup_n Φ^{Z_n}_ζ ≤ C(log T)^{C} for cluster zeros, and sup_n Φ^{Z_n}_w ≤ C(log T)^{β/2} for background zeros, by (a). By Lemma 5.2(ii), Φ̄_ζ := liminf_n Φ^{Z_n}_ζ ≥ Φ^Z_ζ, so this is **PolyΦ** in the form Φ̄_ζ ≤ C(log T)^C, which is what (iii) uses. [revised after review]

**Lemma 5.2 (the infinite synthetic set) [P]** [revised after review; this answers `review_round3.md` U1, i.e. `review_round2.md` U3].

Setting:
- Z ⊂ ℝ is locally finite, and every ζ ∈ Z has positive distance η_ζ to Z∖{ζ}. The set of §5.2 qualifies.
- For ζ ∈ Z put Z_n := Z ∩ [ζ − n, ζ + n], which is finite, ℓ_n := ℓ^{Z_n}_ζ and Φ_n := ‖(x − ζ)ℓ_n‖_σ.

Then:
- (i) ℓ^Z_ζ, the minimal-norm element of A := {f ∈ H : f|_Z = δ_{ζ·}}, exists, and ℓ_n → ℓ^Z_ζ in H.
- (ii) If Φ̄_ζ := liminf_n Φ_n < ∞, then (x − ζ)^jℓ^Z_ζ ∈ H with ‖(x − ζ)^jℓ^Z_ζ‖_σ ≤ C_{σ,j}Φ̄_ζ for every j ≥ 1, where C_{σ,1} = 1 and C_{σ,j} are the constants of the finite moment lemma (round 2 §1.2). In particular Φ^Z_ζ ≤ Φ̄_ζ.
- (iii) For every test, the row of ζ in Z satisfies b_ζ ≤ C_{φ,N}(1 + |γ_ζ|)^{−N}Φ̄_ζ, with the configuration-free constant of round 2 §1.6.

*Proof.*

(i) Existence and convergence.
1. A is non-empty: it contains ψ((x − ζ)/η_ζ), with ψ ∈ C_c^∞(−1, 1) and ψ(0) = 1.
2. A_n := {f ∈ H : f|_{Z_n} = δ_{ζ·}} is closed and affine, since point evaluation is continuous on H. Also A_n ⊇ A_{n+1} and ∩_nA_n = A.
3. ℓ_n is the minimal-norm element of A_n, i.e. the finite lift.
4. For m ≥ n we have ℓ_m ∈ A_n, and ℓ_n is orthogonal to the direction space of A_n. So ‖ℓ_m‖² = ‖ℓ_n‖² + ‖ℓ_m − ℓ_n‖².
5. Also ‖ℓ_n‖ ≤ inf_A‖·‖. So ‖ℓ_n‖ is nondecreasing and bounded, and (ℓ_n) is Cauchy.
6. Its limit lies in every A_n, hence in A, and has norm ≤ inf_A‖·‖. By uniqueness of the minimal-norm element it is ℓ^Z_ζ.

(ii) The moment bound.
1. For finite Z_n, x^m k(· − t) ∈ H for every m, because ∂_τ^m(1+τ²)^{−σ} = O((1+τ²)^{−σ−m/2}). So (x − ζ)^{2j}ℓ_n ∈ H, and the finite moment lemma (round 2 §1.2; `review_round2.md` §3.1) gives ‖(x − ζ)^jℓ_n‖ ≤ C_{σ,j}Φ_n.
2. Choose a subsequence with Φ_n → Φ̄_ζ and (x − ζ)^jℓ_n ⇀ g weakly in H.
3. Fix ψ ∈ C_c^∞. The map f ↦ ∫f·(x−ζ)^jψ is a bounded functional on H, since ‖f‖_{L²} ≤ √(2π)‖f‖_σ. So ∫(x−ζ)^jℓ_nψ → ∫(x−ζ)^jℓ^Z_ζψ, because ℓ_n → ℓ^Z_ζ in H.
4. The map f ↦ ∫fψ is also bounded on H, so ∫(x−ζ)^jℓ_nψ → ∫gψ.
5. Hence g = (x − ζ)^jℓ^Z_ζ, and ‖g‖_σ ≤ liminf‖(x − ζ)^jℓ_n‖_σ ≤ C_{σ,j}Φ̄_ζ.

(iii) The row bound.
1. The row formula b_ζ = √k(0)‖(M − M(ζ))ℓ^Z_ζ‖_σ (report §1) holds for any Z. Here ℓ^Z_ζ ∈ V = Θ^⊥, and (M − M(ζ))ℓ^Z_ζ ∈ H vanishes on Z, hence lies in Θ, so P_V(Mℓ^Z_ζ) = M(ζ)ℓ^Z_ζ.
2. The proof of round 2 §1.6 then applies word for word to ℓ = ℓ^Z_ζ. Its near part uses ‖(x − ζ)ℓ‖ ≤ Φ̄_ζ; its far part uses ‖(x − ζ)^{N+1}ℓ‖ ≤ C_{σ,N+1}Φ̄_ζ.
3. Both come from (ii). The multiplier bounds (C² multipliers on H^σ, σ ≤ 2) do not depend on the configuration. ∎

**The four properties.**
1. Lemma 5.2(iii) gives b_ζ ≤ C_{φ,N}(1 + |γ_ζ|)^{−N}Φ̄_ζ. With Φ̄_ζ ≤ C(log T)^C and the zero count, Σ_z b_z < ∞ for every test. [revised after review]
2. Each unit window contains ≤ (1/2π)log(2 + |t|) + 2 background zeros and at most one cluster, of 6L_m + 3 ≤ (6c/log(1/ρ))log T_m + O(log log T_m) zeros.
3. Relative separation:
   - Within a level, every pair is isolated at a radius comparable to its gap. The constant depends only on P and ρ.
   - Background pairs have gaps ≍ isolation radius.
   - The triple's pairs have gap ≍ h and isolation radius ≍ h.
   - Alternatively it follows from PolyΦ and the n = 2 first-moment lemma (round 2 §1.6).
4. The triple T_m + h_m{−½, 0, ½} has diameter h_m ≤ exp(−T_m^c). ∎

**What Theorem B does and does not say.**
- It is a statement about synthetic one-dimensional zero sets and the 1-D model of the rows (rounds 1–2).
- It shows that no argument can derive `LineTripleSep` from the statement, zero counting and relative separation alone.
- It says nothing about whether the zeros of actual Dirichlet L-functions satisfy `LineTripleSep`.

### 5.3 Wording of absence claims (the coordinator's items 2 and 3)

These replace any absence claims in the round-1 and round-2 texts.
- We know of no result that gives a polynomial lower bound for the gaps between distinct zeros of a Dirichlet L-function, even assuming GRH.
- We know of no result that proves `LineKSep(A)` for any fixed A. That is: no result bounds below by a power of the height the diameter of A distinct zeros of one type.

Both are statements about our knowledge, not about the literature. They were not checked here.

The following side remarks of report §4 are **unchecked heuristics or citations from memory**. Nothing in rounds 2–3 uses them, and they should be dropped or labelled as such:
- the GUE density exponent ε^{k²−1};
- the threshold N > 1/8;
- Montgomery's 2/3;
- Cheer–Goldston;
- Conrey–Ghosh–Gonek.

## 6. s = 3: what is still open, and why the s < 3 proof does not transfer

**Status.** Uniform hiding at s = 3 (max Φ ≤ C R₀/log R₀ for every L) is still **[N]**: 10 levels at R₀ = 10⁵, 4 at 10⁸, 3 at 10¹² (round 2 §2.4). It is not proved here. [Erratum (round 4): for the ν = 4 family it is numerically false for R₀ > R_crit ≈ 1.6·10⁹, because Φ of the middle zero grows by a factor c(R₀) > 1 per level. For the perfect screen (μ\*, ν\*) it is [N] (round 4 §5).]

**Exactly where the proof breaks** [P, each item is a computation]:
1. **The homogeneous point model degenerates.** At β = 2, Γ(X, Y) = |X|² + |Y|² − |X − Y|² = 2XY has rank one. So (C2) fails.
   - [N] `scan_screens.out`: the least eigenvalue of Γ along the screen branch is 0.85, 0.39, 0.13, 0.039 and 0.018 at s = 2.25, 2.5, 2.75, 2.9 and 2.95.
   - The kernel's leading singular term at s = 3 is x² log|x| [S: from the subordination integral with α = 1, where Γ(−α) has a pole]. That term is not homogeneous. So the scale-free level matrices of §2.2 depend on log d, and there is no single level map to iterate. [Erratum (round 4): the dipole screen condition q = 1 is scale-free (round 4 Lemmas 3.2 and 3.3), and by the energy identity (4.1) of round 4 only ℓ = log R₀ enters between levels, with log d at the top only. The level map still depends on log d, through c_d = 4(log(1/d) − κ), with κ = γ_E − ½ − log 2, and through the inner factor 1/(1 − m₁₁X₁₁) of round 4 (3.2).]
2. **The Bessel corrections stop being small.**
   - The remainder in Lemma K1 is O(|z|²), the same order as the main term up to log(1/|z|).
   - So the screen defect C_scr d^{2−β} becomes O(1/log(1/d)). [Erratum (round 4): wrong for the dipole entry (I − Ŷ)₁₁. At q = 1 its defect is O(d²) (round 4 §3.3, consequence 2, restricted to the dipole entry as in review_round4 F3). The value entry is not covered by that correction. At s = 3 the value channel has an O(1) transfer per level, about 0.0317 at the perfect screen, and the value equation e = 0 of round 4 removes its dependence on log R₀.]
3. **The octupole leak stops being small.**
   - At β = 2 the dipole grows by r^{β−1} = r per level and the octupole is damped by r^{β−3} = r^{−1}.
   - The coupling r_{j+1}^{β−3}r_j^{β−1} of (E3) becomes R₀^{−1}R₀ = 1, up to logarithms.
   - So the per-level odd-channel map of Lemma 4.2 is not a perturbation of a nilpotent map. Its spectral radius is an O(1) number that has to be computed.
   - This is why the s = 3 construction tunes one μ_k per level (`s3_screens3.py`) rather than using a fixed screen. [Erratum (round 4): tuning is unnecessary. The tuned μ_k converge to μ_∞ = 2.989358760739…, the certified root of q(μ, 4) = 1, and the fixed screen (μ_∞, 4) gives the same Φ (round 4 §3.5).]

**What a proof would need** [S]:
- a uniform bound on the products of the odd-channel transfer maps of the tuned geometric family;
- equivalently, convergence of the tuned recursion μ_k → μ_∞ with geometric rate, uniformly as R₀ → ∞. [Erratum (round 4): these odd-channel conditions do not suffice, because the obstruction is in the even channel. Replace them by a statement about the even channel, uniform hiding for the perfect screen with e = 0 (Conjecture A₃ of round 4). For Theorem B, FD suffices (round 4 §6.1 and §6.3).]

The exact identities (2.1)–(2.5) still hold at s = 3, since they are algebra. The numerics show the inner μ_k equal 2.989359 to 7 digits at every level and max Φ constant for L ≤ 10. This round did not turn that into a proof.

**Consequence for Theorem B at s = 3.** Not proved. The refutation at s = 3 still rests on the [N] input. Note that at s = 3 the round-1 family needs R₀ = T^{K′}, so Φ is polynomial rather than bounded, and the claim needed is max Φ ≤ C R₀/log R₀. [Erratum (round 4): only FD is needed (round 4 §6.1). With R₀ = T_m^{K′} and L_m → ∞ slowly, FD gives Theorem B at s = 3. FD is open, so Theorem B at s = 3 holds given FD.]

## 7. All s ∈ (2, 3)

- **[P+C] at 19 values.** The proof of Theorem A uses s only through (C1)–(C3) and constants that are finite for each fixed s ∈ (2, 3). So Theorem A, and with it Theorem B, holds at every s where (C1)–(C3) pass.
  - `certify_grid.py` → `certify_grid.out` runs the same checks (Krawczyk boxes of radius 10⁻³⁰, 600 bits) at s = 41/20, 21/10, …, 59/20, i.e. s = 2.05, 2.10, …, 2.95.
  - **All pass.** At the ends of the grid: ν\* = 202.9 at s = 2.05; the least leading minor of Γ is 0.0021 at s = 2.95.
- **[N] continuum.** `scan_screens.out` follows the branch from s = 2.05 to 2.95 in steps of 0.05. Along it det J > 0 and Γ is positive definite. As s → 2, ν\* → ∞ (202.9 at s = 2.05) and det J → 0. As s → 3, Γ degenerates (§6).
- **[S] continuum proof.** A proof on whole s-intervals needs (C1)–(C2) with s as a ball. This was tried (`certify_screen_s.py`) and fails as written:
  - With s a ball of radius 10⁻⁶, the 6 × 6 solve loses about 10⁴ to dependency, and F's enclosure is wider than the box.
  - A mean-value form in s plus a centred form for Γ⁻¹ would fix this. It was not done.
- **[S] the ends.** The constants of Theorem A degenerate in both limits:
  - as s → 2⁺, ν\* → ∞, so ω → ∞;
  - as s → 3⁻, γ → 0 and d^{2−β} → 1.
  So even a continuum version would give non-uniform D_0(s). [Erratum (round 4): unchanged as a statement about D_0(s). The screen branch itself continues regularly to s = 3. Round 4's referee followed it from s = 2.95 to s = 2.99999, and it converges linearly in 3 − s to the perfect s = 3 screen (μ\*, ν\*) of round 4 (`../round4/review_round4.md` §3.4 item 3, [N]).]

## 8. Files (all in `round3/`)

**Part of the proof** (ball arithmetic only):
- `certify_screen.py` → `certify_screen.out` (and an identical re-run, `certify_screen.out2`): checks (C1) Krawczyk, (C2) leading minors of Γ and (C3) ordering, at s = 9/4, 5/2, 11/4.
- `certify_grid.py` → `certify_grid.out`: the same checks at s = 2.05, 2.10, …, 2.95.

**Numerical checks, not part of any proof:**
- `check_identities.py` → `check_identities.out`: the exact identities (2.1)–(2.3) against direct high-precision inversion. [revised after review] The script now uses the screen of the given s, and the output has been re-run.
- `check_screen_hat.py` → `check_screen_hat.out`: Ŷ^{hom} at the 60-digit screens; the Bessel defects (1 − Ŷ(d))_{00} and _{11} as functions of d; the constant A; the least eigenvalue of Γ.
- `family_check.py`, `run_family.sh` → `family_s25.out`, `family_s25_Dscan.out`, `family_s225.out`, `family_s275.out`: Φ in the family of Theorem A.
- `scan_screens.py` → `scan_screens.out`: the screen branch for s from 2.05 to 2.95.
- `explore_leak.py` → `explore_leak.out`: exploratory, homogeneous model, asymmetric triple. The residual plateau after one screen decays like r^{β−2} and the residual dipole like r^{−2}.

**Failed attempt, kept for the record:** `certify_screen_s.py` → `certify_screen_s.out`, the continuum in s (§7). It does not certify anything. [revised after review] The output is now saved. At s = 2.25, on [2.2, 2.3], no s-interval passed even at width 0.001/2¹².

**Reused, unmodified:** `../attack_triple/screens_hp.txt` (centres only) and `research_7406_mid/mpconf.py` (`analyse`, used by `family_check.py`).

## 9. Limits

1. **Constants.** D_0 and C in Theorem A are not explicit. Theorem A is therefore an asymptotic statement, for small outer scale D. That is all the refutation needs, since D ≍ 1/log T → 0.
   - It does **not** prove the round-1/2 numerical claims as stated. Those used the top scale 0.05, an asymmetric triple, 60-digit screens, and at s = 2.75 the value ρ = 0.9 with interleaved top levels.
   - Those remain [N]. [revised after review] An earlier version inferred from the D = 10⁻³ runs at s = 2.5 that "D_0 is not very small". That inference is withdrawn: in those runs the levels interleave (r = 10 < ν\*), so they lie outside the proof's geometry (§4.7).
   - [revised after review] **D_0 can be astronomically small near the ends of the grid.** The referee's example (`review_round3.md` U3):
     - at s = 2.95 and ρ = 0.99 the exponent e₃ is 9.1·10⁻⁴;
     - so τ(D) ≤ 1/(18C₂²) forces log₁₀(1/D_0) ≥ 1.4·10³, even with C₂ = 1.
     - This is harmless for Theorem B, where D_m ≍ 1/log T_m → 0.
     - But **no numerical run is known to lie inside the proved regime** D ≤ D_0, at any s. The [N] runs of §4.7 and the referee's runs are evidence of robustness, not instances of Theorem A.
2. **Symmetric triple.** Theorem A uses the exact reflection symmetry. For the asymmetric triple, parity mixing enters through the inner cluster only, at relative size O(r^{−1}). The proof should go through with extra cross terms, but that is [S].
3. **Exact screens.** "Every L" needs the exact (μ\*, ν\*). The 60-digit screens fail at extreme depth (§0 item 3, order of magnitude [S]).
4. **Krawczyk's theorem** and Sylvester's criterion are used as classical theorems **[M]**.
   - The Bessel kernel facts are proved from the Lean subordination formula: §1.2, from `besselKernel_eq_integral_heatKernel`.
   - The analyticity of k(z) on Ω by dominated convergence and Morera is a standard step, written out only in outline.
5. **Inputs from rounds 1–2.** Theorem B inherits the [P] status of these items, which `review_triple.md` and `review_round2.md` checked; they are not re-proved here:
   - the finite moment lemma (1.1);
   - tool (a);
   - the rank-one update (c), now used only for finite sets;
   - the proof of the converse row bound §1.6;
   - the first-moment lemma.

   [revised after review] `review_round2.md` U3 asked how the moment lemma passes to *infinite* synthetic sets. Round 2 had it only "by the same proof" as a Lean lemma about L-function lifts. It is now **proved directly**, by Lemma 5.2 [P]: finite truncations, H-convergence of the lifts, and weak lower semicontinuity. The row bound is stated with Φ̄_ζ = liminf_n Φ^{Z_n}_ζ, which §5.2 bounds uniformly in n.

   `review_round2.md` U1 still applies: the Lean form of §1.6 needs the hypotheses of the existing converse. Theorem B is a statement about the 1-D synthetic model.
6. **s = 3** is not proved (§6). **The continuum s ∈ (2, 3)** is not proved: there are 19 certified values plus an [N] scan (§7).
7. **Arithmetic.** Nothing here bears on whether actual L-function zeros satisfy `LineTripleSep` (§5.3).
