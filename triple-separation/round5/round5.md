# #7406, s = 3: round 5, the fixed-depth hypothesis FD

**Inputs read.**
- The notes in `triple-separation/`: `README.md`, `round2.md`, `round3/round3.md` (§1 to §4) and `round4/round4.md` in full.
- The referee reports `review_round2.md`, `round3/review_round3.md` (on the items cited) and `round4/review_round4.md` in full.
- The round-4 scripts and outputs in `round4/` and `round4/review/`: `kser.py`, `s3lib.py`, `fix_family.py`, `even_mode.py`, `certify_s3*.py`, `indep_phi.py`, `indep_mid.py`, `even_transfer_scan.sh`, and the `deep_*.out` and `fix_family_*.out` files.

**Rules kept.**
- No web or arXiv search. Nothing from any 2026 proof or formalisation of RH, GRH or ERH was read. No Lean.
- Nothing outside `round5/` was written.
- Every Python run used `nice -n 10 python3 -I` under `timeout`, with at most two processes at a time, each under 20 minutes.

**Markers.**
- **[P]** proved on paper here.
- **[P+C]** proved, with a finite list of inequalities checked in ball arithmetic (python-flint 0.9 `arb`).
- **[S]** sketch, with the gap named.
- **[N]** numerical. Most numbers are ball enclosures for the stated finite configuration. They are rigorous for that configuration but are not part of a proof.
- **[M]** from memory, not checked here.

"Round 4" means `round4/round4.md`, and "the referee" means the author of `round4/review_round4.md`.

**Revision.** [corrected after review] This version applies the corrections of the referee report `review_round5.md`, its errors E1 to E8 (§2) and its corrected sentences (§3), and the wording fix for row B in its §1. Each changed passage is marked [corrected after review]. "review_round5 E1" and so on name that report's items. "The referee" still means the author of `round4/review_round4.md`. No output was regenerated.
- E1. The display of Theorem 1 stated R₀ + 1/D, and its proof gives R₀/D. The display now states R₀/D, and FD is unaffected.
- E2. Lemma C (i) and step 1 of Lemma D now carry the term CD(1 + log 1/D) of the top even terms (T3).
- E3. The (T5) bound for levels a < L now keeps the factor (D/ν)² that it had dropped.
- E4. The D threshold of Lemma 4 for ν = 4 is D ≤ 0.0976. The value 0.053 omitted κ.
- E5. (T7) was not a term of cᵀGc. The sentence that replaces it names the sources of the factor (1 + ℓ).
- E6. Row T now gives the error order O(ℓᵏR₀⁻¹) of Proposition 5, as §4.1 and §9 do.
- E7. This note measures D at the outer edge, and round 4 §6.1 at the top-level scale. §1.1 now states the factor ν between them.
- E8. Step 5 of Theorem 1 reads log(2/h), Lemma D has N ≤ 6, and the round's own scripts call Proposition 5 by its number.

**Status after review** (review_round5 §6). Theorem 1 holds only in its corrected form, Φ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}R₀/D, at [P+C] given (K) [M], Krawczyk and Sylvester [M]. The R₀ + 1/D shape is [N], with a repair route that is [S]. FD for (μ\*, ν\*), (4.6355…, ν\*) and (μ_∞, 4), with a = 2, is [P+C] given (K) [M]. Theorem B at s = 3 is [P+C], given (K) [M], Krawczyk and Sylvester [M], and the round-2/3 items as passed. It was checked by one referee instance, with no human check. A₃ stays open, and the tuned family stays [S].

**Addendum after review: (K) is proved.** The note `k_sector.md` in this folder proves (K) on paper from the Lean subordination formula `besselKernel_eq_integral_heatKernel` alone, with Ω₀ = {|arg z| < π/4, 0 < |z| ≤ 2√2} and C_ρ = 5/32 + 1/(16e) + (3/16) log 2 ≈ 0.3092. It also gives the Cauchy estimates that (T6) of Lemma C uses, with C = C_Tν⁴ and C_T ≈ 2.004, and the bounds on ρ and ρ′ that round 4 Lemma 3.3 uses. So every "(K) [M]" in this note can now be read as (K) [P], and the inputs from memory of Theorem 1, FD and Theorem B at s = 3 are Krawczyk's theorem and Sylvester's criterion. The coordinating instance checked `k_sector.md` line by line. No separate referee instance and no human has checked it.

**Modelled judgements of review_round5.** These are modelled judgements, not results. FD as corrected is correct with probability about 0.9. Theorem B at s = 3 holds given the inherited items with probability about 0.85.

## 0. Results

| # | claim | status |
|---|---|---|
| H | **Hierarchical coordinates.** The coordinates are the cumulative value, dipole and quadrupole of the levels inside each level, plus the moment-free part of each level. The odd part of each level is "dressed" by its screen response to the inner dipole. In these coordinates the s = 3 energy cᵀGc is block diagonal at leading order, with one even and one odd block per level (Lemmas 1 to 3) | **[P]** for the homogeneous kernel, exact algebra (§2, §3) |
| B | **The leading blocks.** The odd block of level n is 2(Γ_o + (4ℓ − p_b)XXᵀ). The top odd block is 2(Γ_o + 4\|λ\|XXᵀ) and the triple's is 2ℓ − p_b/2. [corrected after review] Every interior even block is Jᵀ(−2Γ₂ᵉ)J, in the variables (incoming value, outgoing quadrupole, moment-free part), and it does not depend on ℓ. The triple's block is 8 log 2, and the top block carries an extra 2 for 𝒱_L. The ℓ-weighted even chain −2ℓΣ𝒱_n𝒬_n of round 4 (4.1) couples blocks n and n + 1 with weight 2ℓ/R₀ in normalised units | **[P]** (§3.1 to §3.3) |
| C | **The blocks are positive** for (μ\*, ν\*) and for (μ_∞, 4), uniformly, once ℓ and \|λ\| pass explicit thresholds. These are ℓ ≥ 5.03 and \|λ\| ≥ 5.26 for the perfect screen, and ℓ ≥ 4.07 and \|λ\| ≥ 4.33 for ν = 4. The inputs are Γ_o > 0 on X^⊥, Γ_o + c₀XXᵀ > 0 at c₀ = 2/\|p\|, and −Γ₂ᵉ > 0 on ℝ³ | **[P+C]** (`certify_blocks.py` → `certify_blocks.out`, all PASS), with round 4 (D1) and (S1) for q = 1 at the exact roots |
| U1(a) | **The leading-order pencil.** At fixed L the leading-order normalised Gram is block diagonal and affine in (ℓ, λ). Its determinant is K_e^L·8 log 2·2·(2ℓ − p_b/2)·∏_{n=1}^{L−1}[8 det Γ_o(1 + (4ℓ − p_b)p)]·8 det Γ_o(1 + 4\|λ\|p). This is a nonzero polynomial of degree L in ℓ for every L, and it is positive in the ranges of row C. The even chain enters only at relative order ℓ/R₀, as an explicit term R₀⁻¹(A₁ᵉ + ℓA₂ᵉ) | **[P]** given C (§3.4) |
| T | **The even transfer in closed form.** For a lift seen from outside, the state (q_n, κ_n) evolves by (q_n, κ_n)ᵀ = T(ℓ)(q_{n−1}, κ_{n−1})ᵀ. Here q_n is the cumulative quadrupole, κ_n an accumulated value multiplier, and T(ℓ) = [[a, 2e], [ℓa − 2s_u, b + 2eℓ]]. det T does not depend on ℓ and tr T = a + b + 2eℓ. [corrected after review] In the leading-order one-way model (homogeneous kernel, terms of relative order R₀⁻² dropped), the spectrum of the even transfer is ℓ-independent exactly when e = 0 [P for the model]. That the model gives the transfer of the full problem is [S], supported by 4–5-digit agreement [N]. U3 is answered in the leading-order model. At ν\* the eigenvalues are a = −0.0158547 and b = 0.0317066 | algebra **[P]** in the leading-order one-way model. That it is the transfer of the full problem up to O(ℓᵏR₀⁻¹) is **[S]** + **[N]** (§4) [corrected after review] |
| T′ | [corrected after review] **T reproduces the measured even transfers for R₀ ≥ 10³ to the printed digits, and is 5% low at R₀ = 10².** For ν = 4 it gives 0.84096, 0.97251, 1.10407, 1.36721, 2.4199, 3.73583, 6.36774 at R₀ = 10⁸, 10⁹, 10¹⁰, 10¹², 10²⁰, 10³⁰, 10⁵⁰. The referee measured 0.8410, 0.9725, 1.1041, 1.3672, 2.4199, 3.7358, 6.3677. [corrected after review] The value at 10⁸ is a midpoint value [N] (§4.2). ν\* ± 0.1 agree to 4 digits. The slope 2\|e\| = 0.0571520 is the referee's fitted 0.0571. [corrected after review] The crossing of the leading-order model, det(T(ℓ)+I) = 0, is enclosed in exp(21.2044228858 ± 10⁻¹¹) = 1.6179454·10⁹ ± 40 [P+C]. That it is the R_crit of the full problem is [S]+[N] | comparison **[N]**. The enclosures of e, a, b, det T and of the model crossing are **[P+C]** (`certify_blocks.out` (B6)) [corrected after review] |
| L-C | **Coupling bounds.** In normalised coordinates, A = A_lead + E with \|E_{kk′}\| ≤ C_L(1 + ℓ)R₀^{−\|k−k′\|} between blocks k ≠ k′. The exception is the odd pair (L − 1, L), where the Bessel defect of the top screen gives C_L D²(1 + log 1/D) | **[P]** by enumeration of the terms (§5), constants not explicit, given the kernel expansion (K), which is **[M]** + [N] as in round 4 |
| L-D | **Inverse decay, path counting (U2).** \|(A⁻¹)_{kk′}\| ≤ C_L(1 + ℓ)^{\|k−k′\|}R₀^{−\|k−k′\|}, with blocks L − 1 and L merged in the odd sector. No factor log(1/d) enters through the octupole feed, because the multipole tail coefficients φ_j (j ≥ 3) of x² log\|x\| contain no logarithm | **[P]** given L-C (§6) |
| FD | **Theorem 1.** [corrected after review] For every L there are R_L, D_L, C_L such that, for R₀ ≥ R_L and D ≤ D_L, every zero of Z(R₀, L, D) has Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}·R₀/D. The sharper shape R₀ + 1/D (up to logarithms) is [N]. So FD holds with a = 2, and with any a > 1. This covers the perfect screen (μ\*, ν\*), its inversion image (4.6355…, ν\*), and the untuned ν = 4 screen (μ_∞, 4). FD does not need the value condition e = 0 | **[P+C]**, given (K) [M+N], Krawczyk and Sylvester [M] as in rounds 3 and 4, and round 2's moment lemma at σ = 3/2 (review_round4 §3.1) (§7) |
| B₃ | **Theorem B at s = 3** holds for both screens, by round 4 §6.1 with FD from Theorem 1 | **[P+C]** with the same inputs, plus the round-2/3 items that round 4 §6.1 cites and the referees passed |
| FD-N | **FD in numbers.** max Φ·ℓ/R₀ is 0.3622, 0.3652, 0.3664 for the perfect screen and 0.3913, 0.3950, 0.3965 for ν = 4, at R₀ = 10⁶, 10¹², 10²⁰. These values are the same for L = 2, …, 8. The top-level Φ·D is 0.169, 0.0413, 0.0137 at D = 0.05, 10⁻⁴, 10⁻¹² (perfect screen). The Jacobi-scaled hierarchical Gram has spectrum in [0.356, 1.69] (perfect screen) and [0.446, 1.79] (ν = 4), for L ≤ 3, R₀ from 10⁶ to 10⁹⁶ and D from 10⁻⁴⁰ to 0.05 [corrected after review]. The spectra are for L ≤ 3. L = 4 gives only λ_min, in `check_decay`. Every value agrees with round 4 and the referee where they overlap | **[N]** (§8) |
| tuned | FD for the round-2 tuned ν = 4 family | **[S]**. The proof applies once the tuned μ_k exist for every L with \|μ_k − μ_∞\| ≤ Cℓ/R₀² in the interior. That existence is round 4's Kantorovich sketch K, which has not been carried out (§9) |
| A₃ | Uniform hiding in L for the perfect screen | **Not proved.** Lemma D loses a factor (Cℓ)^distance. T gives the exact leading-order even contraction of 0.0317 per level at e = 0, which is a first step (§9) |

**Bottom line.**
- **FD is proved at every depth L** for the perfect screen (μ\*, ν\*) and for the untuned ν = 4 screen (μ_∞, 4), with a = 2. Any a > 1 works.
  - [corrected after review] The proved bound is Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}·R₀/D (review_round5 E1).
- The status is [P+C]. The computer checks the block-positivity inequalities (B1) to (B5) and round 4's (D1) and (S1).
- [corrected after review] The [M] inputs are those of round 4, the DLMF expansion of xK₁(x), Krawczyk's theorem and Sylvester's criterion, and the extension of (K) to a complex sector-disc for the Cauchy estimates of (T6). Round 4 cross-checked the expansion numerically against the Lean subordination integral, on the real line only.
- The coupling lemma L-C is proved by enumerating the terms, with non-explicit constants. A referee should check it.
- With round 4 §6.1, **Theorem B at s = 3 follows** for both screens, at the same status.
- **The structural point is the choice of scale for the cumulative moments.**
  - The cumulative value of the levels inside level n is measured at the scale of level n + 1. Their cumulative quadrupole is measured at the scale of level n.
  - The indefinite even chain then becomes an O(ℓ/R₀) coupling between adjacent blocks.
  - The leading-order pencil is block diagonal with positive blocks for every L, and its determinant is an explicit nonzero polynomial in ℓ.
  - The O(ℓ) even transfer per level is that coupling multiplied by the scale change R₀.
- [corrected after review] **As a by-product, U3 is answered in the leading-order model.** In the leading-order one-way model (homogeneous kernel, terms of relative order R₀⁻² dropped), the spectrum of the even transfer is ℓ-independent exactly when e = 0 [P for the model]. That the model gives the transfer of the full problem is [S], supported by 4–5-digit agreement [N]. In the model the even transfer is the spectral radius of an explicit 2 × 2 matrix T(ℓ), whose trace has slope 2e in ℓ and whose determinant does not depend on ℓ. T reproduces round 4's and the referee's measured transfers for R₀ ≥ 10³ to the printed digits, and is 5% low at R₀ = 10².

---

## 1. Setting

### 1.1 Notation

- σ = 3/2. The kernel is k(x) = ∫(1 + τ²)^{−3/2} cos(xτ) dτ = 2|x|K₁(|x|), with k(0) = 2 (Lean `besselKernel`). k_{5/2} and k_{7/2} are as in round 4 §1.1.
- κ := γ_E − ½ − log 2. k_hom(x) := 2 + x²(log|x| + κ), and ρ := k − k_hom.
- **(K)** [M, N-checked in round 4 `check_kernel.out`] [Addendum: now [P], see `k_sector.md`]. ρ extends analytically to the sector-disc Ω₀ = {|arg z| < π/4, 0 < |z| ≤ r₀}, with |ρ(z)| ≤ C_ρ|z|⁴(1 + |log|z||). This is the DLMF 10.31.1 series of xK₁(x), the same input as round 4 Lemma 3.3.
- **The family Z = Z(R₀, L, D)**, as in round 4 §5, `fix_family.py` and the referee's `indep_phi.py`:
  - level 0 is the triple h·{−½, 0, ½};
  - level n = 1, …, L is S_n = ±d_n{1, μ, ν}, with d_n = hR₀ⁿ;
  - the outer edge is D = νd_L (round 4 uses D = 0.05).
  - [corrected after review] Round 4 §6.1 uses D for the top-level scale, with D_m = δ/(4ν), hull radius νD_m and h_m = D_mT_m^{−K′L_m}. This note uses D for the outer edge νd_L. The two differ by a factor ν, which C_L and D_L absorb (review_round5 E7).
- ℓ := log R₀ and λ := log d_L + κ < 0.
- Assume R₀ ≥ 8ν. Then |t_q| ≤ |t_p|/8 whenever p lies on a level above q.
- X = (1, μ, ν), w = (X_i²), ψ = (X_i² log X_i), u = (3/2 + log X_i), 1 = (1, 1, 1).
- Γ_o, b₀ and Γ₂ᵉ are those of round 4 (3.3) and (4.2). Put r := Γ_o⁻¹b₀, q := Xᵀr, p := XᵀΓ_o⁻¹X, p_b := b₀ᵀr and e := wᵀ(Γ₂ᵉ)⁻¹1.
- Γ̃ := 2ψ1ᵀ + 2·1ψᵀ − Γ₂ᵉ. On the diagonal, Γ̃(X, X) = (2X)² log(2X).
- For a coefficient vector c on Z, 𝒱_n, 𝔐_n and 𝒬_n are the cumulative value, dipole and quadrupole of levels 0, …, n, as in round 4 §4.1.

### 1.2 Hypotheses on the screen

- **(H1)** q(μ, ν) = 1 exactly.
- **(H2)** Γ_o > 0 on X^⊥. Then Γ_o + cXXᵀ > 0 for all c ≥ some c₀, by the Schur complement of the X-direction. (B5) gives an explicit c₀.
- **(H3)** −Γ₂ᵉ is positive definite on ℝ³. Equivalently, −Γ₂ᵉ > 0 on 1^⊥ and det Γ₂ᵉ < 0. By Courant–Fischer, a symmetric 3 × 3 matrix that is positive on a 2-dimensional subspace has at least two positive eigenvalues. A positive determinant then makes the third positive.

(H1) holds at the certified roots (μ_∞, 4) and (μ\*, ν\*), by round 4 (D1) and (S1). (H2) and (H3) are checked on round 4's boxes in `certify_blocks.out` [P+C]. All entries below are ball enclosures valid on the whole box of radius 10⁻³⁰, which contains the exact root.

| | (μ_∞, 4) | (μ\*, ν\*) |
|---|---|---|
| (B1) det Γ_o | −1389.171453 | −2624.767384 |
| (B2) minors of Γ_o on X^⊥ | 26.68, 160.46 | 1.272, 249.73 |
| (B3) leading minors of −Γ₂ᵉ | 2.7726, 41.956, 214.34 | 2.7726, 2.7811, 262.04 |
| (B4) p, p_b | −0.1155058, −1.0589798 | −0.0951446, −0.9129123 |
| (B5) c₀ = 2/\|p\| and the leading minors of Γ_o + c₀XXᵀ | c₀ = 17.315, minors 14.54, 266.8, 1389.2 | c₀ = 21.021, minors 18.25, 20.92, 2624.8 |
| (B6) e | −0.0285760234284 | 0, enclosed in ±1.8·10⁻²⁷ |

For the second perfect-screen root (4.6355…, ν\*), round 4's (S1), (S2) and (S3) give (H1), (H2) and (H3) in the forms above.

## 2. The energy in hierarchical coordinates

### 2.1 Lemma 1 (exact decomposition) [P]

For every real c on Z,

> cᵀG_hom c = 2𝒱_L² + λ(2𝒱_L𝒬_L − 2𝔐_L²) + 2ℓ Σ_{n<L}(𝔐_n² − 𝒱_n𝒬_n) + Σ_{n=0}^{L} B_n + Σ_{n=1}^{L} (C_n + T_n).

Write X_p := t_p/d_n for p ∈ S_n. The terms are:
- B_n := Σ_{p,q∈S_n} c_pc_q(t_p − t_q)² log(|t_p − t_q|/d_n);
- C_n := 2Σ_{p∈S_n} c_p[t_p² log|X_p|·𝒱_{n−1} − (2t_p log|X_p| + t_p)𝔐_{n−1} + (log|X_p| + 3/2)𝒬_{n−1}];
- T_n := 2Σ_{p∈S_n} c_p Σ_{j≥3} φ_j(t_p)𝒪_{j,n−1}, with φ_j(t) = −2(j − 3)!/(j! t^{j−2}) and 𝒪_{j,n−1} := Σ_{q on levels < n} c_q t_q^j.

*Proof.*
1. Round 4 (4.1), which the referee re-derived, gives the first three terms and the ℒ-term Σ_{p,q} c_pc_q(t_p − t_q)²ℒ_pq.
2. Split the ℒ-term by the higher level n of the pair. Pairs inside S_n give B_n.
3. For p ∈ S_n and q below, the function s ↦ (t_p − s)² log(|t_p − s|/d_n) is real-analytic for |s| < |t_p|, and |t_q| ≤ |t_p|/8.
4. Its Taylor coefficients at s = 0 are t_p² log|X_p|, −(2t_p log|X_p| + t_p), log|X_p| + 3/2, and φ_j(t_p) for j ≥ 3. The last uses (y² log y)‴ = 2/y.
5. Summing over q gives C_n + T_n. The factor 2 counts the two orders of each pair. ∎

### 2.2 Parity and coordinates

G commutes with t ↦ −t. So even and odd coefficient vectors are G-orthogonal, and the lifts split as in round 3 §2.2.

**Even sector** (dimension 3L + 2).
- For n ≥ 1 write c(±d_nX_i) = α_{n,i} and g_n := d_n²α_n ∈ ℝ³.
- For the triple write c(0) = α₀₀ and c(±h/2) = α₀₁, and put g₀ := h²(α₀₀, α₀₁).
- Own moments: V^{(n)} = 2·1ᵀg_n/d_n² and Q^{(n)} = 2wᵀg_n.
- Coordinates:
  - q_n := 𝒬_n for 0 ≤ n ≤ L;
  - v_n := d_{n+1}²𝒱_n for 0 ≤ n < L;
  - V_L := 𝒱_L;
  - ω_n := f̂ᵀg_n for 1 ≤ n ≤ L, where f̂ is the unit vector along 1 × w.
- Let W̃ : ℝ² → ℝ³ be the linear map with 1ᵀW̃(s, t) = s, wᵀW̃(s, t) = t and f̂ᵀW̃(s, t) = 0. Let J(v, q, ω) := W̃(−v/2, q/2) + ωf̂, an invertible linear map of ℝ³. Then, exactly:

> g_n = J(v_{n−1}, q_n, ω_n) + W̃(v_n/(2R₀²), −q_{n−1}/2) for 1 ≤ n < L,
> g_L = J(v_{L−1}, q_L, ω_L) + W̃(d_L²V_L/2, −q_{L−1}/2),
> g₀ = (v₀/R₀² − 4q₀, 2q₀).

- **Normalised even coordinates**: y₀ := q₀/h, y_n := (v_{n−1}, q_n, ω_n)/d_n ∈ ℝ³ for 1 ≤ n ≤ L, and y_V := V_L.
- Even block n is y_n. y_V is added to block L.

The value 𝒱_{n−1} of the levels inside S_n is measured at the scale d_n of S_n. Their quadrupole q_{n−1} is measured at their own scale. This choice makes the leading order block diagonal (§3.4).

**Odd sector** (dimension 3L + 1).
- For n ≥ 1 write c(±d_nX_i) = ±β_{n,i} and z_n := d_nβ_n.
- For the triple write c(±h/2) = ±β₀. Then 𝔐₀ = hβ₀.
- 𝔐_n = 𝔐_{n−1} + 2Xᵀz_n.
- **Dressed coordinates**: z′_n := z_n + (𝔐_{n−1}/2)r. Under (H1), 𝔐_n = 2Xᵀz′_n for n ≥ 1.
- Normalised odd coordinates: y₀ᵒ := 𝔐₀ and y_nᵒ := z′_n. Odd block n is y_nᵒ.

Let Λ be the linear map from the normalised coordinates y to c, and let A := ΛᵀGΛ.

**Coefficient sizes** [P, read off from the formulas above]. A unit vector of block k is supported on levels k − 1, k and k + 1.
- On level k its coefficients are ≤ C/d_k.
- On level k + 1 they are ≤ Cd_k/d_{k+1}² for even vectors (through −q_k/2 in g_{k+1}) and ≤ C/d_{k+1} for odd vectors (through the dressing).
- On level k − 1 they are ≤ C/d_k for even vectors (through v_{k−1}/(2R₀²) in g_{k−1}) and zero for odd vectors.
- In every case they are ≤ C/d_{max(k, a)} on level a.

## 3. The leading blocks

### 3.1 Lemma 2 (odd sector, dressing) [P]

Assume (H1). The odd part of the right side of Lemma 1, without the tails T_n, equals

> (2ℓ − p_b/2)𝔐₀² + Σ_{n=1}^{L−1} 2z′_nᵀ(Γ_o + (4ℓ − p_b)XXᵀ)z′_n + 2z′_Lᵀ(Γ_o + 4|λ|XXᵀ)z′_L.

*Proof.*
1. For odd c the value and the quadrupole vanish.
2. B₀ = 0. The only odd pair of the triple is (h/2, −h/2), at distance h, and log(h/h) = 0.
3. For n ≥ 1, B_n = 2z_nᵀΓ_oz_n by round 4 Lemma 3.3 applied to the pairs (±X, ±Y). Also C_n = 2𝔐_{n−1}b₀ᵀz_n, since 2Σβ(2X log X + X) = −b₀ᵀz/d_n.
4. Substitute z_n = −(𝔐_{n−1}/2)r + z′_n. This gives 2z_nᵀΓ_oz_n + 2𝔐_{n−1}b₀ᵀz_n = 2z′_nᵀΓ_oz′_n − (p_b/2)𝔐_{n−1}².
5. Then 𝔐_n = (1 − q)𝔐_{n−1} + 2Xᵀz′_n = 2Xᵀz′_n.
6. Collect 2ℓ𝔐_n² − (p_b/2)𝔐_n² for n < L, and −2λ𝔐_L² = 2|λ|𝔐_L² at the top. ∎

This is the s = 3 Sherman–Morrison step of round 4 Lemma 3.2, written in the energy. With q = 1 a dressed level transmits none of the inner dipole, so the ℓ-weighted odd chain splits into one term per level.

### 3.2 Lemma 3 (even sector) [P]

The even part of the right side of Lemma 1, without the tails, equals

> B₀ + Σ_{n=1}^{L} (−2/d_n²) g_nᵀΓ₂ᵉg_n + 2V_L² + 2λV_Lq_L − 2ℓ Σ_{n<L} 𝒱_nq_n + Σ_{n=1}^{L} [4(ψᵀg_n)𝒱_n + 4(uᵀg_n)q_{n−1}/d_n²],

with B₀ = −(log 2)g₀₀g₀₁/h² = 8 log 2·q₀²/h² − 2 log 2·v₀q₀/(R₀²h²).

*Proof.*
1. For even c the dipoles vanish.
2. B_n = 2g_nᵀΓ̃g_n/d_n², from the pairs (±X, ±Y). C_n = 4(ψᵀg_n)𝒱_{n−1} + 4(uᵀg_n)𝒬_{n−1}/d_n².
3. Use gᵀΓ̃g = −gᵀΓ₂ᵉg + 4(ψᵀg)(1ᵀg) and 1ᵀg_n = d_n²(𝒱_n − 𝒱_{n−1})/2. Then B_n + 4(ψᵀg_n)𝒱_{n−1} = −2g_nᵀΓ₂ᵉg_n/d_n² + 4(ψᵀg_n)𝒱_n.
4. For the triple, only the pairs (0, ±h/2) have a nonzero logarithm. ∎

**In normalised coordinates.** Put ĝ_n := Jy_n. Then

> g_n/d_n = ĝ_n + W̃(y_{n+1,v}/(2R₀), −y_{n−1,q}/(2R₀)) for n < L,  g_L/d_L = ĝ_L + W̃(d_Ly_V/2, −y_{L−1,q}/(2R₀)),

and the even energy is

> 8 log 2·y₀² + Σ_{n=1}^{L} (−2)(g_n/d_n)ᵀΓ₂ᵉ(g_n/d_n) + 2y_V²
> − (2ℓ/R₀) Σ_{n<L} y_{n+1,v}y_{n,q} + (4/R₀) Σ_{n<L} ψᵀ(g_n/d_n)y_{n+1,v} + (4/R₀) Σ_{n=1}^{L} uᵀ(g_n/d_n)y_{n−1,q} − (2 log 2/R₀)y_{1,v}y₀
> + 2λd_L y_V y_{L,q} + 4d_L ψᵀ(g_L/d_L)y_V.

Each term follows by substituting q_n = d_ny_{n,q}, v_n = d_{n+1}y_{n+1,v} and d_{n+1} = R₀d_n.

### 3.3 Lemma 4 (positivity of the blocks) [P+C]

Assume (H2) and (H3). Define the blocks:
- odd: A₀ᵒ := 2ℓ − p_b/2, A_nᵒ := 2(Γ_o + (4ℓ − p_b)XXᵀ) for 1 ≤ n < L, and A_Lᵒ := 2(Γ_o + 4|λ|XXᵀ);
- even: A₀ᵉ := 8 log 2, A_nᵉ := Jᵀ(−2Γ₂ᵉ)J for 1 ≤ n < L, and A_Lᵉ := Jᵀ(−2Γ₂ᵉ)J ⊕ (2).

If 4ℓ − p_b ≥ c₀ and 4|λ| ≥ c₀, every block is ≥ γ·I, where

> γ := min{2λ_min(Γ_o + c₀XXᵀ), λ_min(Jᵀ(−2Γ₂ᵉ)J), 2, 8 log 2, c₀/2} > 0.

*Proof.*
- For c ≥ c₀, Γ_o + cXXᵀ ≥ Γ_o + c₀XXᵀ > 0, by (B5).
- −Γ₂ᵉ > 0 by (B3), and J is invertible.
- 2ℓ − p_b/2 = (4ℓ − p_b)/2 ≥ c₀/2. ∎

The thresholds (`certify_blocks.out`) are:

| screen | condition on ℓ | condition on \|λ\| | in terms of D |
|---|---|---|---|
| (μ\*, ν\*) | ℓ ≥ (c₀ + p_b)/4 = 5.027 | \|λ\| ≥ c₀/4 = 5.256 | D ≤ 0.064 |
| (μ_∞, 4) | ℓ ≥ 4.065 | \|λ\| ≥ 4.329 | D ≤ 0.0976 [corrected after review] |

The last column uses |λ| = log(ν/D) − κ.

[corrected after review] The ν = 4 entry read D ≤ 0.053, which omits κ = −0.61593. With κ the threshold is D ≤ 0.0976, which review_round5 §6 rounds to 0.098. The old value is conservative, so nothing else changes (review_round5 E4). The ν\* entry 0.064 is right. The exact threshold there is 0.0649.

The positivity of Γ_o on X^⊥ and of −Γ₂ᵉ on 1^⊥ is the CPD-2 property of x² log|x| on the screen's points. The new requirement is that −Γ₂ᵉ is positive on all of ℝ³, which is the condition det Γ₂ᵉ < 0.

### 3.4 The leading-order pencil, and U1(a) [P]

Write A = A_lead + E, where A_lead := ⊕_k (A_kᵉ ⊕ A_kᵒ) collects the blocks of Lemma 4. By Lemmas 2 and 3, A_lead is affine in (ℓ, λ). Using det(Γ_o + cXXᵀ) = det Γ_o(1 + cp),

> det A_lead = K_e^L·8 log 2·2·(2ℓ − p_b/2)·∏_{n=1}^{L−1} 8 det Γ_o(1 + (4ℓ − p_b)p)·8 det Γ_o(1 + 4|λ|p),  with K_e := det Jᵀ(−2Γ₂ᵉ)J.

For every L this is a nonzero polynomial of degree L in ℓ and of degree 1 in λ, in closed form. Each odd factor is positive once c > 1/|p|, because det Γ_o < 0 and 1 + cp < 0.

The even part of A is, by §3.2, an explicit matrix polynomial in ℓ:

> Aᵉ(ℓ) = A₀ᵉ + R₀⁻¹(A₁ᵉ + ℓA₂ᵉ) + R₀⁻²A₃ᵉ + O(D(1 + |λ|)).

- A₀ᵉ is the block diagonal part.
- ℓA₂ᵉ is the chain, with entries −ℓ between y_{n+1,v} and y_{n,q}.
- A₁ᵉ and A₃ᵉ collect the other coupling terms of §3.2.

In these coordinates the indefinite even chain of round 4 (4.1) is an adjacent-block coupling of size ℓ/R₀, outside the leading-order pencil.

The referee's pencil puts 𝒱_n and 𝒬_n on one scale, which makes the chain leading and indefinite. Multiplying 𝒱_n by R₀ (the value as seen from the next level) and 𝒬_n by R₀⁻¹ is a diagonal change of variables. It moves the chain to order ℓ/R₀ and leaves positive blocks. The ℓ-growth of the even transfer returns when the scales are undone, as the product of the coupling ℓ/R₀ and the scale change R₀ (§4).

## 4. The even transfer in closed form (U3)

### 4.1 Proposition 5 [P in the one-way model, S + N for the full problem]

Take a lift created at level m, and outer levels n with m + 2 ≤ n < L. Keep the terms of Lemma 3 at the energy scale 1/d_n² that involve g_n or v_{n−1}. Drop terms of relative order R₀⁻², namely the feedback of outer levels on inner ones and the tails. Stationarity in the variables of level n, together with stationarity of level n − 1, gives

> Γ₂ᵉg_n = q_{n−1}u + κ_{n−1}1,  q_n = q_{n−1} + 2wᵀg_n,  κ_n = κ_{n−1} + ℓq_n − 2ψᵀg_n.

Hence (q_n, κ_n)ᵀ = T(ℓ)(q_{n−1}, κ_{n−1})ᵀ, with

> T(ℓ) = [[a, 2e], [ℓa − 2s_u, b + 2eℓ]],  a := 1 + 2wᵀ(Γ₂ᵉ)⁻¹u,  b := 1 − 2ψᵀ(Γ₂ᵉ)⁻¹1,  s_u := ψᵀ(Γ₂ᵉ)⁻¹u.

*Derivation.*
1. The terms at scale 1/d_n² that contain v_{n−1} or g_n are:
   - −2g_nᵀΓ₂ᵉg_n and 4q_{n−1}uᵀg_n;
   - −2ℓv_{n−1}q_{n−1} and 4(ψᵀg_{n−1})v_{n−1};
   - the part of the energy of level n − 1 that is linear in v_{n−1}, through W̃(v_{n−1}/(2R₀²), ·) in g_{n−1}. This part is (−2Γ₂ᵉg_{n−1} + 2q_{n−2}u)ᵀW̃_s v_{n−1}, where W̃_s := W̃(1, 0).
2. At fixed inner variables, the variables of level n move g_n freely, with v_{n−1} = −2·1ᵀg_n. Stationarity gives Γ₂ᵉg_n = q_{n−1}u + κ_{n−1}1, with κ_{n−1} = ℓq_{n−1} − 2ψᵀg_{n−1} − ¼(−4Γ₂ᵉg_{n−1} + 4q_{n−2}u)ᵀW̃_s.
3. Stationarity of level n − 1 says −4Γ₂ᵉg_{n−1} + 4q_{n−2}u = −4κ_{n−2}1. Since 1ᵀW̃_s = 1, this gives the recursion for κ. It also shows that the choice of W̃ drops out. ∎

**Consequences** [P, algebra on T].
- det T = ab + 4es_u does not depend on ℓ, and tr T = a + b + 2eℓ. [corrected after review] In the leading-order one-way model (homogeneous kernel, terms of relative order R₀⁻² dropped), the spectrum of the even transfer is ℓ-independent exactly when e = 0 [P for the model]. That the model gives the transfer of the full problem is [S], supported by 4–5-digit agreement [N]. This answers the referee's U3 in the leading-order model.
- At e = 0, T is lower triangular. Its eigenvalues are a (the quadrupole mode) and b (the multiplier mode). At ν\*, a = −0.0158547460869 and b = 0.0317065917877. The second is the 0.0317 that round 4 and the referee measured.
- For e ≠ 0 the dominant eigenvalue is tr T − det T/tr T + O(ℓ⁻²) = −2|e|(ℓ − ℓ₀) + O(1/ℓ), with ℓ₀ = (a + b)/(2|e|). At ν = 4, 2|e| = 0.0571520 and ℓ₀ = 3.7125, against the referee's fit c ≈ 0.0571(ℓ − 3.69).
- [corrected after review] In the model the dominant eigenvalue equals −1 where det(T + I) = 0, that is (a + 1)(b + 1) + 2eℓ + 4es_u = 0. At ν = 4, the crossing of the leading-order model, det(T(ℓ)+I) = 0, is enclosed in exp(21.2044228858 ± 10⁻¹¹) = 1.6179454·10⁹ ± 40 [P+C, (B6)]. That it is the R_crit of the full problem is [S]+[N]. The referee interpolated 1.6·10⁹.

**What is not proved.** The statement that the transfer of the full problem equals the spectral radius of T(ℓ) up to O(ℓᵏR₀⁻¹) is not written out [S]. Lemmas C and D bound the neglected terms. Theorem 1 does not use Proposition 5.

### 4.2 Checks [N]

**On exact lifts** (`check_even_response.out`: middle zero, exact Bessel kernel, 150-digit screens):
- On interior levels the part of Γ₂ᵉg_n − q_{n−1}u off the direction 1 is ≤ 2.5·10⁻²² (relative) at R₀ = 10¹².
- On interior levels the κ-recursion holds to relative error ≤ 1.1·10⁻²¹ at R₀ = 10¹² and ≤ 2.7·10⁻⁴⁰ at R₀ = 10³⁰.
- On the top level both are about 5·10⁻⁴, the Bessel defect at D = 0.05.
- At ν\* the ratio q_n/q_{n−1} is −0.015854746 on every interior level, which is a.

**Against round 4 and the referee** (`leading_model.out`). For ν = 4:

| R₀ | 10² | 10³ | 10⁴ | 10⁵ | 10⁸ | 10⁹ | 10¹⁰ | 10¹² | 10²⁰ | 10³⁰ | 10⁵⁰ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| measured | 0.0594 | 0.185 | 0.315 | 0.447 | 0.8410 | 0.9725 | 1.1041 | 1.3672 | 2.4199 | 3.7358 | 6.3677 |
| ρ(T(ℓ)) | 0.0564 | 0.1843 | 0.3152 | 0.4465 | 0.84096 | 0.97251 | 1.10407 | 1.36721 | 2.41990 | 3.73583 | 6.36774 |

- The measured values at 10² to 10⁵ are round 4's profile ratios. The others are the referee's 18-level ratios (`deep_*.out`).
- [corrected after review] The quoted 0.8410 comes from `deep_nu4_1e8_L16.out`, whose balls blew up (relative radius 10⁹⁹). It is a midpoint value [N], not an enclosure. The 10⁹ and 10¹⁰ values are confirmed by the referee's `_p13` runs, which have radius 0.
- The gap at R₀ = 10² is the expected R₀⁻¹ correction.

Near ν\* (each cell: measured, then ρ(T)):

| R₀ | 10⁴ | 10¹² | 10²⁰ | 10³⁰ |
|---|---|---|---|---|
| ν\* | 0.0316, 0.031707 | 0.0316, 0.031707 | 0.0316, 0.031707 | 0.0316, 0.031707 |
| ν\* + 0.1 | 0.0378, 0.03785 | 0.0626, 0.06262 | 0.0902, 0.09020 | 0.1262, 0.12616 |
| ν\* − 0.1 | not converged, 0.0262 | 0.0370, 0.03700 | 0.0620, 0.06201 | 0.0972, 0.09717 |

The measured values are the referee's `even_transfer_scan.out`, the last ratio at L = 10. At ν\* the alternation has not fully settled there, so 0.0316 means 0.0316 ± 0.0002.

## 5. Lemma C (coupling bounds) [P, given (K), constants not explicit]

Assume (H1) and fix L. There are C, R and D′ > 0, depending on μ, ν and L, such that for R₀ ≥ R and D ≤ D′ we have A = A_lead + E with:
- (i) inside block k: |E| ≤ C(1 + ℓ)R₀⁻¹ + CD(1 + log(1/D)) [corrected after review];
- (ii) between blocks k ≠ k′: |E| ≤ C(1 + ℓ)R₀^{−|k−k′|};
- (iii) for the odd pair (L − 1, L), as an exception: |E| ≤ C(1 + ℓ)R₀⁻¹ + CD²(1 + log(1/D)).

[corrected after review] (i) read CD²(1 + log(1/D)). The top even terms (T3) lie inside block L and are of size D(1 + log 1/D), for example 2λd_L·y_V·y_{L,q} (review_round5 E2).

*Proof, by listing all terms.* Every term of cᵀGc is either in A_lead or in one of (T1) to (T6) [corrected after review]. The coefficient sizes of §2.2 are used throughout.

- **(T1) Even shifts.** In (−2)(g_n/d_n)ᵀΓ₂ᵉ(g_n/d_n), the shifts W̃(y_{n+1,v}/(2R₀), −y_{n−1,q}/(2R₀)) give couplings of size R₀⁻¹ between block n and blocks n ± 1, and of size R₀⁻² between n − 1 and n + 1. In B₀ the shift gives (2 log 2/R₀)y_{1,v}y₀.
- **(T2) Explicit even couplings** from §3.2: (2ℓ/R₀)y_{n+1,v}y_{n,q}, (4/R₀)ψᵀ(g_n/d_n)y_{n+1,v} and (4/R₀)uᵀ(g_n/d_n)y_{n−1,q}. All are between adjacent blocks and of size ≤ C(1 + ℓ)R₀⁻¹.
- **(T3) Top even terms**: 2λd_L y_V y_{L,q}, 4d_Lψᵀ(g_L/d_L)y_V, and the shift d_Ly_V/2 in g_L. All lie inside block L and are ≤ CD(1 + log(1/D)).
- **(T4) Multipole tails T_n.**
  - By parity, only odd j ≥ 3 occur in the odd sector and only even j ≥ 4 in the even sector.
  - Take a unit vector b′ of block k′ on level a and a unit vector b of block k on a level i < a. Then |φ_j(t_p)| ≤ d_a^{2−j}, |b′_p| ≤ C/d_a and |𝒪_j(b)| ≤ C(νd_i)^j/d_i. So the tail is ≤ Cν(νd_i/d_a)^{j₀−1}.
  - That is ≤ CR₀^{−2(a−i)} in the odd sector (j₀ = 3) and ≤ CR₀^{−3(a−i)} in the even sector (j₀ = 4).
  - In the odd sector a ∈ {k′, k′ + 1} and i ∈ {k, k + 1}, so |k − k′| ≤ (a − i) + 1 ≤ 2(a − i).
  - In the even sector |k − k′| ≤ (a − i) + 2 ≤ 3(a − i).
  - So the tails are ≤ CR₀^{−|k−k′|}.
  - The φ_j contain no logarithm. This answers U2's worry about a factor log(1/d) entering through the octupole feed.
- **(T5) Bessel, same level.** By (K), |ρ(d_a(X − Y))| ≤ Cd_a⁴(1 + log(1/d_a)). So for unit vectors touching level a the contribution is ≤ Cd_a²(1 + log(1/d_a)).
  - For a < L, d_a ≤ DR₀⁻¹/ν. [corrected after review] Since x² log(1/x) is increasing for small x, the contribution is ≤ C(D/ν)²R₀⁻²(1 + log(ν/D) + ℓ) ≤ C′(1 + ℓ)R₀⁻². The bound first given, CR₀⁻²(1 + log(1/D) + Lℓ), dropped the factor (D/ν)² and is not ≤ C(1 + ℓ)R₀⁻² uniformly in D (review_round5 E3). It involves blocks at distance ≤ 2.
  - For a = L the contribution is:
    - ≤ CD²(1 + log(1/D)) inside block L;
    - ≤ CR₀⁻¹D²(1 + log(1/D)) between even blocks L − 1 and L, through one even shift;
    - ≤ CD²(1 + log(1/D)) between odd blocks L − 1 and L, through the dressing. This is exception (iii).
- **(T6) Bessel, cross-level.**
  - The disc of radius |t_p|/2 about t_p > 0 lies in the sector of (K). Cauchy's estimate gives |ρ^{(j)}(t_p)/j!| ≤ Cd_a⁴(1 + log(1/d_a))(2/d_a)^j.
  - Expand ρ(t_p − s) at s = 0. The series converges for |s| ≤ |t_p|/8.
  - The terms j = 0, 1, 2 pair with the cumulative moments 𝒱_{a−1} (block a), 𝔐_{a−1} (block a − 1) and 𝒬_{a−1} (block a − 1). They contribute ≤ Cd_a²(1 + log(1/d_a)), ≤ Cd_a²(1 + log(1/d_a)) and ≤ CR₀⁻¹d_a²(1 + log(1/d_a)) respectively.
  - The tail j ≥ 3 is bounded like (T4), times d_a²(1 + log(1/d_a)).
  - At a = L the odd term j = 1 is the Bessel defect 1 − Y₁₁ = O(d²) of round 4 (3.3), as re-derived by the referee. It is again exception (iii).
- [corrected after review] The factor (1+ℓ) in (ii) comes only from the chain (T2) and from log(1/d_a) ≤ log(1/D) + Lℓ in (T5)–(T6). This replaces an item (T7) on ℓ-weights, which was not a term of cᵀGc (review_round5 E5).

All other terms of Lemma 1 lie in A_lead. ∎

The list is complete, but no constant was computed. The [M] input is (K) on the complex sector-disc. Round 4 used (K) on the real line and cross-checked it there against the Lean subordination integral to 10⁻³³ (`round4/check_kernel.out`).

**Numerical check [N]** (`explore_A.out`, Jacobi scaling, exponents between R₀ = 10¹² and 10²⁴):
- In dressed coordinates every inter-block entry has R₀-exponent −1, −2, −3 or −4, in the predicted pattern. Even adjacent couplings go like R₀⁻¹, odd couplings like R₀⁻², and even entries two blocks apart like R₀⁻² or R₀⁻³ [corrected after review]. The shift–shift term of (T1) is R₀⁻², and Q0–V1 has exponent −2 in `explore_A.out`.
- Without dressing (first table of `explore_A.out`), the odd entries M_{n−1}–M_n have exponent 0. That is the dipole chain which the dressing removes.
- After dressing, the only inter-block odd entries that do not decay with R₀ are those between M_{L−1} and level L. They are of size 2·10⁻⁷ at D = 0.05, which is exception (iii).

## 6. Lemma D (inverse decay, path counting) [P, given Lemmas C and 4]

Assume (H1) to (H3) and fix L. There are R_L, D_L and C_L such that, for R₀ ≥ R_L and D ≤ D_L, A is invertible with ‖A⁻¹‖ ≤ C_L. Moreover, for entries i ∈ block k and j ∈ block k′,

> |(A⁻¹)_{ij}| ≤ C_L(1 + ℓ)^{|k−k′|}R₀^{−|k−k′|_*}.

Here |k − k′|_* = |k − k′| in the even sector. In the odd sector it is the distance after blocks L − 1 and L are merged.

*Proof.*
1. Let Â be A_lead plus the within-block part of E, with the odd blocks L − 1 and L merged. By Lemma 4 and Lemma C (i), (iii), Â ≥ (γ/2)I as soon as C(1 + ℓ)R₀⁻¹ + CD(1 + log(1/D)) ≤ γ/4 [corrected after review]. This read CD²(1 + log(1/D)) (review_round5 E2). Then ‖Â⁻¹‖ ≤ 2/γ.
2. The remainder E′ := A − Â has no entries inside a (merged) block. By Lemma C (ii), |E′_{kk′}| ≤ C(1 + ℓ)R₀^{−|k−k′|_*}.
3. Expand A⁻¹ = Σ_{s≥0} (−Â⁻¹E′)^sÂ⁻¹.
   - The (k, k′) block entry of the s-th term is a sum over block paths k = k₀, k₁, …, k_s = k′ with k_i ≠ k_{i+1}.
   - Each path contributes at most (2C(1 + ℓ)N/γ)^s R₀^{−Σ|k_i − k_{i+1}|_*}, where N ≤ 6 is the largest block size in each sector [corrected after review]. This read N ≤ 7 (review_round5 E8).
   - Every step has length ≥ 1, so Σ|k_i − k_{i+1}|_* ≥ max(s, |k − k′|_*).
   - There are at most (L + 1)^s paths.
4. Put M := 2C(1 + ℓ)N(L + 1)/γ. The s-th term is ≤ (2/γ)M^sR₀^{−max(s, |k−k′|_*)}.
   - Suppose R₀ ≥ 2M.
   - The terms with s ≤ |k − k′|_* sum to ≤ (2/γ)(|k − k′| + 1)M^{|k−k′|}R₀^{−|k−k′|_*}.
   - The terms with s > |k − k′|_* sum to ≤ (4/γ)(M/R₀)^{|k−k′|_*}. ∎

R₀ ≥ 2M holds for R₀ ≥ R_L, because M is linear in ℓ = log R₀. D_L is set by the top even terms (T3), the Bessel terms and the condition |λ| ≥ c₀/4 [corrected after review]. (T3) enters through step 1 (review_round5 E2).

**About U2.** In round 4's port form, the inner cluster enters each level through the factor 1/(1 − m₁₁X₁₁) ≈ (log(1/d_in) − κ)/ℓ. That factor appears when the whole inner cluster is Schur-complemented into one compliance. Here the inner levels stay separate blocks:
- each block has its own stiffness 2ℓ𝔐_n²;
- only the top block carries the absolute depth, through |λ|;
- the path count of step 3 carries no depth factor;
- the only logarithms of absolute scales sit in Bessel terms multiplied by d², which are tiny.

This agrees with round 4 §2.1, where the odd two-level factor is the same at every depth.

**Numerical check [N]** (`check_decay.out`, `check_decay_hp.out`, L = 4).
- The quantity log₁₀(max|(A⁻¹)_{block k, block k′}|·R₀^{|k−k′|}) stays between −3.7 and 3.4 for every pair outside the top edge. This holds for R₀ = 10⁸, 10¹⁶, 10³² and D = 0.05, 10⁻⁸, on both screens.
- At distance 1 it grows by about 0.3 per doubling of ℓ, which is the factor (1 + ℓ).
- The top-edge entries scale exactly like D². From D = 0.05 to D = 10⁻⁸ they drop by 10^{13.4}, the ratio of the two values of d_L².
- With round 4's 60-digit screens a floor near 10⁻⁶² appears at R₀ = 10³². It is the screen defect |1 − q| ≈ 10⁻⁶⁰, which is the referee's U4. The floor disappears with the 150-digit screens of `hp_screens.py`.

## 7. From the lift to Φ, and Theorem 1

### 7.1 Lemma E [P]

Let ζ be a zero of a finite configuration contained in [−1, 1], with lift coefficients c. Put 𝒱 = Σc_i, 𝔐 = Σc_it_i and N_ζ := ‖ℓ_ζ‖_{σ−1}. Then

> Φ_ζ ≤ √3·N_ζ,  N_ζ ≤ (4/3)^{1/2}|𝒱| + (2/3)^{1/2}|𝔐| + √2 Σ_i |c_i| t_i²(log(1/|t_i|) + 7/3)^{1/2}.

*Proof.*
1. The first inequality is round 3 (1.1), the moment lemma of round 2 §1.2, at σ = 3/2. review_round4 §3.1 checked that it holds at σ = 3/2.
2. By duality (round 3 Lemma 4.5, step 1), N_ζ = sup |Σc_if(t_i)| over ‖f‖_{5/2} ≤ 1.
3. For such f, |f(0)|² ≤ k_{5/2}(0) = 4/3 and |f′(0)|² ≤ k(0) − k_{5/2}(0) = 2/3.
4. Also |f′(x) − f′(y)|² ≤ 2(k(0) − k(x − y)) (round 3 Lemma 4.5, step 3).
5. **Log-Hölder bound.** For 0 < δ ≤ 1, k(0) − k(δ) = ∫(1 − cos δτ)(1 + τ²)^{−3/2} dτ.
   - On |τ| ≤ 1/δ, use 1 − cos δτ ≤ δ²τ²/2 and τ²(1 + τ²)^{−3/2} ≤ min(τ², 1/τ). This part is ≤ δ²(1/3 + log(1/δ)).
   - On |τ| > 1/δ, use 1 − cos ≤ 2. This part is ≤ 2δ².
   - So k(0) − k(δ) ≤ δ²(log(1/δ) + 7/3).
6. The function s ↦ s²(log(1/s) + 7/3) increases on (0, 1]. Write Σc_if(t_i) = 𝒱f(0) + 𝔐f′(0) + Σc_i∫₀^{t_i}(f′ − f′(0)) and apply steps 3 to 5. ∎

This is round 4 §6.3 step 5, with an explicit constant. It costs a factor (log(2/h))^{1/2} ≤ (log(ν/D) + Lℓ + 3)^{1/2} [corrected after review], which is harmless at fixed L, as the referee noted.

### 7.2 Theorem 1 (FD) [P+C, given (K)]

Let (μ, ν) satisfy (H1), (H2) and (H3). Examples are (μ\*, ν\*), (4.6355…, ν\*) and (μ_∞, 4). For every L ≥ 1 there are R_L, D_L and C_L such that, for R₀ ≥ R_L and D ≤ D_L, every zero ζ of Z(R₀, L, D) satisfies

> Φ_ζ ≤ C_L(1 + ℓ)^{L+2}(1 + log(1/D))^{1/2}·R₀/D.

[corrected after review] The display read (R₀ + 1/D) in place of R₀/D. The proof gives only R₀/D (review_round5 E1). The sharper shape R₀ + 1/D (up to logarithms) is [N].

In particular FD (round 4 §6.1) holds with a = 2, and with any a > 1.

*Proof.* Let ζ lie on level m. Treat the even and odd parts of e_ζ separately. In normalised coordinates the lift is y = A⁻¹Λᵀe_ζ.

1. **Sources.** By the coefficient sizes of §2.2:
   - even: |Λᵀe_ζ| ≤ C/d_m on block m, ≤ C/(R₀d_m) on blocks m ± 1, and zero elsewhere;
   - odd: |Λᵀe_ζ| ≤ C/d_m on block m − 1 (through the dressing) and on block m, and zero elsewhere.
2. **Lemma D.** For k ≥ m:
   - even: |y_kᵉ| ≤ C_L(1 + ℓ)^{k−m}R₀^{−(k−m)}/d_m = C_L(1 + ℓ)^{k−m}/d_k;
   - odd: |y_kᵒ| ≤ C_L(1 + ℓ)^{k−m+1}R₀^{−(k−m)}/d_m for k ≤ L − 1, and |y_Lᵒ| ≤ C_L(1 + ℓ)^{L−m+1}R₀^{−(L−1−m)}/d_m, because the top is merged.

   For k < m the same bounds hold with R₀^{−(m−k)}, which is smaller. If m ∈ {L − 1, L}, the odd source sits in the merged top block and |y| ≤ C/d_m there.
3. **Level coefficients.** Put H_n := d_n² max_{i∈S_n} |c_i|.
   - **Even.** Level n receives d_n·O(|y_nᵉ|) from block n, d_{n−1}·O(|y_{n−1}ᵉ|) from block n − 1 through the q-shift, and (d_n/R₀)·O(|y_{n+1}ᵉ|) from block n + 1. Each is ≤ C_L(1 + ℓ)^L.
   - **Odd.** H_n = d_n|z_n| ≤ Cd_n(|y_{n−1}ᵒ| + |y_nᵒ|).
     - For n ≤ L − 1, d_n|y_{n−1}ᵒ| ≤ C_L(1 + ℓ)^{L+1}R₀ (since d_n = R₀d_{n−1}) and d_n|y_nᵒ| ≤ C_L(1 + ℓ)^{L+1}.
     - For n = L both terms are ≤ C_L(1 + ℓ)^{L+1}R₀.
     - This R₀ is the bump of round 4. It appears at most once in each bound, because the dressing of level n involves only 𝔐_{n−1}, whose size Lemma D controls.
   - So H_n ≤ C_L(1 + ℓ)^{L+1}R₀ for every n.
4. **Top moments.**
   - 𝔐_L = 2Xᵀz′_L, so |𝔐_L| ≤ C|y_Lᵒ| ≤ C_L(1 + ℓ)^{L+1}R₀/d_L.
   - y_V lies in even block L, so |𝒱_L| = |y_V| ≤ C_L(1 + ℓ)^L/d_L.
5. **Lemma E.** Σ_i|c_i|t_i² ≤ 6ν² Σ_n H_n, and log(1/|t_i|) ≤ log(2/h) = log(2ν/D) + Lℓ, since the smallest |t_i| is h/2 [corrected after review]. This read log(1/h) (review_round5 E8). With d_L = D/ν,

   > Φ_ζ ≤ C_L(1 + ℓ)^{L+1}[R₀/D + 1/D + R₀(1 + log(1/D) + Lℓ)^{1/2}],

   [corrected after review] For R₀ ≥ 1 and D ≤ 1 the bracket is ≤ C_L(1 + ℓ)(1 + log(1/D))^{1/2}R₀/D, which gives the claim. The term R₀/D comes from 𝔐_L in step 4. Odd blocks L − 1 and L are merged, so the top block inherits the scale of block L − 1. R₀/D is not bounded by (R₀ + 1/D) times logarithms. At D = 1/R₀ it is R₀², while R₀ + 1/D = 2R₀ (review_round5 E1).
6. **FD.** For R₀ ≥ 1 and D ≤ 1, (1 + ℓ)^{L+2} ≤ C_LR₀ and (1 + log(1/D))^{1/2} ≤ C/D. So Φ_ζ ≤ C′_L(R₀/D)² [corrected after review]. The step R₀ + 1/D ≤ 2R₀/D is no longer used. ∎

**Remarks.**
- [corrected after review] Up to logarithms the proved bound is R₀/D. The numerics show max(R₀/(2.7ℓ), c/(D log 1/D)) [N]. The first term is the triple's bump. The second is Theorem A's top-scale law D^{1−β} at β = 2. Both appear in the numbers of §8.
- [corrected after review] In review_round5's run in this note's coordinates, 𝔐_L of a level-(L − 1) zero is 5.34·10⁴, against R₀/d_L = 1.3·10¹⁴ (R₀ = 10¹², D = 0.05) [N]. This matches `explore_scaling.out`.
- [corrected after review] **A plausible repair [S], not checked** (review_round5 E1). Do not merge the top pair. Give the top hop the weight CD²(1 + log 1/D) of exception (iii) in the path count. That would give |𝔐_L| ≲ (1+ℓ)^L(R₀D log(1/D) + 1)/d_L, hence R₀ + 1/D up to logarithms.
- The value condition e = 0 is not used. The even transfer enters only through (1 + ℓ)^L, which is harmless at fixed L. That is why FD holds for the ν = 4 screen even though its uniform hiding fails (round 4 claim F2).
- The only computer checks are (B1) to (B5) and q = 1 at the exact root (round 4 (D1) or (S1)).

### 7.3 Corollary: Theorem B at s = 3

Round 4 §6.1 proves Theorem B₃ given FD, and review_round4 found that reduction to hold [P given FD]. Every round-2/3 item it cites holds at σ = 3/2. With Theorem 1, Theorem B₃ therefore holds for the perfect screen and for the untuned ν = 4 screen. The constants R_L, D_L and C_L may be non-explicit, because round 4 §6.1 chooses L_m from them.

Status: [P+C]. It rests on (K) [M+N], Krawczyk and Sylvester [M], Lemma C (enumeration, constants not explicit), and the round-2/3 items as passed by their referees.

## 8. Numerical checks [N]

### 8.1 Conditioning of the hierarchical Gram

Source: `explore_jacobi.out` (undressed coordinates, Jacobi scaling).

| screen | L | R₀ | D | spectrum |
|---|---|---|---|---|
| (μ\*, ν\*) | 1, 2, 3 | 10⁶, 10¹², 10²⁴, 10⁴⁸ | 0.05 | [0.3563, 1.6861] in every case |
| (μ\*, ν\*) | 3 | 10⁶, 10²⁴, 10⁹⁶ | 0.05 | [0.3563, 1.6861] |
| (μ\*, ν\*) | 3 | 10¹² | 10⁻¹², 10⁻⁴⁰ | [0.3564, 1.6844] |
| (μ_∞, 4) | 3 | 10⁶, 10²⁴, 10⁹⁶ | 0.05 | [0.4463, 1.7940], [0.4510, 1.7311], [0.4510, 1.7311] |
| (μ_∞, 4) | 3 | 10¹² | 10⁻¹² | [0.4538, 1.7250] |

- The eigenvalues come in near-triples, one member per level, as block diagonality predicts.
- The Jacobi-scaled even block Jᵀ(−2Γ₂ᵉ)J of Lemma 3 has eigenvalues 0.356371, 0.959192, 1.68444 at the perfect screen and 0.453818, 0.821185, 1.72500 at ν = 4 (`even_block_check.out`). These are the ℓ-independent triplets of the numerical spectra.
- The ℓ-dependence of the spectrum is in the odd blocks, through the weight 4ℓ − p_b. For example, an eigenvalue moves from 0.588 at 10⁶ to 0.626 at 10⁹⁶.

The conditioning is uniform in R₀, D and L over this range, while Φ of the middle zero grows like 1.37^L at ν = 4, R₀ = 10¹². The two are consistent. The inter-block entries are of size ℓ/R₀ and the scale changes are R₀, and their product is the transfer of §4.

### 8.2 FD in numbers

Source: `fd_numerics.out` (exact Bessel kernel, ball arithmetic).

| screen | D | R₀ | max Φ·ℓ/R₀, at L = 1 and at L = 2, 3, 4, 6, 8 | top-level Φ·D |
|---|---|---|---|---|
| (μ\*, ν\*) | 0.05 | 10⁶ | 0.362226, then 0.362228 for all | 0.169287 |
| (μ\*, ν\*) | 0.05 | 10¹² | 0.365193, then 0.365195 for all | 0.169296 |
| (μ\*, ν\*) | 0.05 | 10²⁰ | 0.366394, then 0.366396 for all | 0.169300 |
| (μ\*, ν\*) | 10⁻⁴ | 10⁶, 10¹² | 0.362228, 0.365195 | 0.041314 |
| (μ\*, ν\*) | 10⁻¹² | 10¹² | 0.377494 (top level) | 0.013662 |
| (μ_∞, 4) | 0.05 | 10⁶ | 0.391251, then 0.391259 for all | 0.235674 |
| (μ_∞, 4) | 0.05 | 10¹² | 0.394963, then 0.394972 for all | 0.235674 |
| (μ_∞, 4) | 0.05 | 10²⁰ | 0.396468, then 0.396477 for all | 0.235674 |
| (μ_∞, 4) | 10⁻¹² | 10¹² | 0.601083 (top level) | 0.021754 |

- **Shape.** max Φ is max(R₀/(2.7ℓ), c/(D log(1/D))). At D = 10⁻¹² and R₀ = 10⁶ the top level wins, with Φ = 1.37·10¹⁰ against a triple bump of 2.6·10⁴. [corrected after review] This is the shape R₀ + 1/D up to logarithms [N]. Theorem 1 proves R₀/D.
- **Top level.** The top-level Φ·D falls like 1/log(1/D) (0.169, 0.0413, 0.0137). This is the effect of the top dipole stiffness 2|λ|𝔐_L².
- **Middle zero at ν = 4.** At R₀ = 10²⁰, Φ of the middle zero is 26.5, 69.5, 170.2, 412.7, 2417.9 and 14158.9 for L = 1, 2, 3, 4, 6, 8. The ratio tends to 2.42 = ρ(T(log 10²⁰)). At fixed L this is (Cℓ)^L, so FD holds although uniform hiding fails.
- **Agreement with earlier runs:**
  - perfect screen at R₀ = 10¹²: max Φ = 1.3216856·10¹⁰ and Φ(middle) = 14.417302, as in round 4 `fix_family_star.out` and the referee's runs;
  - ν = 4 at R₀ = 10¹²: max Φ = 1.4294508·10¹⁰, and Φ(middle) = 15.920395, 26.949106, 40.125209, 57.114367, 110.10242, 207.56339 for L = 1, 2, 3, 4, 6, 8. These match round 4 `even_mode_1e12_inf.out` (L ≤ 7) and the referee's 207.563387 at L = 8.

### 8.3 What the lift looks like

Source: `explore_scaling.out`.
- **End zero, R₀ = 10¹², L = 3.** The scaled coefficients d_n² max|c| on levels 1, 2, 3 are:
  - 1.54·10¹⁰ on level 1, the bump, ≈ 0.42R₀/ℓ;
  - 0.135 on level 2;
  - 2.5·10⁴ ≈ 1.9·10⁻⁵R₀/ℓ² on level 3, the bump re-created two levels later by the octupole of the dressed level.
  - The last is round 4's "R₀ at odd distances". In the proof it is the term d_n|y_{n−1}ᵒ| of step 3, where |y_{n−1}ᵒ| has size R₀⁻²/d_m because of the R₀⁻² octupole coupling of Lemma C.
- **Middle zero.** The cumulative value of the levels inside level n + 1 is of order 1/d_{n+1}², and smaller than the natural 1/d_n²: d_{n+1}²𝒱_n = −19, −0.29, −0.014 for n = 0, 1, 2. This is the scale choice of §2.2.

## 9. Limits and open points

1. **Lemma C** is proved by an enumeration with non-explicit constants. Each term is listed with its order, and the orders are confirmed numerically (§5, `explore_A.out`), but no constant was computed. A referee should check this step first. [corrected after review] review_round5 found the enumeration complete, with the corrections E2, E3 and E5, and asks for a full term-by-term write-up. Explicit constants would give explicit R_L and D_L, which round 4 §6.1 does not need.
2. **(K)** on the complex sector-disc is [M]. Round 4 used the same expansion on the real line, as [M] + [N]. A proof from the subordination formula, as round 3 K1 does for σ < 3/2, was not written. [Addendum: it is now written, in `k_sector.md`, with explicit constants.]
3. **Proposition 5** (the closed-form even transfer) is exact algebra in the one-way leading-order model and agrees with exact lifts to 10⁻²¹. The statement that the true transfer is ρ(T(ℓ)) + O(ℓᵏR₀⁻¹) is [S]. Theorem 1 does not use it.
4. **The tuned round-2 family** is [S].
   - Theorem 1 needs q = 1 at every interior level up to O(ℓR₀⁻²). Through the merged top block it allows an O(1) defect at the top level.
   - So it applies once the tuned μ_k exist for every L with |μ_k − μ_∞| ≤ Cℓ/R₀² in the interior. That existence is round 4's Kantorovich sketch K. Round 4 §3.5 gives this size of deviation numerically.
   - The untuned screen (μ_∞, 4) already gives Theorem B₃.
5. **A₃ is not proved.** Lemma D loses (Cℓ)^distance, so it cannot give uniformity in L. Three pieces are now in place:
   - the conditioning of A is uniform in L numerically (§8.1);
   - at e = 0 the exact leading-order even transfer is the triangular T, with eigenvalues −0.0159 and 0.0317;
   - after dressing, the odd blocks decouple.

   A proof of A₃ would sum the Neumann series of Lemma D along the exact transfer T instead of bounding each hop. It would also need log-Hölder weights for each level in place of Lemma E's √(Lℓ) loss, as the referee pointed out.
6. **Screen digits.** Numerics at R₀ ≥ 10³⁰ need the 150-digit screens of `hp_screens.py`, which have |1 − q| ≈ 10⁻¹⁵² and |e| ≈ 10⁻¹⁵¹. This is the referee's U4. The proof uses the exact roots.
7. **Krawczyk's theorem and Sylvester's criterion** are [M], as in rounds 3 and 4.
8. **Synthetic only.** Nothing here bears on the zeros of actual L-functions.
9. [corrected after review] **The shape of the bound.** Theorem 1 proves R₀/D. The shape R₀ + 1/D up to logarithms is [N], and the repair route of §7.2 is [S] (review_round5 E1).

## 10. Files

All files are in `round5/`.

**Part of the proof (ball arithmetic):**
- `certify_blocks.py` → `certify_blocks.out`: (B1) to (B6) on round 4's boxes, at 500 bits, in under a second. It reads `../round4/centres_s3*.txt`.

**Numerical** (driver `run_all.sh`, about 12 minutes, at most two processes):
- **Libraries:**
  - `fdlib.py`: the kernel via arb `bessel_k`, configurations, Gram matrices, and the referee's positive formula for Φ;
  - `hier.py`: hierarchical and dressed coordinates;
  - `leading_model.py`: Γ_o, Γ₂ᵉ, q, p, p_b, e and T(ℓ) in mpmath.
- `hp_screens.py` → `hp_screens.out`, `centres_hp.txt`: both screens to 150 digits.
- `leading_model.py` → `leading_model.out`: the level data and ρ(T(ℓ)) for ν = 4, ν\* and ν\* ± 0.1.
- `even_block_check.py` → `even_block_check.out`: the even block of Lemma 3 against the spectrum.
- `check_even_response.py` → `check_even_response.out`: Proposition 5 on exact lifts.
- `explore_scaling.py` → `explore_scaling.out`: cumulative moments of lifts, level by level.
- `explore_jacobi.py` → `explore_jacobi.out`: spectra of the Jacobi-scaled hierarchical Gram.
- `explore_A.py` → `explore_A.out`: entry sizes and R₀-exponents, undressed and dressed.
- `check_decay.py` → `check_decay.out`, `check_decay_hp.out`: Lemma D numerically.
- `fd_numerics.py` → `fd_numerics.out`: max Φ, Φ(middle) and top-level Φ for L ≤ 8 and three values of D.

[corrected after review] The docstrings of `certify_blocks.py`, `check_even_response.py` and `leading_model.py` called Proposition 5 "Prop. 4", and once "Prop. 3.3". They now say "Prop. 5" (review_round5 E8). The docstring of `fd_numerics.py` said that Theorem 1 predicts the shape R₀ + 1/D, and it now gives the proved R₀/D (review_round5 E1). Only the docstrings changed, so the code and the outputs are unchanged. The referee's copies in `review/` keep the old docstrings. The referee's files for this round are in `review/` and are described in `review_round5.md` §5.
