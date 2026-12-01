# E11 at order s: the corner term without the rank factor

Round 11 (E11 in the lab notebook this came from, which is not included). It sharpens the corner bound of Theorem 5.7 of `writeup.md`.

**Issue #7406, row "clusters of zeros at strip width α > 0".** Research note, 1 December 2026. It follows notebook entry E11 (`notebook.md`, lines 407–456, not included) and its referee report (`reviews/review_r11_M0.md`, called "the referee" below). It writes out the M₀ theorem with the referee's two repairs, and proves the order-s version that the referee sketched in its §4.

**What I read.**
- `docs/writeup.md` §§1–6.
- `docs/round9.md` §§0–2.6 and §§5–6.
- The parts of `round6.md`, `round7.md` and `round8.md` that the order-s argument rests on, and `review_r9.md` §§0–3.
- E11, E10 and E12 in the notebook (not included), BS23 and BS26 in `ideas2.md` (not included), and the referee's report and scripts.

**Markers.**
- [P]: proved here on paper.
- [C]: checked in the cited source file at the place named. Line numbers refer to the files as they stand today.
- [M]: from memory, not checked here.
- [N]: numerical. The script is named.
- [S]: a sketch, with the gap named.

**Rules kept.**
- No web or arXiv access, and no Lean.
- I met no 2026 proof of RH, GRH or ERH, or any formalisation of one.
- Everything I wrote is in `num/` (prefix `r11_`), except this note.
- Python ran as `nice -n 10 python3 -I`, at most two processes at a time, each under 20 minutes.

**Review [revised after review].** A second referee, called "the order-s referee" below, checked every step of Theorems 1 and 2, Lemmas A and B, Corollary 2.1, §4 and §5 (`reviews/review_r11.md`). In this note, `review_r11_M0.md` is the E11 referee's report and `review_r11.md` is the order-s referee's.
- *Verdict.* β₀ < 2 holds at every order s > 1. Its status is [P] given the refereed round-8 and round-9 inputs. These are Theorem B3(a), Lemmas B3.1–B3.3 and M3 (checked by review_r9), Theorem S7 through Lemma S12 (checked by review_r8), Lemma S9(a) and F3 (review_r11.md:30).
- *Findings.* There are two failures, both cosmetic (F1 in Theorem 2 step 4, F2 in (a3″)), and four unclear points (U1–U4). None touches the exponent. Each is addressed at the place it concerns and marked "[revised after review]". No conclusion changed.
- *Lemma B, checked numerically.* The referee used an independent implementation of Ξ_K in the vertical form, in six configurations: random depths with boundary zeros at η₀ = 0.3 and 0.05, shallow pairs across both cuts, a cluster of width exactly η₀, and α = 0.4. The measured constant of Lemma B is at most 0.15 against the claimed 4.2, both within η₀/2 of a cut and elsewhere. The step-4 sup bound for g_i holds with ratio ≤ 0.015 at the largest admissible μ_w = σ″/4. A mean-value test shows that Ξ_K is holomorphic across both segments, with errors ≤ 3·10⁻¹⁴ (`referee/review_r11/order_s/out_lemmaB.txt` and `out_lemmaB_D.txt`, review_r11.md:76–92).
- *Numerics.* The referee reran `num/r11_e11s_corner.py` at s = 2, L = 16, got every printed digit back, and found every entry of Tables N1 and N2 consistent with the output files.

---

## 0. Results

**Notation in brief** (full definitions in §1.1).
- t₁ < t₂ are the cuts, T := t₁ > 0, K is the cluster of zeros between them and |K| its number of jets.
- The corner term is A G M_e Π′_K (order 0, in M₀) or A G_s M_e Π′^{(s)}_K (order s, in H_s). It factors as 𝒥_c∘R_c, where R_c restricts the cluster projection to the line Im ζ = c.
- W and W_s are the windows around the cuts. N is the window around the whole cluster.
- Q_c, q_c (order 0) and Q̂_c (order s) are the drops of the Blaschke potential at a cut. Large drops mean a badly placed cut.
- μ_w is the Combes–Thomas rate of the exponential weights and ν := μ_w − κ/α the net decay rate. η₀ is the wide-strip margin of round 9, and η₀^{−J_s}L₀ is its polylog loss.

| # | item | result | tag |
|---|---|---|---|
| T1 | **Theorem 1** (M₀, the improved Theorem 5.7) | The drops are multiplied by (2W)^{1/2}T⁻² in place of (\|N\|\|K\|)^{1/2}T⁻². The referee's repairs (a) and (b) are folded in. The Q-free constant is computed in closed form: ‖R_0‖_HS ≤ 2K_c^{1/2}(t₂ − t₁)^{1/2}, with K_c = (π/4α)sec(πc/2α). The bound for the horizontal sides equals the HS norm of the identity part exactly | [P] given the cited lemmas. Closed form [N] to 10⁻¹⁵ |
| LA | **Lemma A** (Hilbert–Schmidt norm of a weighted line evaluation, from M₀ or H_s) | ‖F ↦ ωF(· + ic)‖²_HS = K_c∫\|ω\|² from M₀, and ≤ that from H_s | [P] |
| LB | **Lemma B** (B3.2(ii) up to the cuts) | Theorem B3(b) step 3 uses the decay bound of B3.2(ii) within η₀/2 of a cut, where B3.2 does not state it. Splitting Ξ_K = Ξ^{(1)} − Ξ^{(2)} gives it with constant 4.2. The order-s referee measured ≤ 0.15 [revised after review] | [P] |
| T2 | **Theorem 2** (order s, a replacement for "Theorem 5.7 at order s" in B3(b), (a2′) and (a3′)) | No \|K\| anywhere. The Q̂-free part is ≲ T⁻²((t₂ − t₁ + W_s)(t₂ − t₁ + 1/μ_w))^{1/2}. Each drop e^{Q̂} is multiplied by W_s^{1/2}ν^{−1/2}η₀^{−J_s}L₀T⁻². The tail is ≲ ν^{−1/2}T⁻⁴ | [P] given Theorem B3(a), Lemmas B3.1–B3.3, Lemma M3, Theorem S7, Lemma S9(a) and F3 |
| C2.1 | **Corollary 2.1** | R^{(s)}_c is Hilbert–Schmidt, with ‖R^{(s)}_c‖_HS ≲ (t₂ − t₁ + 1/μ_w)^{1/2} + ν^{−1/2}η₀^{−J_s}L₀(e^{Q̂₁} + e^{Q̂₂}) | [P] |
| a″ | (a2′) and (a3′) restated as (a2″) and (a3″) | The dyadic sum converges for β₀ < 2 | [P] for the bounds. The Lean shapes stay [S], as in round 9 |
| Thr | threshold consequences | **α < 4/d from the upper count alone** (Prop O2, here proved directly in S″), in place of α < 2/d. d ≤ 7 at a = ½ given (S), but (S) has a source only in degree 1. BS23 and BS26 gain nothing beyond their domains | [P] given the cited propositions |
| N | order-s numerics, s = 2 and s = 3.5 | With the cut neighbourhoods fixed and \|K\| from 8 to 66, ‖R^{(s)}_c‖_HS is constant up to the identity part K_s·(t₂ − t₁). The cut-local HS mass is independent of \|K\| to 4 digits. The true ‖X_s‖₁ stays below the shared first step, and its drop-dependent part does not grow with \|K\| | [N] |

**No step failed.** [revised after review] The order-s referee found one false intermediate inequality (F1, Theorem 2 step 4) and one constant slip (F2, (a3″)). Both are corrected below, and neither affects a conclusion. Two features are weaker than the statement suggests, and §3.7 records them.
- The proved localisation rate ν = μ_w − κ/α is tiny (≤ 0.01 at s = 2), so W_s is 800 to 1200 times log T at s = 2. This costs only W_s^{1/2}, a polylog factor, but the size condition W_s ≤ T/2 holds only for very large T, T ≳ 3·10⁴ at s = 2 [revised after review]. The result is asymptotic only [revised after review].
- e^{Q̂} grossly overestimates a pair of zeros straddling a cut (by a factor ≍ ε⁻¹ in §5). This is inherited from the sup bounds of B3(b), and it does not affect the exponent count.

**Bottom line.** The order-s corner bound needs no rank factor. Round 9's corner condition e^{Q̂} ≤ T^{1−δ} relaxes to **e^{Q̂} ≤ T^{2−δ}** at every Sobolev order s > 1. The concrete gain is Prop O2's range, α < 4/d from the upper count alone. Every other gap of the row is unchanged. The statement is asymptotic, with constants not evaluated for s > 2 (§3.7) [revised after review].

---

## 1. Setting and inputs

### 1.1 Objects, in the order they are used

**The strip and the zeros.**
- S := {|Im ζ| < α}, with α > 0.
- Λ is the multiset of zeros, ζ_ρ = γ − ib. Here γ is the height and b ∈ [−α, α] is the offset (writeup §1.2).
- (Z): finitely many zeros below each height. (B): the Blaschke condition. (N): the upper count of zeros per unit height.
- The evaluation line is Im ζ = c, with |c| < α (writeup §1.3).

**Spaces.**
- M₀ := L²(2cosh(2αx)dx). H_s := W^s_cosh = L²(2cosh(2αx)⟨x⟩^s dx), where ⟨x⟩ := (1 + x²)^{1/2}.
- By F1 (writeup.md:159), u ↦ U(ζ) := ∫u(x)e^{iζx}dx is an isometry of M₀ onto the Hardy space H²(S). It maps H_s onto H² ∩ L²_s(∂S) (writeup §6). Also ‖u‖_{M₀} ≤ ‖u‖_{H_s}.
- K(ζ, w) is the reproducing kernel of H²(S) (F2, writeup.md:168–170). On the line c its diagonal is the constant
  **K_c := K(y + ic, y + ic) = (π/4α)sec(πc/2α).**

**Blaschke products and drops.**
- B is the Blaschke product of S built on the interior zeros, and Φ := log|B| ≤ 0 (F3, writeup.md:183).
- Φ_c(y) := Φ(y + ic). For 0 < κ < π/4, the **envelope** is Φ̃(t) := sup_y[Φ_c(y) − (κ/α)|y − t|] (writeup.md:247–251).
- The **sup-drop** is q_c(t) := Φ̃(t) − inf_vΦ(t + iv). The **averaged drop** is Q_c(t), with its weight W_c(θ) and kernel J_κ (writeup.md:252–255).

**Projections and operators.**
- Θ_s ⊂ H_s is the common kernel of the admissible jets (round6.md:75, Definition 1.1).
- G′_s is the H_s-orthogonal projection onto Θ_s, and P′_s := 1 − G′_s. G_s is the max-weight orthogonal projection onto Θ_s.
- At s = 0 these are G′, P′ and G.
- Π′^{(s)}_K is the cosh cluster projection of the cluster K := K(t₁, t₂) between cuts t₁ < t₂ (writeup §1.2). At s = 0 it is Π′_K.
- M_e is multiplication by e^{−4α|x|}.
- A is convolution with φ ∈ C_c^∞ (writeup §1.4).

**The corner term.**
- It is −A G_s M_e Π′^{(s)}_K, measured in trace norm S₁. Its W^s_max trace norm is at most twice its H_s trace norm (writeup §5.1, :388–393, and §6 at every s).
- The bump is p^{(c)}_τ(x) := (1/2π)e^{−4α|x|}e^{cx}e^{−iτx}, and Ψ_c(τ) := A G_s p^{(c)}_τ.
- 𝒥_c g := ∫g(τ)Ψ_c(τ)dτ maps L²(dτ) to H_s.
- R_c u := (Π′^{(s)}_K U)(· + ic) maps H_s to L²(dy). Write R^{(s)}_c when the order matters.
- For a set I ⊂ ℝ, 1_I is multiplication by its indicator.

**Wide-strip objects (round9.md:329–343, §2.2).**
- 0 < η₀ ≤ min(α/2, 1), α″ := α + η₀, S″ := {|Im ζ| < α″} and σ″ := π/(4α″).
- B″ is the S″-Blaschke product of all zeros of the closed strip S̄, and Φ″ := log|B″| ≤ 0.
- The S″-depth of a cut is μ(t) := −inf_{|v|<α″}Φ″(t + iv). The **modified drop** is Q̂_c(t) := Φ̃(t) + μ(t) (round9.md:408). Q̂_c ≥ 0, because Φ̃(t) ≥ Φ_c(t) ≥ Φ″_c(t) ≥ −μ(t).
- The wide-strip idempotent is Ξ_K := 1_{(t₁,t₂)}(Re ζ) − B″(I₂ − I₁), with I_i the Cauchy integral of k̃″/B″ over the vertical segment V″(t_i) (round9.md:341–343).
- L₀ := log(2 + α/η₀), the log factor ℓ(x) := 1 + log(1 + α/x), and J_s := 4⌈s/4⌉ + 2.

**Round 7's cutoffs (round7.md:175, :209).**
- σ := π/(4α). To avoid a clash with round 9's ℓ, I write the logistic function as ℓ_σ(z) := (1 + e^{−σz})⁻¹.
- χ(ζ) := ℓ_σ(ζ − t₁) − ℓ_σ(ζ − t₂).
- t_m := (t₁ + t₂)/2, ψ₁ := 1 − ℓ_σ(· − t_m) and ψ₂ := ℓ_σ(· − t_m), so ψ₁ + ψ₂ = 1.

**Exponential weights (Lemma S9, round7.md:115–135, and round9.md:56–68).**
- A := max(3α/2, 1), s_t(ζ) := ((ζ − t)² + A²)^{1/2} (principal branch), and the uncapped weight h^∞_{μ,t} := exp(μ s_t).
- The two-centred weight is h_cl^∞ := h^∞_{μ,t₁}h^∞_{μ,t₂}/h^∞_{μ,t₁}(t₂).
- μ_s(α) is the rate at which the capped weights have Combes–Thomas defect x ≤ 0.27 at order s (round9.md:407). At s = 2 it is μ₀(α) = 0.02 min(1, 2/α) (Lemma S9(d)).
- μ_w is the rate used, and ν := μ_w − κ/α is the net decay rate along the line.

**Constants of the Key Lemma.**
- C_KL is the constant of Theorem 5.5 (writeup.md:498): ‖AGp^{(c)}_τ‖_{M₀} ≤ C_KL⟨τ⟩⁻² for every τ and every |c| < α, uniformly in Λ.
- C_{KL,s} is the same at order s (Theorem S7, round6.md:267). By Lemma S12 it holds at every s > 0 (round8.md:205 and :228–230).

### 1.2 The inputs and where they are

| input | location | used in |
|---|---|---|
| F0, F1, F2, F3 (item 4: division by B preserves the H² norm, Θ = BH²) | writeup.md:152, :159, :168, :183–202 | Lemma A, Thm 1, Thm 2 step 4 |
| Theorem 3.2 (contour formula) | writeup.md:218–236 | Thm 1 step 1 |
| Theorem 3.4, step 3 (Minkowski over the vertical side) | writeup.md:282–286 | Thm 1 step 3 |
| §5.2 factorisation A G M_e Π′_K = 𝒥_c∘R_c | writeup.md:395–419 | Thm 1 step 0 |
| Theorem 5.5 (Key Lemma) | writeup.md:498–545 | Thm 1 step 4 |
| Theorem 5.7 (the bound replaced) | writeup.md:555–587 | Thm 1 |
| §6 order-s setting, Prop 6.1 step 1 (pairing at order s) | writeup.md:616–644 | Thm 2 step 0 |
| Theorem S7 (Key Lemma at order s), every s > 0 | round6.md:267, round8.md:228–230 | Thm 2 step 5 |
| Prop O2 | round6.md:351–368 | §4.3 |
| Lemma S9(a) (Re s_t ≥ \|Re ζ − t\| on \|Im ζ\| ≤ α) | round7.md:116–119 | Thm 2 steps 3, 4 |
| χ, ψ_i, §2.4a (three-region bookkeeping) | round7.md:175, :209, :247–250 | Thm 2 step 4 |
| Prop O12, Prop O13 | round8.md:264, :279 | §4.3 |
| two-centred weight, modulus bounds | round9.md:56–68 | Thm 2 step 3 |
| (a2′), (a3′), Remark C5.2′ | round9.md:87–135 | §4 |
| Lemma M1, Lemma M3 (uncapped weights at every s) | round9.md:237, :255–267 | via B3.3, Thm 2 steps 3, 4 |
| Lemma B3.1 (holomorphy and interpolation of Ξ_K) | round9.md:345–369 | Lemma B, Thm 2 |
| Lemma B3.2 (size of Ξ_K) | round9.md:371–384 | Lemma B, Thm 2 step 2 |
| Lemma B3.3 (bounded holomorphic multipliers on H_s) | round9.md:386–399 | Thm 2 steps 3, 4 |
| Theorem B3(a), (b) | round9.md:403–441 | Thm 2 step 1 |
| Cor B4.1, Prop B5, B6 | round9.md:511–528, :534, :550 | §4 |
| review_r9 §3.1 (h_cl^∞ bounds, the requirement 2μ_w ≤ μ_s) | review_r9.md:153–155 | Thm 2 hypothesis |
| the referee, §2 steps 6–7, §4, §5 | review_r11_M0.md:58–64, :147–169, :171–188 | all |

---

## 2. Theorem 1: the corner term in M₀

### 2.1 Statement

**Theorem 1 [P given the inputs of §1.2].**
- *Setting.* This is Theorem 5.7's setting (writeup.md:555–565).
  - Λ ⊂ S satisfies (Z) and (B).
  - |c| < α and 0 < κ < π/4.
  - 0 < t₁ < t₂ are not heights of zeros. Put T := t₁ and K := K(t₁, t₂).
  - The case t₂ < 0 is the mirror image, with T := |t₂|.
- *Drops and windows.*
  - q_i := q_c(t_i) and Q_i := Q_c(t_i).
  - W := (α/(π/4 − κ))(4 log T + max(q₁, q₂)).
  - N := [t₁ − W, t₂ + W] and N_i := [t_i − W, t_i + W].
- *Size condition.* 4α/π ≤ W ≤ T/2.
- *Conclusion.*
  > ‖A G M_e Π′_K‖_{S₁(M₀)} ≤ 4C_KL T⁻²·[2K_c^{1/2}(t₂ − t₁)^{1/2}|N|^{1/2} + √π A₁(c, κ)(2W)^{1/2}(Q₁ + Q₂)] + C_KL(π/2)^{1/2}·[2C_V(κ) + C_h(α)(t₂ − t₁)^{1/2}]·T⁻⁴.
- *Constants.*
  - K_c = (π/4α)sec(πc/2α).
  - A₁(c, κ) is the constant of Theorem 3.4 (writeup.md:261).
  - C_V(κ) is the constant of Theorem 5.7 (writeup.md:563): C_V(0.3) = 1.228 and C_V(0.6) = 1.987 [N, `num/r11_out_constants.txt`].
  - C_h(α) := α^{−1/2}(1 − e^{−2})⁻¹ = 1.157α^{−1/2}.
  - |N| = t₂ − t₁ + 2W.

Compared with Theorem 5.7:
- The factor |K|^{1/2} has gone from both terms.
- The drops are multiplied by (2W)^{1/2} ≍ (log T)^{1/2} in place of (|N||K|)^{1/2} ≍ T(log T)^{1/2} for dyadic clusters.

In the referee's notation (review_r11_M0.md:62), C(α, c) = 2K_c^{1/2} = (π/α)^{1/2}sec(πc/2α)^{1/2}, and the tail constant C″ is replaced by the explicit pair above.

### 2.2 Proof

**Step 0, the factorisation [C, writeup.md:395–419].**
- A G M_e Π′_K = 𝒥_c∘R_c, with ‖𝒥_c1_I‖²_HS = ∫_I‖Ψ_c(τ)‖²dτ for every measurable I.
- Two ideal inequalities are used throughout: ‖XY‖_{S₁} ≤ ‖X‖_HS‖Y‖_HS and ‖XY‖_{S₁} ≤ ‖X‖‖Y‖_{S₁}.

**Step 1, the split [C, writeup.md:218–236, and the referee, review_r11_M0.md:47].**
- Theorem 3.2 at ζ = y + ic, y ∉ {t₁, t₂}, gives R_cu(y) = R_0u(y) + R_{v,1}u(y) + R_{v,2}u(y).
- R_0 is the identity term 1_{(t₁,t₂)}(y)U(y + ic) plus the two horizontal sides.
- R_{v,i} is the vertical side at t_i:
  R_{v,i}u(y) = ε_i(1/2π)∫_{−α}^{α}U(t_i + iv)·B(y + ic)k̃(t_i + iv − y − ic)/B(t_i + iv) dv,
  with ε₁ = +1, ε₂ = −1 and k̃(w) := (π/4α)/sinh(πw/4α) (F4).
- The proof of Theorem 3.4 bounds each piece as an operator M₀ → L²(dy), so the identity holds between bounded operators.

**Step 2, R_0 is Hilbert–Schmidt, with the exact constant [P].**
- *Identity part.* Lemma A(a) below with ω = 1_{(t₁,t₂)} gives HS norm (K_c(t₂ − t₁))^{1/2}.
- *Horizontal sides.* The horizontal part is H = Σ_± S_±∘T_±.
  - T_±u := U(· ± iα)|_{(t₁,t₂)}/B(· ± iα) ∈ L²(t₁, t₂). Since |B| = 1 on ∂S, F0 gives Σ_±‖T_±u‖² ≤ Σ_±‖U_±‖² = 2π‖u‖²_{M₀}. So u ↦ (T_+u, T_−u) has norm ≤ (2π)^{1/2}.
  - S_± is the integral operator with kernel (1/2π)B(y + ic)k̃(x ± iα − y − ic), x ∈ (t₁, t₂). Since |B(y + ic)| ≤ 1, its HS norm is at most (1/2π)(t₂ − t₁)^{1/2}‖k̃(· + iβ_±)‖_{L²(ℝ)}, where β_± := ±α − c. (I used |k̃(−u + iβ)| = |k̃(u − iβ)| = |k̃(u + iβ)| for real u.)
  - The pair (S_+, S_−) acting on L² ⊕ L² has HS² = HS²(S_+) + HS²(S_−). Hence
    ‖H‖_HS ≤ (2π)^{−1/2}(t₂ − t₁)^{1/2}(Σ_±‖k̃(· + iβ_±)‖²)^{1/2}.
- *The closed form.*
  - Substitute a = πu/4α and θ = πβ/4α. Then ‖k̃(· + iβ)‖² = (π/4α)∫da/(sinh²a + sin²θ) = (π/4α)·2(π − 2θ)/sin 2θ. This uses ∫_ℝ db/(cosh b − cos φ) = 2(π − φ)/sin φ for 0 < φ < 2π, with b = 2a and φ = 2θ.
  - For β_± the angle is 2θ_± = π/2 ∓ πc/2α. So sin 2θ_± = cos(πc/2α), and the two numerators add up to (π/2 + πc/2α) + (π/2 − πc/2α) = π.
  - Therefore **Σ_±‖k̃(· + iβ_±)‖² = (π²/2α)sec(πc/2α)**, and ‖H‖_HS ≤ (2π)^{−1/2}(π²/2α)^{1/2}sec(πc/2α)^{1/2}(t₂ − t₁)^{1/2} = K_c^{1/2}(t₂ − t₁)^{1/2}.
  - [N, `num/r11_e11s_constants.py` → `num/r11_out_constants.txt`] Quadrature agrees with the closed form to ≤ 4·10⁻¹⁵ at α ∈ {0.5, 1, 3} and c/α ∈ {0, 0.3, 0.6, 0.9}.
- *Together:* **‖R_0‖_HS ≤ 2K_c^{1/2}(t₂ − t₁)^{1/2}.**
  - At α = 1, c = 0 and t₂ − t₁ = 30 this is 9.708. That is consistent with the referee's part 1 (review_r11_M0.md:82, "HSB0 + ν₁ + ν₂ = 10.7" with ν₁ + ν₂ = 1.03).
  - No zero and no drop enter. The constant grows like (α − |c|)^{−1/2} as |c| → α.

**Step 3, R_{v,i} is nuclear [P, reading Theorem 3.4 step 3 as a trace-norm bound].**
- *The rank-one pieces.* Write R_{v,i} = ∫_{−α}^{α} f_v ⊗ ℓ_v dv. Here ℓ_v(u) := U(t_i + iv) has norm K(t_i + iv, t_i + iv)^{1/2} = ((π/4α)sec(πv/2α))^{1/2} (F2), and f_v(y) := ε_i(1/2π)B(y + ic)k̃(t_i + iv − y − ic)/B(t_i + iv).
- *Continuity.* v ↦ ℓ_v is continuous into M₀* on (−α, α). v ↦ f_v is continuous into L²(dy) off v = c. So v ↦ f_v ⊗ ℓ_v is continuous into S₁ off v = c.
- *Integrability.* ‖f_v ⊗ ℓ_v‖_{S₁} = ‖f_v‖‖ℓ_v‖, and its integral is finite by the computation below.
- *Identification.* The S₁-valued Bochner integral exists, and ‖·‖_{S₁} is at most ∫‖f_v‖‖ℓ_v‖dv. Applied to u, it agrees a.e. in y with the pointwise integral that defines R_{v,i}u (Fubini). So it is R_{v,i}.
- *The integral.* |B(y + ic)| = e^{Φ_c(y)} ≤ e^{Φ̃(t_i) + (κ/α)|y − t_i|} by the definition of Φ̃. Hence ‖f_v‖ ≤ (1/2π)e^{Φ̃(t_i) − Φ(t_i + iv)}·α^{−1/2}J_κ((v − c)/α), the last factor by writeup.md:285. With v = αθ, the integral is (1/2π)(π/4)^{1/2}∫W_c(θ)e^{Φ̃ − Φ(t_i + iαθ)}dθ. That is
  **‖R_{v,i}‖_{S₁} ≤ √π A₁(c, κ)Q_c(t_i),** with Theorem 3.4's constant exactly.

**Step 4, the windows [P from Theorem 5.5].**
- On N, |τ| ≥ t₁ − W ≥ T/2, so ‖Ψ_c(τ)‖ ≤ C_KL⟨τ⟩⁻² ≤ 4C_KL T⁻².
- Hence ‖𝒥_c1_N‖_HS ≤ 4C_KL|N|^{1/2}T⁻² and ‖𝒥_c1_{N_i}‖_HS ≤ 4C_KL(2W)^{1/2}T⁻².
- ‖𝒥_c‖ ≤ ‖𝒥_c‖_HS ≤ C_KL(∫⟨τ⟩⁻⁴dτ)^{1/2} = C_KL(π/2)^{1/2}.

**Step 5, the tails: the referee's repairs (a) and (b) [P].** Repair (a) is the referee's step 6 (review_r11_M0.md:58) and repair (b) its step 7 (review_r11_M0.md:60–64).
- *(a) Vertical sides outside N_i, in trace norm.*
  - For |y − t_i| ≥ W, use the envelope bound of step 3 and |k̃(u + iβ)| ≤ (π/4α)/|sinh(πu/4α)|.
  - Then ∫‖1_{N_i^c}f_v‖‖ℓ_v‖dv ≤ (1/2π)e^{q_i}·∫‖ℓ_v‖dv·‖e^{κ|u|/α}(π/4α)sinh(π|u|/4α)⁻¹1_{|u|≥W}‖_{L²(du)}.
  - Theorem 5.7's computation (writeup.md:581–585) evaluates this to C_V(κ)e^{q_i}e^{−(π/4−κ)W/α}.
  - The same Bochner argument gives ‖1_{N_i^c}R_{v,i}‖_{S₁} ≤ C_V(κ)e^{q_i}e^{−(π/4−κ)W/α} ≤ C_V(κ)T⁻⁴, by the choice of W.
  - Only |y − t_i| ≥ W and the envelope bound are used, so points of N_i^c inside the cluster are covered too.
- *(b) Horizontal sides outside N, in HS norm.* The identity part is supported in (t₁, t₂) ⊂ N. For y ∉ N and x ∈ (t₁, t₂), |y − x| ≥ W. As in step 2,
  - ‖1_{N^c}H‖_HS ≤ (2π)^{1/2}(2π)⁻¹(t₂ − t₁)^{1/2}(Σ_±∫_{|u|≥W}|k̃(u + iβ_±)|²du)^{1/2}.
  - For πW/4α ≥ 1, sinh a ≥ (1 − e^{−2})e^a/2 for a ≥ 1, so ∫_{|u|≥W}|k̃(u + iβ)|²du ≤ (π/α)(1 − e^{−2})^{−2}e^{−πW/2α} ([N] checked in `num/r11_out_constants.txt`).
  - Hence ‖1_{N^c}R_0‖_HS ≤ C_h(α)(t₂ − t₁)^{1/2}e^{−πW/4α} ≤ C_h(α)(t₂ − t₁)^{1/2}T⁻⁴, since πW/4α ≥ 4 log T.

**Step 6, assembly [P].**
- Write 𝒥_cR_c = 𝒥_c1_NR_0 + 𝒥_c1_{N^c}R_0 + Σ_i(𝒥_c1_{N_i}R_{v,i} + 𝒥_c1_{N_i^c}R_{v,i}).
- Then:
  - ‖𝒥_c1_NR_0‖₁ ≤ ‖𝒥_c1_N‖_HS‖R_0‖_HS ≤ 4C_KL|N|^{1/2}T⁻²·2K_c^{1/2}(t₂ − t₁)^{1/2}.
  - ‖𝒥_c1_{N^c}R_0‖₁ ≤ ‖𝒥_c‖_HS‖1_{N^c}R_0‖_HS ≤ C_KL(π/2)^{1/2}C_h(t₂ − t₁)^{1/2}T⁻⁴.
  - ‖𝒥_c1_{N_i}R_{v,i}‖₁ ≤ ‖𝒥_c1_{N_i}‖‖R_{v,i}‖₁ ≤ 4C_KL(2W)^{1/2}T⁻²√πA₁Q_i.
  - ‖𝒥_c1_{N_i^c}R_{v,i}‖₁ ≤ ‖𝒥_c‖‖1_{N_i^c}R_{v,i}‖₁ ≤ C_KL(π/2)^{1/2}C_VT⁻⁴.
- Summing gives the theorem. ∎

*Remarks.*
1. The (t₂ − t₁)^{1/2}T⁻⁴ term is summable in every application: dyadic clusters, and t₁^{(1+ε)/2−4} along t_{j+1} = t_j^{1+ε} for BS25 (review_r11_M0.md:64).
2. The improvement is all in the Q-term. In the Q-free term, |K|^{1/2}‖R_c‖ becomes 2K_c^{1/2}(t₂ − t₁)^{1/2}, a gain of (log T)^{1/2} only (review_r11_M0.md:66).

---

## 3. Theorem 2: the corner term at order s

### 3.1 What round 9 uses, and what is replaced

- **(a2′)** (round9.md:131) uses "Theorem 5.7 at order s, with ‖R_c‖ bounded at the selected cuts by Theorem B3(b) and the tail by B3(c)". That is
  ‖AG_sM_eΠ′^{(s)}_K‖₁ ≤ C(t₂ − t₁ + W)^{1/2}|K|^{1/2}T⁻²‖R^{(s)}_c‖ + C|K|T⁻⁴, with ‖R^{(s)}_c‖ ≤ Cη₀^{−J_s}L₀(1 + e^{Q̂₁} + e^{Q̂₂}) (B3(b)).
- **Remark C5.2′** (round9.md:91) uses the same bound for fringes.
- Theorem 2 replaces both. It uses B3(a) and the decomposition written in B3(b)'s proof, but neither B3(b)'s capped bracket nor B3(c).

**Hypotheses (H) of Theorem 2.**
- *Zeros.* α > 0 and s > 1. Λ is a zero set in the closed strip S̄ with multiplicities, satisfying (Z) and (N). Boundary zeros carry N_s(ρ) jets (round 9 §2 standing assumptions, round9.md:309–316). No depth condition.
- *Line.* |c| < α.
- *Cuts.* 0 < t₁ < t₂ are not zero heights, with t₂ − t₁ ≥ η₀. Put T := t₁ ≥ 2 and K := K(t₁, t₂). The case t₂ < 0 is the mirror image.
- *Wide strip.* 0 < η₀ ≤ min(α/2, 1).
- *Rates.*
  - **0 < μ_w ≤ min(μ_s(α)/2, σ″/4).** The factor ½ on μ_s is needed because Lemma M3 is applied to the two-centred weight, whose defect is that of Lemma S9 at rate 2μ_w (round9.md:59). review_r9.md:155 asks that this be stated. B3(b) itself only states μ_w ≤ μ_s(α). [revised after review] Round 9 states Lemma M3 for both weights under μ ≤ μ_s(α) (round9.md:256). For the two-centred h_cl^∞ that hypothesis should read 2μ ≤ μ_s(α), and the order-s referee agrees (review_r11.md:49). Theorem 2 assumes μ_w ≤ μ_s(α)/2, so it is unaffected.
  - **0 < κ ≤ 0.9αμ_w**, as in B3(b). Put ν := μ_w − κ/α ≥ μ_w/10.
- *Drops.* Q̂_i := Q̂_c(t_i), with Φ̃ taken with this κ.
- *Window.* W_s := (4 log T + max_iQ̂_i + log(η₀^{−J_s}L₀))/ν, with N := [t₁ − W_s, t₂ + W_s] and N_i := [t_i − W_s, t_i + W_s].
- *Size condition.* W_s ≤ T/2.

### 3.2 Two lemmas

**Lemma A (line evaluation is Hilbert–Schmidt) [P].** Let ω be measurable on ℝ and |c| < α.
- (a) The map E_ω : H²(S) → L²(dy), F ↦ ω(·)F(· + ic), satisfies ‖E_ω‖²_HS = K_c∫|ω(y)|²dy.
- (b) The same map from H_s satisfies ‖E_ω‖²_HS ≤ K_c∫|ω|².
- (c) For a bounded operator L into H² or H_s, ‖E_ω∘L‖_HS ≤ ‖E_ω‖_HS‖L‖.

*Proof.*
- (a) Take an orthonormal basis (e_n) of H². For a reproducing-kernel space, Σ_n|e_n(ζ)|² = K(ζ, ζ). By Tonelli, Σ_n‖E_ωe_n‖² = ∫|ω(y)|²Σ_n|e_n(y + ic)|²dy = ∫|ω|²K(y + ic, y + ic)dy. Then use K(y + ic, y + ic) = K_c (F2).
- (b) E^{H_s}_ω = E^{H²}_ω∘ι, where ι : H_s → H² is the inclusion, of norm ≤ 1.
- (c) This is the ideal property of HS operators. ∎

This is the referee's fact (F) (review_r11_M0.md:154). I compose with the inclusion, so the order-s kernel itself is never needed.

**Lemma B (decay of Ξ_K − 1_{(t₁,t₂)} up to the cuts) [P].** Assume η₀ ≤ min(α/2, 1) and t₂ − t₁ ≥ η₀. For |Im ζ| ≤ α + η₀/2 and Re ζ ∉ {t₁, t₂}:
  |Ξ_K(ζ) − 1_{(t₁,t₂)}(Re ζ)| ≤ 4.2 L₀ Σ_{j=1,2} e^{μ(t_j)}e^{−σ″|Re ζ − t_j|}.

B3.2(ii) states this only when |Re ζ − t_j| ≥ η₀/2 for both j. B3(b) step 3 (round9.md:434–439) uses the decay of the t_{i′}-part at every point, including points within η₀/2 of t_i, where only B3.2(i) is stated. B3.2(i) carries e^{μ(t_{i′})} without the factor e^{−σ″D/4}, which the cross-term bookkeeping needs. So the lemma closes a small gap in B3(b) step 3, and Theorem 2 needs it too.

*Proof.*
1. **Two one-cut pieces.** Put Ξ^{(j)} := 1_{Re ζ > t_j} + B″I_j. Since 1_{(t₁,t₂)} = 1_{>t₁} − 1_{>t₂}, we get Ξ_K = Ξ^{(1)} − Ξ^{(2)}.
   - By the Plemelj step of B3.1(a) (round9.md:358–362), the jump of B″I_j across V″(t_j) cancels the jump of 1_{>t_j}. I_j is holomorphic off V″(t_j). So Ξ^{(j)} is holomorphic on S″.
   - Off the segments, Ξ_K − 1_{(t₁,t₂)} = B″I₁ − B″I₂.
2. **The pointwise bound** (B3.2's proof, round9.md:378–383, with review_r9.md:125).
   - |B″| ≤ 1, and |1/B″| ≤ e^{μ(t_j)} on V″(t_j). With X_j := σ″(t_j − Re ζ):
     |B″I_j(ζ)| ≤ ½e^{μ(t_j)}·min(arcsinh(1/|X_j|), 2.4e^{−|X_j|}).
   - If |Re ζ − t_j| ≥ η₀/2, then 2/|X_j| ≤ 4/(σ″η₀) ≤ 8α/η₀. Hence ½arcsinh(1/|X_j|) ≤ ½log(1 + 8α/η₀) ≤ ½(log 8 + L₀) ≤ 1.25L₀, using L₀ ≥ log 4.
   - For |X_j| ≤ 1, e^{−|X_j|} ≥ e⁻¹. So in every case |B″I_j| ≤ 3.4L₀e^{μ(t_j)}e^{−σ″|Re ζ − t_j|}.
3. **Away from both cuts** (|Re ζ − t_j| ≥ η₀/2 for j = 1, 2). Step 2 gives the claim with 3.4.
4. **Near t_j** (|Re ζ − t_j| < η₀/2). Then |Re ζ − t_{j′}| ≥ t₂ − t₁ − η₀/2 ≥ η₀/2, and
   |Ξ_K − 1_{(t₁,t₂)}| ≤ |Ξ^{(j)}| + 1 + |B″I_{j′}|.
   - *The disc average.* |Ξ^{(j)}| is subharmonic. Average it over D := D(ζ, η₀/4) ⊂ {|Im| ≤ α + 3η₀/4} ⊂ S″, as in B3.2(i) (round9.md:384).
   - The pointwise bound holds a.e. on D. With u := Re ζ′ − t_j, 1 + 2/(σ″|u|) ≤ (1 + 8/(σ″η₀))max(1, η₀/(4|u|)).
   - The density of u on D is ≤ 8/(πη₀), and ∫_{|u|<η₀/4}log(η₀/(4|u|))du = η₀/2. So the average of log₊(η₀/4|u|) is ≤ 4/π.
   - Since 8/(σ″η₀) ≤ 16α/η₀ and 1 + 16α/η₀ ≤ 16(2 + α/η₀), log(1 + 8/(σ″η₀)) ≤ log 16 + L₀ ≤ 3L₀. Also 4/π ≤ 0.92L₀.
   - Hence |Ξ^{(j)}(ζ)| ≤ 1 + ½e^{μ(t_j)}(log(1 + 8/(σ″η₀)) + 4/π) ≤ 1 + 1.96L₀e^{μ(t_j)}.
   - *Collecting.* With step 2 for j′: |Ξ_K − 1_{(t₁,t₂)}| ≤ 2 + 1.96L₀e^{μ(t_j)} + 3.4L₀e^{μ(t_{j′})}e^{−σ″|Re ζ − t_{j′}|}.
   - Near t_j, e^{−σ″|Re ζ − t_j|} ≥ e^{−π/16} ≥ 0.82 (as σ″η₀/2 ≤ π/16), μ ≥ 0 and L₀ ≥ log 4 ≥ 1.38. So 2 + 1.96L₀e^{μ(t_j)} ≤ 3.41L₀e^{μ(t_j)} ≤ 4.2L₀e^{μ(t_j)}e^{−σ″|Re ζ − t_j|}. ∎

### 3.3 Statement

**Theorem 2 (corner term at order s, without the rank) [P given Theorem B3(a), Lemmas B3.1–B3.3, Lemma M3, Theorem S7, Lemma S9(a) and F3].** Under (H),
> ‖A G_s M_e Π′^{(s)}_K‖_{S₁(H_s)} ≤ 4C_{KL,s}T⁻²·[C_a(t₂ − t₁ + 2W_s)^{1/2}(t₂ − t₁ + μ_w⁻¹)^{1/2} + 2Γ W_s^{1/2}(e^{Q̂_c(t₁)} + e^{Q̂_c(t₂)})] + C_{KL,s}C_b T⁻⁴,

with
- Γ := 1.9(K_cI_ℓ)^{1/2} + 2C_v ν^{−1/2}η₀^{−J_s}L₀,
- C_a := K_c^{1/2} + C_cl,
- C_b := (π/2)^{1/2}[C_cl(2μ_w)^{−1/2} + 7.6(4K_c/(3σ″))^{1/2} + 4C_vν^{−1/2}].

The constants are listed in §3.6. In the W^s_max trace norm the bound doubles (writeup §5.1 at order s).

[revised after review] **The theorem is asymptotic only.** For s > 2 the constants C_{KL,s}, C_s(α), C′_s and μ_s(α) are not evaluated (round 9 U5). At s = 2 and α = 1 the size condition W_s ≤ T/2 needs T ≳ 3·10⁴ (§3.7, item 2, and review_r11.md:45).

**Corollary 2.1 [P].** Under (H) without the window and size conditions, R^{(s)}_c is Hilbert–Schmidt, with
  ‖R^{(s)}_c‖_HS ≤ C_a(t₂ − t₁ + 1/μ_w)^{1/2} + Γ(e^{Q̂_c(t₁)} + e^{Q̂_c(t₂)}).
Round 9 gives only ‖R^{(s)}_c‖ ≤ Cη₀^{−J_s}L₀(1 + e^{Q̂₁} + e^{Q̂₂}), and hence ‖R^{(s)}_c‖_HS ≤ |K|^{1/2} times that. [revised after review] R^{(s)}_c has rank ≤ |K|, so being Hilbert–Schmidt is automatic. The content of the corollary is the bound, which carries no |K| (review_r11.md:23).

### 3.4 Proof of Theorem 2

**Step 0, the factorisation at order s [C, writeup.md:620 and :640–644, and P for the line c].**
- For f ∈ H_s and v ∈ H_s, ⟨M_ef, v⟩_{H_s} = ∫(fe^{−cx})·(e^{cx}e^{−4α|x|}v̄ w^s_cosh)dx, where w^s_cosh(x) := 2cosh(2αx)⟨x⟩^s.
  - The first factor is in L², since e^{−2cx} ≤ w^s_cosh.
  - The second is in L² with norm ≤ C_s^{1/2}‖v‖_{H_s}, since e^{2cx−8α|x|}w^s_cosh ≤ 2e^{(2|c|−6α)|x|}⟨x⟩^s ≤ C_s.
  - Parseval with F(τ + ic) = ∫fe^{−cx}e^{iτx}dx gives M_ef = ∫F(τ + ic)p^{(c)}_τdτ weakly in H_s.
- A and G_s are bounded on H_s (Prop 6.1 step 1). So A G_s M_e Π′^{(s)}_K = 𝒥_c∘R^{(s)}_c, with Ψ_c(τ) = A G_s p^{(c)}_τ.
- Theorem S7 gives ‖Ψ_c(τ)‖_{H_s} ≤ C_{KL,s}⟨τ⟩⁻² for every τ, uniformly in Λ and in |c| < α.

**Step 1, the decomposition [C, round9.md:405 and :421].**
- By B3(a), Π′^{(s)}_Ku = P′_s(Ξ_KU) = Ξ_KU − G′_s(Ξ_KU).
- Write Ξ_K = χ + ψ₁(Ξ_K − χ) + ψ₂(Ξ_K − χ). Each product with U lies in H_s by Lemma B3.3, since χ, ψ_i and Ξ_K are bounded and holomorphic on S_{α+η₀/2} := {|Im| < α + η₀/2}.
- Restricted to the line,
  R^{(s)}_c = P_id + P_Ξ − P_cl − P₁ − P₂,
  where:
  - P_id u := 1_{(t₁,t₂)}U(· + ic).
  - P_Ξ u := ω₀U(· + ic), with ω₀(y) := Ξ_K(y + ic) − 1_{(t₁,t₂)}(y).
  - P_cl u := G′_s(χU)(· + ic).
  - P_i u := G′_s(ψ_i(Ξ_K − χ)U)(· + ic).
- P_id and P_cl contain no zero-dependent factor. They are the **Q̂-free** pieces. P_Ξ, P₁ and P₂ are the **cut** pieces.

**Two facts about the cutoffs on S_{α+η₀/2} [P].**
- On |Im z| ≤ 5α/4 we have |Im σz| ≤ 5π/16 < π/2. Hence |1 + e^{−σz}|² = 1 + 2e^{−σRe z}cos(σIm z) + e^{−2σRe z} ≥ max(1, e^{−2σRe z}).
- So |ℓ_σ(z)| ≤ min(1, e^{σRe z}) and |1 − ℓ_σ(z)| ≤ min(1, e^{−σRe z}). With y := Re ζ:
  - |1_{(t₁,t₂)}(y) − χ(ζ)| ≤ e^{−σ|y−t₁|} + e^{−σ|y−t₂|}, and |χ| ≤ 2e^{−σD(y)} with D(y) := dist(y, [t₁, t₂]).
  - |ψ_i| ≤ 1, and |ψ_i| ≤ e^{−σ|y−t_m|} on t_{i′}'s side of t_m (i′ is the other index).
- Round 7 has √2 in place of 1 on |Im| ≤ α (round7.md:230). The sharper constant is not needed.

**Step 2, P_id and P_Ξ [P].**
- By Lemma A(b), ‖P_id‖_HS ≤ K_c^{1/2}(t₂ − t₁)^{1/2}.
- *The bound on ω₀.* By step 2 of Lemma B's proof on the line, |ω₀(y)| ≤ Σ_i|B″I_i(y + ic)|. Then:
  - B3.2's pointwise bound on the line (round9.md:375 and :383) gives |B″I_i(y + ic)| ≤ 1.9e^{Φ″_c(y)+μ(t_i)}ℓ(|y − t_i|)e^{−σ″|y−t_i|}, with x := y − t_i and X := σ″x.
    - For |X| ≤ 1: 2/|X| = 8α″/(π|x|) ≤ 4α/|x|, and log(1 + 4α/|x|) ≤ log 4·ℓ(|x|). So ½arcsinh(1/|X|) ≤ 0.70ℓ(|x|) ≤ 0.70e·ℓ(|x|)e^{−|X|} ≤ 1.9ℓ(|x|)e^{−|X|}.
    - For |X| ≥ 1 the bound is 1.2e^{−|X|}.
    - [N] The worst ratio over a grid of x, Im ζ, α and η₀ is 0.48 (`num/r11_out_constants.txt`, item 5).
  - Φ″ ≤ Φ on S (round9.md:338), and Φ_c(y) ≤ Φ̃(t_i) + (κ/α)|y − t_i|. Also κ/α ≤ 0.9μ_w ≤ 0.9σ″/4.
  - So **|ω₀(y)| ≤ 1.9Σ_i e^{Q̂_i}ℓ(|y − t_i|)e^{−(3/4)σ″|y−t_i|}.**
- Lemma A(b) then gives ‖P_Ξ‖_HS ≤ 1.9(K_cI_ℓ)^{1/2}(e^{Q̂₁} + e^{Q̂₂}), with I_ℓ := ∫_ℝℓ(|x|)²e^{−(3/2)σ″|x|}dx. At α = 1, I_ℓ = 11.7, 10.8 and 10.4 for η₀ = 0.3, 0.1 and 0.01 [N].
- *Tail.* For W_s ≥ α we have ℓ ≤ 2 on |x| ≥ W_s. Then
  ‖1_{(N₁∪N₂)^c}P_Ξ‖_HS ≤ 3.8(4K_c/(3σ″))^{1/2}Σ_ie^{Q̂_i − (3/4)σ″W_s} ≤ 7.6(4K_c/(3σ″))^{1/2}T⁻⁴.
  - The last step uses (3/4)σ″ ≥ ν and the choice of W_s.
  - W_s ≥ α holds for T ≥ 2, because ν ≤ σ″/4 ≤ π/(16α) gives W_s ≥ 64α log T/π.

**Step 3, P_cl [P].**
- *The weight.* By Lemma S9(a), log|h^∞_{μ,t}(y + ic)| = μRe s_t ≥ μ|y − t|. The normaliser satisfies μs_{t₁}(t₂) ≤ μ(t₂ − t₁ + A). With |y − t₁| + |y − t₂| = (t₂ − t₁) + 2D(y):
  |h_cl^∞(y + ic)|⁻¹ ≤ e^{μ_wA − 2μ_wD(y)}.
  This agrees with round9.md:62–68 and review_r9.md:153.
- *The multiplier.* On |Im ζ| ≤ 5α/4:
  - |s_t(ζ)| ≤ |ζ − t| + A, so log|h_cl^∞| ≤ μ_w(2D(y) + 5α/2 + 2A).
  - |χ| ≤ 2e^{−σD(y)} and 2μ_w ≤ σ″/2 < σ.
  - So sup|h_cl^∞χ| ≤ 2e^{μ_w(5α/2+2A)}.
  - s_t is holomorphic on |Im| < A, because Re((ζ − t)² + A²) ≥ A² − (Im ζ)² > 0. And χ is holomorphic on |Im| < 4α.
  - So Lemma B3.3 applies on S_{α+η₁/2} with the **fixed** η₁ := min(1, α/2), and ‖h_cl^∞χ‖_{mult(H_s)} ≤ C′_sη₁^{−J_s}·2e^{μ_w(5α/2+2A)}. There is no η₀-loss in this Q̂-free piece.
- *The operator.* Lemma M3 with the two-centred weight (rate 2μ_w ≤ μ_s(α)) gives, for L_cl u := h_cl^∞G′_s(χU),
  ‖L_cl‖_{H_s→H_s} ≤ C_s(α)(1 − x)⁻¹‖h_cl^∞χ‖_{mult(H_s)}.
- *The HS bound.* P_cl = E_{ω_cl}∘L_cl with ω_cl := 1/h_cl^∞(· + ic). Lemma A(b), (c) give
  ‖P_cl‖_HS ≤ ‖L_cl‖·(K_ce^{2μ_wA}∫e^{−4μ_wD(y)}dy)^{1/2} = ‖L_cl‖K_c^{1/2}e^{μ_wA}(t₂ − t₁ + 1/(2μ_w))^{1/2}.
  Write this as C_cl(t₂ − t₁ + 1/(2μ_w))^{1/2}.
- *Tail.* Outside N, D(y) ≥ W_s, and ∫_{D≥W}e^{−4μ_wD} = e^{−4μ_wW}/(2μ_w). So
  ‖1_{N^c}P_cl‖_HS ≤ C_cl(2μ_w)^{−1/2}e^{−2μ_wW_s} ≤ C_cl(2μ_w)^{−1/2}T⁻⁴, since 2μ_w ≥ ν.

**Step 4, P_i [P].** Fix i, and let i′ be the other index.
- *Division by B.* f := ψ_i(Ξ_K − χ)U ∈ H_s, and G′_sf ∈ Θ_s vanishes at the interior zeros with full multiplicity (Definition 1.1). Put h_i := h^∞_{μ_w,t_i}.
  - Lemma M3 (single centre, rate μ_w ≤ μ_s(α)) gives h_iG′_sf ∈ H_s with ‖h_iG′_sf‖_{H_s} ≤ C_s(α)(1 − x)⁻¹‖h_if‖_{H_s}.
  - h_i is zero-free, so h_iG′_sf ∈ H² vanishes on Λ ∩ S. By F3 item 4, φ̃_i := h_iG′_sf/B ∈ H² with ‖φ̃_i‖_{H²} = ‖h_iG′_sf‖_{H²} ≤ ‖h_iG′_sf‖_{H_s}.
  - Write Φ_i : u ↦ φ̃_i, a bounded map H_s → H². Then P_iu(y) = (B/h_i)(y + ic)·φ̃_i(y + ic), so P_i = E_{ω_i}∘Φ_i with ω_i := (B/h_i)(· + ic).
- *The weight on the line.* |B(y + ic)| = e^{Φ_c(y)} ≤ e^{Φ̃(t_i)+(κ/α)|y−t_i|}, and |h_i(y + ic)| ≥ e^{μ_w|y−t_i|} (Lemma S9(a)). So
  **|ω_i(y)| ≤ e^{Φ̃(t_i)}e^{−ν|y−t_i|}**, and by Lemma A(a)
  ‖E_{ω_i}‖_HS ≤ e^{Φ̃(t_i)}(K_c/ν)^{1/2} and ‖1_{N_i^c}E_{ω_i}‖_HS ≤ e^{Φ̃(t_i)}(K_c/ν)^{1/2}e^{−νW_s}.
  - This is where the uncapped weight matters. Round 7's bracket e^{Φ_c}/|h_i| ≤ e^{Φ̃(t_i)} (round7.md:272–276) is exact but gives no decay with a cap. Without the cap the decay e^{−ν|y−t_i|} is immediate, and F2 of review_r9 does not arise.
- *The multiplier.* g_i := h_iψ_i(Ξ_K − χ) is holomorphic on S_{α+η₀/2}. So ‖h_if‖_{H_s} ≤ ‖g_i‖_{mult(H_s)}‖u‖ ≤ C′_sη₀^{−J_s}sup|g_i|·‖u‖ (Lemma B3.3).
- *The sup of g_i (three regions, as in B3(b) step 3 and round7.md:247–250).*
  - |h_i| ≤ e^{μ_w(5α/4+A)}e^{μ_w|y−t_i|}.
  - By Lemma B and step 1's facts, |Ξ_K − χ| ≤ (4.2 + 1)L₀Σ_je^{μ(t_j)}e^{−σ″|y−t_j|}, using L₀ ≥ 1, μ ≥ 0 and σ ≥ σ″.
  - The j = i term is ≤ e^{(μ_w−σ″)|y−t_i|} ≤ 1.
  - For j = i′, write r := |y − t_{i′}| and D := t₂ − t₁. The exponent μ_w|y − t_i| + log|ψ_i| − σ″r is:
    - beyond t_{i′}: ≤ (μ_w − σ/2)D ≤ −σD/4.
    - between t_m and t_{i′}: the exponent is linear in r, so it is ≤ max((μ_w − σ/2)D, (μ_w − σ″)D/2) ≤ −σ″D/4, using μ_w ≤ σ″/4 and σ ≥ σ″. [revised after review] The earlier "≤ −(3/8)σ″D" is false when η₀ < α/4, because σ/σ″ = 1 + η₀/α. Only −σ″D/4 is used below (F1 of the order-s referee).
    - on t_i's side of t_m: ≤ (μ_w − σ″)D/2.
    
    All three are ≤ −σ″D/4.
  - Hence sup|g_i| ≤ 5.2e^{μ_w(5α/4+A)}L₀(e^{μ(t_i)} + e^{−σ″D/4}e^{μ(t_{i′})}).
- *The drops.* e^{Φ̃(t_i)}e^{μ(t_i)} = e^{Q̂_i}. Since Φ̃ is (κ/α)-Lipschitz and κ/α < σ″/4,
  e^{Φ̃(t_i)}e^{−σ″D/4}e^{μ(t_{i′})} ≤ e^{Φ̃(t_{i′})+μ(t_{i′})} = e^{Q̂_{i′}}.
- *Collecting.*
  ‖P_i‖_HS ≤ C_vν^{−1/2}η₀^{−J_s}L₀(e^{Q̂_i} + e^{Q̂_{i′}}) and ‖1_{N_i^c}P_i‖_HS ≤ C_vν^{−1/2}η₀^{−J_s}L₀(e^{Q̂_i} + e^{Q̂_{i′}})e^{−νW_s} ≤ 2C_vν^{−1/2}T⁻⁴,
  with C_v := 5.2K_c^{1/2}C_s(α)(1 − x)⁻¹C′_se^{μ_w(5α/4+A)}. The localisation is at t_i, at rate ν, for both drops.

**Step 5, assembly [P].**
- Put N_∪ := N₁ ∪ N₂, so |N_∪| ≤ 4W_s. On N and on N_∪, |τ| ≥ t₁ − W_s ≥ T/2. Step 0 and Theorem S7 give
  - ‖𝒥_c1_N‖_HS ≤ 4C_{KL,s}|N|^{1/2}T⁻².
  - ‖𝒥_c1_{N_∪}‖_HS ≤ 8C_{KL,s}W_s^{1/2}T⁻².
  - ‖𝒥_c‖_HS ≤ C_{KL,s}(π/2)^{1/2}.
- Split each piece P by its window: N for P_id and P_cl (P_id is supported in N), and N_∪ for P_Ξ, P₁ and P₂. Then ‖𝒥_cP‖₁ ≤ ‖𝒥_c1_{window}‖_HS‖P‖_HS + ‖𝒥_c‖_HS‖1_{window^c}P‖_HS.
  - *Q̂-free:* 4C_{KL,s}|N|^{1/2}T⁻²(K_c^{1/2}(t₂ − t₁)^{1/2} + C_cl(t₂ − t₁ + 1/(2μ_w))^{1/2}) ≤ 4C_{KL,s}T⁻²C_a|N|^{1/2}(t₂ − t₁ + 1/μ_w)^{1/2}.
  - *Cut:* 8C_{KL,s}W_s^{1/2}T⁻²(‖P_Ξ‖_HS + ‖P₁‖_HS + ‖P₂‖_HS) ≤ 8C_{KL,s}W_s^{1/2}T⁻²Γ(e^{Q̂₁} + e^{Q̂₂}).
  - *Tails:* C_{KL,s}(π/2)^{1/2}[C_cl(2μ_w)^{−1/2} + 7.6(4K_c/(3σ″))^{1/2} + 4C_vν^{−1/2}]T⁻⁴ = C_{KL,s}C_bT⁻⁴.
- Summing gives the theorem. Corollary 2.1 is steps 2–4 without the windows. ∎

### 3.5 Comparison with the referee's sketch (review_r11_M0.md:153–167)

- **Same route.** The decomposition, fact (F), the uncapped weights through Lemma M3, and the localisation rates (3/4)σ″, 2μ_w and ν all agree with the sketch.
- **Added hypothesis.** μ_w ≤ μ_s(α)/2, for M3 with the two-centred weight. B3(c) needs the same and also leaves it implicit (review_r9.md:155). [revised after review] Round 9's statement of M3 itself should read 2μ ≤ μ_s(α) for h_cl^∞ (U3 of the order-s referee).
- **Added lemma.** Lemma B, for the cross term near t_i.
- **No trace-norm input at order s.** Every piece is Hilbert–Schmidt, so the composition needs only HS × HS. Theorem 1's Minkowski bound in S₁ has no order-s analogue here, and none is needed.
- **No (t₂ − t₁)^{1/2}T⁻⁴ term.** The sketch carries one. At order s the Q̂-free leak outside N is P_cl's, whose HS mass there is e^{−4μ_wW}/(2μ_w) with no width factor.
- **The window.** W_s includes log(η₀^{−J_s}L₀) and divides by ν. The sketch's (4 log T + max Q̂ + C log log T)/(μ_w − κ/α) is the same up to the choice η₀ ≥ 1/log log T.
- **Q̂ enters through sup bounds only** (B3.2 and the sup of g_i). No averaged form of Q̂ is used. This answers E11's question (iii) (notebook.md:456, not included), as the referee said (review_r11_M0.md:194).

### 3.6 Constants

| constant | value or source | enters |
|---|---|---|
| K_c | (π/4α)sec(πc/2α), F2 | everything on the line |
| C_{KL,s} | Theorem S7 (round6.md:267, round8.md:230), uniform in Λ and \|c\| < α. Not evaluated | all terms |
| C_s(α), x | Lemma M3 (round9.md:256–257): x ≤ 0.27, so (1 − x)⁻¹ ≤ 1.37. C_s(α) not evaluated | C_cl, C_v |
| C′_s | Lemma B3.3 (round9.md:389). Not evaluated | C_cl, C_v |
| μ_s(α) | rate with x ≤ 0.27 at order s. At s = 2, μ₀(α) = 0.02 min(1, 2/α) (Lemma S9(d), [N] in round 7). Not evaluated for s > 2 (round 9 U5) | μ_w ≤ μ_s/2 |
| 1.9 | B3.2's pointwise constant, [P] above. [N] worst measured 0.48 | Γ, tails |
| 4.2 | Lemma B [P] | C_v (as 4.2 + 1) |
| I_ℓ | ∫ℓ(\|x\|)²e^{−(3/2)σ″\|x\|}dx, 10.4–11.7 at α = 1 [N] | Γ |
| C_cl | K_c^{1/2}e^{μ_wA}C_s(α)(1 − x)⁻¹C′_sη₁^{−J_s}·2e^{μ_w(5α/2+2A)}, η₁ = min(1, α/2) | C_a, C_b |
| C_v | 5.2K_c^{1/2}C_s(α)(1 − x)⁻¹C′_se^{μ_w(5α/4+A)} | Γ, C_b |
| η₀^{−J_s}L₀ | Cauchy estimates in B3.3 and the log of B3.2. (log log T)^{O(1)} for η₀ ≥ 1/log log T | Γ, W_s |
| ν^{−1/2} | from ∫e^{−2ν\|y−t_i\|}dy = 1/ν. ≤ (10/μ_w)^{1/2}. With κ = αμ_w/2 it is (2/μ_w)^{1/2} | Γ, C_b |

All constants depend on α, s, c and the choice of μ_w and κ, never on Λ, |K| or T. The c-dependence is through K_c ≍ (α − |c|)⁻¹. For the edge case c = ±α, round 9 evaluates on c′ = c ∓ 1/log T (round9.md:458), which costs a factor (log T)^{1/2}.

### 3.7 What is not proved, and the honest limits

1. **The constants C_{KL,s}, C_s(α), C′_s and μ_s(α) are not evaluated for s > 2.** This is round 9 U5. It does not affect the T-dependence. [revised after review] Together with item 2 this makes the result asymptotic only, like the T₀ of Prop O10 (review_r7 F1).
2. **W_s is a large multiple of log T.**
   - At s = 2 and α = 1, μ_w ≤ 0.01. With κ = αμ_w/2, ν = 0.005 and W_s = 200·(4 log T + max Q̂ + log(η₀^{−6}L₀)). For Q̂ ≤ β₀ log T with 0 ≤ β₀ < 2 this is 800 to 1200 times log T, plus a log log T term.
   - It enters only as W_s^{1/2}, a polylog factor, so the summations of §4 are unaffected.
   - The size condition W_s ≤ T/2 holds only for T ≳ 3·10⁴ here, with η₀ = 0.3 and β₀ near 2 [revised after review]. At T = 3·10⁴, W_s ≈ 200(6 log T + log(0.3⁻⁶L₀)) ≈ 1.39·10⁴ ≤ T/2 = 1.5·10⁴. The earlier "T ≳ 10⁵" was a loose estimate (U1 of the order-s referee).
   - [N] §5 shows the true localisation rate of the cut excess is about 0.5, a hundred times faster than ν.
3. **e^{Q̂} is a crude measure of a straddling pair.** A pair of zeros at t_i ± ε/2 raises e^{Q̂} like ε⁻², while ‖R^{(s)}_c‖ grows like ε⁻¹ (§5). This is the order-s analogue of the referee's observation for Q_c (review_r11_M0.md:113). It is inherited from the sup bounds of B3.2 and B3(b), and it does not change the exponent count of §4.
4. **Theorem 2 does not use B3(c) or B3(b)'s capped bracket.** Those remain valid, but the corner bound no longer needs them.

---

## 4. (a2′) and (a3′) with the new bound, and the thresholds

### 4.1 (a2″), replacing (a2′) of round9.md:127–132 [P for the bound, S for the Lean shape]

- *Setting.* As in (a2′): cuts t_j chosen by the Gap O input, with |t_j| ∈ [2^j, 2^{j+1}] for j ≥ j₀ and the mirror cuts on the negative side. K_j is the cluster between t_j and t_{j+1}.
- *Assumption at the selected cuts.* e^{Q̂_c(t)} ≤ C(1 + |t|)^{β₀} and e^{μ(t)} ≤ |t|^{C₀}. The second is what Lemma C2.2′ and the other polynomial uses need (round9.md:571).
- *The block of K_j* is bounded by the sum of three terms.
  - The cosh part: unchanged.
  - The middle term C_NT_j^{−N}: unchanged.
  - The corner term (Theorem 2, with W_j := W_s for that cluster and T_j := min(|t_j|, |t_{j+1}|)):
    > C[(t_{j+1} − t_j + W_j)^{1/2}(t_{j+1} − t_j + 1)^{1/2}T_j⁻² + W_j^{1/2}(log log T_j)^{J_s+1}(1 + |t_j| + |t_{j+1}|)^{β₀}T_j⁻² + T_j⁻⁴].
    - Here η₀ = η₀(T_j) ≥ 1/log log T_j, so η₀^{−J_s}L₀ ≤ (log log T_j)^{J_s+1} for large T_j.
    - [revised after review] A cut t_{j+1} shared by K_j and K_{j+1} enters Theorem 2 with two values of η₀, namely η₀(T_j) for K_j and η₀(T_{j+1}) ≤ η₀(T_j) for K_{j+1}. Q̂_c depends on η₀ through μ. This is harmless. The Green function of S_{α+η} increases with η (domain monotonicity, round9.md:495), so Φ″ decreases and μ(t) increases with η₀, while Φ̃ does not depend on η₀. Select each cut with the larger value η₀(T_j). Its bounds on Q̂_c and μ then hold for the smaller η₀(T_{j+1}) as well. Alternatively, fix one η₀ small enough for the margin 2 − β₀, as B4.1 allows (round9.md:519–522). Round 9's (a2′) is silent on this point too (U2 of the order-s referee).
    - W_j ≍ (log T_j)/ν when β₀ ≤ 2.
    - C depends on α, s, c, μ_w and κ.
- *What changed against (a2′).*
  - The factor |K|^{1/2} is gone from both terms.
  - The tail no longer carries |K|.
  - The bracket is no longer ‖R_c‖. It is the split form, with the drops multiplied by W_j^{1/2} only.
- (a1′) is untouched, and round 9 says (a3′) does not use it (round9.md:133).

### 4.2 (a3″), replacing (a3′) of round9.md:134 [P]

With t_{j+1} − t_j ≤ 3·2^j, T_j ≥ 2^j and W_j ≍ j:
  Σ_j[(3·2^j + W_j)^{1/2}(3·2^j + 1)^{1/2}2^{−2j} + j^{1/2}(log j)^{J_s+1}2^{(j+3)β₀}2^{−2j} + 2^{−4j}] ≲ Σ_j[2^{−j} + j^C2^{(β₀−2)j} + 2^{−4j}],
which is **finite for β₀ < 2**. Round 9's (a3′) summed (2^j)^{1/2+1/2+β₀−2}(log 2^j)^C and needed β₀ < 1. [revised after review] The factor is 2^{(j+3)β₀}, since 1 + |t_j| + |t_{j+1}| ≤ 1 + 2^{j+1} + 2^{j+2} ≤ 2^{j+3}. The earlier 2^{(j+2)β₀} was off by the constant 2^{β₀} (F2 of the order-s referee).

Two side conditions also hold for β₀ < 2 and large T_j.
- The size condition W_j ≤ T_j/2.
- e^{μ} ≤ T^{C₀} at the cuts. On the O2 route §4.3 bounds μ itself. On the O12 route B4.1 chooses the cut below average for Q̂_c and for −Φ_c at once, which gives μ ≤ Q̂_c + C log T (round9.md:518).

**Scope caveat.** If a restated frozen file keeps (a1′) as a separate conjunct with "the assembly needs β₀ < 1" (round9.md:124), that conjunct is not relaxed here. Only the corner route is. Round 9 and the referee say (a3′) does not need (a1′). Whether the final statement drops it is the coordinator's decision (round 9 U3).

**Fringes (Remark C5.2′, round9.md:90–97).** The fringe corner term becomes
  ≲ T⁻²[(3/2 + W)^{1/2}(3/2 + 1/μ_w)^{1/2} + W^{1/2}Γ(e^{Q̂(t)} + e^{Q̂(g)})] + T⁻⁴ ≲ (log T)^{1/2}(log log T)^CT^{n−2},
using Q̂(g) ≤ μ(g) ≤ n log T + O(1) at a grid height g (B6). The summability condition Q̂_c(g) ≤ (2 − ε)log T is unchanged, and only the polylog improves. The fringe corner terms do not enter C5.3 in any case (review_r11_M0.md:43). [revised after review] Applying Theorem 2 to a fringe needs |t − g| ≥ η₀, the hypothesis of Lemma B. If |t − g| < η₀, move the cut t within its range or merge the fringe into the neighbouring cluster. Since fringes do not enter C5.3, nothing depends on this (U4 of the order-s referee).

### 4.3 The thresholds

**What (a3″) asks of Gap O.** In every dyadic range there must be a cut t with Q̂_c(t) ≤ β₀ log T + O(log log T), with β₀ < 2, and μ(t) ≤ C log T.

**Prop O2 in S″, directly [P].**
- Lemma 3.6a(b) (writeup.md:297) holds in S″ with α″ in place of α, for every zero of S̄, since those are interior zeros of S″. So μ(t) ≤ Σ_m −log tanh(π|t − γ_m|/4α″).
- The proof of Prop O2 (round6.md:358–368), run with α″ and ∫−log tanh(π|u|/4α″)du = πα″ (Lemma 3.6a(c)), gives a cut t ∈ [T, 2T] with μ(t) ≤ (α″d/2)log T + C log log T. It uses only the RvM upper count.
- Then Q̂_c(t) ≤ μ(t), because Φ̃ ≤ 0. Take η₀ = 1/log log T, so α″ = α + o(1).
- This is a direct route to what B4.1 gives for O2 (round9.md:518, "Props O2, O10, O12 and O13 hold with q_c replaced by Q̂_c").

| input | β₀ | condition β₀ < 2 | before (β₀ < 1) | scope |
|---|---|---|---|---|
| RvM upper count only (Prop O2, any a, any \|c\| < α) | αd/2 + o(1) | **α < 4/d** | α < 2/d | This is the concrete gain. ζ: α < 4. Degree 2: α < 2. RvM for Hecke L-functions of degree ≥ 2 rests on Palojärvi Thm 5.2 given Selberg-class membership [M] (round9.md:765) |
| (S) + RvM main term at a = ½ (Prop O12 for α ≥ ½, transferred by B4.1, and O2 for α < ½) | d/4 + o(1) | d ≤ 7 | d ≤ 3 | **(S) is sourced only in degree 1**: ζ (Selberg, zeta paper, Thm 6, CP p. 253 [C in round9.md:163]) and Dirichlet L-functions (secondary, Fujii (V) quoting Fujii (I), round9.md:164–168). There d/4 = ¼ < 1 already sufficed. Hecke L-functions of degree ≥ 2 have no source for (S) (round9.md:169). **So "d ≤ 7 under (S)" adds no sourced instance today** |
| (S) + (D) at a = ½ (Prop O13) | o(1) | every d | every d | unchanged |
| edge case \|a − ½\| = α, (D) + upper count (Prop B5) | o(1) | every d | every d | unchanged. ζ and Dirichlet only |
| BS23 tilt law at a ≠ ½ | (d/4)(\|c\|/α) | \|a − ½\| < 8α/d | \|a − ½\| < 4α/d | **Capped by the domain \|c\| < α** of every line-c result and of BS23 itself. For d ≤ 8, 8α/d ≥ α, so nothing is gained there. BS23 is [O, N] with no tilted BS22 lemma (ideas2.md:162, not included), and E10 found that lone zeros bind before the tilt law (notebook.md:491–533, not included). No claim |
| BS26, density at one depth δ (Prop O13 at fixed δ) | dδ/2 | δ < 4/d | δ < 2/d | **Capped by Prop O13's domain δ < α − \|c\|** (round8.md:279), i.e. δ < α at a = ½. Also capped by BS26's open check that X_δ(α, 0) = πδ holds for δ up to ½, the condition V ≤ min(α, \|c\| + ½) of Lemma O8 (ideas2.md:227, not included). (S) is still needed |

- O12's exponent does not depend on κ. Its proof uses κ only through the window ρ = (α/κ)C log T (round8.md:270–272), which stays O(log T) for fixed κ. So the small κ ≤ 0.9αμ_w of Theorem 2 is allowed [C, round8.md:264–275, and review_r11_M0.md:178].
- O2's bound uses Φ̃ ≤ 0 and does not see κ at all.

**Reading.** The unconditional gain is Prop O2's range doubled, α < 4/d from the upper count alone. It also shrinks the share of the row that rests on (S) and (D) (review_r11_M0.md:180). The (S)-conditional gain has no sourced instance beyond degree 1.

---

## 5. Numerical check at order s [N]

**Script.** `num/r11_e11s_corner.py` → `num/r11_out_s2.txt` (s = 2) and `num/r11_out_s3.5.txt` (s = 3.5, a non-even order). The constants are in `num/r11_e11s_constants.py` → `num/r11_out_constants.txt`.

**The model.** It is new, because the existing scripts are s = 0 (the referee's `referee/review_r11/e11_*.py`, `num/r5_keylemma.py`) or Gram-matrix only (`num/kl.py`, `num/kls.py`).
- *The x-picture.* H_s = L²(w^s_cosh dx) on x ∈ [−24, 24] with step 0.01, at α = 1. Every object is defined in the discrete space with the discrete inner product, so all identities (duality, projections) are exact there.
  - ev_p(u) = Σu(x_j)e^{ρ_px_j}dx, with representers k_p = e^{ρ̄_px}/w^s_cosh. Π′^{(s)}_K is built from the dual basis.
  - G_s is the max-weight projection onto {ev_p = 0} (co-finite for a finite zero set).
  - M_e is multiplication, and A is convolution with the r5 test function φ.
  - X_s := A G_s M_e Π′^{(s)}_K. Its H_s trace norm is computed from an SVD.
- *The line.* R^{(s)}_c (c = 0) is evaluated exactly on a y-grid of step 0.01 over [t₁ − 40, t₂ + 40], through the table F(Δ) = Σe^{iΔx_j}/w dx.
- *The windows.* ‖𝒥1_I‖_HS comes from a τ-sweep of ‖Ψ(τ)‖²_{H_s} (step 0.1) over the same range.
- *The zeros.* Centre-line zeros on a lattice of spacing 1 on [T − 15, T + L + 15], with T = t₁ = 50 and t₂ = 50 + L. Optionally a pair at t_i ± ε/2 across each cut.
  - With no jitter, the neighbourhoods of both cuts are identical for every L. So only L and |K| change.
  - Spacing 0.5 (the referee's) gave Gram condition numbers 3.6·10¹⁰ with pairs at s = 2 and visible rounding noise, in a first test run whose output was not kept. Spacing 1 gives ≤ 1.1·10⁸ (s = 2) and ≤ 1.0·10⁹ (s = 3.5), with duality errors ≤ 6·10⁻⁸.
- *Checks.* The discrete kernel F(Δ) agrees with oscillatory quadrature to ≤ 3·10⁻¹⁵ for Δ ≤ 5 (absolute error ≤ 3·10⁻¹⁷ at Δ = 31.4). The order-s Key-Lemma calibration is τ²‖Ψ(τ)‖_{H_s} = 0.93–1.01 at τ ∈ [50, 114].

**Table N1** (s = 2). "cut HS²" is the HS mass of R^{(s)}_c within 5 of t₁ (the same at t₂). "int HS²" is the mass in (t₁ + 5, t₂ − 5), with the identity part K_s(0, 0)·(L − 10) in brackets, where K_s(0, 0) = 0.59549. "shared" is ‖𝒥1_N‖_HS‖R‖_HS with N = [t₁ − 8, t₂ + 8]. "Thm 5.7" is ‖𝒥1_N‖_HS|K|^{1/2}‖R‖.

| L | config | \|K\| | ‖X_s‖₁ | ‖R‖ | ‖R‖_HS | \|K\|^{1/2}‖R‖ | cut HS² | int HS² | shared | Thm 5.7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | no pair | 8 | 1.443e−3 | 1.579 | 2.177 | 4.47 | 2.96 | n/a | 3.83e−3 | 7.85e−3 |
| 16 | no pair | 16 | 1.930e−3 | 1.703 | 3.083 | 6.81 | 2.96 | 3.572 (3.573) | 5.66e−3 | 1.25e−2 |
| 32 | no pair | 32 | 2.323e−3 | 1.751 | 4.362 | 9.91 | 2.96 | 13.10 (13.10) | 8.37e−3 | 1.90e−2 |
| 64 | no pair | 64 | 2.568e−3 | 1.767 | 6.171 | 14.1 | 2.96 | 32.15 (32.16) | 1.22e−2 | 2.80e−2 |
| 8 | ε = 0.06 | 10 | 1.616e−3 | 13.95 | 18.82 | 44.1 | 186.7 | n/a | 3.31e−2 | 7.76e−2 |
| 16 | ε = 0.06 | 18 | 2.072e−3 | 13.31 | 19.00 | 56.5 | 176.4 | 5.74 (3.57) | 3.49e−2 | 1.04e−1 |
| 32 | ε = 0.06 | 34 | 2.446e−3 | 13.29 | 19.24 | 77.5 | 176.4 | 15.27 (13.10) | 3.69e−2 | 1.49e−1 |
| 64 | ε = 0.06 | 66 | 2.682e−3 | 13.29 | 19.73 | 108.0 | 176.4 | 34.31 (32.16) | 3.91e−2 | 2.14e−1 |
| 8 | ε = 0.02 | 10 | 2.034e−3 | 44.10 | 59.31 | 139.5 | 1850 | n/a | 1.04e−1 | 2.45e−1 |
| 16 | ε = 0.02 | 18 | 2.427e−3 | 42.08 | 59.51 | 178.5 | 1747 | 25.34 (3.57) | 1.09e−1 | 3.28e−1 |
| 32 | ε = 0.02 | 34 | 2.762e−3 | 42.03 | 59.59 | 245.1 | 1747 | 34.88 (13.10) | 1.14e−1 | 4.70e−1 |
| 64 | ε = 0.02 | 66 | 2.979e−3 | 42.03 | 59.75 | 341.5 | 1747 | 53.93 (32.16) | 1.18e−1 | 6.76e−1 |

At L = 8 the two radius-5 windows overlap, which is why its cut mass differs. The drops are the same for every L:
- no pair: Q̂ = 3.29, e^{Q̂} = 27.
- ε = 0.06: Q̂ = 11.3, e^{Q̂} = 8.2·10⁴.
- ε = 0.02: Q̂ = 13.5, e^{Q̂} = 7.4·10⁵.

These use κ = αμ_w/2, μ_w = 0.01 and η₀ = 0.3.

**Table N2** (s = 3.5, K_s(0, 0) = 0.51574, same columns).

| L | config | \|K\| | ‖X_s‖₁ | ‖R‖ | ‖R‖_HS | \|K\|^{1/2}‖R‖ | cut HS² | int HS² | shared | Thm 5.7 |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | no pair | 8 | 1.492e−3 | 1.545 | 2.027 | 4.37 | 2.57 | n/a | 3.77e−3 | 8.12e−3 |
| 16 | no pair | 16 | 2.021e−3 | 1.689 | 2.870 | 6.76 | 2.57 | 3.095 (3.094) | 5.57e−3 | 1.31e−2 |
| 32 | no pair | 32 | 2.445e−3 | 1.747 | 4.060 | 9.88 | 2.57 | 11.35 (11.35) | 8.24e−3 | 2.00e−2 |
| 8 | ε = 0.06 | 10 | 4.000e−3 | 16.25 | 21.41 | 51.4 | 245.0 | n/a | 3.98e−2 | 9.55e−2 |
| 16 | ε = 0.06 | 18 | 4.267e−3 | 15.29 | 21.68 | 64.9 | 226.5 | 9.56 (3.09) | 4.21e−2 | 1.26e−1 |
| 32 | ε = 0.06 | 34 | 4.506e−3 | 15.23 | 21.87 | 88.8 | 226.5 | 17.83 (11.35) | 4.44e−2 | 1.80e−1 |
| 8 | ε = 0.02 | 10 | 9.852e−3 | 51.24 | 67.43 | 162.0 | 2426 | n/a | 1.25e−1 | 3.01e−1 |
| 16 | ε = 0.02 | 18 | 9.931e−3 | 48.23 | 68.01 | 204.6 | 2241 | 67.71 (3.09) | 1.32e−1 | 3.97e−1 |
| 32 | ε = 0.02 | 34 | 9.994e−3 | 48.06 | 68.07 | 280.2 | 2241 | 76.11 (11.35) | 1.38e−1 | 5.68e−1 |

**Readings.**
1. **The Q̂-free part is the identity part (Theorem 2, P_id).**
   - Without a pair, the interior HS² equals K_s(0, 0)·(L − 10) to 4 digits at both orders.
   - Without a pair, ‖R‖²_HS = K_s(0, 0)(t₂ − t₁) to 0.1% (L = 64: 38.08 against 38.11).
2. **The cut part is local and does not see |K|.**
   - At fixed ε the cut HS² is identical to 4 digits for every L ≥ 16 (176.4 and 1747 at s = 2, 226.5 and 2241 at s = 3.5).
   - The excess of the interior mass over the identity part is constant in L: 2.17 and 21.77 at s = 2, and 6.47 and 64.7 at s = 3.5.
   - ‖R‖_HS moves by 5% (s = 2) and 2% (s = 3.5) while |K| grows 6.6-fold and 3.4-fold, and |K|^{1/2}‖R‖ grows 2.4-fold and 1.7-fold.
   - In the pair runs ‖R‖_HS/‖R‖ stays at 1.32–1.48, as in M₀ (review_r11_M0.md:112). [revised after review] The earlier upper end 1.49 was a rounding slip (19.73/13.29 = 1.485).
3. **The cut excess decays fast.**
   - At s = 2, ε = 0.02, the excess HS² beyond distance 5 from both cuts is 44 (L ≥ 16) and beyond 10 it is 0.16–0.22, against 1.4·10³ beyond 2. That is an amplitude rate of about 0.5.
   - At s = 3.5 the tail is heavier (11 beyond 10) but equally independent of L.
   - Theorem 2 proves only the rate ν = 0.005 (§3.7 item 2).
4. **The true corner.**
   - ‖X_s‖₁ lies below the shared first step in every run, by a factor 2.6–51, and below Theorem 5.7's shape by 5–230.
   - ‖X_s‖₁ ≈ ‖X_s‖, so 𝒥_c is nearly rank one here, as the referee found in M₀ (review_r11_M0.md:144).
   - The pair's contribution ΔX := ‖X_s‖₁(pair) − ‖X_s‖₁(no pair) does not grow with |K|:
     - at s = 2, ΔX·10³ is 0.173, 0.141, 0.123, 0.114 (ε = 0.06) and 0.591, 0.497, 0.440, 0.411 (ε = 0.02) for L = 8 to 64.
     - at s = 3.5 it is 2.51, 2.25, 2.06 and 8.36, 7.91, 7.55.
   - The decrease matches two cut-local terms weighted by t_i⁻². At s = 2, (t₁⁻² + t₂⁻²) falls by the factor 0.68 from L = 8 to L = 64, and ΔX falls by 0.66 and 0.70.
5. **The drop overestimates the pair.** From ε = 0.06 to 0.02, ‖R‖ grows by 3.2 and e^{Q̂} by 9 (s = 2). e^{Q̂}/‖R‖ goes from 17 (no pair) to 5.9·10³ and 1.7·10⁴. This is §3.7 item 3, seen directly.

**What the numerics do not test.**
- They do not test the individual pieces P_cl and P_i of B3(b)'s decomposition. Those need Ξ_K and G′_s(χU), which this model does not build. They test the conclusion, its |K|-independence and the split between the identity part and a cut-local part.
- Model limits: one height T = 50, centre-line zeros only, c = 0, α = 1, finite zero sets, s ∈ {2, 3.5}. This is a consistency check of the structure. It is not a test of the asymptotics in T or of the unevaluated constants.

---

## 6. Files

| file | content |
|---|---|
| `docs/round11_corner_bound.md` | this note |
| `num/r11_e11s_corner.py` → `num/r11_out_s2.txt`, `num/r11_out_s3.5.txt` | the order-s corner trace norm, R^{(s)}_c (norm, HS, density, local masses), ‖𝒥1_I‖_HS, the drops μ, Φ̃, Q̂ and q₀ at the cuts, the measured split bound. Usage `python3 r11_e11s_corner.py s L1 L2 … eps=e1,e2` |
| `num/r11_e11s_constants.py` → `num/r11_out_constants.txt` | the closed form of Σ_±‖k̃(· + iβ_±)‖², the tail integral of Theorem 1 step 5, s₀, C_V, C_h, I_ℓ and the worst constant of B3.2's pointwise bound |

Nothing was committed, pushed or posted. No file outside this note and its scripts and outputs (`num/r11_*`) was changed. No Lean was run.
