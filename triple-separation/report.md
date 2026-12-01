# #7406 at α = 0, 2 < s ≤ 3: does the statement imply `LineTripleSep`?

(Saved by the main session from the agent's hand-back. Refereed in `review_triple.md`. The corrections for its points F1 to F5 are applied below and marked [corrected].)

Read first: `scope_7406_forward/scope.md` §2, `scope_7406_forward/attack.md` §1–§2, and `Sec4b_LineTripleSep.lean` (read-only, `rm-7406f`). I also used the earlier study `research_7406_mid/`:
- its report;
- its row factor Φ (`lib.py`, `mpconf.py`);
- its checks (`check_lib.py`, `out_check_lib.txt`, `out_rows_screened.txt`);
- its perfect screens for pairs (`run_kappa2.py`, `run_perfect.py`, `out_perfect_*.txt`).

Nothing in a repository was edited. Nothing from the November 2026 formalisation of the Riemann hypothesis was used. All new files are in `scope_7406_forward/attack_triple/`.

**Erratum (round 4, added after review).** At s = 3 this report uses the family of §3.4 (geometric levels of ratio R₀ with screens ±d_k{1, μ_k, 4}, one tuned μ_k per level). Round 4 (`round4/round4.md` §2) and its referee (`round4/review_round4.md` §3.3 and §4) found that this family does not hide uniformly in depth at s = 3. Its maximum of Φ, at the triple's ends, stays ≈ R₀/(2.6 ln R₀). Φ of the triple's middle zero grows by a factor c(R₀) per level, where c(R₀) ≈ 0.057 ln(R₀/40) is the per-level transfer factor of the even (value and quadrupole) sector [N]. Once R₀ exceeds R_crit ≈ 1.6·10⁹, where c = 1, the middle zero's Φ is unbounded in L [N]. With R₀ = T^{K′} and L ≈ c₀ log T levels it is T^{c₀·ln(0.057K′ ln T)}, which is superpolynomial in T. So this family does not attain the T^{−c log T} shape, and the claimed sharpness of the Q^{−C log Q} rate at s = 3 is open. It would follow from Conjecture A₃ of round 4, uniform hiding in depth for the perfect s = 3 screen (μ\*, ν\*) ≈ (1.4478, 6.7111), which solves both the dipole equation q = 1 and the value equation e = 0 of round 4. A₃ is [N]. The s = 3 assembly of §3.5, with R₀ = T^{K′} and L ≈ c log T, is replaced by round 4 §6.1, where L_m grows slowly and the proof assumes the fixed-depth hypothesis FD, which says that for each number L of levels, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and outer scale D ≤ D_L, with a independent of L. Given FD, the synthetic refutation (Theorem B of round 3) holds at s = 3, with triple diameters ≤ T_m^{−N} for every N (round 4, Theorem B₃). FD is open. The lower bound Q^{−C·K·log Q} of §2.3 is unaffected, and so are the data at 4 to 6 levels. The text below is left as it was reviewed, with notes where these corrections apply.

Markers: **[P]** proved here on paper; **[N]** numerical (script → output); **[S]** sketch; **[M]** from memory, not checked.

## 0. Verdict

**Evidence that the statement does not imply `LineTripleSep` by any argument that uses only what it says about the lifts, even together with zero counting and relative separation.** [corrected] The evidence is explicit finite configurations and a sketched assembly into a full configuration (§3.5). It is not a proof.
- There are synthetic finite configurations, computed explicitly, in which every row stays bounded while a triple is extremely tight. Extending them to a full configuration that satisfies every such consequence is a sketch, and needs a localisation estimate that is not proved (§3.5).
- For 2 < s < 3, every row stays bounded by an absolute constant while a triple has diameter exp(−T^c).
- At s = 3, the rows are ≤ T^K while a triple has diameter T^{−c log T}. [Erratum (round 4): for the family used (ν = 4, one tuned μ per level), Φ of the middle zero grows like c(R₀)^L, with c(T^{K′}) ≈ 0.057K′ ln T. With L ≈ c₀ log T this is T^{c₀·ln(0.057K′ ln T)}, superpolynomial [N]. The T^{−c log T} shape is not attained by that family. See the erratum at the top.]
- What the analytic content does give is a weak triple separation, and the constructions show that it is sharp.
- With one open arithmetic input, bounded clustering at polynomially small scales, the implication becomes a theorem on paper.

| outcome | probability | basis |
|---|---|---|
| **Refuted for synthetic configurations**: no proof from the analytic content of the statement + zero counting + relative separation | **0.9** | first-moment lemma (sharp, [P]); hidden-triple constructions down to diameter 10⁻²⁵⁶ ([N]); assembly into a full configuration ([S]) |
| **Reduced to a named statement**: statement + `LineKSep(A)` for some fixed A ⇒ `LineTripleSep` | **0.8** (that the reduction is correct as written) | [P] given link (R) below, which is [S] + [N] |
| `LineKSep(A)` (any fixed A) is known for Dirichlet L-functions | ≈ 0.02 | [M]: open even under GRH. [Audit note: not checked against a source. It is a statement about our knowledge. We know of no result that proves `LineKSep(A)` (round 3 §5.3).] |
| **Proved**: an unconditional proof of statement ⇒ `LineTripleSep` is found | **≈ 0.02** | it would need arithmetic input of the `LineKSep` kind, or a property of the statement that the synthetic models lack |

The referee's estimates (`review_triple.md`) are lower: 0.8 that the synthetic refutation holds, 0.7 that the reduction is correct as written, and 0.7 that weak triple separation follows from the statement. [corrected]

What the method does prove, given link (R) and zero counting:
- **Weak triple separation** [P]: any three distinct zeros of one type near height T, with Q = 1 + |γ| + size, have diameter
  - ≥ exp(−C·K·log Q·Q^{A₀ log a(s)}) for 2 < s < 3;
  - ≥ Q^{−C·K·log Q} at s = 3.
  Here a(s) = (s−1)/(2(s−2)) and A₀ is the zero-counting constant.
- **Sharpness** [N]: both rates are attained by synthetic configurations (§3). The exp(−Q^c) shape is attained for s < 3. The Q^{−c log Q} shape at s = 3 is attained for up to 4–6 levels, the depth tested. [Erratum (round 4): the data at 4 to 6 levels are correct, but the shape claim fails for that family as T → ∞, because with L ≈ c₀ log T the middle zero's Φ is superpolynomial in T. Sharpness at s = 3 is open. It would follow from Conjecture A₃ of round 4 for the perfect screen, which is [N].]

Answers to the three suggested approaches:
1. **Direct.**
   - It works when the triple is isolated in a fixed window. Then max_{ζ in triple} Φ_ζ ≥ c·h^{2−s}, uniformly in the zeros outside the window. So κ = s − 2 [P given (R), §2.2] [corrected].
   - Tuned extra zeros inside the window defeat it.
   - Hiding a triple of diameter h with all rows ≤ E takes Θ(log log(1/h) − log log E) extra zeros. The lower bound is log(log(1/h)/Λ_E)/log a(s) [P if E bounds Φ, P given (R) if E bounds the rows, §2.4] [corrected]. The construction uses 6 per level, which is 96 extra zeros for h = 10⁻²⁵⁶ [N, §3].
   - That is far below the C log T that zero counting allows. Zero counting excludes hiding only below exp(−T^{c}).
2. **Induction on cluster size.** This is what the method gives, and it settles the question in the negative.
   - A k-cluster of diameter d forces a (k+1)-th zero within (C k^{3/2} E)^{2/(s−1)} d^{1/a(s)} [P].
   - That is polynomially comparable, but the exponent 1/a(s) = 2(s−2)/(s−1) is < 1 for s < 3, so it compounds along the chain.
   - With the C log T count this gives exp(−T^{c}) for s < 3, not a polynomial. At s = 3 the exponent is 1 up to a logarithm, which gives exactly T^{−C log T}.
   - The A3 analysis guessed T^{−C log T}; that is right only at s = 3. For s < 3 the truth for the method is exp(−T^{Θ(1)}) [P lower bound, N construction].
3. **Arithmetic input.**
   - The weakest input of the natural shape is `LineKSep(A)`, for some fixed A and B: no A distinct zeros of one type, seen by a test, lie in an interval of length c·Q^{−B}.
   - With it the chain has at most A − 3 steps below scale Q^{−B}. `LineTripleSep` follows with exponent a(s)^{A−3}(B + O(K)) [P given (R), §2.5].
   - `LineTripleSep` itself is `LineKSep(3)`. Nothing known gives `LineKSep(A)` [M, §4]. [Audit note: not checked against a source. Round 3 §5.3 rewords it as "We know of no result that proves `LineKSep(A)` for any fixed A."]

---

## 1. Setting: what the statement says about the lifts

[P unless marked] Fix a type. At α = 0 and s ≤ 3, the lift of the zero ζ is the minimal interpolant ℓ_ζ ∈ H = H^σ(ℝ), σ = s/2, with ℓ_ζ(w) = δ_{ζw} on the zero set Z. Write β = s − 1 ∈ (1, 2].
- **Normalisation.** ⟨u, v⟩_μ = (4π²)⁻¹∫ û·conj(v̂)·(1+τ²)^μ dτ. With it the reproducing kernel is k(x − w), where k(x) = ∫(1+τ²)^{−σ}cos(xτ)dτ is `besselKernel`.
- **Subspaces.** Θ = {f ∈ H : f|_Z = 0} and V = Θ^⊥ = the closed span of the k_w.
- **The lift is determined.** S_a x_j is the unique element of V with jet values δ_{ij}, since V ∩ Θ = 0. So "every basis" adds nothing at s ≤ 3.

**Rows.** The block of ζ is rank one, with trace norm b_ζ = √k(0)·‖(M − M(ζ))ℓ_ζ‖_σ. Here M is the Mellin transform of the test on the line (`research_7406_mid/lib.py`, docstring).
- By the triangle inequality, ‖Σ_{z∈K} block_z‖₁ ≤ Σ_{z∈K} b_z. Taking K = {ζ} gives b_ζ ≤ sup_K ‖Σ_{z∈K} block_z‖₁.
- So sup_K ‖Σ_{z∈K} block_z‖₁ lies between sup_ζ b_ζ and Σ_ζ b_ζ. The statement for a test holds whenever Σ_z b_z < ∞.
- Trace norms of cluster sums carry no information beyond the rows.

**Row factor.** Φ_ζ := ‖(x − ζ)ℓ_ζ‖_σ.
- (Φ1) **Commutator identity** [P].
  - ℓ_ζ ∈ V and (x−ζ)²ℓ_ζ ∈ Θ. Integrating by parts in τ gives Φ_ζ² = ½(4π²)⁻¹∫|ℓ̂_ζ|²W″, with W = (1+τ²)^σ. This is the identity of scope §2.1.
  - W″ ≥ 2σ(1+τ²)^{σ−1}, so **Φ_ζ ≥ √σ·‖ℓ_ζ‖_{σ−1}**.
  - Checked by brute force on the τ side in `research_7406_mid/out_check_lib.txt`. Here, link (a) of `lemma_check.out` holds with ratio ≥ 1.09.
- (Φ2) **Pointwise far field** [P].
  - |t − ζ|·|ℓ_ζ(t)| = |((x−ζ)ℓ_ζ)(t)| ≤ √k(0)·Φ_ζ, so Λ(ζ) ≤ √k(0)·Φ_ζ.
  - So bounded Φ gives bounded Λ, the quantity of the Lean theorem `forall_farField_of_blocks_bddAbove_line_mid`.
- (Φ3) **Upper bound for rows** [P].
  - M − M(ζ) = (x − ζ)·m, with m the divided difference.
  - Multiplication by m is bounded on H^σ for σ ≤ 2, with norm ≤ C‖m‖_{C²} ≤ C‖M‖_{C³}.
  - So b_ζ ≤ C_φ·Φ_ζ.
- (R) **Lower bound for rows** [S + N].
  - Take a gliding-hump test with |M′(ζ)| ≈ c_m and M nearly linear on the support of ℓ_ζ. Then b_ζ ≥ c·c_m·Φ_ζ − (lower order).
  - Hence, by the hump argument of `forall_farField_line_zero` with the full norm in place of the Riesz evaluation: **statement ⇒ Φ_ζ ≤ C(1 + |γ_ζ|)^K**. Call this A2′.
  - Numerically, b_ζ/(√k(0)|M′(ζ)|Φ_ζ) ∈ [0.991, 1.012] for Gaussian tests, including screened configurations (`research_7406_mid/out_check_lib.txt`, `out_rows_screened.txt`).
  - Lean has only the pointwise version A2. A2′ needs a multiplier estimate: ‖m(x−ζ)ℓ‖ ≥ |m(ζ)|Φ − ‖(x−ζ)²m̃ℓ‖. Making that a proof uses the localisation of lifts that #7921 proves for the converse.

## 2. The first-moment lemma and what it gives

### 2.1 Lemma [P]

Let C ⊂ Z be finite, with n = |C| ≥ 2, diameter d and mean t̄. Let r satisfy:
- d ≤ r ≤ 1;
- no zero of Z ∖ C lies within 2r of t̄.

Then for 2 < s < 3:

> **max_{ζ∈C} Φ_ζ ≥ c_s · n^{−3/2} · r^{β/2} · d^{1−β}**,  with c_s = √σ / (√2 · C_σ · K_χ).

The constants:
- C_σ = sup_{x>0}(k(0) − k(x))/x^β. It is finite for β < 2. Numerically it is 3.00, 3.34 and 5.10 at s = 2.25, 2.5 and 2.75 (`lemma_check.out`).
- K_χ = ‖yχ(y)‖_{σ+1}, for a fixed smooth χ that is 1 on [−1, 1] and 0 outside [−2, 2]. It is 6.25, 7.96 and 10.27 at the same s.
- At s = 3, replace d^{1−β} by d^{−1}/log(e/d), and C_σ by sup_{0<x≤1}(k(0) − k(x))/(x² log(e/x)).

*Proof.*
1. **Duality.**
   - Put u_w = w − t̄ for w ∈ C, and f(x) = (x − t̄)χ((x − t̄)/r). Then f = u on C and f = 0 on Z ∖ C.
   - The interpolant of f|_Z in V is Σ_{w∈C} u_w ℓ_w, since V ∩ Θ = 0.
   - Hence D_ζ := ⟨ℓ_ζ, f⟩_σ = Σ_{w∈C} u_w⟨ℓ_ζ, ℓ_w⟩_σ.
   - By Cauchy–Schwarz with the weights (1+τ²)^{(σ∓1)/2}, |D_ζ| ≤ ‖ℓ_ζ‖_{σ−1}‖f‖_{σ+1}.
2. **Scaling.** Write f = r·g(·/r). For r ≤ 1, 1 + η²/r² ≤ r^{−2}(1 + η²), so ‖f‖_{σ+1} ≤ K_χ r^{−β/2}.
3. **Schur complement.**
   - Let F = Z ∖ C and e_w = k_w − P_{V_F}k_w.
   - Then ℓ_ζ ∈ span{e_w : w ∈ C}, ⟨ℓ_ζ, e_v⟩ = δ_{ζv}, and (⟨ℓ_ζ, ℓ_w⟩)_{C×C} = S⁻¹ with S = (⟨e_v, e_w⟩).
   - Projection decreases norms, so S ≤ G_CC = (k(v − w)) in the PSD order. So D = S⁻¹u.
4. **Lower bound for D.**
   - u^TS⁻¹u ≥ ‖u‖₂⁴/(u^TSu) ≥ ‖u‖₂⁴/(u^TG_CCu).
   - Since Σu = 0, u^TG_CCu = −Σ u_v u_w(k(0) − k(v − w)) ≤ C_σ d^β ‖u‖₁².
   - Also u^TS⁻¹u = Σ u_ζD_ζ ≤ ‖u‖₁ max|D_ζ|.
   - With ‖u‖₁ ≤ √n‖u‖₂ and ‖u‖₂ ≥ d/√2: **max_ζ |D_ζ| ≥ d^{1−β}/(√2 C_σ n^{3/2})**.
5. Combine with (Φ1). ∎

Remarks.
- Nothing in the lemma depends on Z ∖ C beyond the empty 2r-window, so tuned zeros outside cannot defeat it.
- It proves the Φ form of the "end-zero growth for clusters" of scope §2.2. It is also the "first-moment lemma" behind `LineClusterRelPolySep` in `research_7406_mid/report.md`, which rated it about 70%.
- **Numerical check [N]** (`lemma_check.py` → `lemma_check.out`).
  - Setup: 144 configurations at 60 digits; s ∈ {2.25, 2.5, 2.75}; d ∈ {10⁻², 10⁻⁴}; symmetric, asymmetric and random clusters.
  - Outer zeros: a lattice, a tuned screen placed exactly at 2r, two screens, or random positions.
  - Every link holds:
    - (a) Φ/(√σ‖ℓ‖_{σ−1}) ≥ 1.09;
    - (b) the duality step has slack 7–930;
    - (c) max|D| over its bound is ≥ 2.0;
    - (d) the proved constant (0.002–0.008) lies below the observed ratio (≥ 0.176).
  - The lemma's scaling is sharp. In §3.3 the observed max Φ equals 0.147 times the lemma's scale B (s = 2.5) from 10⁻³² to 10⁻²⁵⁶.

### 2.2 Direct approach with a fixed window [P given (R)]

Suppose the triple is isolated at a fixed radius ρ₀. Take r = ρ₀/2.
- Some zero of the triple has Φ ≥ c ρ₀^{β/2} h^{2−s}.
- With (R), its row is ≳ h^{−κ} with κ = s − 2, uniformly in the zeros outside the window.
- This is A3 restricted to n ≤ 3, in Φ form. `attack.md` §2.4 called it "plausible".

### 2.3 Chain argument: weak triple separation [P given (R) and zero counting]

Start from three distinct zeros C₀ of diameter δ₀. Let C_{i+1} = C_i ∪ {the zero of Z ∖ C_i nearest to t̄_i}. Write d_i = diam C_i, λ_i = log(1/d_i) and ρ_i = dist(t̄_i, Z ∖ C_i). At each step one of three cases holds:
- (A) ρ_i < 2d_i. Then d_{i+1} ≤ 3d_i.
- (B) 2d_i ≤ ρ_i ≤ 2. The lemma with r = ρ_i/2 and Φ ≤ E gives ρ_i ≤ 2(E/κ_n)^{2/β} d_i^{1/a}, with **a = a(s) = β/(2(β−1))**. Then d_{i+1} ≤ 2ρ_i.
- (C) ρ_i > 2. The lemma with r = 1 gives d_i ≥ (κ_n/E)^{1/(β−1)}. Stop.

The chain also stops as soon as d_i ≥ 1. Without this rule case (A) could repeat indefinitely in a dense background, and adding it does not change the bounds below. [corrected]

So λ_i ≤ a(λ_{i+1} + Λ_E), with Λ_E = (2/β)log(E/κ_N) + log 4. The chain stays within distance 3 of its start, so it stops after m ≤ N steps, where N is the number of zeros within distance 3. Iterating gives, for 2 < s < 3:

> **log(1/δ₀) ≤ O(1) · a(s)^N · (log E + (3/2) log N + O(1))**.

Plug in N ≤ A₀ log Q (zero counting, A0 of the scope, [M]) and E = C·Q^K (A2′). This gives δ₀ ≥ exp(−C·K·log Q·Q^{A₀ log a(s)}).

At s = 3, case (B) reads ρ_i ≤ 2(E/κ_n)·d_i·log(e/d_i). So λ_i ≤ λ_{i+1} + log(12E/κ_N) + log(1 + λ_i), hence λ₀ = O(N log(NE)) and **δ₀ ≥ Q^{−C·K·log Q}**.

Notes:
- a(s) is 2.5, 1.5, 7/6 and 1 at s = 2.25, 2.5, 2.75 and 3.
- Lean proves only the Λ bound. Running this chain on Λ would need a Λ version of the lemma, which is [S] only: the duality test function has tails beyond |t − γ| = 1/2, where Λ gives no control. If such a lemma holds, its exponent is worse: a_Λ = β/(β−1).

### 2.4 How many extra zeros hiding needs [P if E bounds Φ; P given (R) if E bounds the rows] [corrected]

Suppose a triple of diameter h has all rows ≤ E. By the chain, the number of extra zeros within distance 3 is:
- for 2 < s < 3, at least log(log(1/h)/Λ'_E)/log a(s) − O(1), with Λ'_E = O(log E);
- at s = 3, at least c·log(1/h)/log(E·log(1/h)).

### 2.5 Reduction to `LineKSep` [P given (R)]

**Definition, `LineKSep(A)`.** For every test there are c_A > 0 and B such that any A distinct zeros of one angular type that the test sees, near height γ, have diameter ≥ c_A(1 + |γ| + size)^{−B}.
- `LineTripleSep` is `LineKSep(3)`.
- `LineKSep(A)` gets weaker as A grows.

**Argument.** In the chain, |C_i| = i + 3, so `LineKSep(A)` gives d_{A−3} ≥ c_A Q^{−B}. Then

> log(1/δ₀) ≤ a(s)^{A−3}·(B log Q + O(K log Q + log A)),

so δ₀ ≥ c·Q^{−a(s)^{A−3}(B + O(K))}. At s = 3 the exponent is B + (A − 3)(K + o(1)). This is `LineTripleSep`.

**Conclusion.** Statement + `LineKSep(A)` ⇒ `LineTripleSep`, for every fixed A.
- Over ℚ, combined with `blocks_bddAbove_line_mid_iff_linePolySep_rat_iff`, this makes the statement equivalent to `LinePolySep` under `LineKSep(A)`.
- Each test sees finitely many types over ℚ (`rat_finite_angularTypes`), so the constants are uniform.

## 3. Hidden triples: the method cannot do better [N]

### 3.1 Construction

**Layout** (`triple_screens.py`). This is the layout of `research_7406_mid/run_perfect.py`, with the pair replaced by a triple.
- The triple has diameter h: either {−h/2, 0, h/2} (sym) or {−h/2, −h/5, h/2} (asym).
- Around it are levels k = 1, 2, … of zeros at ±d_k{1, μ, ν}, with d_1 = h^ρ and d_k = d_{k−1}^ρ. The levels stop when ν·d_k > 0.05.
- (μ, ν) is the **perfect symmetric screen** of `run_kappa2.py`. In the homogeneous model it cancels the far fields of a value source and of a dipole source at the centre.
- I re-solved it to 60 digits (`screen_hp.py` → `screens_hp.txt`, `screen_hp.out`; residuals ≤ 5·10⁻⁷⁹). At s = 2.5, (μ, ν) = (1.9128361476769…, 12.637818244562…).
- Computation: the true Bessel kernel, mpmath at (3β + 0.6)·log₁₀(1/h) + 40 digits, up to 1,345 digits.

**Why a screen hides a triple exactly as it hides a pair** [S].
- Seen from outside the cluster, a lift of a cluster point has coefficients c_C = h^{−β}Φ_v⁻¹[(data − R)|_C]. Here R is the regular part coming from the outer zeros.
- The quadratic term R₂h²v² enters with relative weight h^{2−β} → 0.
- So hiding imposes the same two conditions as for a pair, on the value and slope of R. They do not depend on the cluster's size or shape.
- The numbers agree: one and the same screen hides both triple shapes.

### 3.2 Results (`hp.out`; 60-digit screens; Φ = row factor)

| s | ρ | h | zeros (levels) | max Φ, all zeros | Φ on the triple | isolated triple |
|---|---|---|---|---|---|---|
| 2.5 | 0.75 | 10⁻³² | 57 (9) | 0.916 | 1.5·10⁻³ | 2.1·10¹⁵ |
| 2.5 | 0.75 | 10⁻⁶⁴ | 69 (11) | 1.147 | 1.5·10⁻⁵ | 2.1·10³¹ |
| 2.5 | 0.75 | 10⁻¹²⁸ | 81 (13) | 1.538 | 1.5·10⁻⁹ | 2.1·10⁶³ |
| 2.5 | 0.75 | 10⁻²⁵⁶ | 99 (16) | 1.029 | 1.5·10⁻¹⁷ | 2.1·10¹²⁷ |
| 2.5 | 0.70 | 10⁻²⁵⁶ | 81 (13) | 0.966 | 5.8·10⁻⁸ | 2.1·10¹²⁷ |
| 2.25 | 0.5 | 10⁻¹²⁸ | 33 (5) | 0.855 | 1.7·10⁻⁹ | 2.2·10³¹ |
| 2.75 | 0.9 | 10⁻⁶⁴ | 189 (31) | 2.445 | 3.7·10⁻⁴ | 1.4·10⁴⁷ |

- The symmetric triple gives the same max Φ (s = 2.5, 10⁻¹²⁸).
- In every row the maximum sits at the outermost level, |t| ≈ 10⁻², not at the triple.
- The rows are bounded by an absolute constant while the triple's diameter falls to 10⁻²⁵⁶. The number of zeros grows like log log(1/h), by 6 per level.

**Controls.**
- Untuned screen, (μ, ν) = (2, 3) (`triple_screens.out`): max Φ = 1.48 and 1.15 at h = 10⁻¹⁶ and 10⁻³², but 3.2·10⁸ at 10⁻⁶⁴.
- The original 7-digit constants (`triple_screens.out`, `threshold.out`): the triple reappears at 10⁻¹²⁸, with Φ between 1.4·10³ and 4·10¹⁰.
  - The innermost screen must cancel to relative accuracy ≈ h^{(β−1) − ρ²β/2}, about h^{0.078} at s = 2.5 and ρ = 0.75.
  - Exact tuning exists by the implicit function theorem around the homogeneous solution [S].
  - Numerically, 60 digits suffice down to 10⁻²⁵⁶.

**Dense background** (`background_check.py` → `background_check.out`). A lattice of spacing 0.05 on 0.04 ≤ |t| ≤ 2.5 (100 zeros) stands in for the real zero density (log T)/2π.
- The hidden cluster (51 zeros at h = 10⁻³², 63 at 10⁻⁶⁴) has max Φ = 0.216 and 0.269.
- The background's max Φ is 0.8293 in both cases. That equals, to 4 digits, the value for the same background around a single zero at 0.
- So the cluster is invisible from outside.

### 3.3 The threshold ρ* = 1/a(s) is sharp (`hp.out`)

The lemma forbids bounded rows whenever d_k shrinks faster than d_{k−1}^{1/a(s)}, that is for ρ < ρ* = 2(β−1)/β. It then predicts growth like B = max_k d_k^{β/2}d_{k−1}^{1−β}.

| s (ρ*) | ρ | h = 10⁻³² | 10⁻⁶⁴ | 10⁻¹²⁸ | 10⁻²⁵⁶ | max Φ / B |
|---|---|---|---|---|---|---|
| 2.5 (0.667) | 0.70 | 1.09 | 1.04 | 1.00 | 0.97 | bounded |
| 2.5 (0.667) | 0.62 | 1.93 | 25.5 | 4.4·10³ | 1.34·10⁸ | 0.146, 0.146, 0.146, 0.147 |
| 2.5 (0.667) | 0.55 | 92.5 | 5.8·10⁴ | 2.3·10¹⁰ | – | 0.147, 0.147, 0.147 |
| 2.25 (0.4) | 0.5 | 0.855 | 0.855 | 0.855 | – | bounded |
| 2.25 (0.4) | 0.3 | 16.8 | 1.7·10³ | 1.7·10⁷ | – | 0.168, 0.168, 0.168 |
| 2.75 (0.857) | 0.9 | 2.11 | 2.45 | – | – | bounded |
| 2.75 (0.857) | 0.8 | 3.72 | 145 | – | – | 0.094, 0.092 |

- Below ρ*, max Φ is a fixed multiple of the lemma's scale B to three digits, over 224 orders of magnitude in h.
- Above ρ*, max Φ stays bounded.
- So for this method the exponent a(s) of §2.3 cannot be improved, and neither can the exp(−T^{c}) shape.

### 3.4 s = 3

At s = 3, a = 1, and the lemma allows only a bounded ratio per level, up to a logarithm.

**Layout** (`s3_screens3.py`).
- Geometric levels: d_k = R₀^k h, with screens ±d_k{1, μ_k, 4} and one tuned μ_k per level.
- Level 1 is tuned so that the odd lift of the triple has zero first moment over C₁.
- Level k ≥ 2 is tuned so that the odd lift of level k−1's anchors (±d_{k−1}) has zero first moment over C_k.
- Newton residuals are ≤ 10⁻³⁸.

| R₀ | L | h | zeros | max Φ | max Φ on inner levels | isolated triple |
|---|---|---|---|---|---|---|
| 10⁵ | 1 | 1.2·10⁻⁷ | 9 | 3386 | – | 3.1·10⁵ |
| 10⁵ | 3 | 1.2·10⁻¹⁷ | 21 | 3386 | 980 | 1.3·10¹⁵ |
| 10⁵ | 6 | 1.3·10⁻³² | 39 | 3386 | 980 | 6.8·10²⁹ |
| 10⁸ | 1 | 1.3·10⁻¹⁰ | 9 | 2.13·10⁶ | – | 2.2·10⁸ |
| 10⁸ | 4 | 1.3·10⁻³⁴ | 27 | 2.13·10⁶ | 5.7·10⁵ | 6.4·10³¹ |

(Full lists in `s3_screens3.out` and `s3_screens3_R1e8.out`.)

- max Φ ≈ R₀/(2.6 ln R₀): the prediction is 3342 and 2.09·10⁶. This is the lemma's s = 3 scale, and it does not grow with L. [Erratum (round 4): true for the maximum, at L ≤ 8 in round 4 and at L ≤ 20 in its referee's runs. Φ of the middle zero grows by a factor c(R₀) per level (round 4 §2.2).]
- The inner μ_k converge to the same value, 2.989359, at every level; the outermost is 2.991233.

**Controls.**
- Untuned (μ = 2) at R₀ = 10⁵ grows by about 30 per level: max Φ = 1.1·10⁵, 3.6·10⁶, 1.2·10⁸ and 4.0·10⁹ for L = 2…5 (`s3_screens.out`, `s3_screens_R1e5.out`).
- Tuning every level to the triple's own source (`s3_screens.py`) hides the triple but not the intermediate levels. At R₀ = 10⁵, max Φ = 3386, 3386, 6864, 4.7·10⁴ and 3.3·10⁵ for L = 1…5. The outer levels converge there to other roots (μ = 3.09 or 5.57). At R₀ = 10³ this is harmless: max Φ = 55.65 for L = 1…5.
- A two-parameter variant (`s3_screens2.py`) gives a singular Newton system: its two conditions coincide at leading order.

**Consequence.** Take R₀ = T^{K′}. Then the rows are ≲ T^{K′}, h = R₀^{−L}, and L ≤ c log T gives h = T^{−cK′ log T}. So the Q^{−C log Q} bound of §2.3 is attained in shape: [N] for L ≤ 6, [S] beyond. [Erratum (round 4): the [S] part is false for this family. With L ≈ c log T levels the middle zero's Φ is superpolynomial in T, so the rows are not ≲ T^{K′}. See the erratum at the top.]

### 3.5 From configurations to a counterexample family [S]

Take Z to be a background of spacing 2π/log T, the real zero density, together with hidden triples at heights T_m → ∞.

**For s < 3**, take:
- h_m = exp(−T_m^{c});
- top scale 1/(10 log T_m);
- L_m ≈ c log T_m/log(1/ρ) levels.

The family has these properties:
- (i) Every Φ is bounded: [N] for the clusters (§3.2) and in the background check. [corrected] (Φ2) does not give this, because it bounds the far field by Φ and not Φ itself.
- (ii) The rows satisfy b_z ≤ C_φ·Φ_z by (Φ3). Summing them needs the lifts to be localised. [corrected] #7921 proves localisation under polynomial separation, which these configurations violate by design, so a new localisation estimate is needed. It is plausible but not proved. At s = 3 it matters more, because the triple's own Φ grows polynomially in the height.
- (iii) Hence the synthetic statement holds for every test, since Σ b_z < ∞ (§1).
- (iv) Relative separation holds. Each zero's nearest and second-nearest neighbours are within a polynomial ratio, because d_{k−1} = d_k^{1/ρ}.
- (v) Zero counting holds: (1/2π)log T + 6L_m + 3 ≤ A₀ log T for c < (A₀ − 1/2π)·log(1/ρ)/6.
- (vi) `LineTripleSep` fails, with triple diameter exp(−T_m^c).

**For s = 3**, take R₀ = T^{K′} and L ≈ c log T. Then h = T^{−cK′ log T} and the rows are ≤ T^{K′}. [Erratum (round 4): replaced by round 4 §6.1, with R₀ = T^{K′} and L_m → ∞ slowly, given the fixed-depth hypothesis FD. Then the triple diameters are ≤ T_m^{−N} for every N. With L ≈ c log T the rows of this family are not ≤ T^{K′}, because the middle zero's Φ is superpolynomial. FD is open. See the erratum at the top.]

**Under GRH-strength counting**, the excess is only O(log T/log log T) zeros. Then take c/log log T in place of c; the diameters stay super-polynomially small.

Status of the steps: (i), (iv), (v) and (vi) hold by construction. (ii) and (iii) are sketched, not proved: they need the localisation estimate in a form uniform over these configurations.

## 4. Arithmetic input (approach 3) [M]

`LineKSep(A)` is the input needed (§2.5). Its status, from memory:
- **Zero counting.**
  - Unconditionally, N(T+1) − N(T) ≪ log(q(|T| + 2)) (Riemann–von Mangoldt; for Dirichlet L-functions, Davenport ch. 16; Iwaniec–Kowalski Prop. 5.7).
  - Under GRH, S(T) ≪ log T/log log T (Littlewood, Selberg).
  - Neither bounds the number of zeros in windows of length T^{−B} by a constant. Fed into §2.3, they give exp(−T^{c}) and exp(−T^{c/log log T}) for s < 3.
- **Zero-density estimates** count zeros off the line (Re s ≥ σ > 1/2). They say nothing about clustering on the line.
- **Pair correlation** (Montgomery, under RH) and the n-level correlations of Rudnick–Sarnak (restricted Fourier support) are averages.
  - They give proportions of simple zeros: Montgomery's 2/3, then Cheer–Goldston, Conrey–Ghosh–Gonek and later work.
  - They give the existence of small and large gaps.
  - They cannot exclude rare tight clusters. [Audit note: this item is checked only in part. Simonič, Trudgian and Turnage-Butterbaugh, arXiv:2010.10675, pp. 1 to 3, survey results on small and large gaps under RH and report that at least 40.75% of the zeros of ζ are simple. Montgomery's 2/3, Cheer–Goldston, Conrey–Ghosh–Gonek and Rudnick–Sarnak were not checked against a source.]
- **Gaps.** No polynomial lower bound for gaps between distinct zeros is known, even under GRH. Even the simplicity of all zeros is open. [Audit note: the first sentence is from memory and not checked against a source. Round 3 §5.3 rewords it as "We know of no result that gives a polynomial lower bound for the gaps between distinct zeros of a Dirichlet L-function, even assuming GRH." For ζ the second sentence is supported by arXiv:2010.10675, p. 3.]
- **Heuristic.** Under GUE statistics `LineKSep(A)` is expected to hold, and so is `LineTripleSep` itself. Both are far out of reach. [Audit note: a density exponent for tight k-clusters and a threshold for the exponent N, stated here from memory, were removed after the memory audit. Neither was checked against a source, and nothing in rounds 1 to 3 uses them.]

So the arithmetic reduction is to a strictly weaker statement than `LineTripleSep`, but still an open one. [Audit note: "open" is from memory and not checked against a source. It means that we know of no result that proves `LineKSep(A)`.]

## 5. Consequences for the Lean plan

- **`blocks_bddAbove_line_mid_iff_linePolySep_rat_iff`.** On this evidence its right side (statement ⇒ `LineTripleSep`) is probably not reachable from the analytic content alone. [corrected] The synthetic configurations of §3 satisfy every consequence the existing proofs extract: A2, the `LineRelPolySep` of `lineMid_between_rat`, and zero counting.
- **Provable replacements:**
  - `LineWeakTripleSep`: diameter ≥ exp(−C·Q^{c}) for s < 3, and ≥ Q^{−C log Q} at s = 3 (§2.3).
  - `statement ∧ LineKSep(A) ⇒ LineTripleSep` (§2.5).
- **Pieces needed for them:**
  - A2′, the Φ form of A2, which needs link (R) (§1). This is the one new analytic piece.
  - The first-moment lemma (§2.1): a Schur complement, one duality and one explicit test function, with no configuration analysis.
  - The chain (§2.3): bookkeeping.
  - A0, zero counting: a classical input.
- **A3 and A3′ of `Frozen.lean`** are false for configurations (`attack.md`). Their true replacement is the first-moment lemma, which is cluster-local, has the exponent of §2.1, and is proved.

## 6. Files (all in `scope_7406_forward/attack_triple/`)

- `lemma_check.py` → `lemma_check.out`: every inequality of the lemma, 144 configurations.
- `screen_hp.py` → `screens_hp.txt`, `screen_hp.out`: the perfect screens to 60 digits.
- `triple_screens.py`: the hidden triples. Outputs:
  - `triple_screens.out`: 7-digit screens and the untuned control;
  - `threshold.out`: 7-digit ρ scan, superseded by `hp.out`;
  - `hp.out`: 60-digit screens, main results and the threshold scan.
- `background_check.py` → `background_check.out`: a hidden triple inside a dense background.
- s = 3:
  - `s3_scan.py`: the one-level condition;
  - `s3_screens.py` → `s3_screens.out`, `s3_screens_R1e5.out`: one parameter per level, tuned to the triple;
  - `s3_screens3.py` → `s3_screens3.out`, `s3_screens3_R1e8.out`: one parameter per level, tuned to the previous level (the main s = 3 result);
  - `s3_screens2.py` → `s3_screens2.out`: two parameters per level; the Newton system is singular.
- `timing.py` and `run_*.sh`: drivers.
- Reused, unmodified: `research_7406_mid/mpconf.py` (Φ via `analyse`), `research_7406_mid/lib.py`, and the screens of `research_7406_mid/run_kappa2.py`.

## 7. Limits

- **Link (R)**, statement ⇒ Φ ≤ CQ^K, is a sketch, backed by the 1% numerical agreement in `research_7406_mid`. The positive results (§2.3–2.5) depend on it. The refutation (§3) does not: it uses only the upper bound (Φ3) and Λ ≤ √k(0)Φ.
- **§3.5**, the assembly into an infinite configuration satisfying the full statement, is a sketch. The numerics cover finite clusters of up to 189 zeros, with or without a background lattice.
- **Exact tuning** at every depth is [S], via the implicit function theorem around the homogeneous screen. The numerics use 60-digit homogeneous constants. These suffice down to 10⁻²⁵⁶; the accuracy needed is about h^{0.08}.
- **s = 3** is shown for at most 6 levels (R₀ = 10⁵) and 4 levels (R₀ = 10⁸).
- **Constants.** The proved constant of the lemma (≈ 0.006 at s = 2.5, n = 3) is about 25 times below the observed 0.147. The chain exponents a(s)^N are qualitative; only their shape is claimed sharp.
- **Synthetic is not arithmetic.** Nothing here decides whether the statement implies `LineTripleSep` for actual Dirichlet L-functions. It shows that a proof needs either arithmetic input as strong as `LineKSep`, or some property of the statement that its rows do not show.
