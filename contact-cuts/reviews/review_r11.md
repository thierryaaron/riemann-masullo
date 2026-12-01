# Referee report on `docs/round11_corner_bound.md` (E11 at order s: the corner term without the rank factor)

Adversarial referee, 1 December 2026. I read `docs/round11_corner_bound.md` (612 lines) in full, both scripts and the three output files. I checked every step of Theorems 1 and 2, Lemmas A and B, Corollary 2.1, §4 and §5 against the places they cite: `writeup.md` §§3.1–3.2, 5.2–5.5, 6, `round9.md` §§1.1, 1.2, 1.6 (M3), 2.2–2.6, `round8.md` §4, `round7.md` Lemma S9, `round6.md` Theorem S7 and Prop O2, and `review_r9.md` §3.1.

Markers: [C] checked by me here, [N] numerical (script named), [M] from memory. No web access, no Lean, no 2026 RH material. Everything I ran is in `referee/review_r11/order_s/`, under `nice -n 10 python3 -I`, at most two processes at a time. The only file I wrote in the author's folder is this report.

---

## 0. Verdicts

| # | item | verdict |
|---|---|---|
| 1 | **Theorem 1** (M₀, repairs (a) and (b) folded in) | **holds** [C]. The closed form Σ_±‖k̃(· + iβ_±)‖² = (π²/2α)sec(πc/2α) is right (the two numerators π − 2θ_± add up to π), so the horizontal-side bound is K_c^{1/2}(t₂ − t₁)^{1/2} and C(α, c) = 2K_c^{1/2}. It reproduces my earlier HSB0 values exactly (9.708 at c = 0, 11.54 at c = 0.5, width 30). The tail constant C_h = α^{−1/2}(1 − e⁻²)⁻¹ is right |
| 2 | Lemma A (HS norm of a weighted line evaluation, from M₀ or H_s) | **holds** [C] |
| 3 | **Lemma B** (Ξ_K = Ξ⁽¹⁾ − Ξ⁽²⁾, decay up to the cuts, constant 4.2) | **holds** [C]. The gap it closes is real. B3.2(ii) is stated only away from both cuts, and B3.2(i) carries e^{μ(t_{i′})} without the decay that B3(b) step 3 needs for the cross term near t_i. Every numerical constant checks. [N] the measured constant is ≤ 0.15 in six configurations (claimed 4.2), and Ξ_K passes a mean-value test across both segments |
| 4 | Added hypothesis μ_w ≤ μ_s(α)/2 | **holds, and needed** [C]. Lemma M3 is applied to the two-centred weight, whose defect is that of S9 at rate 2μ_w (round9.md:59). Round 9 states M3 with μ ≤ μ_s for both weights, which is the gap review_r9.md:155 flagged. E11s's reading is the safe one |
| 5 | Theorem 2, step 0 (order-s factorisation, Theorem S7 uniform in Λ and c) | **holds** [C] (round6.md:267–269 states C_{KL,s} independent of Λ and c) |
| 6 | Step 1 (B3(b)'s decomposition R^{(s)}_c = P_id + P_Ξ − P_cl − P₁ − P₂) | **holds** [C] |
| 7 | Step 2 (P_id and P_Ξ Hilbert–Schmidt, the constant 1.9, I_ℓ) | **holds** [C]. [N] I_ℓ reproduced (11.71, 10.82, 10.39) |
| 8 | Step 3 (P_cl Hilbert–Schmidt, Q̂-free, no η₀-loss via the fixed margin η₁) | **holds** [C] |
| 9 | Step 4 (P_i Hilbert–Schmidt, localised at rate ν) | **holds** [C], with one false intermediate inequality (F1 below, no consequence). [N] at the largest admissible μ_w = σ″/4 the sup bound for g_i holds with ratio ≤ 0.015 |
| 10 | Step 5 and the constants Γ, C_a, C_b | **hold** [C] |
| 11 | Corollary 2.1 | **holds** [C]. R^{(s)}_c has rank ≤ \|K\|, so "is Hilbert–Schmidt" is automatic. The content is the bound, which holds |
| 12 | (a2″), (a3″) | **hold** [C], with a constant slip (F2) and one unstated point about η₀ at shared cuts (U2) |
| 13 | α < 4/d from the upper count, via Prop O2 run in S″ | **holds** [C] |
| 14 | d ≤ 7 at a = ½ under (S) | **arithmetic holds** [C]. The scope caveat (no sourced (S) beyond degree 1) is stated correctly |
| 15 | BS23 and BS26 rows, fringes | **hold** [C]. The fringe paragraph needs \|t − g\| ≥ η₀ for Lemma B (U4) |
| 16 | Order-s numerics (`num/r11_e11s_corner.py`) | **hold** [N]. The script implements what §5 says. I reran s = 2, L = 16 and got every printed digit back. Every number in Tables N1 and N2 and in readings 1–5 matches `num/r11_out_s2.txt` and `num/r11_out_s3.5.txt` |

**Bottom line.** **β₀ < 2 holds at order s.** Its status is [P given the refereed round-8/9 inputs]: Theorem B3(a), Lemmas B3.1–B3.3 and M3 (checked by review_r9), Theorem S7 through Lemma S12 (checked by review_r8), Lemma S9(a) and F3. With this report the order-s argument of E11s is refereed. I found two failures, both cosmetic, and four unclear points, none of which touches the exponent. The limits are those E11s states itself. The constants C_{KL,s}, C_s(α), C′_s and μ_s(α) are not evaluated for s > 2, and the proved localisation rate ν is small, so W_s is about 10³ log T at s = 2 and the size condition holds only for T beyond roughly 10⁴–10⁵. The concrete gain is unconditional. Gap O holds for α < 4/d from the upper count alone. The (S)-conditional gain to d ≤ 7 has no sourced instance beyond degree 1.

---

## 1. Failures, with repairs

**F1. Theorem 2, step 4, middle region (round11_corner_bound.md:395).** The text says the exponent between t_m and t_{i′} is ≤ max((μ_w − σ/2)D, (μ_w − σ″)D/2) ≤ −(3/8)σ″D. The first entry is (μ_w − σ/2)D ≤ (σ″/4 − σ/2)D. Since σ/σ″ = 1 + η₀/α, this is ≤ −(3/8)σ″D only when σ ≥ (5/4)σ″, i.e. η₀ ≥ α/4. For the small η₀ that §4 uses (η₀ = 1/log log T) and μ_w near σ″/4, the value at y = t_{i′} is about −σ″D/4, not −(3/8)σ″D.
- *Repair.* Replace "≤ −(3/8)σ″D" by "≤ −σ″D/4", which holds since σ ≥ σ″. The next line ("All three are ≤ −σ″D/4") and everything after it use only that.
- *Consequence.* None.

**F2. (a3″), the dyadic sum (round11_corner_bound.md:482).** 1 + |t_j| + |t_{j+1}| ≤ 1 + 2^{j+1} + 2^{j+2} ≤ 2^{j+3}, so the factor is 2^{(j+3)β₀}, not 2^{(j+2)β₀}.
- *Consequence.* A constant factor 2^{β₀}. None.

## 2. Unclear points

**U1. Unevaluated constants and the size of T₀.** C_{KL,s}, C_s(α), C′_s and μ_s(α) for s > 2 are round 9's U5. At s = 2, α = 1, μ_w = μ₀/2 = 0.01 and κ = αμ_w/2 give ν = 0.005, and W_s ≤ T/2 needs T ≳ 3·10⁴ (η₀ = 0.3, β₀ near 2). E11s §3.7 says this. The statement is asymptotic, like Prop O10's T₀ (review_r7 F1).

**U2. η₀ at a cut shared by two clusters.** In (a2″), η₀ = η₀(T_j) is chosen per cluster, so the cut t_{j+1} enters K_j with η₀(T_j) and K_{j+1} with η₀(T_{j+1}) < η₀(T_j). Q̂ depends on η₀ through μ. This is harmless, because μ increases with η₀ (domain monotonicity of the S″ Green function), so a cut chosen with the larger η₀ serves both clusters. Alternatively, fix η₀ small enough for the margin 2 − β₀, as B4.1 allows. (a2″) should say which. Round 9's (a2′) has the same silence.

**U3. Lemma M3's hypothesis for h_cl^∞.** round9.md:256 states M3 for "h^∞_{μ,t} … or the two-centred h_cl^∞" under μ ≤ μ_s(α). For h_cl^∞ the defect is at rate 2μ (round9.md:59), so the hypothesis should read 2μ ≤ μ_s(α). E11s assumes μ_w ≤ μ_s/2 and is therefore safe. Round 9's statement of M3 should be amended to match.

**U4. Fringes.** The fringe paragraph (round11_corner_bound.md:491–493) applies Theorem 2 to a fringe between a cut t and a grid height g with |t − g| ≤ 3/2. Lemma B needs t₂ − t₁ ≥ η₀. If |t − g| < η₀, either move the cut within its range or merge the fringe into the neighbouring cluster. Fringes do not enter C5.3, so nothing depends on this.

## 3. Details

### 3.1 Theorem 1 [C]

- *Step 2, closed form.* With θ = π|β|/4α, ‖k̃(· + iβ)‖² = (π/4α)∫da/(sinh²a + sin²θ) = (π/4α)·2(π − 2θ)/sin 2θ. For β_± = ±α − c, 2θ_± = π/2 ∓ πc/2α, so sin 2θ_± = cos(πc/2α) and the numerators add up to π. Hence Σ_± = (π²/2α)sec(πc/2α), and (2π)^{−1/2}(Σ_±)^{1/2} = K_c^{1/2}. `num/r11_out_constants.txt` item 1 agrees to ≤ 4·10⁻¹⁵ at twelve (α, c) pairs. My earlier HSB0 (referee/review_r11/out_part1, part 3) is 9.708 at c = 0 and 11.54 at c = 0.5, width 30. Both equal 2K_c^{1/2}·30^{1/2}.
- *Step 5(b), tail.* For a := π|u|/4α ≥ 1, sinh a ≥ (1 − e⁻²)e^a/2. Then ∫_{|u|≥W}|k̃|² ≤ 2(π/4α)²·4(1 − e⁻²)⁻²(2α/π)e^{−πW/2α} = (π/α)(1 − e⁻²)⁻²e^{−πW/2α}. Summing over ± and multiplying by (2π)^{−1/2} gives C_h = α^{−1/2}(1 − e⁻²)⁻¹. πW/4α ≥ 4 log T from the definition of W. `num/r11_out_constants.txt` item 2 confirms the tail bound at 18 points.
- Steps 3, 4, 5(a) and 6 are my repairs (a) and (b) and the assembly of my earlier report, written out correctly.

### 3.2 Lemma B [C]

- *Step 1.* Ξ_K = (1_{>t₁} + B″I₁) − (1_{>t₂} + B″I₂). Each bracket is continuous across its segment, by the Plemelj jump of B3.1(a) (left minus right of I_j is 1/B″ for upward orientation). So each is holomorphic on S″.
- *Step 2.* The b-range of the v-integral has length π/2 inside [−π/2, π/2], which gives ½e^{μ}min(arcsinh(1/|X|), 2.4e^{−|X|}) (review_r9 §3.1). I checked each inequality:
  - 4/(σ″η₀) = 16α″/(πη₀) ≤ 7.7α/η₀.
  - arcsinh z ≤ log(1 + 2z).
  - 1 + 8α/η₀ ≤ 8(2 + α/η₀).
  - ½(log 8 + L₀) ≤ 1.25L₀ for L₀ ≥ log 4, which holds since η₀ ≤ α/2.
  - 1.25e = 3.40.
- *Step 4, the disc average.*
  - The marginal density of Re ζ′ on a disc of radius r is ≤ 2/(πr).
  - ∫_{|u|<r}log(r/|u|)du = 2r, so the average of log₊ is ≤ 4/π.
  - 32α″/(πη₀) ≤ 15.3α/η₀ ≤ 16α/η₀, and log 16 = 2.7726 ≤ 2L₀ for L₀ ≥ 1.3863. Hence log(1 + 8/(σ″η₀)) ≤ 3L₀. The margin is a rounding hair, but the inequality holds.
  - 2 ≤ 1.45L₀ e^{μ} holds because e^{μ} ≥ 1 and L₀ ≥ log 4.
  - e^{−π/16} = 0.822 ≥ 3.41/4.2 = 0.812.
- [N, `referee/review_r11/order_s/lemmaB_check.py` → `out_lemmaB.txt`. Independent code. The vertical form is computed with graded Gauss panels refined towards Im ζ and towards the zeros next to each cut.]
  - Six configurations: random depths with boundary zeros at α = 1 and η₀ ∈ {0.3, 0.05}, shallow pairs at distance 0.01–0.02 across both cuts, a cluster of width exactly η₀, and α = 0.4.
  - Results (`out_lemmaB.txt`, and `out_lemmaB_D.txt` for D):

    | config | μ(t₁), μ(t₂) | Lemma B ratio, within η₀/2 of a cut / elsewhere | step-4 ratio (i = 1, 2) | mean-value error |
    |---|---|---|---|---|
    | A, α = 1, η₀ = 0.3 | 5.53, 4.91 | 0.038 / 0.058 | 0.004, 0.004 | 1.9·10⁻¹⁴ |
    | A′, η₀ = 0.05 | 3.96, 3.34 | 0.048 / 0.057 | 0.006, 0.005 | 1.5·10⁻¹⁴ |
    | B, shallow pairs, η₀ = 0.3 | 6.34, 9.08 | 0.019 / 0.053 | 0.002, 0.000 | 1.7·10⁻¹⁴ |
    | B′, η₀ = 0.05 | 4.19, 4.55 | 0.034 / 0.053 | 0.005, 0.002 | 2.9·10⁻¹⁴ |
    | C, width η₀ = 0.3, \|K\| = 1 | 8.50, 6.20 | 0.004 / 0.006 | 0.000, 0.000 | 1.2·10⁻¹⁴ |
    | D, α = 0.4, η₀ = 0.2 | 2.69, 2.19 | 0.141 / 0.147 | 0.013, 0.015 | 1.3·10⁻¹⁴ |

  - The constant 4.2 is very generous, by a factor of about 30. The bound has the right shape, including within η₀/2 of the cuts, where B3.2(ii) says nothing.
  - The step-4 ratios use the largest admissible μ_w = σ″/4, the worst case for the three-region bookkeeping.
  - The mean-value test averages Ξ_K over circles of radius 0.04 (scaled for small η₀ and α) that cross V″(t_j). Values of Ξ_K differing from the centre by a jump of 1 would show up at order 1. The jump of Ξ_K across Re z = t_j, measured at ±10⁻⁶, is ≤ 4·10⁻⁴, consistent with a derivative of size e^{μ}.
  - A first version of the script, with quadrature refined only towards Im z, gave mean-value errors of 10⁻¹ for configuration B. Zeros at distance 0.01–0.02 from a cut make 1/B″ sharply peaked on the segment. Refining the panels towards those zeros removed the error. All the numbers above come from the refined version. The first D run placed one test circle outside S″ for α = 0.4, and the rerun in `out_lemmaB_D.txt` fixes that.

### 3.3 Theorem 2 [C]

- *Step 0.* e^{−2cx} ≤ w^s_cosh and e^{2cx−8α|x|}w^s_cosh ≤ 2e^{(2|c|−6α)|x|}⟨x⟩^s ≤ C_s. Parseval then gives the weak representation, exactly as writeup Prop 6.1 step 1. Theorem S7 (round6.md:267–269) states C_{KL,s} independent of Λ and c, and Lemma S12 (refereed r8) extends it to every s > 0.
- *Step 1.* ψ₁ + ψ₂ = 1 gives G′_s(Ξ_KU) = G′_s(χU) + Σ_iG′_s(ψ_i(Ξ_K − χ)U). The cutoff facts hold on |Im z| ≤ 2α, since cos(σ Im z) ≥ 0 there, which covers S_{α+η₀/2} ⊂ {|Im| ≤ 5α/4}. I checked the three cases y < t₁, t₁ < y < t₂ and y > t₂ of |1_{(t₁,t₂)} − χ|.
- *Step 2.* 8α″/π ≤ 3.82α. log(1 + 4z) ≤ log 4 + log(1 + z) ≤ log 4·(1 + log(1 + z)). ½log 4·e = 1.88 ≤ 1.9. κ/α ≤ 0.9μ_w ≤ 0.9σ″/4, which gives the rate (3/4)σ″. For the tail, ℓ ≤ 1 + log 2 < 2 on |x| ≥ W_s ≥ α, and W_s ≥ 64α log T/π ≥ 14α for T ≥ 2. The P_Ξ tail uses (3/4)σ″ ≥ ν and η₀^{−J_s}L₀ ≥ 1.
- *Step 3.*
  - Lower bound on the weight: Re s_t ≥ |Re ζ − t| on |Im ζ| ≤ α, because p² − q² = X² + A² − (Im ζ)² > X² for s = p + iq (Lemma S9(a)). The normaliser satisfies s_{t₁}(t₂) ≤ t₂ − t₁ + A, so |h_cl^∞|⁻¹ ≤ e^{μ_wA − 2μ_wD}.
  - Upper bound: |s_t| ≤ |ζ − t| + A and the normaliser is ≥ μ(t₂ − t₁), so log|h_cl^∞| ≤ μ_w(2D + 5α/2 + 2A) on |Im| ≤ 5α/4.
  - h_cl^∞χ is bounded because 2μ_w < σ. B3.3 then applies with the fixed margin η₁ = min(1, α/2), on which h_cl^∞ and χ are holomorphic (A ≥ 3α/2 and 4α respectively). So this piece has no η₀-loss. That is right, and it is a small improvement on my sketch.
  - ∫_{D≥W}e^{−4μD} = e^{−4μW}/(2μ).
- *Step 4.*
  - h_iG′_sf ∈ H_s ⊂ H² by M3. It vanishes on Λ ∩ S to full order, because interior jets are all admissible in Θ_s. F3 division is isometric. |ω_i| ≤ e^{Φ̃(t_i)}e^{−ν|y−t_i|} follows from the definition of Φ̃ and from S9(a).
  - The j = i term of g_i is ≤ e^{(μ_w−σ″)|y−t_i|} ≤ 1.
  - For the j = i′ term:
    - beyond t_{i′}: (μ_w − σ/2)D ≤ −σD/4, since μ_w ≤ σ/4.
    - on t_i's side: the maximum is at y = t_m, (μ_w − σ″)D/2 ≤ −(3/8)σ″D.
    - between t_m and t_{i′}: the exponent is linear in r, so the maximum is at an end. See F1.
  - The cross-term transfer uses that Φ̃ is (κ/α)-Lipschitz and κ/α < σ″/4.
- *Step 5.* |N_∪| ≤ 4W_s gives ‖𝒥_c1_{N_∪}‖_HS ≤ 8C_{KL,s}W_s^{1/2}T⁻². Γ collects ‖P_Ξ‖_HS + ‖P₁‖_HS + ‖P₂‖_HS, with each P_i carrying both drops. C_b collects the four tails. The theorem's display agrees term by term.
- *What is new against my sketch (review §4).* The fixed margin η₁ for P_cl. The observation that the order-s Q̂-free leak carries no (t₂ − t₁)^{1/2} factor (my sketch carried one unnecessarily). Lemma B. All three are right.

### 3.4 §4: (a2″), (a3″) and the thresholds [C]

- (a3″): Σ_j[2^{−j}·C + j^C2^{(β₀−2)j} + 2^{−4j}] < ∞ iff β₀ < 2, with F2's constant. The size condition and e^{μ} ≤ T^{C₀} hold on both routes: O2 bounds μ itself, and on O12, B4.1 gives μ ≤ Q̂ + C log T (round9.md:518).
- **Prop O2 in S″.**
  - Every zero of S̄ is interior to S″.
  - Lemma 3.6a(b) in S″ gives sup_v(−log|b″_m(t + iv)|) ≤ −log tanh(π|t − γ_m|/4α″), so μ(t) ≤ Σ_m −log tanh(π|t − γ_m|/4α″).
  - O2's averaging (round6.md:358–368) with ∫−log tanh(π|u|/4α″)du = πα″ gives μ ≤ (α″d/2)log T + C log log T.
  - Φ̃ ≤ 0 gives Q̂ ≤ μ.
  - With η₀ = 1/log log T, the excess (η₀d/2)log T is o(log T), and Theorem 2's η₀^{−J_s}L₀ is (log log T)^{O(1)}.
  - Only the RvM upper count with leading coefficient d/2π enters.
  - So α < 4/d, for every a and every |c| < α.
- **O12.** Its κ enters only through ρ = (α/κ)C log T (round8.md:270–272). For the small κ ≤ 0.9αμ_w this is a larger multiple of log T, still inside the (log T)² windows that (S) controls. So d/4 + o(1), and with B4.1, d ≤ 7.
- **Scope.** The table's source column agrees with round9.md:761–765. (S) has a source only for ζ and (secondary) Dirichlet. Hecke L-functions of degree ≥ 2 have none. RvM for Hecke L-functions rests on Palojärvi Thm 5.2 given Selberg-class membership [M in round 9].
- BS23, BS26: as in my earlier report.

### 3.5 Numerics [N]

- *The script.*
  - Representers k_p = e^{ρ̄_px}/w_c reproduce ev_p(u) = Σu e^{ρ_px}dx = U(γ_p) for centre-line zeros.
  - Gc[p, q] = ev_p(k_q), Vc = Kc·Gc⁻¹ is the dual basis, and Π′_K = Σ_{q∈K}v_q ⊗ ev_q is the order-s cosh cluster projection.
  - G_s is the max-weight orthogonal projection onto {ev_p = 0}.
  - The SVD of √W_c·Z·L_c, with GcK = L_cL_c^*, gives the H_s singular values.
  - On the line c = 0, U = k_p becomes F(y − γ_p).
  - μ = −Φ″(t) at v = 0 is correct for centre-line zeros, because |b″_m(t + iv)| increases with |v| (Lemma 3.6a(a) in S″).
- *Rerun.* `referee/review_r11/order_s/e11s_corner_copy.py 2 16` → `out_rerun_s2_L16.txt` reproduces the three L = 16 blocks of `num/r11_out_s2.txt` digit for digit.
- *The tables.* Every entry of N1 and N2 matches the output files. The derived readings check:
  - interior excess 2.17 and 21.77 at s = 2, constant in L.
  - ‖R‖_HS/‖R‖ = 1.32–1.48.
  - ΔX = 0.173 … 0.411 (·10⁻³).
  - (t₁⁻² + t₂⁻²) ratio 0.684.
  - e^{Q̂}/‖R‖ = 17, 5.9·10³ and 1.7·10⁴.
  - the ratios "2.6–51" and "5–230".
- *Limits*, as E11s says: centre-line zeros at c = 0 only, so Φ̃ ≈ −0.1 and the drop is μ alone. P_cl and P_i are not tested individually. My Lemma B check covers the Ξ_K part with off-line and boundary zeros.

## 4. Files (mine)

- `referee/review_r11/order_s/lemmaB_check.py` → `out_lemmaB.txt` (configurations A–C, and a first D run whose mean-value circle was misplaced) and `out_lemmaB_D.txt` (D, corrected, usage `lemmaB_check.py D`). It checks Lemma B and the step-4 sup bound with an independent implementation of Ξ_K in the vertical form, and tests holomorphy across both segments by the mean-value property. The circle-centre fix only rescales the centres by α, so for α = 1 the current script reproduces A–C.
- `referee/review_r11/order_s/e11s_corner_copy.py` → `out_rerun_s2_L16.txt`: an unmodified copy of `num/r11_e11s_corner.py`, rerun at s = 2, L = 16.
