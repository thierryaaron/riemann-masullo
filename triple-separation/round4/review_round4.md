# Referee report on `round4/round4.md` (#7406, α = 0, s = 3: uniform hiding at the endpoint)

**What I read.**
- `round4/round4.md` (429 lines) in full, and every script and output in `round4/`.
- Background: `report.md`, `review_triple.md`, `round2.md`, `review_round2.md`, `round3/round3.md` and `round3/review_round3.md` (including §6, the second round).
- `bluesky/shed/notebook.md` entries E4 and E7, and `bluesky/shed/bs16_phi_1e3.out` (to compare the E4 reproduction digit by digit).

**Rules kept.**
- No web or arXiv search. I read nothing from any 2026 proof or formalisation of RH, GRH or ERH, and met none.
- No Lean build, no repository opened, no git command.
- Nothing outside `round4/review/` was edited, apart from this report, which is the requested output. Timestamps confirm that no file of rounds 1 to 4 changed.
- Every Python run used `nice -n 10 python3 -I`, with at most two processes at a time. The round's scripts were run from copies through `review/runner.py`, which puts `review/` on `sys.path` (needed under `-I`).

**Markers.** [C] checked by me (by hand, or by reading code against text). [M] from memory. [N] numerical (my own runs unless stated). Round 4's own markers ([P], [P+C], [S]) are quoted as such.

**My files** (all in `round4/review/`):
- `rerun_certify_s3*.out`, `run_all_review.sh` with `runner.py`, `rerun_compare.out`: re-runs of every round-4 output.
- `indep_certify.py` → `indep_certify.out`: an independent re-certification of (D1)–(D4) and (S1)–(S4) in a different interval library.
- `indep_phi.py`, `indep_mid.py` → `indep_*.out`, `deep_*.out`: my own Φ code in ball arithmetic (arb `bessel_k`, a different Φ formula), with deep runs to L = 20.
- `s_to_3.py` → `s_to_3.out`: round 3's screen branch continued from s = 2.95 to s = 2.99999.
- `even_transfer_scan.sh` → `even_transfer_scan.out`: the even transfer at and near ν\* for R₀ up to 10³⁰.
- `inversion_check.py`, `onelevel_transmission.py`, `screen_truncation.out`, `screen_sensitivity.out`, `round_screen_defect.py`, `float_decimal_mismatch.out`, `odd_profile.py`, `profile_radii.py`, `branch2_profile_radii.py` and their outputs: the specific checks cited below.

---

## 0. Verdicts

| round-4 claim | verdict |
|---|---|
| **R** (E4 reproduced) | **holds** [N]. The Φ maxima and relative changes match `bs16_phi_1e3.out` digit for digit [C], and the Jacobian ratios match the E4 table at R₀ = 30, 10², 10³, 10⁵. My re-run of every round-4 output is identical |
| **Claim F1** (the locality rate is c(R₀)², not R₀^{−1/2}) | **holds** [N]. Measured rates 1/285, 1/29.5, 1/10, 1/4.7 to 1/5.4 against c² = 1/283, 1/29.2, 1/10.1, 1/5.0. My deep profiles give c(R₀) = 0.0571(ln R₀ − 3.69) to 3 digits between 10⁸ and 10¹², and to 0.1% up to 10⁵⁰ |
| **Claim F2** (uniform hiding fails for the round-2 family once R₀ > R_crit) | **holds** [N], and is stronger than stated. With independent code, Φ of the middle zero at R₀ = 10¹² keeps growing by 1.3672 per level up to L = 20 (Φ = 8884.62 at L = 20). Direct 18-level profiles give c(10⁹) = 0.9725 and c(10¹⁰) = 1.1041, so 10⁹ < R_crit < 10¹⁰, and R_crit ≈ 1.6·10⁹ |
| **W** (identity (4.1)) | **holds** [C], re-derived by summation by parts. The causal reading (even chain ⇒ c ∝ ℓ) is [S], as labelled |
| **S1** (port form, Sherman–Morrison, q = 1 is the dipole screen) | **holds** in substance. Three minor failures: the hypothesis of Lemma 3.1 (F1 below), the transmission formula of consequence 3 (F2), and the scope of the correction to round 3 (F3) |
| **C1** (μ_∞ certified) | **holds** [P+C]. Re-run identical, and independently re-certified [C] |
| **S2** (perfect screen certified) | **holds** [P+C]. Re-run identical, independently re-certified. The "second root" is the image of the first under μ ↦ ν/μ (exact to 50 digits, [N]), so it is the same screen read from the other end |
| "e = 0 is the right value condition" | **holds** as the formal β → 2 limit [C]. I also derived that the odd equation's limit is q = 1 [C], continued round 3's branch to s = 2.99999 (it converges to (μ\*, ν\*) linearly in 3 − s, [N]), and checked that the even transfer at ν\* is the same (≈ 0.0317) for every R₀ from 10⁴ to 10³⁰ [N]. A derivation from the s = 3 kernel itself is still missing (U3) |
| **A** (uniform hiding for the perfect screen) | **holds** as [N]. Reproduced with independent code, and extended to L = 20 at R₀ = 10¹² (no change in 13 digits). The R₀ = 10³⁰ numbers use a 30-digit screen and are good to 2·10⁻¹⁰ relative, but the same strings fail at R₀ = 10⁴⁰ (U4) |
| **K** (Kantorovich not needed) | **holds** as [S] |
| **B** (Theorem B₃ given FD) | **holds** [P given FD] [C]. Every round-2/3 item it cites holds at σ = 3/2. No step of round 2 §1.2 or §1.6 needs σ < 3/2 |
| FD and the §6.3 plan | **unclear** (U1, U2). FD is plausible [N]. Step 3 is harder than "constant chasing", and step 5 loses √L, which is harmless for FD but fatal for A₃ |
| **T** (2 < s < 3, and the extrapolation to s = 3) | **holds** as [S]/[N]. The quadratic extrapolation is (1.4481, 6.7176) by my arithmetic, and the direct continuation settles the point (s → 3⁻ end is regular) |
| Contradictions with rounds 2–3 | Round 4 amends round 3 §6 in several places, and rounds 1 and 2 in their s = 3 assembly and sharpness claims. It names only one of these (round 3 §6 item 2). Full list in §4 |

**Count.** 4 failures (F1–F4), all minor, none in a [P] conclusion or in a certified inequality. 4 unclear points (U1–U4). I found no error in (4.1), in Lemma 3.2, in the certifications, or in the §6 reduction.

---

## 1. Failures

### F1. Lemma 3.1: the hypothesis "|t| ≤ |w|/2", and "K2 holds verbatim at σ = 3/2" (round4.md:143, :147)

- Round 3's Lemma K2 gives the multipole series of k(ξ − t) for |t| < |ξ|/2, from Cauchy estimates on the disc |z − ξ| ≤ |ξ|/2. At |t| = |ξ|/2 the Cauchy majorant has ratio 1 and gives no convergence. Round 3's Lemma 2.1 avoids this by assuming |w| ≥ 4ρ_I (ratio ≤ ½). Round 4 weakens the hypothesis to |t| ≤ |w|/2.
- K2's displayed bound uses the constants A and C_ρ of Lemma K1. At σ = 3/2 (α = 1), A = −√πΓ(−α)/(2^βΓ(σ)) has a pole and C_ρ contains 1/(1 − α). So K2's quantitative form is not available "verbatim".
- What does survive at σ = 3/2 is the qualitative bound. On the sector Ω, |k(z)| ≤ k(0) (since |e^{−z²/4r}| ≤ 1), so Cauchy gives |q_b(ξ)| ≤ k(0)(2/|ξ|)^b [C]. That is all Lemma 3.1 needs.
- **Repair.** State Lemma 3.1 with |w| ≥ 4 max_{t∈I}|t|, as in round 3, and cite K2 in the form |q_b(ξ)| ≤ k(0)(2/|ξ|)^b. In the construction the ratio is R₀/ν ≥ 4, so nothing downstream changes.

### F2. §3.3 consequence 3: the transmission of an untuned screen omits the inner factor (round4.md:193)

- The text says a screen with q ≠ 1 transmits (1 − q)/(1 + c_dp) ≈ (1 − q)/(4|p| log(1/d)). That is the factor (1 − Y₁₁) alone. Formula (3.2) multiplies it by 1/(1 − m₁₁X₁₁).
- In the dipole truncation, for q near 1, X₁₁ ≈ ½(b₀ᵀΓ_o⁻¹b₀ + c_d) (exact at q = 1), and m₁₁ ≈ 2/c_in for an inner cluster of scale d_in, so 1/(1 − m₁₁X₁₁) ≈ (log(1/d_in) − κ)/ℓ [C]. The net transmission is ≈ (1 − q)/(4|p|ℓ). It is small by log R₀ only, and its size does not depend on the absolute depth.
- [N] (`onelevel_transmission.out`, one untuned level around the triple, μ = μ_∞ + 10⁻⁴, ν = 4):

| R₀, h | measured M₁′/M₁ | round 4's formula | with the inner factor |
|---|---|---|---|
| 10⁶, 10⁻²⁰ | 6.55·10⁻⁸ | 1.98·10⁻⁸ | 6.67·10⁻⁸ |
| 10⁶, 10⁻⁶⁰ | 4.87·10⁻⁸ | 4.94·10⁻⁹ | 4.96·10⁻⁸ |
| 10⁶, 10⁻¹²⁰ | 4.57·10⁻⁸ | 2.32·10⁻⁹ | 4.66·10⁻⁸ |
| 10¹², 10⁻¹²⁰ | 2.44·10⁻⁸ | 2.45·10⁻⁹ | 2.46·10⁻⁸ |

- The conclusion of consequence 3 ("a logarithm is not enough, q = 1 is needed") is unchanged, and in fact stronger.
- **Repair.** Replace the formula by (1 − q)/((1 + c_dp)(1 − m₁₁X₁₁)) ≈ (1 − q)/(4|p|ℓ).

### F3. §0 S1 and §3.3 consequence 2: the correction of round 3 §6 item 2 holds for the dipole entry only (round4.md:30, :192)

- In the odd block the point model of round 3 and the port model of round 4 coincide. Q m_pt has only a column of order 0, which is even, and k(w)k(w′) vanishes on odd functionals. So (I − Ŷ)₁₁ of round 3 is exactly 1 − Y₁₁ of round 4 [C], and at q = 1 it is O(d² log 1/d) (I get O(d²) from the Sherman–Morrison form of the error).
- For the value entry the correction does not apply. Round 4's own §4 shows that at s = 3 the even transfer of the perfect screen is an R₀-independent 0.0317, which is not a defect tending to 0.
- **Repair.** Say "corrects round 3 §6 item 2 for the dipole entry (I − Ŷ)₁₁", and add that the value channel at s = 3 has an O(1) transfer whose ℓ-dependence is removed by e = 0.

### F4. [N] hygiene (several small slips, none used in a conclusion)

1. **Float/decimal mismatch in ν** (`branch2_profile.py`, `even_scan2.py`, `even_scan.py`). The scripts read ν as a Python float, solve q(μ, ν_float) = 1 in mpmath (which takes the binary value exactly), and then build the configuration with `arb(str(nu))`, the decimal value. For ν not exactly representable in binary this leaves a dipole defect |1 − q| ≈ 10⁻²⁰ to 2·10⁻¹⁹ (`float_decimal_mismatch.out`). It explains every large odd entry at even level distances in `branch2_profile*.out` and `even_scan2.out`:
   - at ν\* (R₀ = 10¹², level 2) the file has 54, against 8.86·10⁻⁴ in the consistent configuration (`odd_profile.out`)
   - at ν = 6.6 it has 1.3·10³, against 9.46·10⁻³
   - ν = 4, 6, 6.5 and 7.5 are exact binary numbers and are unaffected.
   
   With radii printed, the round's own configuration gives 53.8 ± 7·10⁻⁴ (`branch2_profile_radii.out`), so these are true values of a slightly mistuned configuration, not rounding. The even (middle-zero) columns are unaffected by parity, and the text cites only those. The comment added by hand to `branch2_profile_star.out` ("odd-part midpoints lost precision") misdiagnoses the R₀ = 10³⁰ case, which is this mismatch amplified by R₀. **Repair.** Pass ν as a string to both the solver and the configuration.
2. **Branch labels in §4.4** (round4.md:287). The ν = 4 and ν = 6 columns come from `even_scan.py` with guess 2.99, i.e. the large-μ roots μ = 2.989 and 4.193, not the round-3 (small-μ) branch. Because of the inversion symmetry (§3.4 below) the even transfer is the same on both branches, so no number changes.
3. `certify_s3.py` docstring, (D3′): "positive definite iff 1 + cp > 0" has the inequality reversed. The text (§3.4) has the correct 1 + cp < 0.
4. "Every run used `nice -n 10` and `timeout`" (round4.md:12): `run_all.sh` runs `branch2.py` and `even_eq.py` without either. These runs take seconds.
5. Lemma 3.3 is stated "[P] given the expansion", and §3.5 is labelled "[P + N]". The identification of the round-2 tuning equations with q = 1 is a leading-order argument, so §3.5 is [S] + [N].

---

## 2. Unclear points

### U1. FD and the proof plan of §6.3

FD itself is plausible. The perfect screen shows no L-dependence at all (§3.3 below), and for ν = 4 the only L-growth is the middle zero's 16·c(R₀)^{L−1}, which is (O(ℓ))^L, hence ≤ C_L R₀ for each fixed L. The plan, however, understates two steps.
- **Step 3 is not constant chasing.** "The even transfer is ≤ Cℓ per level for any shape" is the even-sector problem itself. There is no small parameter in the even chain (c(R₀) ≈ 0.057ℓ exceeds 1 for R₀ > R_crit), so a Neumann-series path count does not apply. Step 3 and step 4 are one problem.
- **Step 4, for FD, can be posed at fixed L.** By (4.1) the leading-order scaled Gram G̃_∞(ℓ) is affine in ℓ, of fixed size 6L + 3. FD then needs two things for each L:
  - (a) det G̃_∞(ℓ) is not identically zero as a polynomial in ℓ, so that ‖G̃_∞(ℓ)⁻¹‖ ≤ C_L ℓ^{k_L} for ℓ ≥ ℓ_L, and the error E (|E| ≲ R₀⁻²ℓ^C) is absorbed.
  - (b) a hierarchical scaling in which Φ is controlled by poly(ℓ) times one factor R₀/D, with an exponent of R₀ that does not grow with L.
  
  (a) is a statement about a fixed finite matrix pencil for each L, but it is needed for every L, so it still needs a structural argument (or a positivity argument for G̃_∞(ℓ) on the relevant subspace). (b) is where the dipole screen enters, and it is the real content of FD.
- **Step 5 loses √(L log R₀).** That is harmless for FD (fixed L) but would destroy uniformity in L, so it does not serve A₃ as written. A₃ would need the log-Hölder bound applied per level with weights that sum.
- **Repair.** Split §6.3 into a plan for FD (fixed-L pencil, (a) and (b) above) and a separate plan for A₃ (uniform transfer bound, spectral radius 0.0317 at ν\*).

### U2. The depth factor 1/(1 − m₁₁X₁₁) in step 2

F2 above shows that the odd channel of each level carries the factor (log(1/d_in) − κ)/ℓ, which grows linearly with depth. At q = 1 it multiplies an O(d²) defect and is harmless. In the path counting of step 2 ("≲ R₀^{−2⌊j/2⌋}ℓ^{Cj}") it must be checked that no factor log(1/d) enters through the octupole feed. The numerics say it does not (the two-level odd factor is the same at every depth, `profiles_nu4.out`), but the plan should account for it.

### U3. e = 0 from the s = 3 kernel itself

Round 4 derives e = 0 as a formal β → 2 limit and supports it numerically. I confirm both (§3.4). What is missing is the s = 3 analogue of Lemma 3.2 for the even block. A concrete route [C] starts from the even level Gram. With even functionals (δ_{dX} + δ_{−dX})/√2 and k = 2 + x² log|x| + κx², one has

> G^e(X, Y) = 4 + d²[−Γ₂ᵉ(X, Y) + a_X + a_Y],  a_X = 2X²(log(dX) + κ),

so log d enters only through the symmetric rank-two term in span{1, w}, w = (X²). A Woodbury computation on that rank-two term, in the role Lemma 3.2 plays for the rank-one odd term c_dXXᵀ, should show that the ℓ-dependent part of the level-to-level even transfer is proportional to e = wᵀ(Γ₂ᵉ)⁻¹1. That would upgrade "e = 0 is the right condition" from [S] + [N] to [P] in the truncated model.

### U4. The range of the [N] evidence for A

- `fix_family.py` uses ν = 6.7110974178102487162397904286 (29 digits) and μ rounded to 30 significant digits. The resulting dipole defect is |1 − q| = 5.1·10⁻³⁴ (`round_screen_defect.out`).
- At R₀ = 10³⁰ this changes Φ(end) by 2.0·10⁻¹⁰ relative (5.312856578298810·10²⁷ against 5.312856577237507·10²⁷ for the exact screen, `screen_truncation.out`). So the round's 9-digit values stand for the exact screen.
- At R₀ = 10⁴⁰ the same strings give Φ(end) = 8.8·10⁴⁷ against 4.0·10³⁷ for the exact screen. With a perturbed μ (`screen_sensitivity.out`) the leak at L = 3 grows like (δμ)² R₀³/ℓ³, consistent with a per-level dipole amplification ∝ |1 − q|R₀/ℓ (F2).
- So A is supported only for R₀ ≲ 10³², by the strings used. Any extension needs at least 2 log₁₀R₀ + 10 digits of the screen. The mathematics is unaffected, since (S1) certifies the exact root. §5 should still state this limit, as round 3 did for its 60-digit screens.

---

## 3. What I checked, and how

### 3.1 The [P] items, line by line

**(4.1) [C].** With S_n := Σ_{p,q ≤ n}c_pc_q(t_p − t_q)² = 2𝒱_n𝒬_n − 2𝔐_n², the pairs with max level n contribute S_n − S_{n−1}, and summation by parts gives Σ_n log d_n(S_n − S_{n−1}) = log d_L·S_L − ℓΣ_{n<L}S_n. Adding k(0)𝒱_L², κ(2𝒱_L𝒬_L − 2𝔐_L²) and the ℒ-term gives (4.1) exactly. The diagonal p = q contributes only k(0)c_p², as the convention 0·log 0 = 0 requires. The identity is algebra for k_hom, and the Bessel remainder ρ adds Σc_pc_qρ(t_p − t_q).

**Lemma 3.1 [C], with F1.** Setting m_pt = 0 in round 3's Lemma 2.1 gives R_pt = T, Σ_pt = G_S and δm = m, and (2.2) becomes (3.1). The push-through identity needs only Σ = G_S − QmQᵀ invertible, which holds because it is the Schur complement in a positive definite Gram matrix. The identity Σ = G_S − QmQᵀ needs B = T_IQᵀ with absolutely convergent sums, hence F1. In the scalar truncation, 1 − m₁₁X₁₁ = det Σ/det G_S restricted to one dipole functional. Its positivity is exact for the full odd block (det(I − mX) > 0) and holds in the truncation up to O(R₀⁻²).

**Lemma 3.2 [C].** Standard Sherman–Morrison, checked line by line.

**Lemma 3.3 [C], given the expansion.** With the odd functionals p_X = (δ_{dX} − δ_{−dX})/2:
- G_S(X, Y) = ½[k(d(X−Y)) − k(d(X+Y))] = (d²/2)(Γ_o + c_dXY), since (X+Y)² − (X−Y)² = 4XY multiplies log d and κ.
- the dipole column is −k′(dX) = (d/2)(b₀ + c_dX).
- the moments are dX.

The constant κ = γ_E − ½ − log 2 matches xK₁(x) = 1 + (x²/2)log(x/2) + (x²/4)(2γ_E − 1) + … [M], and `check_kernel.out` matches the Lean subordination integral to 10⁻³³ [N, re-run identical].

**(3.3) [C].** By Sherman–Morrison, XᵀA⁻¹ = XᵀΓ_o⁻¹/(1 + cp) = O(1/c) and A⁻¹(b₀ + cX) = Γ_o⁻¹b₀ + cΓ_o⁻¹X(1 − q)/(1 + cp) = O(1), with A = Γ_o + cXXᵀ. So the remainder is O(d²), better than the O(d² log 1/d) stated. The threshold c_d > −1/p ⇔ log(1/d) > κ − 1/(4p) is correct, and det(Γ_o + cXXᵀ) = det Γ_o(1 + cp) with det Γ_o < 0 gives "positive definite iff 1 + cp < 0" [C].

**§6.1, Theorem B₃ [C], given FD.**
- L_m → ∞: for each fixed L the three conditions R_L ≤ T_m^{K′}, D_L ≥ D_m, C_L ≤ T_m hold for large m. (If the set is empty for small m, take L_m = 1.)
- Φ^{Z₀} ≤ T_m(4νT_m^{K′}log(2 + T_m)/2π)^a is polynomial with a fixed exponent, because C_{L_m} ≤ T_m.
- The other-cluster sum: h_{m′} = D_{m′}T_{m′}^{−K′L_{m′}}, the triple's gap is h/2, and tool (a) at β = 2 gives Φ_w ≤ C h_w⁻¹ ≤ C′T_{m′}^{K′L_{m′}}log T_{m′}. Since L_{m′} ≤ log T_{m′}, this is e^{O((log T_{m′})²)}, against e^{−max(T_m, T_{m′})/3}. For m′ < m, the number of terms is ≤ m ≤ log₃T_m. The sum is bounded uniformly in m.
- Zero counting, relative separation (every isolated pair has gap ≥ c·radius with c depending on μ, ν only) and the failure of `LineTripleSep` (h_m ≤ T_m^{−N−1} for large m, for each N) all check.

**The inherited items at σ = 3/2 [C].** I went through each step.
- *Round 2 §1.2 (moment lemma).*
  - Step 1: the boundary terms are f̄W^{(k)}∂^m f ~ τ^{−2σ−k} → 0 for any σ > 0, for finite Z.
  - Step 3: integrability ∫W|∂^j f|² ~ ∫τ^{−2σ} < ∞ needs σ > ½.
  - Steps 4–5: |W^{(2i)}| ≤ c_i(1+τ²)^{σ−i} and ‖·‖_{σ−i} ≤ ‖·‖_{σ−1} hold for every σ.
  - Step 6: W″ ≥ 2σ(1+τ²)^{σ−1} needs 2σ − 1 ≥ 1, i.e. σ ≥ 1.
  - Step 7: round 2 even computes C₂ = 3.87 at s = 3.
- *Round 2 §1.6 (converse row bound).* The near part uses Schwartz decay of M, the far part uses the moment lemma and C² multipliers on H^σ for σ ≤ 2 (`fracEnergy_mul_le`, [M] for its range, as round 2 states it). Both hold at σ = 3/2.
- *Tool (a).* ‖ψ((· − w)/(h/2))‖²_σ ≤ Ch^{1−2σ} for h ≤ 1, at any σ.
- *Lemma 5.1 and K3.* At σ = 3/2 the subordination weight is r^{σ−3/2} = 1, and the e^{−x²/8r} factor makes every r^{−p} integrable at 0. ‖·‖_{σ+1} ≤ ‖·‖₃ needs σ ≤ 2.
- *Lemma 5.2 and (Φ2).* Point evaluation needs σ > ½. Nothing else depends on σ.

**Conclusion.** No step of round 2 §1.2 or §1.6, nor of the other cited items, needs σ < 3/2. What fails at σ = 3/2 is round 3's Lemma 4.5 (C_σ = ∞) and the quantitative K1/K2, which Theorem B₃ does not use (F1 covers the one place K2 appears).

### 3.2 The certifications

- **Re-runs.** `certify_s3.py 30 400` and `certify_s3_star.py 30 500`, run from copies, are identical to the round's outputs.
- **What the code proves** [C]:
  - D1/S1 implement K(B) = c − Pre·F(c) + (I − Pre·J(B))(B − c) correctly. F is evaluated at the centre ball, J(B) by forward-mode dual numbers with the whole box as input, so J(B) encloses the Jacobian over B. The check |K − c| < w(1 − 10⁻⁶) puts K(B) in the interior of B, with margin for the radius of the centre ball. Pre is any matrix (Krawczyk's theorem [M] allows that), and the success of the test implies that every matrix in J(B) is nonsingular. So "unique zero in B, nonsingular Jacobian" is proved [M for Krawczyk].
  - D2/S2: det Γ_o and det Γ₂ᵉ exclude 0 on B, so q and e are defined.
  - D3/S3: u₁ = (μ, −1, 0), u₂ = (ν, 0, −1) span X^⊥, and (1, −1, 0), (0, 1, −1) span 1^⊥. Positive leading minors of the 2 × 2 restrictions on B give positive definiteness (Sylvester [M]). On 1^⊥ the terms 2X²log X + 2Y²log Y of Γ₂ᵉ drop out, so −Γ₂ᵉ|_{1^⊥} is the even CPD-2 form, as claimed.
  - D4/S4: ordering.
- **Equations match the text** [C]. `gam`, `gam_o`, `gam_2e`, `b0`, q and e in the scripts are Γ_o, Γ₂ᵉ (4.2), b₀ (Lemma 3.3), q (3.3) and e (4.2), and `fix_family.py`, `even_scan.py` and `branch2.py` use the same q.
- **Independent re-certification** (`indep_certify.out`). I used mpmath interval arithmetic in place of arb, analytic Jacobians (∂q = ∂Xᵀz + XᵀΓ_o⁻¹(∂b₀ − ∂Γ_o z), and the analogue for e) in place of dual numbers, Gaussian elimination in place of Cramer, a different basis of X^⊥ ((μ, −1, 0), (0, ν, −μ)), and centres truncated to 45 digits. All four boxes (ν = 4, ν = 667/100, both perfect-screen roots) pass, with |K − c| ≤ 7.9·10⁻⁴⁶. The determinants agree with the round's to every printed digit.
  - I also get p = −0.09514 < 0 at (μ\*, ν\*), which the round does not print. So the positivity threshold of §3.4 also holds for the perfect screen, at log(1/d) > 2.01.

### 3.3 Claims F1 and F2: are they robust?

**Independent code.** `indep_phi.py` uses arb's `bessel_k` directly (not the series of `kser.py`) and the positive form Φ² = σcᵀ[(2σ−1)K_{σ+1} − 2(σ−1)K_{σ+2}]c. I derived it from Φ² = ½∫W″|ℓ̃|² (round 2 §1.2 step 6). Along the way I re-derived the round's formula 4σ²cᵀ(K₊ − K₊₊)c − uᵀGu from the τ-side expansion [C]. The two formulas agree on every run to ≤ 10⁻⁵⁸ absolute.

| check | round 4 | mine |
|---|---|---|
| ν = 4, R₀ = 10¹², Φ(middle), L = 1…7 | 15.920395 … 151.36960 | identical to 7–8 digits |
| same, L = 8, 9, 10, 20 | L = 8 ball blew up | 207.563387, 284.227622, 388.924112, **8884.624928** |
| same, max Φ | 1.4294508·10¹⁰ | 1.429450784·10¹⁰ for every L ≤ 20 |
| perfect screen, R₀ = 10¹², L = 1…7 | 1.32168556·10¹⁰, 14.417302 | same, and unchanged at L = 20 |
| perfect screen, R₀ = 10³⁰, L = 2…8 | 5.31285658·10²⁷, 36.014291 | 5.312856577·10²⁷, 36.0142907 (L = 2…5, exact screen) |

**Even transfer from 18-level profiles** (`deep_*.out`, H-ratios of the middle zero's lift, constant to 4 digits over 18 levels):

| R₀ | 10⁸ | 10⁹ | 10¹⁰ | 10¹² |
|---|---|---|---|---|
| c(R₀), mine | 0.8410 | **0.9725** | **1.1041** | 1.3672 |
| round 4 (fit) | 0.844 | 0.976 | 1.109 | 1.374 |
| Φ(middle) at L = 7 (round) → L = 20 (mine) | | 29.09 → 41.95 | 49.02 → 203.05 | 151.37 → 8884.6 |

The slopes are 0.05711, 0.05715 and 0.05713 per unit of ln R₀, so c = 0.0571(ln R₀ − 3.69) holds to 3 digits on [10⁸, 10¹²]. The same law predicts 2.419, 3.734 and 6.363 at R₀ = 10²⁰, 10³⁰ and 10⁵⁰, and I measure 2.4199, 3.7358 and 6.3677 (`deep_nu4_largeR0.out`, L = 10, 10 and 6). So c(R₀) keeps growing like 0.057 ln R₀ at least up to 10⁵⁰, which is what the errata of §4 about L ≈ c₀ log T rely on.

**How much weight each item can bear.**
- **Claim F1** is robust. It is a ratio law (c² against the measured locality rate) checked at four values of R₀ to 1–3%, plus an [S] explanation (in and out through the even sector). No extrapolation is involved.
- **The growth at R₀ = 10¹²** is robust. Two independent codes, ball enclosures with radii ≤ 10⁻⁶, and a per-level ratio constant over 18 levels. It is still [N], since no finite computation proves unboundedness in L. But the transfer depends only on ℓ (the ratio stays at 1.3672 while log(1/d) varies by more than a factor 10 across the levels used), as (4.1) predicts, so a fixed linear recursion is the natural model.
- **The bracket 10⁹ < R_crit < 10¹⁰** is now direct. Both ends are measured at depth 20, with no fit. The value R_crit ≈ 1.6·10⁹ (mine, log-linear interpolation of two measured values) or 1.5·10⁹ (round, six-point fit) is good to about 10%.
- **The crossover L ≈ 65** is an extrapolation of a constant ratio by 45 levels beyond my deepest run (from L = 20 I get 65.7). It can bear weight as an estimate. It is not needed for F2: at fixed R₀ > R_crit the middle zero's Φ is unbounded in L, which already refutes uniform hiding at that R₀, for any C.
- **Below R_crit** hiding is uniform in L numerically, but the constant degenerates as R₀ ↑ R_crit (Φ(middle) at 10⁹ is still rising at L = 20, with ratio 0.9725). The round could add this.

### 3.4 Is e = 0 the right value condition?

1. **The β → 2 expansion [C].** With orthonormal even functionals, Γᵉ(X, Y) = 2|X|^β + 2|Y|^β − |X−Y|^β − |X+Y|^β = −εΓ₂ᵉ + O(ε²), with Γ₂ᵉ exactly as in (4.2). Hence Ŷ₀₀ = −(2/ε)wᵀ(Γ₂ᵉ)⁻¹1 + O(1), and Ŷ₀₀ = 1 forces e = O(ε). This needs det Γ₂ᵉ ≠ 0, which (S2) certifies. The round's factor 1/ε in place of 2/ε is a normalisation and changes nothing.
2. **The odd limit [C], not in the round.** The same expansion gives Γᵒ = 4XXᵀ + εΓ_o + O(ε²) and Q̂₁ = 2X + (ε/2)b₀ + O(ε²). So Ŷ₁₁ = Xᵀ(Γ_o + (4/ε)XXᵀ + O(ε))⁻¹(b₀ + (4/ε)X + O(ε)), and Lemma 3.2 with c = 4/ε gives 1 − Ŷ₁₁ = (1 − q_ε)/(1 + 4p/ε) with q_ε = q + O(ε). So the full limit of round 3's system is {q = 1, e = 0}. The parameter 4/ε plays the part of c_d = 4(log(1/d) − κ).
3. **Direct continuation [N]** (`s_to_3.out`). Newton on (1 − Ŷ₁₁, ε(1 − Ŷ₀₀)), from round 3's certified root at s = 2.95 down to s = 2.99999, gives
   - (μ − μ\*)/ε → 0.5963 and (ν − ν\*)/ε → 5.8209,
   - q − 1 and e both O(ε).
   
   The branch is regular at s = 3, with linear approach. Combined with the nonsingular Jacobian of (S1) and the analyticity of |x|^{2−ε} in ε, an implicit-function argument should give round 3's screens on (3 − ε₀, 3) and join them to (μ\*, ν\*) [S]. That is the [2.95, 3] link of §8.
4. **e = 0 removes the ℓ-growth [N]** (`even_transfer_scan.out`, L = 10, last ratio of the profile. At L = 20 the ν\* value converges to 0.0317). Per-level even transfer:

| R₀ | 10⁴ | 10¹² | 10²⁰ | 10³⁰ |
|---|---|---|---|---|
| ν\* | 0.0316 | 0.0316 | 0.0316 | 0.0316 |
| ν\* + 0.1 | 0.0378 | 0.0626 | 0.0902 | 0.1262 |
| ν\* − 0.1 | (not converged) | 0.0370 | 0.0620 | 0.0972 |

   Over 60 units of ln R₀ the transfer at ν\* moves by less than 10⁻⁴, while 0.1 away it grows by about 1.5·10⁻³ per unit of ln R₀. So the ℓ-free point is within ~10⁻³ of ν\*.
5. **The second root is the same screen [N]** (`inversion_check.out`). For every (μ, ν) tested, e(ν/μ, ν) = e(μ, ν) to 50 digits, and q(ν/μ, ν) − 1 = λ·(q(μ, ν) − 1) with λ ∈ [0.978, 1.013] > 0. The certified roots satisfy μ₁μ₂ = ν\* to at least 50 digits. So the "curiosity" of §4.2 is an exact symmetry under the inversion x ↦ ν/x of {1, μ, ν}, and the second root is its image. A proof would come from the transformation of x²log|x| under inversion, whose extra terms are of low rank [S].

### 3.5 FD

- **Evidence [N].** Perfect screen: Φ constant in L to 13 digits up to L = 20 (R₀ = 10¹²) and up to L = 8 (R₀ = 10³⁰). ν = 4: the only L-dependence is the middle zero's c(R₀)^L. FD with a = 1 is consistent with every run, and is much weaker than uniform hiding.
- **Proof.** Open (U1, U2). The §6.3 diagnosis that the indefinite even chain is the crux is right. The plan underestimates step 3, and step 5 as written is for FD only.

### 3.6 Full re-run of `run_all.sh`

`run_all_review.sh` is `run_all.sh` with every call under `nice -n 10 timeout 1700 python3 -I runner.py`. It reproduces all 22 outputs. Every output is identical to the round's once timings are stripped. The one exception is `branch2_profile_star.out`, whose original carries a comment line added by hand (`rerun_compare.out`).

---

## 4. Places where a published round needs an erratum

Round 4 names only round 3 §6 item 2. The full list follows. Each item is a consequence of claims F1 and F2 ([N]) or of §3 of round 4 ([P] in the dipole truncation).

**Round 1 (`report.md`).**
1. §0, third bullet (l. 20): "At s = 3, the rows are ≤ T^K while a triple has diameter T^{−c log T}." For the family used (ν = 4, one tuned μ per level), Φ of the middle zero grows like c(R₀)^L, with c(T^{K′}) ≈ 0.057K′ln T. With L ≈ c₀ log T this is T^{c₀·ln(0.057K′ln T)}, superpolynomial [N]. The T^{−c log T} shape is not attained by that family.
2. §0, "Sharpness [N]" (l. 38): "The Q^{−c log Q} shape at s = 3 is attained for up to 4–6 levels." The data at 4–6 levels are correct, but the shape claim fails for that family as T → ∞, because with L ≈ c₀ log T the middle zero's Φ is superpolynomial in T (item 1). Sharpness at s = 3 is open. It would follow from A₃ for the perfect screen, which is [N].
3. §3.4 (l. 269): "max Φ ≈ R₀/(2.6 ln R₀) … does not grow with L" is true for the maximum at L ≤ 8, but Φ of the middle zero grows. In l. 277, "[N] for L ≤ 6, [S] beyond", the [S] part is false for this family.
4. §3.5 (l. 296): "For s = 3, take R₀ = T^{K′} and L ≈ c log T" (the c there is a constant, c₀ in my notation). Replace by round 4's slowly growing L_m with FD.

**Round 2 (`round2.md`).**
1. §0, row 2′: "Hiding verified to L = 10 levels (R₀ = 10⁵) and at R₀ = 10¹²". The runs are correct, but at R₀ = 10¹² the middle zero already grows (26.9 → 40.1 for L = 2 → 3, `round2/s3_screens3_R1e12.out`), unremarked.
2. §0, "What is still not proved" (s = 3 part): "≤ C·R₀/log R₀ at s = 3 … for every L". This is numerically false for that family once R₀ > R_crit ≈ 1.6·10⁹. The [S] reason given ("Bessel corrections ≲ d_k^{2−β}, summable") is void at β = 2.
3. §2.3(d): "geometric levels with R₀ = T_m^{K′}, L_m ≈ c log T_m" and "s = 3: Φ^{Z₀} ≈ R₀/(2.6 ln R₀) ≤ T^{K′}". With L_m ≈ c₀ log T_m, PolyΦ fails for that family [N], as in the round-1 item 1. The conclusion "triple diameters … T_m^{−cK′ log T_m} (s = 3)" must become "≤ T_m^{−N} for every N", with L_m → ∞ slowly and FD (round 4 §6.1).
4. §2.4, last bullets: "There is no drift with L up to 10" should say "no drift of the maximum". "The triple's own Φ is the bump R₀/log R₀, so it is polynomial in T" holds for L fixed or slowly growing only.

**Round 3 (`round3/round3.md`).**
1. §0, row S3: "the per-level coupling that is small for s < 3 is O(1) at s = 3". The odd two-level factor is ≈ 5.5·10⁻⁵/ln R₀ (round 4 §2.1), small. The obstruction is the even transfer c(R₀).
2. §6 "Status": "Uniform hiding at s = 3 … is still [N]". For the ν = 4 family it is numerically false for R₀ > R_crit. For the perfect screen (μ\*, ν\*) it is [N].
3. §6 item 1: "there is no single level map to iterate". The dipole screen condition q = 1 is scale-free (Lemmas 3.2–3.3), and by (4.1) only ℓ enters between levels (log d only at the top). The level map still depends on log d through c_d and through 1/(1 − m₁₁X₁₁).
4. §6 item 2: correct for the dipole entry. The defect is O(d²) at q = 1 (round 4, restricted as in F3 above).
5. §6 item 3: "This is why the s = 3 construction tunes one μ_k per level". Tuning is unnecessary, since μ_k → μ_∞ = 2.989358760739… and the fixed screen gives the same Φ.
6. §6 "What a proof would need" (odd-channel products, μ_k → μ_∞): replace by the even channel (the perfect screen with e = 0), or by FD for Theorem B.
7. §6 "Consequence for Theorem B at s = 3": "the claim needed is max Φ ≤ C R₀/log R₀". Only FD is needed (round 4 §6.1).
8. §7 "[S] the ends": unchanged as a statement about D₀(s), but add that the branch continues regularly to s = 3 (§3.4 item 3 above).

The reviews `review_triple.md` (U3) and `review_round2.md` (§2.3 and the 0.85 entry) accepted the L ≈ c log T assembly at s = 3. They should carry the same note.

---

## 5. Bottom line

**What round 4 establishes, and at what status.**
- **[P] (checked):**
  - the energy identity (4.1).
  - the port form (3.1) and the Sherman–Morrison transmission (3.3) in the dipole truncation, given the kernel expansion, which is [M] plus [N]. Hence the s = 3 dipole screen is the single scale-free equation q = 1.
  - the reduction of Theorem B at s = 3 to FD. Every round-2/3 input holds at σ = 3/2.
- **[P+C] (re-run and independently re-certified):** μ_∞(4), the 6.67 root, and the perfect screen (μ\*, ν\*), with nonsingular Jacobian and positive CPD-2 forms. The second root is the inversion image of the first.
- **[N], strong:**
  - Claim F1. The E4 locality rate is c(R₀)², with c ≈ 0.057 ln(R₀/40).
  - Claim F2. Uniform hiding fails for the round-2 s = 3 family for R₀ > R_crit, with 10⁹ < R_crit < 10¹⁰ measured directly. Growth confirmed to L = 20.
  - Claim A. Uniform hiding for (μ\*, ν\*) up to R₀ = 10³⁰ and L = 20 (at 10¹²), with the caveat U4.
  - e = 0 is the right value condition. It is the s → 3⁻ limit of round 3's screen (now by direct continuation) and removes the ℓ-growth up to R₀ = 10³⁰.
- **Open:**
  - FD, and with it Theorem B at s = 3. Steps 3–4 of §6.3 are one problem (the even chain), and U3 is the most promising first step.
  - A₃.

**Errors.** Four minor failures: the Lemma 3.1 hypothesis, the transmission formula of consequence 3, the scope of the correction to round 3, and [N] hygiene (float/decimal ν, branch labels). None affects a [P] or [P+C] conclusion. The main omission is the list of errata to rounds 1–3 (§4). The s = 3 assembly with L ≈ c log T, and the s = 3 sharpness claim, are no longer supported.
