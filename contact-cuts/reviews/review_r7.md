# Referee report on `round7.md` (Gap S at s = 2, Gap O with the geometry of the zeros)

Adversarial referee, round 7. I read `round7.md` (584 lines) in full and checked every [P] claim of S9–S11 and O8–O11, together with the repairs. I re-ran a representative subset of the `r7_` numerics and added checks of my own.

Where my files are:
- copies of the author's scripts, and their re-runs, in `referee/review_r7/run/`;
- my own scripts in `referee/review_r6/mine/` (`r7_threshold.py` → `out_r7_threshold.txt`).

Nothing in the document directory other than this file was written, and no repository or worktree was touched. I fetched nothing. The only external text used is Trudgian's paper (arXiv:1208.5846), which the coordinator fetched into `a local text copy of arXiv:1208.5846 (not included)`; I read it as data. Nothing from the November 2026 RH formalisation was used. Statements from memory are marked **[M]**.

**Scope facts I checked in `scope_7406_poswidth2/Frozen.lean`.**
- **The zero set.** `Z(χ)` is defined by `0 < order(χ ω, ·)` with `order = meromorphicOrderAt (continuedCompletedHeckeL χ)` (lines 79–89). These are zeros of the **completed** Hecke L-function, so there are no trivial zeros, and (Z1) [M] applies to every element of `Z(χ)`.
- **The field.** `variable {F : Type u} [Field F] [NumberField F]` (line 54). The row is for every number field F, i.e. every degree d.
- **The height threshold.** The bounds are of the form "∀ ω, ∃ T₀" (line 197). Only eventual bounds per type are needed, so lower-order terms affect T₀ and nothing else.

---

## 0. Verdicts at a glance

| # | item | verdict | where |
|---|---|---|---|
| 1 | Lemma S9: exact modulus bound, x₂ ≤ 0.27, δ_X = 0.153 | **holds**. The modulus bound is proved exactly. x₂ ≤ 0.27 holds numerically with a margin of 3·10⁻⁴, but its stated justification is incomplete (F2). δ_X = 0.1531 reproduced | :115–143 |
| 2 | S4″ step 6 (absolute-kernel Schur); Lemma S10 (localised β) | **holds**. Step 6 is repaired. S10 has a wrong constant (F4), and the s-dependence of S4″ is not tracked (F3) | :145–190 |
| 3 | Lemma C₂ at s = 2, loss (log T)^{5/2} | **holds**, with one omitted term (F5) and unevaluated constants | :171–250 |
| 4 | Theorem S11: Gap B void for α > \|a − ½\| + ½ given (Z1) | **holds** (the zero set has no trivial zeros, see above). Two repairable steps: the cap limit (F6) and μ for s ∈ (1, 2) (F3) | :252–287 |
| 5 | Lemma O8, Props O9, O10: K = π/2, main term d/4, error 2C_S log cot(π/8α), α\* = 13.97 | O8, O9, O10 **hold** given RvM. K = π/2 and d/4 are exact. **α\* = 13.97 is wrong**: 0.112 is not Trudgian's constant; with 0.111, α\* = **14.36** (F1). The threshold is exponentially sensitive to C_S (dα\*/dC_S ≈ −400). The lower-order terms matter only for T₀ | :319–405 |
| 6 | Prop O11: no O3 obstruction for ζ under Z1, Z2; tilt bound for a ≠ ½ | **holds** (a) and (c). (b) is labelled [P] but its last sentence is an interpretation (F8) | :407–422 |
| 7 | Repairs in O3 (F4), O7 (F5), tanh inequality | **hold** | :424–442 |
| 8 | E15′, E17′, E17″, E18 | all re-runs **reproduce exactly**. Two harder E18 cases of my own also satisfy the bounds | :289–311, :444–519 |
| 9 | Probabilities ≈ 0.035 and ≈ 0.065 | arithmetic holds except one sensitivity endpoint (F7). The row's Gap O factor is too high, because the row covers every number field and every type (§4) | :523–552 |

Count: **10 failures** (all minor or repairable; the only numerical headline affected is α\*, and it moves upward); **4 unclear points**. Everything else holds.

---

## 1. Failures

### F1. α\* = 13.97 for ζ rests on a constant that is not in the source (round7.md:46, :360, :397)

**What the paper says.** Trudgian, arXiv:1208.5846, Theorem 1 (`the local text copy of arXiv:1208.5846`, lines 20 and 45–47):
- |S(T)| ≤ **0.111** log T + 0.275 log log T + 2.450 for T ≥ e.
- 0.112 does not appear in the paper.
- Its Table 2 gives |S(T)| ≤ α log T for T ≥ T₀, with α = 0.260 at T₀ = 10⁶ down to α = 0.193 at T₀ = 10¹⁵.

**What I recomputed** (mpmath, `referee/review_r6/mine/r7_threshold.py` → `out_r7_threshold.txt`), using β(α) = ¼ + (1/π)∫_0^{2πC_S}G(x, i/2)dx:

| C_S | 0.1038 [M: a later bound, not checked against a source] | **0.111 (Trudgian, Thm 1)** | 0.112 (round 7) | 0.12 | 0.15 | 0.193 (Table 2, T₀ = 10¹⁵) | 0.26 (Table 2, T₀ = 10⁶) |
|---|---|---|---|---|---|---|---|
| α\* | 17.8 | **14.36** | 13.97 (reproduced) | 11.4 | 6.7 | 4.3 | 3.0 |

- With the correct leading constant the threshold rises from 13.97 to **14.36**, so the round's conclusion gets slightly stronger.
- The closed-form bound ¼ + 2C_S log cot(π/8α) gives only 11.5 (C_S = 0.111). The 14.36 needs the exact integral, which the text uses.
- **Sensitivity.** dα\*/dC_S ≈ −396 at 0.111. Roughly α\* ≈ (π/8)exp(3/(8C_S)), so α\* is exponentially sensitive to the leading coefficient of S(T).

**The lower-order terms.** They do not change α\*, because Prop O10 is asymptotic and only the coefficient of log T enters β. They do set T₀. With C_S(T) := 0.111 + (0.275 log log T + 2.450)/log T, the S-term alone gives β(α, C_S(T)) < 1 only for:
- log T > 56 at α = 5;
- log T > 263 at α = 10;
- log T > 1177 at α = 13.

The other o(1) terms of O10 (the window H = (log T)², the C₂ and O(α)/log T terms) push T₀ further. Since the frozen statements are "∀ ω, ∃ T₀" (`Frozen.lean:197`), this is harmless for the theorem. But "closed for α < 14.36" is a statement about astronomically large heights. At every height where S(T) bounds are numerically useful (T ≤ 10¹⁵, Table 2) the effective threshold is 3–4.

### F2. Lemma S9(d): x₂ ≤ 0.27 is true, but the stated argument is incomplete (round7.md:132–135)

- **The Λ-dependence is not "below 3%".** At α = 2, μ = 0.02, x₂ = 0.2515, 0.2658 and 0.2687 for Λ = 1, 5 and 20, a 6.8% change. Theorem S11 uses the *uncapped* weight. I ran the author's function at Λ = 10², 10³ and 10⁴: the limit is **x₂ = 0.2697** at α = 2, a margin of 3·10⁻⁴.
- **x₂ is not monotone on (0.05, 4).** The monotonicity argument covers only α > 4 and α < 0.05, and the grid {0.05, 0.25, 0.5, 1, 2, 4} misses a local maximum at α = 2/3, where A = max(3α/2, 1) switches branch. Fine scan with Λ = 10³: x₂ = 0.2508, 0.2608, **0.2644**, 0.2641 and 0.2612 at α = 0.64, 0.66, 2/3, 0.67 and 0.70.
- **x₂ here is a sup measured on grids**, not the analytic bound of S9(c). Inserting the Λ-free bounds of S9(c) (ε₁ ≤ 1.07μ, ε₂′ ≤ 2.6μ/A + 3.3μ², sup|ω − 1| ≤ 2.1μα, sup|ω′| ≤ 2ε₁) into Lemma S4 gives x₂ ≈ 0.30 at α = 2 (my hand evaluation).
- None of this matters for the logic, since only x < 1 is needed. But "[P, with numerically evaluated constants]" should read "x₂ ≤ 0.27 by grid sups (max 0.2697), ≤ 0.30 from the analytic bounds".

### F3. Theorem S11 for s ∈ (1, 2): the weight constant is only checked at s = 2 (round7.md:256, :271)

S11 takes "μ := min(μ₀(α), σ/4), and the exponential weights have x ≤ 0.27 (Lemma S9)". Lemma S9(d) evaluates Lemma S4, which is s = 2 only. For s ∈ (1, 2) the defect comes from Lemma S4″, whose constant C_β is not evaluated and diverges as s → 2⁻:
- β = 2 − s/2 → 1, and G_β′(u) ~ c|u|^{β−2}, so ∫|G_β′| ≍ 1/(β − 1) = 2/(2 − s).

So μ must depend on s, and the theorem holds with μ₀(α, s) and C(α, s). That suffices, since the row is per s, but the statement as written is not established for s ∈ (1, 2).

### F4. Lemma S10, the constant (round7.md:181)

C_β ≲ (1 + α/δ₀)/α undercounts for large α. Each zero with |X| < 1, i.e. |Re ζ − γ_m| < 4α/π, contributes up to (π/4α)C(1 + α/δ₀), and there are ≍ (1 + α)A_N log(3 + |y|) of them. Hence C_β ≲ (1 + α/δ₀)(1 + 1/α). Only C(α) changes.

### F5. Lemma C₂, proof (round7.md:221–222)

The four-term expansion of (h_iψ_iBR_j)′ omits h_i′ψ_iBR_j. It is bounded by ε₁‖h_iψ_iBR_j‖ ≤ 1.07μ‖·‖, so the omission is harmless, but the term belongs in the proof.

### F6. "Monotone convergence in the cap" (round7.md:137, :271)

At s = 2 the H_2 norm contains ‖(h_Λf)′‖, which is not monotone in Λ. The correct passage to the uncapped weight is:
- Fatou on the left;
- dominated convergence on the right, using |h_Λ′| ≤ 1.07μ|h_Λ| (Λ-free, S9(c)) and |h_Λ| ≤ e^{O(μα)}|h_∞|.

Repairable in two lines.

### F7. Row sensitivity range (round7.md:539)

Gap O = 0.55 and Gap S = 0.85 give 0.357 × 0.55 × (0.85·0.93·0.78) × 0.37 = **0.0448**, not 0.049. The lower end 0.024 is right.

### F8. Prop O11(b) labelled [P] (round7.md:414–416)

What is proved:
- Φ(y + iv) is even in v under (Z2) at a = ½;
- the window-averaged potential −(2π/|I|)ΣG₁(v, v_m) is even and convex, hence minimal at v = 0.

"Hence the collective (tent) part of D₀ vanishes identically" is an interpretation, not a statement about D₀. D₀ itself does not vanish: it is ≍ log(1/dist) near a zero close to the cut, and Prop O9 only bounds its average by π|v_m| per zero. This is not used downstream, so it is a labelling issue only.

### F9. "K ≤ π/2 + π|c|(|c| + ½)/α in every case computed" (round7.md:399)

At α = 30, c = 0.25 the output has K = 1.5910 > 1.5904 (`out_r7_band.txt`). This is quadrature error, of the same size as at c = 0, where the exact π/2 is computed as 1.5715. It is not a counterexample, but the rows with α = 30 should be discarded with those at α ≥ 100, or the sentence qualified.

### F10. Cross-reference (round7.md:97)

The response table puts F10 (the tanh inequality) in §3.4; it is §3.5.

---

## 2. Unclear points

### U1. Other types ω, and the meaning of "closed for ζ"

For F = ℚ the types are Dirichlet characters, and the row needs all of them.
- Trudgian's constant is for ζ, the trivial type, only. The threshold for L(s, χ) needs the leading coefficient of an explicit S(T, χ) bound.
- [M] I recall an explicit bound of the shape |N(T, χ) − (T/π)log(qT/2πe)| ≤ ≈0.25·log(qT) + O(1) for zeros with |γ| ≤ T. That counts both ends, so the per-end coefficient lies somewhere between ≈ 0.12 and ≈ 0.25, giving α\* between ≈ 11 and ≈ 3.4. I have not checked the paper. [Audit note: the bound in Trudgian, arXiv:1206.1844, Theorem 1, p. 1, is 0.317 log kT + 6.401 for primitive χ mod k. No checked source has 0.25. The package README uses Trudgian's constant.]
- The same method applied to L(s, χ) plausibly yields the ζ coefficient asymptotically, but that would have to be proved.
- So "Gap O is closed for ζ at a = ½ for every α < 13.97" (:397) is closed **for the trivial type of F = ℚ**, at a = ½, for α < 14.36. For the other Dirichlet types it depends on a constant not in hand.

### U2. Degrees d ≥ 2

The d = 2, 3 thresholds (:398) use C_S = 0.112 "illustratively". Explicit S-bounds for degree-d L-functions are of the form c·log(conductor·T^d) [M], so their log T coefficient grows like d, and the true thresholds are probably well below the illustrated 3.95 and 1.28. For d ≥ 4 the main term d/4 ≥ 1 and O10 gives nothing, as the author says. Since `Frozen.lean:54` quantifies over every number field, this is most of the row.

### U3. a ≠ ½

- K(α, c) for c ≠ 0 is numerical only [N].
- α ∈ [|c|, |c| + ½) is open for |c| ≥ 2/d.
- I did not check whether the row also needs α < |a − ½|. In that case the strip misses the critical line, and its zeros are off-line zeros within distance < ½ of a boundary line.

### U4. What E17″ shows about Prop O10

The chain test forces one cut into every window of length 6, so q ≈ L/4 − κ·(distance to the step) → L/4 as L grows. That is consistent with d/4 being the depth contrast of a symmetric step. Prop O10, however, picks the best cut in a window of length (log T)², which may lie far from any step. So E17″ does not test O10's bound.

The candidate obstruction for d ≥ 4 (symmetric blocks of length ≍ (α/κ)(d/4)log T) is untested, as the author says. It is the most informative next experiment.

---

## 3. What holds

### 3.1 Lemma S9 (item 1)

- **(a)** h ∈ 𝔐. Branch points at ±iA with A ≥ 3α/2. Re s ≥ (Re(s²))^{1/2} ≥ |Re ζ − t|, because A² ≥ α². |Im s| = |Re ζ − t||Im ζ|/Re s ≤ α.
- **(b) Modulus, exact.**
  - Re tanh(X + iY) = sinh 2X/(cosh 2X + cos 2Y) ≥ tanh X, since cos 2Y ≤ 1 and the denominator is positive for |Y| ≤ ¼.
  - Then Λ tanh(x/Λ) ≥ tanh(1)·min(x, Λ).
  - My F1 of round 6 is repaired with no O(μα) loss. The author's 72 grid checks are ≥ 0.
- **(c) Derivative bounds.**
  - |s′| ≤ 1 needs A² ≥ 2α² ✓.
  - A²/|s|³ ≤ (9/5)^{3/2}/A ✓.
  - |sech²(X + iY)| ≤ sec²Y ✓.
  - m″/m = −(log h̄)″ + ((log h̄)′)², so ε₂′ ≤ |(log h)″| + ε₁², which is sharper than round 6's +2ε₁² ✓.
  - |Im tanh| ≤ |tan Y|, so sup|ω − 1| ≤ 2.1μα ✓.
- **(d)** See F2. My re-runs of `r7_weights.py` match `out_r7_weights.txt`.
- **δ_X.** `out_r7_deltaX.txt` (0.0179, 0.0545, 0.1531, 0.1453, 0.1426) equals my round-6 dense-τ values digit for digit.

### 3.2 S4″ step 6 and Lemma S10 (item 2)

- **S4″ step 6.**
  - Ẽ(g) := [J^σ, g]J^{−σ}g⁻¹ has the kernel majorant |g(y′) − g(y)|/|g(y″)| ≤ e^{ε₁|y′−y″|}ε₁|y − y′|e^{ε₁|y−y′|}, and |g′(y)/g(y″)| ≤ ε₁e^{ε₁|y−y″|}. Both absorb into the e^{−|u|} decay of G_β and G_σ.
  - J^σhP₊h⁻¹J^{−σ} = (1 + Ẽ(h))hP₊h⁻¹(1 + E(h⁻¹)), and J^σN_hJ^{−σ} = (1 + Ẽ(h))ω(1 + Ẽ(h⁻¹)*) − 1. Both identities verified.
  - U2 of round 6 is resolved (the s-dependence is F3).
- **Lemma S10.**
  - The formula for (log b_m)′ is right, and so is its validity across ∂S: b_m is meromorphic on ℂ, so the reflection agrees with it.
  - |ζ − ζ_m| ≥ δ₀/2, and the tanh poles are at distance ≥ δ₀/2.
  - The cancellation for |X| ≥ 1: |coth z − tanh z′| ≤ 4e^{−2X}/(1 − e^{−2}) = 4.63e^{−2X} (same real part).
  - β(y) ≤ β_T + C log(1 + |y − t_i|), since 3 + |y| ≤ T_*(1 + |y − t_i|).
  - Constant: F4. U1 of round 6 is resolved: no global sup remains.

### 3.3 Lemma C.1 and Lemma C₂ (item 3)

- **C.1.**
  - F = χU/B is holomorphic on the zero-free η-bands, since depth ≥ δ₀ ≥ 2η.
  - Ψ ∈ (H²)^⊥ by F4 superposition.
  - Ψ_{η′} − Ψ = F in the band (residue of k̃ at w = ζ is F(ζ)).
  - So G := Ψ_{η′} ∈ H², P₊F = G and QF = −Ψ, and B̄C = −I_η + Ψ = R₁ + R₂ with χ − 1_{(t₁,t₂)} = e₁ − e₂.
  - |e_j| ≤ e^{−σ|Re w − t_j|} because |Im σz| ≤ π/4 keeps |1 + e^{−σz}| ≥ 1.
- **C₂.**
  - |1/B| ≤ e^{ηβ} ≤ e^{1/2}(1 + r)^{1/2} on ∂S_η, using η ≤ 1/(2β_T).
  - Kernel norms: N₀ ≍ log(α/η), N₁ ≍ 1/η, N₀′ ≍ η^{−1/2}, N₁′ ≍ η^{−3/2}; the weight e^{(μ+σ/2)|x|} is integrable since μ < σ/2.
  - I re-derived all three regions of §2.4a, including the middle one ((μ − σ/4)D + (σ/2 − 2μ)r ≤ 0 for r ≤ D/2).
  - The H_2 norm needs no derivative of U: derivatives fall on k̃.
  - Loss: (1 + β_T)η^{−3/2} ≲ (log T)^{5/2} for fixed δ₀. Confirmed.

### 3.4 Theorem S11 (item 4)

- **(Z1) gives the depth.** Every zero has |Im ζ − c| ≤ ½, so for α > |c| + ½ the depth is ≥ δ₀ = α − |c| − ½.
- **No trivial or boundary zeros.** `Z(χ)` consists of zeros of the completed L-function (`Frozen.lean:79–89`), so there are no trivial zeros at Re w ≤ 0 that could be shallow or on ∂S. With δ₀ > 0 there are no boundary zeros either, so Θ_s = BH² ∩ H_s, and step 1 (χU + C has the jets of Π′^{(0)}_K U) is complete.
- **The proof steps.**
  - Step 4 (bracket ≤ e^{Φ̃(t_i)}): checked. With the uncapped weight it is immediate, since μd ≥ (κ/α)d.
  - Step 5 (cross term): Φ̃ is (κ/α)-Lipschitz and κ/α ≤ 0.9μ ≤ 0.225σ < σ/4.
  - Step 6: h_cl is bounded inside [t₁, t₂] (log|h_cl| ≤ O(μA)) and grows like e^{2μ·dist} outside.
  - m_η equals inf_{|v|<α}Φ exactly, by Lemma O8, since V ≤ α − δ₀ < α − η.
- **Consequence.** Combined with Thm S7, the order-s Key Lemma, the Sobolev side of the cluster bound holds for α > |c| + ½ and s ∈ (1, 2], given (Z1) [M], with constants C(α, s) and subject to F3, F5 and F6.

### 3.5 Lemma O8, Props O9, O10 (item 5)

- **O8.** For v ≥ |v_m|, π(v − v_m)/4α and π(v + v_m)/4α both lie in [0, π/2), so sin² increases and cos² decreases. Hence the inf over |v| < α is attained in |v| ≤ V. The formula is symmetric in v ↔ v_m.
- **O9.** ∫e^{(c)}_m = M_V(v_m) − 2πG₁(c, v_m) ≤ πα − 2πG₁ = π|c − w| + πcw/α (algebra checked). At c = 0 this is ≤ π/2.
- **O10, step by step.**
  - **Vertical part.** −inf Φ ≤ Σ sup_{|v|≤V}G. The average uses the upper count with H = (log T)²; the far zeros use 2.32e^{−2a}.
  - **g_c is nonincreasing.** By cos²((π/4α)(c+w)) − sin²((π/4α)(c−w)) = cos(πc/2α)cos(πw/2α) ≥ 0. The identity checks.
  - **Lower count.** RvM on [y − r, y + r] gives N_y(r) ≥ (d/π)r log(y/2) − 2C_S log 2y − 2C₂r − o.
  - **Integration by parts.** Σ g_c(|y − γ_m|) = ∫(−g_c′)N_y by Tonelli. Then ∫(−g′)(Br − A)₊ = B∫_{X₀}^∞ g. This is exact, and gaps of length up to 2X₀ are accounted for.
  - **The bound is uniform.** It holds at every y, including the middle of a gap.
  - **The envelope.** y < T/2 is killed by the κ penalty, for any fixed κ > 0, so O10 is κ-independent and compatible with S11's small κ.
- **c = 0, exact.**
  - sup M_V = M_V(0) = πα, since the vertical sup for an on-line zero is at v = 0 and ∫−log tanh = πα.
  - g₀(x) = G(x, i/2) by O8 and the symmetry, and ∫g₀ = 2πG₁(0, ½) = π(α − ½).
  - **K = π/2 for every α ≥ ½; main term d/4.**
  - G(0, i/2) = −log tan(π/8α) = log cot(π/8α), so the error term is ≤ 2C_S log cot(π/8α).
  - The author's numbers are reproduced (β = 0.4063, 0.9251 and 0.9839 at α = 1, 10 and 13 with C_S = 0.112).
- **Range for ζ at a = ½.** O2 (α < 2) together with O10 (½ ≤ α < α\*) gives Gap O for 0 < α < **14.36**, given (Z1) [M] and Trudgian's Theorem 1, for the trivial type (U1).

### 3.6 Prop O11 (item 6)

- **(a)** Matches my round-6 F3: under (Z1) both α/2-offsets need α ≤ 1, and the step breaks (Z2). For d ≤ 16 there is no admissible O3 configuration; for ζ, O3 says nothing.
- **(c)** For a pair at c ± u, the sum of tents is α − u − cv/α on (c − u, c + u) (slope −c/α) and increases for v < c − u. So max f − f(c) = |c|u/α ≤ |c|/(2α). With pair density (d/4π)log T, the collective drop is ≤ (d/4)(|c|/α)log T. Checked.
- **(b)** See F8.

### 3.7 Repairs (item 7)

- **F4 of round 6.** The bound Q ≥ e^{ℓ₀ − C}/(CL) uses the lattice-fluctuation upper bound log 2 + o(1) and integrates over |v − v₀| ≤ h/2π. It is correct and avoids the zero-height problem.
- **F5 of round 6.** The corrected crossing lemma is right [M]: either the open set has a top–bottom path, or the closed set has a left–right continuum, and then the open set {f < λ + ε} has a polygonal left–right path. The two alternatives are exclusive because a continuum meeting both vertical sides meets every top–bottom path. Polygonal paths make Theorem 3.2 applicable. [Audit note: the lemma is from memory and not checked against a source. Round 9 §1.7 item 4 keeps Prop O7 out of its summary.]
- **The tanh inequality.** −log tanh a = 2 artanh(e^{−2a}) ≤ 2e^{−2a}/(1 − e^{−2a}) ≤ 2.313e^{−2a} ≤ 2.32e^{−2a} for a ≥ 1.

### 3.8 Numerics (item 8): all re-runs reproduce

| check | how | result |
|---|---|---|
| N-S9 | `r7_weights.expweight` at α = 2, 1, 4, 3, Λ up to 10⁴; α-scan 0.6–2.2 | matches `out_r7_weights.txt` at Λ = 20; uncapped limit 0.2697; peak 0.2644 at α = 2/3 (F2) |
| N-O10 | `r7_band_threshold.py` values; my own mpmath threshold | β(1), β(10), β(13) and α\* = 13.969 reproduced at C_S = 0.112; 14.36 at 0.111 (F1) |
| E18 | `r7_S4test` at P = 160: 2c ε = 0.05 and exp μ = 0.05 | identical (1.0009 ≤ 1.1161, 0.0675 ≤ 0.1502, …; 1.0038 ≤ 1.2476, 0.1379 ≤ 0.5479, …) |
| E18, harder | exp μ = 0.1, Λ = 2 (cap active); 2c ε = 0.1, τ = 40 | 1.0124 ≤ 1.518, 0.256 ≤ 1.121, 0.255 ≤ 1.703; 1.0093 ≤ 1.414, 0.216 ≤ 0.527, 0.215 ≤ 0.746: **bounds hold** (`referee/review_r7/run/out_S4test_extra.txt`) |
| E15′ | `r7_step40.py` (arb) | λ′ = 0.5002, 0.0904, 0.3318: **identical**. `out_r7_E15Q.txt` at αL = 20, 30 equals my round-6 Q computation. Bound 3.32–8.42, ratio to λ′ 6.7–37 |
| E17′ | `r7_chain.run` for step and pm-rand at αL = 40 | 3.01 / 4.43 / 1.69 and 0.05 / 0.05 / 0.29: **identical** |
| E17″ | `r7_chain_sym.py 40 80` | all 6 rows **identical** (sym-step 5.26, 11.55; others 0.00) |

**Remark on E18.** On the cylinder, the weight's argument per(z) is bounded by P/2π. In the author's exponential cases the cap is never reached and h varies by at most e^{0.5}–e^{2.6}, so it is a mild regime. My two harder cases close that gap partly. The Nyquist-aliasing explanation for the unrestricted-input excess is plausible; I did not test it independently.

### 3.9 Probability arithmetic (item 9)

- Row: 0.357 × 0.45 × 0.5803 × 0.37 = **0.0345**. ✓
- Instances: 0.357 × 0.95 × 0.58 × 0.33 = **0.0649**. ✓
- The instance sensitivity range 0.045–0.09 is right. The row range should be 0.024–0.045 (F7).

---

## 4. My probabilities

**Changes I accept.**
- Gap S up, but to **0.78** rather than 0.80. S11 holds for α > |c| + ½, s ∈ (1, 2], modulo F3, F5 and F6. Remaining: the s = 2m bookkeeping and non-even s > 2 ([M] commutator lemma, not checked against a source, later proved as Lemma S12 of round 8).
- (H_s) | Gap S: 0.93.
- Gap B: 0.78.
- Formalisation **0.37**: (Z1) and a sharp RvM in Lean.

**The change I do not accept: Gap O for the row stays at 0.45.** The row is for every number field (`Frozen.lean:54`), every type and every α ≥ 0.
- O10 closes Gap O only for the trivial type of F = ℚ at a = ½ (α < 14.36), and for other degree-1 types and d = 2, 3 up to thresholds that depend on unknown constants (U1, U2).
- For d ≥ 4 nothing beyond α < 2/d is proved, and E17″'s mechanism is an *admissible* candidate obstruction to horizontal lines. That is negative evidence the round-6 estimate did not have.
- I lower Gap O for the row to **0.38**.

| | Gap O | Sobolev cluster (0.78 · 0.93 · 0.78) | formalisation | product |
|---|---|---|---|---|
| **Row as stated** (all F, all ω, all α ≥ 0, all s > 1) | 0.38 | 0.566 | 0.37 | 0.357 × 0.38 × 0.566 × 0.37 = **≈ 0.028** (range 0.018–0.04) |
| **Instances α < 2/d** (all s > 1) | 0.95 (Prop O2 given RvM per type [M]) | 0.566 (Gap B still needed: these α include α ≤ \|c\| + ½) | 0.33 | 0.357 × 0.95 × 0.566 × 0.33 = **≈ 0.063**, i.e. ≈ 0.06 (range 0.045–0.085) |

Both are modelled judgements, not results.

---

## 5. Short summary

- **Gap S.** Round 7 genuinely closes the Sobolev side of the cluster bound at s ∈ (1, 2] for α > |a − ½| + ½, given (Z1). I checked Lemma S9's exact modulus bound, the S4″ step-6 repair, the localised β (S10), Lemma C₂ with its (log T)^{5/2} loss, and Theorem S11. There are no trivial zeros, because `Z(χ)` is built from the completed L-function. The defects are repairable:
  - μ must depend on s for s < 2 (F3);
  - the S10 constant is off by a factor (1 + α) (F4);
  - a derivative term is omitted in C₂ (F5);
  - the cap limit needs Fatou plus dominated convergence (F6);
  - x₂ ≤ 0.27 holds only by grid sups, with margin 3·10⁻⁴ (F2).
- **Gap O.** Lemma O8 and Props O9 and O10 are correct. K = π/2 and the α-independent main term d/4 at a = ½ are exact.
  - The threshold used a misattributed constant. With Trudgian's actual 0.111 it is **α\* = 14.36**, not 13.97.
  - It is exponentially sensitive to the S(T) coefficient (C_S = 0.2 would give 4.1).
  - The lower-order terms 0.275 log log T + 2.450 only move T₀, but enormously (log T > 1177 at α = 13). That is allowed by "∃ T₀".
  - What is closed is the trivial type of F = ℚ at a = ½. Other Dirichlet types, d ≥ 2, and a ≠ ½ depend on constants or numerics not in hand.
- **O11, the repairs and the numerics.** Prop O11, the O3 and O7 repairs, and the tanh fix hold. Every re-run (E15′, E17′, E17″, E18, N-S9, N-O10) reproduces, and E18's bounds also hold in two harder cases of my own.
- **Probabilities.** My figures are ≈ 0.028 for the row as stated (author 0.035) and ≈ 0.06 for the instances α < 2/d (author 0.065). I differ on the row because it covers every number field and every type.
