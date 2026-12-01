# Referee report on `round5/round5.md` (FD at s = 3 for every depth L, and Theorem B at s = 3)

## Verdict

The main result survives. The hierarchical decomposition is right, and so are the change of scale that moves the indefinite even chain to order ℓ/R₀, the block positivity and the path-counting argument.

The bound displayed in Theorem 1 does not follow from its proof. Step 5 yields R₀/D where the theorem states R₀ + 1/D. FD (with a = 2, or any a > 1) does not depend on that bound, so FD for (μ\*, ν\*), its inversion image and (μ_∞, 4) holds. Theorem B at s = 3 follows by round 4 §6.1. Its status is [P+C], conditional on (K) [M], Krawczyk and Sylvester [M], and the round-2/3 items as passed.

The other problems are minor slips (listed below) and a few overstatements around Proposition 5, U3 and R_crit.

## 1. Verdict per row of the results table

| row | verdict |
|---|---|
| H (hierarchical coordinates, block diagonal at leading order) | **holds**. I re-derived it by hand and checked it to 10⁻⁹⁶–10⁻¹²¹ with my own code |
| B (leading blocks) | **holds**. Wording fix: "every even block is −2Γ₂ᵉ" should read "every interior even block is Jᵀ(−2Γ₂ᵉ)J; the triple's block is 8 log 2, and the top block carries an extra 2 for 𝒱_L" |
| C (positivity, thresholds) | **holds with correction**. For ν = 4 the D threshold is D ≤ 0.0976, not 0.053: κ was dropped. The stated value is conservative, so no logical damage. The ν\* value 0.064 is right |
| U1(a) (pencil determinant) | **holds** for the report's own pencil A_lead. The referee's (a), as posed for the same-scale pencil, is not proved but superseded. What FD needs (invertibility with poly(ℓ) bounds) is obtained by another route. The corrected Theorem 1 is exactly the referee's (b) |
| T (closed-form even transfer) | **holds** as algebra in the leading-order one-way model [P]. I re-derived T(ℓ) by a cleaner route: global stationarity, differencing K_n, dropping terms of relative order R₀⁻². det T = ab + 4es_u is ℓ-free and tr T = a + b + 2eℓ. Its identification with the true transfer is [S]+[N], as labelled. Inconsistency: the row says "up to O(R₀⁻²)", while §4.1 and §9 say O(ℓᵏR₀⁻¹) |
| T′ (T matches measured transfers; R_crit) | **holds as [N]**. Every quoted measured value matches the files in `round4/` and `round4/review/`. Overstatements: "every" (at R₀ = 10² it is 5% low), and the R_crit enclosure is [P+C] only as a model quantity |
| L-C (coupling bounds) | **holds with corrections**. The enumeration (T1)–(T6) is complete, and every order checks by hand and in my own numerics. (i) must include CD(1 + log 1/D) from (T3). (T5) for a < L drops a factor D². (T7) is not a term. [P] given (K) [M], with constants not explicit |
| L-D (inverse decay, path counting) | **holds** given L-C. ‖Â⁻¹‖ ≤ 2/γ is ℓ-free because Â ≥ (γ/2)I; the ℓ-weighted X directions only help. The Neumann series, path count, merged-top distance and exponent pattern all check |
| FD (Theorem 1) | **holds with correction**. The displayed bound C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}(R₀ + 1/D) is **not proved**. The proof gives Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}·R₀/D. FD with a = 2 (any a > 1) still follows |
| B₃ (Theorem B at s = 3) | **holds**, at [P+C] given (K) [M], Krawczyk and Sylvester [M], and the inherited round-2/3 items |
| FD-N (numerics) | **holds [N]**. Two small descriptive slips (see §3) |
| tuned | **[S], fair** |
| A₃ | correctly **not proved** |

## 2. Errors, each with its correction

**E1. Theorem 1 display (substantive; FD unaffected).**
- Step 4 gives |𝔐_L| ≤ C_L(1+ℓ)^{L+1}R₀/d_L. This is because odd blocks L−1 and L are merged, so the top block inherits the scale of block L−1. Step 5 then correctly writes Φ ≤ C_L(1+ℓ)^{L+1}[R₀/D + 1/D + R₀(1 + log 1/D + Lℓ)^{1/2}] and says "which gives the claim".
- R₀/D is not bounded by (R₀ + 1/D)·polylog. Take D = 1/R₀: R₀/D = R₀², while R₀ + 1/D = 2R₀.
- **Correction.** Replace the display by Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1 + log 1/D)^{1/2}·R₀/D.
- The R₀ + 1/D shape is true numerically. In my run in the report's own coordinates, 𝔐_L of a level-(L−1) zero is 5.34·10⁴ against R₀/d_L = 1.3·10¹⁴ (R₀ = 10¹², D = 0.05). This matches `explore_scaling.out` from independent code.
- A plausible repair [S], not checked: do not merge the top pair. Give the top hop the weight CD²(1 + log 1/D) of exception (iii) in the path count. That would give |𝔐_L| ≲ (1+ℓ)^L(R₀D log(1/D) + 1)/d_L, hence R₀ + 1/D up to logarithms.

**E2. Lemma C (i) and Lemma D step 1.**
- (T3) puts terms of size D(1 + log 1/D) inside even block L, for example 2λd_L·y_V·y_{L,q}. Lemma C (i) states CD²(1 + log 1/D).
- My numerics confirm the within-block-L even entry tracks λd_L: 0.026 at D = 0.05 and 2.1·10⁻⁶ at D = 10⁻⁶.
- **Correction.** In (i) and in the condition of Lemma D step 1, read C(1+ℓ)R₀⁻¹ + CD(1 + log 1/D). This is harmless.

**E3. (T5) for a < L.**
- "≤ CR₀⁻²(1 + log(1/D) + Lℓ)" is not ≤ C(1+ℓ)R₀⁻² uniformly in D.
- **Correction.** The true bound is ≤ C(D/ν)²R₀⁻²(1 + log(ν/D) + ℓ) ≤ C′(1+ℓ)R₀⁻², using that x² log(1/x) is increasing for small x.

**E4. §3.3 threshold table, ν = 4 row.** |λ| ≥ 4.3288 with |λ| = log(ν/D) − κ, κ = −0.61593, gives D ≤ 0.0976. The value 0.053 omits κ. The ν\* row (0.0649) is right.

**E5. (T7)** is not a term of cᵀGc. The factor (1+ℓ) in (ii) comes only from the chain (T2) and from log(1/d_a) ≤ log(1/D) + Lℓ in (T5)–(T6). **Correction:** replace (T7) by that sentence.

**E6. Error order in Proposition 5.** Row T says "up to O(R₀⁻²)"; §4.1 and §9 say O(ℓᵏR₀⁻¹). Use the latter. The 5% gap at R₀ = 10² is first order.

**E7. Convention for D.**
- Round 4 §6.1 uses D for the top-level scale: D_m = δ/(4ν), hull radius νD_m, and h_m = D_m T_m^{−K′L_m}.
- The report uses D for the outer edge νd_L.
- This costs only a factor ν, absorbed in C_L and D_L, but it should be stated.

**E8. Trivia.**
- Step 5 should read log(2/h): the smallest |t_i| is h/2.
- In Lemma D, N ≤ 6 per sector.
- The scripts call Proposition 5 "Prop. 4".

## 3. Overstatements, each with a corrected sentence

- **§0 FD row and §7.2.** Replace "Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}(R₀ + 1/D)" with: "Φ_ζ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}·R₀/D. The sharper shape R₀ + 1/D (up to logarithms) is [N]."
- **§7.2 Remarks.** Replace "Up to logarithms the bound is R₀ + 1/D…" with: "Up to logarithms the proved bound is R₀/D. The numerics show max(R₀/(2.7ℓ), c/(D log 1/D)) [N]."
- **§8.2.** Replace "This is the shape R₀ + 1/D of Theorem 1" with: "This is the shape R₀ + 1/D up to logarithms [N]. Theorem 1 proves R₀/D."
- **§4.1 and bottom line.** Replace "This derives the value condition from the s = 3 kernel itself" / "U3 is settled" with: "In the leading-order one-way model (homogeneous kernel, terms of relative order R₀⁻² dropped), the spectrum of the even transfer is ℓ-independent exactly when e = 0 [P for the model]. That the model gives the transfer of the full problem is [S], supported by 4–5-digit agreement [N]."
- **T′ and §4.1, R_crit.** Replace "R_crit ∈ 1.6179454·10⁹ ± 40 [P+C]" with: "The crossing of the leading-order model, det(T(ℓ)+I) = 0, is enclosed in exp(21.2044228858 ± 10⁻¹¹) = 1.6179454·10⁹ ± 40 [P+C]. That it is the R_crit of the full problem is [S]+[N]."
- **T′, "reproduces every measured even transfer".** Replace with: "…for R₀ ≥ 10³ to the printed digits; 5% low at R₀ = 10²."
- **§5 numerical summary.** Replace "even entries two blocks apart like R₀⁻³" with "R₀⁻² or R₀⁻³". The shift–shift term of (T1) is R₀⁻², and Q0–V1 has exponent −2 in `explore_A.out`.
- **§8.1.** "for L ≤ 4": the spectra are for L ≤ 3. L = 4 gives only λ_min, in `check_decay`.
- **Bottom line on [M] inputs.** Add: "and the extension of (K) to a complex sector-disc for the Cauchy estimates of (T6)." Round 4 used (K) on the real line only.
- **Measured value at 10⁸.** The quoted 0.8410 comes from `deep_nu4_1e8_L16.out`, whose balls blew up (relative radius 10⁹⁹). It is a midpoint value [N], not an enclosure. The 10⁹ and 10¹⁰ values are confirmed by the referee's `_p13` runs, which have radius 0.

## 4. What I checked, item by item

1. **Target.**
   - FD (round 4 §6.1): ∃a ≥ 1 ∀L ∃R_L, C_L, D_L ∀R₀ ≥ R_L ∀D ≤ D_L: max Φ ≤ C_L(R₀/D)^a. The constants may depend on L and the shape, not on R₀ or D.
   - The corrected Theorem 1 implies FD for every a > 1, for example (1+ℓ)^{L+2} ≤ C_{L,ε}R₀^ε.
   - Non-explicit R_L, D_L, C_L are fine: L_m is defined as a max over a finite set, and for each fixed L the conditions hold eventually.
   - The family (symmetric triple, d_n = hR₀ⁿ, h = D/(νR₀^L)) is round 4 §5's, matching `fix_family.py` and `indep_phi.py`. The only difference is the factor ν in D (E7).
2. **Lemma 1.**
   - I re-derived the Taylor coefficients of (t_p − s)² log(|t_p − s|/d_n): t_p² log X_p, −(2t_p log X_p + t_p), log X_p + 3/2, and φ_j = −2(j−3)!/(j! t_p^{j−2}).
   - The factor 2 counts the two orders of each pair. The split by the higher level is exhaustive, and the diagonal gives 0·log 0 = 0.
   - R₀ ≥ 8ν gives a ratio of at most 1/8.
3. **§2.2 coordinates.**
   - Λ is invertible: the coordinates and the g_n determine each other linearly, with dimension 3L + 2 (even) and 3L + 1 (odd).
   - I checked the g_n formulas, the dressing, 𝔐_n = (1−q)𝔐_{n−1} + 2Xᵀz′_n, and the coefficient sizes on levels k−1, k, k+1.
4. **Lemmas 2 and 3.**
   - By hand: B₀, the Sherman–Morrison step 2z_nᵀΓ_oz_n + 2𝔐b₀ᵀz_n = 2z′ᵀΓ_oz′ − (p_b/2)𝔐², and the normalised even energy.
   - Numerically (below), to working precision.
5. **Lemma 4, (H1)–(H3), Courant–Fischer.**
   - Courant–Fischer: positive on a 2-dimensional subspace gives λ₂ > 0, and det(−Γ₂ᵉ) > 0 then makes the third eigenvalue positive.
   - `certify_blocks.py` encloses what the table says. The box radius is 1.0000000017·10⁻³⁰ ≥ round 4's 10⁻³⁰, and the 150-digit root lies 5·10⁻⁶¹ from the centre.
   - The second perfect-screen root gets (H1)–(H3) from (S1)–(S3), with a non-explicit c₀.
6. **Lemma C.**
   - The enumeration is complete: hom part = A_lead + (T1)–(T4); ρ part = (T5) same level + (T6) cross level.
   - Tails: |k − k′| ≤ (a−i)+1 ≤ 2(a−i) (odd) and ≤ (a−i)+2 ≤ 3(a−i) (even). Both check.
   - (K) is correct [M]: zK₁(z) = 1 + (z²/2)log(z/2) + (z²/4)(2γ−1) + O(z⁴ log z), so κ = γ − ½ − log 2 and ρ ≈ (x⁴/8)log|x|.
   - The sector extension is legitimate: the disc |z − t_p| ≤ t_p/2 lies in |arg z| ≤ π/6.
   - No log(1/h) or L-dependence enters except through d_a² log(1/d_a), the path count and Lemma E.
   - Exception (iii) is real: about 6·10⁻⁴ at D = 0.05, independent of R₀, and ∝ D² log(1/D).
7. **Lemma D.** Checked as above. In the report's coordinates, the inverse decays at least like (Cℓ)^d R₀^{−d} (even) and faster in the odd sector.
8. **Theorem 1 and Lemma E.**
   - Steps 1–3 and 6 check. Step 4 and step 5 contain E1.
   - Lemma E: k(0) − k(δ) ≤ δ²(log(1/δ) + 7/3) is proved correctly. Numerically the ratio is ≤ 0.982 on [10⁻⁴⁰, 1].
   - k_{5/2}(0) = 4/3 and k(0) − k_{5/2}(0) = 2/3. Round 3 (1.1) at σ = 3/2 gives the factor √3, from round 2 §1.2 step 6 (σ ≥ 1).
9. **Proposition 5.**
   - T(ℓ), det T and tr T re-derived. The R_crit formula det(T+I) = (a+1)(b+1) + 2eℓ + 4es_u = 0 checks.
   - Quoted data versus files: the 10²–10⁵ values match round4 §2.1; 10⁸–10¹² match `deep_*.out` and `_p13.out`; 10²⁰–10⁵⁰ match `deep_nu4_largeR0.out`; ν\* ± 0.1 match `even_transfer_scan.out`. All match.
10. **Corollary 7.3 inputs.**
    - From this report:
      - (H1) from round 4 (D1)/(S1), which rest on Krawczyk [M];
      - (B1)–(B5) [P+C], with Sylvester [M] and Courant–Fischer;
      - Lemmas 1–3 [P], Lemma 4, Lemma C (needs (K) on the sector-disc [M] and k = 2|x|K₁ [M]), Lemma D and Lemma E;
      - round 3 Lemma 4.5 steps 1–4.
    - From round 2 and round 3:
      - the round-2 moment lemma (1.1) at σ = 3/2, which review_round4 §3.1 checked;
      - the round-4 §6.1 reduction, through round 3 §5.2: Lemma 5.1, Lemma 5.2, tool (a), (Φ2), the rank update, Lemma K3;
      - the round-2 §1.6 converse row bound (`fracEnergy_mul_le` [M]).
    - From round 1:
      - relative separation by construction (or PolyΦ plus the n = 2 first-moment lemma);
      - zero counting;
      - the synthetic sense of the statement (review_triple F5).
    - Implicitly, the correctness of arb.
11. **Honesty of [P+C].** The label is honest once three things are made explicit: the conditioning on (K) [M], E1, and the relabelling of R_crit and U3. Lemma C is written as a terse one-line-per-term enumeration. The orders are right, but it deserves a full write-up.

## 5. What I reran and what I wrote

All my files are in `round5/review/`. Every run used `nice -n 10 timeout 1200 python3 -I`.

- **`certify_blocks_copy.py` → `rerun_certify_blocks.out`.** Identical to the stored output apart from timing. ALL PASS, in 0.05 s.
- **`copies/even_block_check.py`.** Identical: 0.356371, 0.959192, 1.68444 and 0.453818, 0.821185, 1.725.
- **`copies/explore_A.py`**, run at small size (star_hp L = 2, R₀ 10⁶/10¹², dressed; nu4_hp L = 1, D = 10⁻⁶) → `rerun_small.out`. The pattern is as claimed, including exception (iii).
- **`ref_lemmas123.py` → `ref_lemmas123.out`** (my own code, mpmath at 120 digits; star at (R₀, L, D) = (100, 3, 0.05), nu4 at (10⁴, 2, 10⁻³)). Relative errors:
  - Lemma 1: ≤ 3.7·10⁻⁹⁶;
  - Lemma 2: 2·10⁻¹²⁰;
  - Lemma 3: ≤ 7.5·10⁻¹²¹;
  - B₀: exact;
  - the g_n formulas: ≤ 10⁻¹⁰³;
  - the normalised even energy: ≤ 7.5·10⁻¹²¹;
  - 𝔐_n = 2Xᵀz′_n: ≤ 10⁻¹¹⁹.
- **`ref_blocks.py` → `ref_blocks_star.out`, `ref_blocks_nu4.out`, `ref_inverse_decay.out`.** A = ΛᵀGΛ in the report's own coordinates, with the exact kernel 2xK₁ (arb).
  - Even adjacent coupling ≈ ℓ/R₀: 1.6·10⁻⁵ at R₀ = 10⁶ and 3.0·10⁻¹¹ at 10¹².
  - Even at distance 2: ≈ R₀⁻². Odd adjacent: ≈ R₀⁻².
  - Odd pair (L−1, L): 6·10⁻⁴ at D = 0.05 for any R₀, and 10⁻¹² at D = 10⁻⁶.
  - Even entry within block L ≈ λd_L, which is E2.
  - λ_min(A) = λ_min(A_lead) to 4 digits, and the even–odd cross block is exactly 0.
- **`lohoelder_check.out`.** The log-Hölder ratio is ≤ 0.982.
- **D thresholds, recomputed:** 0.0649 for ν\* and 0.0976 for ν = 4.
- **Not rerun:** the full `run_all.sh` (12 minutes). I compared its stored outputs with the report's text instead.

## 6. Recommendation for the notes

- **May enter at [P].**
  - Lemmas 1–3 (hierarchical energy, dressing, normalised even form).
  - Lemma D.
  - Lemma E.
- **May enter at [P+C].** Lemma 4 with (B1)–(B5), with the ν = 4 threshold corrected to 0.098.
- **May enter at [P], given (K) [M], with corrections.** Lemma C, with (i) corrected (E2), (T5) corrected (E3) and (T7) dropped (E5). Constants are not explicit. Ask for a full term-by-term write-up.
- **Theorem 1, only in its corrected form,** Φ ≤ C_L(1+ℓ)^{L+2}(1+log 1/D)^{1/2}R₀/D: [P+C] given (K) [M], Krawczyk and Sylvester [M]. The R₀ + 1/D shape is [N], with a repair route that is [S].
- **FD for (μ\*, ν\*), (4.6355…, ν\*) and (μ_∞, 4), with a = 2:** [P+C] given (K) [M].
- **Theorem B at s = 3.** The README row "Theorem B at s = 3 given FD" can become "Theorem B at s = 3: [P+C], given (K) [M], Krawczyk and Sylvester [M], and the round-2/3 items as passed". Mark it as checked by one referee instance, with no human check.
- **Proposition 5.** [P] as algebra of the leading-order model. Its identification with the full problem is [S]+[N].
  - U3: "answered in the leading-order model".
  - R_crit = 1.6179454·10⁹ ± 40 is a [P+C] enclosure of a model quantity only.
- **Unchanged.** A₃ stays open, and the tuned family stays [S].
- **To remove the last [M] input.** Prove (K) on the sector-disc from the subordination formula, k(z) = 2∫₀^∞ e^{−r−z²/(4r)} dr, as round 3 K1 does.

**My judgement** (modelled, not a result): FD as corrected is correct with probability about 0.9. Theorem B at s = 3 holds given the inherited items with probability about 0.85.
