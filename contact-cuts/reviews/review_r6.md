# Referee report on `round6.md` (Gap S and Gap O at strip width α > 0, issue #7406)

Adversarial referee, third round on this programme. I read `round6.md` (600 lines) in full, together with `writeup.md`, `review.md` and `report.md`. I checked every [P] proof of rounds S1–S8 and O1–O7 line by line, and re-ran the numerics named below.

Where my files are:
- copies of the author's scripts, re-run in `referee/review_r6/run/`;
- my own checks in `referee/review_r6/mine/` (`s2const_tau.py`, `expweight.py`, `e16_check.py`, `step_Q.py`, each with its `out_*.txt`).

Nothing in the document directory other than this file was written. No git repository was touched, no Lean was run, nothing was fetched, and nothing from the November 2026 RH formalisation was used. Statements I make from memory are marked **[M]**.

**The fact supplied to me.** In the Lean statement α is a free, universally quantified parameter (`variable (a : ℝ) {α s : ℝ} (hα : 0 ≤ α) (hs : 1 < s)`, `(ha : 0 < a)`), and the statement is made for each α separately. So a proof for α ∈ (0, 2/d) proves exactly those instances. Closing the row *as stated* still needs every α ≥ 0, and in the same way every s > 1.

---

## 0. Verdicts at a glance

| # | item | verdict | where |
|---|---|---|---|
| 1 | Lemma S1, Lemma S2 (Θ_s invariance, boundedness, Szegő projection) | **holds** (S2 for s ∈ (0,2) needs a repaired step in S4″, U2) | round6.md:89–124, 128–142 |
| 2 | Thm S5, Cor S6, Thm S7; rate min(1, 1/α); s = 2 constants | **holds** for the two-centred weights, with C independent of Λ (Key Lemma at order s, s ∈ (0,2] ∪ 2ℕ). **Fails as stated** for the exponential weights: the modulus formula is wrong (F1), and the rate min(1, 1/α) is not proved for α < 1 (F2). δ_X is 0.153, not 0.143 (F9), still < ¼ | :201–280 |
| 3 | Thm S8 reduces exactly to Lemma C_s + Gap B | **unclear**. Correct in structure, but two things are hidden: the global β is infinite for every L-function zero set (U1), and step 4 depends on F1 | :287–325 |
| 4 | Prop O1 (exponent < 1 suffices) | **holds** for C3 and for (E). At order s it is e^{q}, not Q, that must be < T^{1−δ} | :335–347 |
| 5 | Prop O2 (α < 2/d by averaging) | **holds**, for every a and every \|c\| < α. Trivial slip at :364 (F10). d = [F:ℚ] [M]. Formalising it needs the sharp RvM constant, which Lean does not have (U3) | :351–374 |
| 6 | Prop O3 (step obstruction) | the lower bound **holds** (sketch level) for the abstract configuration, for every partition and every line choice. **Fails** as a statement about the row: the configuration is not a possible zero set of a Hecke L-function for α ≥ 1, i.e. for all of α ≥ 16/d when d ≤ 16, and it breaks the functional-equation symmetry (F3). "Q ≥ e^{q}/(CL)" is false near zero heights (F4) | :378–411 |
| 7 | Lemma O4, Thms O5, O6 | **holds**. Constants depend on L₀ = Lip φ, δ and κ only (O4 on L₀ only) | :413–463 |
| 8 | Prop O7 and the [M] crossing lemma (not checked against a source) | the lemma is **misstated** (F5); with the correct form the duality **holds** | :503–516 |
| 9 | Numerics: E15, E16, N-O4, N-S2 | all re-runs **reproduce exactly**. On the large grid the E16 bound holds in all 4 seed-1 cases I ran. Two readings **fail**: E15 (F6) and E17, which the rows that finished after hand-back contradict (F7). The E16 grid caveat does **not** undermine the [P] claims, but E16 tests only Lemma S1 plus invariance (§3.9) | :225–242, :396–411, :473–499, :577–588 |
| 10 | Probability §3 | the arithmetic **holds** (0.0445). The Gap O factor is **not justified** given that α is free (F8), and the "down" adjustment from O3 is not justified for d ≤ 16 (F3). My figure is ≈ 0.03 for the row as stated | :528–559 |

Count: **11 failures** (2 substantive for the route, F3 and F8; 2 substantive but repairable, F1 and F2; 7 minor or numerical-reading), **3 open unclear points** (U1–U3; U4 was resolved by my large-grid re-run), and the rest holds.

---

## 1. Failures (claim false as stated)

### F1. The modulus of the exponential weight (round6.md:208), and Theorem S8 step 4 (:314–315)

**Claim.** On ∂S, |h_{μ,t}(y ± iα)| = exp(min(μ|y − t|, Λ) + O(μα)).

**Why it is false.** log|h| = Λ·Re tanh(μ s/Λ), and Λ tanh(x/Λ) differs from min(x, Λ) by up to (1 − tanh 1)Λ ≈ 0.24Λ, which is not O(μα).
- Numerically, at α = 1 and μ = 0.1, the minimum of log|h| − min(μ|y−t|, Λ) over y is −0.23, −1.19, −4.77 and −11.92 for Λ = 1, 5, 20 and 50 (`referee/review_r6/mine/out_expweight.txt`).
- What is true: log|h| ≥ tanh(1)·min(μ|y − t|, Λ) − O(μα).

**Consequence.** Theorem S8 step 4 sets the cap Λ := −Φ̃(t_i) and needs e^{Φ_c(y)}/|h| ≤ e^{O(μα)}e^{Φ̃(t_i)} for all y. With the true modulus, at |y − t_i| ≈ Λ/μ the bracket is only ≤ e^{0.76Φ̃(t_i)}. That loses a factor e^{0.24|Φ̃(t_i)|}, a power of T at contact cuts, where |Φ̃| ≍ log T.

**Repair (I checked it).** Take Λ := 2|Φ̃(t_i)| and κ ≤ 0.9αμ. Then
- for (κ/α)d ≤ |Φ̃|, the inequality θv ≤ tanh v holds for v ≤ 1/(2θ) when θ = κ/(αμ) ≤ 0.91;
- beyond that point, 2|Φ̃|·tanh(μd/(2|Φ̃|)) ≥ |Φ̃|.

x does not depend on Λ, as the author says. So this is a repairable error, but Theorem S8 is not [P mod C_s] as written.

### F2. The rate min(1, 1/α) for the exponential weights at α < 1 (round6.md:206, :216; also :24, :173, :299)

**Claim.** With a := 3α/2, "x = O(μ + μα) at every s covered by Lemmas S4–S4″", hence the rate μ ≍ min(1, 1/α). Lemma S4′ asserts ε_j ≤ C_jε^j "for the weights below".

**Why it is false.** For the exponential weight, (log h)″ = μ sech²(·)·a²/s³ + O(μ²/Λ), and at y = t on ∂S this is ≈ 1.61μ/α. So ε₂ ≍ μ/α, not μ².
- Measured at μ = 0.1 (`out_expweight.txt`): ε₂ = 0.15, 0.31, 0.64, 1.60 and 3.21 at α = 1, 0.5, 0.25, 0.1 and 0.05.
- Lemma S4's n₂ is then 1.23, 1.52, 2.22, 4.45 and 8.20. So x₂ > 1, and the stated proof gives no localisation at μ = c₀ for α < 1. What it proves is a rate ≍ min(α, 1/α).
- Even at α = 1, the *analytic* bound at μ = 0.1 is n₂ = 1.23 > 1. The "x ≤ ½ at μ = 0.1" quoted in Theorem S8 (:299) is the E16 numerical value, not the proved bound. A smaller c₀ is needed. That is legitimate, but it should be said.

**Repair (checked numerically).** Take a := max(3α/2, 1). The branch points t ± ia stay outside S̄, |arg h| ≤ μα, and ε₂ ≲ μ. Then n₂ = 1.07, 0.86, 0.78 and 0.76 at α = 0.5, 0.25, 0.1 and 0.05 (μ = 0.1), so the rate is uniform as claimed once c₀ is small. The two-centred weights, used for the Key Lemma (Thm S7), are **not** affected: their ε_j ≍ ε^j.

### F3. Prop O3 as a statement about the row (round6.md:33–35, :52, :379, :543)

**Claim.** The step configuration "has density L/2π … with L = d log T any count of Riemann–von Mangoldt type", and so "Gap O as posed … is false for some configurations allowed by RvM", undecided only for 2/d ≤ α < 16/d. §3 lowers the Gap O factor because "horizontal lines are proved insufficient for α ≥ 16/d".

**What is wrong.** The zero set of the row is not an arbitrary set with an upper count.
1. **Critical strip [M].** Nontrivial zeros of a Hecke L-function satisfy 0 < Re w < 1 (0 ≤ Re w ≤ 1 already follows from the Euler product and the functional equation [M]). With b = Re w − a and Im ζ = −b, every zero has |Im ζ − c| < ½, where c = a − ½.
   - The step puts zeros at Im ζ = ±α/2, i.e. Re w = a ∓ α/2. Both lie in (0,1) only if α < 2·min(a, 1 − a) ≤ 1.
   - **For d ≤ 16 the range α ≥ 16/d ≥ 1 is therefore empty of such configurations**: for ζ (d = 1) O3 says nothing at all.
2. **Functional-equation symmetry [M].** The zeros of L(s, ω) are invariant under ρ ↦ 1 − ρ̄, i.e. symmetric about Im ζ = c at each height. The step is not.
   - For c = 0, the symmetric "two-level" analogue (pairs at ±δ) has the horizontal average −L(α − δ), which is *flat* for |v| ≤ δ. The centre line is then a valley, and the chain argument has nothing to bite on.
3. **The density.** Constant density L/2π at all heights, centred at height 0, violates the upper count at heights x ≪ T. It must be moved to height ≍ T with a slowly varying density. That is routine, but it is not what is written.

**What survives.** Prop O3 refutes Gap O in its *abstract* form (zero sets in S with an upper count, which is how the write-up posed Gap O and Conjecture O_ℓ). It does not show that horizontal lines fail for any actual L-function, and in particular not for d ≤ 16.

**What it reveals.** For α ≥ 1 the zeros fill a band of width < 1 around the line c. That is a strong structural constraint, and no Gap O argument so far uses it (§5).

### F4. "Q_{c_j}(t) ≥ e^{q_{c_j}(t)}/(CL)" (round6.md:381; proof :394)

The proof uses "the tent slope ≤ 3/4" near the valley, which holds for the smoothed potential only. At a cut within o(h) of a zero height, inf_vΦ(t + iv) → −∞ like log(distance). So e^{q} blows up like 1/distance, while Q grows only like (1/distance)^{1/2} (write-up Remark 3.5.2). The inequality is false there.

What the argument gives, and what O3 needs, is Q ≥ e^{αL/16 − C log L}/(CL), with the lower bound in place of q. This is a minor fix.

### F5. The crossing lemma [M] (round6.md:505)

**Claim.** "Exactly one of: {f > λ} contains a path joining the horizontal sides, or {f ≤ λ} contains a path joining the vertical sides."

**Why it is false.** Take f := dist(·, C), where C is a closed connected set separating top from bottom that contains no left–right path (a topologist's-sine-type continuum), and λ = 0. Then neither alternative holds.

**Correct form [M].** Either the open set {f > λ} contains a top–bottom path, or the closed set {f ≤ λ} contains a *continuum* meeting both vertical sides. In the second case, for every ε > 0 the open set {f < λ + ε} contains a left–right path. [Audit note: from memory, not checked against a source.]

Prop O7 already carries an ε′, so its conclusion holds with this form (§3.8). The [P] claim that "Theorem 3.2 holds for regions bounded by two crossing curves" needs rectifiable (e.g. polygonal) crossing curves. The open-set version provides them.

### F6. E15 reading (round6.md:35, :410)

**Claim.** "λ′_K stays 0.2–0.56 on every cluster, against e^{D} ≈ 30–1000 for the best line", and "So the line-c estimate (Thm 3.4) is inherently lossy."

**Measured.**
- From the author's own E15 table, the best of the three tested lines gives max-of-two-cuts e^{D} between 1.15 (blocks1, αL = 20, cuts (−4.25, 3.75)) and 1.6·10² (randv, αL = 30, cuts (−5.1, 2.2)).
- On the step clusters that straddle the step it is 7–27; on the one-sided step clusters (−4, 0) and (0, 4) it is 1.4. Nothing in E15 reaches 1000.
- More importantly, Theorem 3.4 is in terms of the *averaged* drop Q, not e^{D}. I computed Q and the full bound A₀(c) + A₁(c, 0.6)(Q₁ + Q₂) on the step (`referee/review_r6/mine/step_Q.py`):

| αL | cuts | best line (of c = 0, ±0.25, ±0.5) | Q at each cut | e^{q} | Theorem 3.4 bound | exact λ′ (E15) |
|---|---|---|---|---|---|---|
| 20 | (−4, 4) | c = 0 | 1.16 | 9.7 | 4.94 | 0.503 |
| 20 | (−1, 1) | c = 0 | 1.02 | 7.3 | 4.61 | 0.257 |
| 30 | (−4, 4) | c = 0 | 2.24 | 25.1 | 7.52 | 0.499 |
| 30 | (−1, 1) | c = 0 | 2.17 | 26.5 | 7.36 | 0.199 |
| 40 | (−4, 4) | c = 0 | 10.6 | 673 | 27.3 | not computed |
| 40 | (−1, 1) | c = 0 | 6.38 | 156 | 17.4 | not computed |
| 80 | (−4, 4) | c = 0 | 402 | 1.3·10⁴ | 962 | not computed |
| 80 | (−1, 1) | c = 0 | 328 | 1.2·10⁴ | 784 | not computed |
| 160 | (−4, 4) | c = 0 | 4.6·10⁶ | 3.0·10⁸ | 1.1·10⁷ | not computed |
| 160 | (−1, 1) | c = 0 | 4.2·10⁶ | 1.1·10⁹ | 1.0·10⁷ | not computed |

My quadrature gives A₀(0) = 2.1803 and A₁(0, 0.6) = 1.1925, against 1.1939 in the write-up, a 0.1% quadrature difference.

**Reading.**
- At the sizes E15 actually tests (αL = 20, 30), Q is 1.0–2.2, and the full Theorem 3.4 bound is 4.6–7.5. Of that, 4.57 is the constant floor A₀ + 2A₁, which every configuration pays (centre-line lattices included).
- The drop-dependent loss becomes large only from αL ≈ 40: the bound is 27 at αL = 40, 962 at αL = 80 and 1.1·10⁷ at αL = 160.
- Q grows like e^{0.09–0.12·αL}, and q (19.5 at αL = 160) like αL/8. Both are consistent with O3's lower bound αL/16.
- So the *conclusion* "Theorem 3.4 is lossy on the step" is right asymptotically. But E15's evidence for it (e^{D} ≈ 30–1000) is misread, and λ′ itself has been computed only up to αL = 30 (0.50 at both αL = 20 and αL = 30). "λ′ stays O(1)" at larger αL is an extrapolation.

### F7. E17 reading (round6.md:37, :494–499): contradicted by the rows that finished after hand-back

The job `r6_curves.py 80 160` was not interrupted. It ran on during my review and finished, and `out_r6_curves_b.txt` now holds all 12 rows. Each per-window line is printed *before* its summary line (`r6_curves.py:65–66`), so the rows the author did not see read as follows.

| config | αL = 40 (author) | αL = 80 | αL = 160 (new) |
|---|---|---|---|
| step | 4.43 / 0.12 | 9.42 / 0.29 | 19.31 / **inf** (the curve has only 3 contact cuts in [−18, 18]) |
| blocks1 | 0.13 / 0.13 | 0.17 / 0.17 | 0.31 / **0.72** |
| blocks4 | 0.34 / 0.31 | 0.73 / 0.31 | 2.75 / 0.40 |
| ramp | 2.59 / 0.00 | 6.29 / 0.08 | 11.61 / **1.61** |
| randv | 0.01 / 0.05 | 0.08 / 0.03 (new) | 0.00 / 0.16 |
| pm-rand | 0.07 / 1.23 | 0.35 / **1.47** (new) | 0.40 / **8.63** |

Entries are per-window values, worst window: best line / curve.

- "A valley-following curve keeps it at 0.0–0.3" (:37, :497) is false at αL = 160 for the step (inf) and for the ramp (1.61). The curve column grows with αL on step, ramp, blocks1 and pm-rand.
- The line column does grow linearly on the step (4.43 → 9.42 → 19.31, slope ≈ αL/8), consistent with O3's lower bound αL/16.
- **Mechanism.** Along *any* left–right path, Φ must cross the pass at the step. At the step, Φ(0 + iv) ≈ −0.25αL for |v| ≤ α/2, against −0.375αL on the lattice lines, so Φ_ℓ has a bump of height ≈ 0.125αL ≈ 20. The κ-envelope then excludes ℓ-contact cuts within ≈ 0.125αL/κ ≈ 33 of the pass.
- So curves do not "remove the drop". They turn the vertical drop into a horizontal excursion of Φ_ℓ that grows linearly in αL, and the cuts must sit at the passes. That is consistent with Conjecture O_ℓ (one cut per dyadic range, which can be the pass), but it is exactly the gluing problem of §2.6, item 1. E17 is not evidence that the problem is mild.
- On the random ±0.6α configuration the curve is worse than the best line at αL = 80 and 160 (1.47 vs 0.35, 8.63 vs 0.40).
- **A code/comment mismatch, which disadvantages lines.** The header of `r6_curves.py` (lines 3–5) says the line may be chosen per cluster (pair of windows). `winbest` (lines 58–64) uses one line for all four windows. The "best line" column is therefore more pessimistic than Gap O requires.

### F8. The α < 2/d branch of the probability model (round6.md:372–374, :548, :559)

§2.2 Remark 2 asks whether "α is free downstream" and models "P(α < 2/d admissible downstream) ≈ 0.2". Given the supplied fact, α is universally quantified:
- **Prop O2 proves the Gap O input for every instance α < 2/d, for every a and every |c| < α.** That is a genuine partial result for those instances.
- It contributes nothing to the instances α ≥ 2/d. A proof of the row as stated must cover them too.
- The 0.2 branch therefore does not belong in the probability for the row. The "conditional figure ≈ 0.08" is the probability for a *different* statement (the row restricted to α < 2/d), and should be reported as such.

### F9. δ_X ≤ 0.143 (round6.md:19, :251, :583)

`r6_S2constants.py` samples τ ∈ {0, 3, 10, 30, 100, 10³, 10⁴}. The sup of |h′/h| over τ is ε, attained at τ = 2/ε, which the grid misses at ε = 10⁻³: it reports ε₁ = 0.8·10⁻³. The claim is uniform in τ.

With a dense τ scan (`referee/review_r6/mine/out_s2const_tau.txt`):
- ε₁/ε = 1;
- δ_X = 0.0179, 0.0545, **0.153**, 0.145 and 0.143 at α = 0.05, 0.3, 1, 3 and 10.

Still < ¼, so Cor S6 stands, but the quoted figure is understated. Also, `out_r6_S2constants_alpha.txt` has no generating script in `num/`. My α-parametrised version reproduces it with the author's τ set (0.0153, 0.0495, 0.1428, 0.14, 0.1345).

### F10. "−log tanh a ≤ 2e^{−2a} for a ≥ 1" (round6.md:364)

False for every a > 0: −log tanh a = 2(x + x³/3 + …) with x = e^{−2a}. The ratio is 1.0062 at a = 1. Harmless, because the next inequality carries an extra factor 2.

### F11. E16 table footnote (round6.md:239)

"On the small grid that case gave d = 1.82 with inv = 0.026" combines two different zero sets.
- d = 1.82 is the seed-1 set of `r6_holoCT.py`.
- inv = 0.026 belongs to the seed-3 set of `r6_holoCT_b.py`, whose small-grid d is 1.24.
- The starred large-grid value 0.57 is also the seed-3 set.

The text at :241 likewise quotes only the seed-3 violations (0.39, 5.5). The seed-1 set has its own small-grid violations at s = 0 (d = 0.49 vs 0.24 and 6.76 vs 0.91), with inv = 0.064 and 0.31 (my re-run).

---

## 2. Unclear points

### U1. Theorem S8 needs more than Lemma C_s and Gap B (round6.md:288, :322)

Lemma C_s assumes β := sup_{α − δ₀/2 ≤ |Im ζ| ≤ α}|B′/B| < ∞, a sup over *all heights*.
- For any zero set with unbounded local density, as for every L-function (density ≍ log|γ|), |B′/B| at height y is ≍ (local count)/δ₀ → ∞, so β = ∞.
- :322 says "for a zero set truncated at depth δ₀ = 1/log T (Lemma 4.2), β ≲ (log T)²". But Lemma 4.2 needs Λ_T *finite* (write-up :373), so a depth truncation is not an instance of it.
- What is needed is a *height* truncation at ≍ T, whose order-s error term is round 4's "Global (A1) … [S]" (write-up :671), or a localised β: the sup over |Re ζ − t_i| ≤ W, which should suffice because h_μC_i decays exponentially.

Either way, Theorem S8 does not apply to any L-function zero set as stated. The reduction is to Lemma C_s, Gap B **and** an order-s localisation/truncation step, which is currently [S].

### U2. Lemma S4″, step 6 (round6.md:190)

"‖h(1 + E(h))P₊h⁻¹(·)‖ is bounded by moving h through" is not valid as written. h(1 + E(h))h⁻¹ = 1 + [J^σ, h]J^{−σ}h⁻¹ is not controlled by ‖E(h)‖ = ‖h⁻¹[J^σ, h]J^{−σ}‖, and ‖h‖_∞‖h⁻¹‖_∞ is unbounded in τ (≈ 2⟨ετ⟩ for the two-centred weights).

The repair is the one the author uses for N_h: run Schur on absolute kernels, absorbing |h(y)/h(y′)| ≤ e^{ε₁|y−y′|} into the e^{−|u|} decay of the Bessel kernels. The result is C_β with e^{2ε₁|u|}. I believe the repair works, but it is not written. Since the Lean statement has s > 1, this matters for s ∈ (1, 2).

### U3. Prop O2 in Lean (round6.md:351–354)

The exponent αd/2, and hence the threshold 2/d, uses the *sharp* leading constant d/2π of Riemann–von Mangoldt [M].
- Lean has only the Jensen-type count `sum_divisor_le_log_height_window` with an unspecified K (write-up :323, :907). With a count A·log T per unit height, the same averaging gives the exponent παA instead.
- Formalising O2 therefore needs RvM for Hecke L-functions with S(T) = O(log T) [M: argument principle plus Stirling], a substantial addition not counted in §3.
- The identification of the Lean zero sets `Z(χ)` with the nontrivial zeros of the Hecke L-functions L(s, ω) is taken from the scope documents; I did not re-derive it. F3's critical-strip argument depends on it.

### U4. E16: the seed-1 near-boundary set on the large grid, now largely resolved

The author ran the large grid only for the seed-3 set. I ran it for the seed-1 set (`referee/review_r6/mine/out_e16_check.txt`, N = 2048, X = 96).

| case | small grid: d / bound / inv | large grid: d / bound / inv |
|---|---|---|
| s = 0, exp μ = 0.1 | **0.493** / 0.241 / 0.064 | 0.103 / 0.241 / 0.0066 |
| s = 0, exp μ = 0.25 | **6.76** / 0.910 / 0.31 | 0.323 / 1.093 / 0.013 |

Both small-grid violations disappear on the large grid, and both coincided with a large invariance defect. That confirms the author's diagnosis for the second configuration as well.

At s = 2 the large grid gives d = 0.0557 (2c, ε = 0.05, interior; bound 0.0718; inv 0.020) and d = 0.559 (exp μ = 0.25, near-boundary; bound 1.871; inv 0.0017). The bound holds in every large-grid case I ran.

What remains unclear is only that no inv was measured at s = 3.5 (and s = 3.5 has no proof anyway).

---

## 3. What holds, item by item

### 3.1 Lemma S1 and Lemma S2 (item 1): holds

- **S1 (:89–104).** I checked each step.
  - E := RGR⁻¹ is idempotent with range Θ.
  - EG = G and the vanishing block G R^{−*}P = 0 both follow from R⁻¹Θ ⊂ Θ.
  - E − G = RG(R⁻¹ − R^{−*})P = (RGR⁻¹)(1 − RR^{−*})P = EX.
  - E(1 − X) = G gives E − G = GX(1 − X)⁻¹, of norm ≤ x/(1 − x).
  - RPR⁻¹ = 1 − E, and ‖RPR⁻¹‖ ≤ 1/(1 − x).
  - The remark (self-adjoint R gives X = 0) is right.
- **S2, Θ_s invariance (:113–124).**
  - Interior zeros: immediate.
  - Boundary zeros: for r < N_s(ρ) ≤ ⌈(s−1)/2⌉ one has r < (s−1)/2. So ∫|u||x|^j e^{α|x|} < ∞ for j ≤ r, and U^{(j)} is continuous on the *closed* strip. Since Hu ∈ W^s as well, ev_{ρ,r}(Hu) is the continuous boundary value of (hU)^{(r)} = Σ binom h^{(r−j)}U^{(j)}, which vanishes when the lower jets of u do.
  - The same argument for 1/h gives HΘ_s = Θ_s. No Blaschke condition is used. This is correct and is the key idea of the round.
- **Boundedness.** For s = 2m, H and H⁻¹ are bounded on H_s by Leibniz with bounded boundary derivatives of h^{±1}. For s ∈ (0, 2) they are bounded by S4″ (see U2). Only x is quantitative, so the size of ‖H‖ (≈ ⟨ετ⟩ or e^{Λ}) is irrelevant, as it should be.
- **S3 and the Szegő projection (:128–142).**
  - (a) H^{−*} = P₊J^{−s}h̄⁻¹J^s on H_s: the P₊ is forced because the H_s-adjoint must land in H_s, and P₊ is L²_s-orthogonal since it commutes with J.
  - (b) 1 − HH^{−*} = −hP₊h⁻¹N_h, using hP₊h⁻¹g = g for g ∈ H_s.
  - (c) N_h is bounded on L²_s (h̄⁻¹ is bounded on L²_{−s} by duality).
  - All correct. The zero set enters only through Θ, which H preserves. That is why the bound is Λ-free.

### 3.2 Theorem S5, Corollary S6, Theorem S7 (item 2): holds for the two-centred weights

- **Lemma S4 (s = 2, :152–171).**
  - The 2×2 Schur constant δ_h, with the extra 2αε₁ across the lines, is right.
  - (hP₊h⁻¹f)′, the bound (1 + δ_h)(‖f′‖ + 2ε₁‖f‖), and (b + 2εa)² + a² ≤ (1 + 2ε)²(a² + b²) are right.
  - The identity N_h = (ω − 1) + hJ^{−2}(m″ + 2m′∂), with m″/m = −h̄″/h̄ + 2(h̄′/h̄)², is right.
  - The Schur bounds with ½e^{−|u|} and −½ sgn(u)e^{−|u|} against e^{ε₁|u|} are right.
- **The weight h_{ε,τ}.**
  - It lies in 𝔐 for ε ≤ 1/(4α).
  - |h| = ρ_{ε,τ}(1 + O(ε²α²)), with r = 5.6·10⁻⁷ at αε = 10⁻³ (true sup; the author has 5.1·10⁻⁷).
  - ε₁ = ε exactly (sup over τ).
  - x = O(ε + αε) uniformly in τ.
- **Cor S6.**
  - (a): the M_e part is the Lemma 5.3 argument with |h(y)/h(y′) − 1| ≤ (e^{ε₁/ε} − 1)ε|Δ| for |Δ| ≤ 1/ε and the (1 + r)/(1 − r) far bound; at s = 2 it adds 2ε₁(1 + δ_M). Correct.
  - (b): σ_R ∈ 𝔐 with ε₁ ≤ 2ε′ uniformly in R, and G′_s p = σ_R(σ_R⁻¹G′_sσ_R)(σ_R⁻¹p). Correct.
  - Numbers: see F9 (0.153 instead of 0.143, still < ¼). My re-run of `r6_S2constants.py` reproduces `out_r6_S2constants.txt` digit for digit.
- **Theorem S7.**
  - Lemma 5.4(3) is abstract and applies in H_s with H. The proof's dependencies are: (1 − x)⁻¹ = 1 + 2δ′, ‖ρy‖_{L²(∂S)} ≤ (1 − r)⁻¹‖Hy‖_{H_s}, the s = 0 real-line step (needs only y ∈ H²), and the Leibniz bound for ‖hP_τ‖_{L²_s}.
  - **C_{KL,s} is independent of Λ, including boundary zeros.** No Blaschke product and no B′ appear anywhere.
  - **Scope.** It is proved for s ∈ (0, 2] ∪ 2ℕ (s ∈ (1, 2) modulo U2). The Lean statement needs every s > 1, so non-even s > 2 remains [S], with the symbol-calculus commutator lemma [M], as the author says. [Audit note: not checked against a source. Round 8 proves it as Lemma S12, and review_r8 found that it holds.]
- **Wording.** The status row ":47 (H_s)(a) and (b) [P]" is a relabelling. The real-weight hypothesis (H_s) of the write-up is *not* proved; the conclusion of Prop 6.1 is proved by a modified proof (Thm S7). The text says this at :280; the table should too.
- **Rate.** Uniform in Λ: yes. min(1, 1/α): only after the F2 repair.

### 3.3 Theorem S8 (item 3): structure holds

- **Decomposition.** Π′^{(s)}_Ku = P′_s(χU + C) holds for any element of H_s with the right jets.
- **First term.** C_χ via F0 and ‖χ‖_{mult(H_s)}; χ is holomorphic on S_{α′} for σ < π/(2α).
- **Second term.** Theorem 3.4's proof.
- **Third term.** G′_sC_i = Bφ_i, then Theorem S5 and |B| = 1 on ∂S.
- **The step from the line-c L² norm to λ′^{(s)}_K.** This is unwritten but true: ‖M_eu‖_{H_s} ≤ C_s(α)‖U(·+ic)‖, because e^{−8α|x|}cosh(2αx)⟨x⟩^s ≤ C_s e^{−2cx}.
- **Caveats.** F1 for step 4, U1 for the hypotheses, and Lemma C_s itself is [S].

### 3.4 Prop O1 (item 4): holds

- **C3.** With width ≍ T, |K| ≲ T log T and W ≲ log T + q ≪ T, Theorem 5.7 gives ≲ (log T)^{1/2}T⁻¹(1 + Q₁ + Q₂). That sum is summable over dyadic T iff Q ≤ T^{1−δ}.
- **(E).** Hypothesis (E) in `research_poswidth/report.md:56` reads "λ_K ≤ C_ω T_K^β, β < 1", and line 55 adds "No uniformity in ω". Theorem 3.4 gives it at s = 0.
- **Order s.** Theorem S8 is in terms of e^{q_c}, not Q. So for the Lean setting (s > 1) the condition is q ≤ (1 − δ)log T, as the "precise target" line (:347) says. The first sentence of O1 (Q ≤ CT^{1−δ}, q ≤ C log T) is the s = 0 version only.

### 3.5 Prop O2 (item 5): holds

I checked every line.
- Φ̃ ≤ 0, and −inf_vΦ ≤ Σ −log tanh (Lemma 3.6a(b)).
- Near zeros cost πα each; far zeros cost ≤ (8α/π)e^{−πr/2α} each, with F10 harmless.
- With R = (4α/π)log log T, the far total is ≤ C(α)(log T)^{−1}.
- The average over I is (αd/2)log T + O(1). That is better than the stated O(log log T), since R/H·log T → 0.
- A cut below the average exists and can avoid zero heights.
- Nothing depends on a or c. The statement holds for every a > 0 and every |c| < α, in particular c = a − ½ when |a − ½| < α.

**The counts, from memory.**
- [M] For a Hecke character of a number field F, L(s, ω) has degree d = [F:ℚ] = r₁ + 2r₂ (one Γ_ℝ per real place, a Γ_ℂ per complex place).
- [M] N(x + H) − N(x) = (d/2π)H log x + O_ω(H) + O_ω(log x), with S(T) = O(log(q_ω T^d)).
- [M] The O_ω terms depend on the conductor and on the archimedean parameters of ω. That is allowed, since (E) is per type ("C_ω", "no uniformity in ω").
- So d is the right degree, the hypothesis of O2 is RvM, and the conclusion is per type with T₀ = T₀(ω).

### 3.6 Prop O3 (item 6): the lower bound holds for the abstract configuration

- **Tent arithmetic.** G₁(v, α/2) has slopes ¼ and −¾ and G₁(0, ±α/2) = α/4, so the left-far bound is (L/4)|c − α/2| and the right-far bound is (L/4)|c + α/2|.
- **Central cut.** It uses v_far = −α/2 for c ≥ 0 (G₁(c, −α/2) = (α − c)/4) and +α/2 for c < 0, giving (L/4)|c| − 2κR₁/α − C.
- **Flatness of the centre line (ii).** It is exact in the continuum by the reflection symmetry g(y, 0; w) = g(y, 0; −w). The lattice corrections are e^{−αL/2}, and the half-lattice edge gives O(1). E15's D₀ = 0.00 at the step cut agrees.
- **Chain argument.** The three open intervals (α/4, 3α/4), (−α/4, α/4) and (−3α/4, −α/4) are disjoint, and any partition with one line per cluster has a cluster with two cut types (including a single cluster spanning [−R₁, R₁]). So the bound αL/16 − C log L holds for **every partition and every line choice**, at sketch level for (i)–(iii).
- **Admissibility.** Not admissible for actual L-zeros (F3). The Q statement needs F4.

### 3.7 Lemma O4, Theorems O5, O6 (item 7): hold

- **O4.**
  - The Poisson representation with P_{2α}(s) = (2α/π)/(4α² + s²) is right.
  - The contour shift is valid: the poles y ± 2iα lie outside S̄, U is bounded on |Im w| ≤ α − δ, and P = O(|w|⁻²).
  - |4α² + z²| ≥ 3α² + x², and the Schur constant (2/√3)(1 + L₀²)^{1/2} is right.
  - The constant depends on L₀ only.
- **O5.**
  - The reproducing kernel and k̃ bounds with sin²/cos² ≥ σ_δ² for |φ| ≤ α − δ are right, as is Young with c₁(σ_δ).
  - Vertical sides: |w| ≥ |b|/2 on |y − t| ≤ |b|/(2L₀); the complement norm² is ≲ C(κ)(L₀/|b| + 1/α), which needs κ < π/4; this gives J^ℓ_κ ≲ (1 + L₀)^{1/2}|θ − φ(t)/α|^{−1/2} + C.
  - Integrability against sec^{1/2} is uniform because |φ(t)| ≤ α − δ keeps the two singularities apart.
  - Constants depend on L₀, δ and κ.
- **O6.** P_{4α}(w − ζ) = P^{(Im w)}_{Re w}(ζ) is verified algebraically; Theorem 5.5's uniformity in c is used correctly; the HS factor (1 + L₀²)^{1/2} is right.
- **Order s on ℓ.** Correct modulo S8's own issues (F1, U1). The exponential weight's modulus at height φ(y) behaves like that at ±α.

### 3.8 Prop O7 (item 8): holds with the corrected lemma

- If λ < ℒ*, a top–bottom path in {Φ > λ} exists. Every left–right path meets it, so inf_ℓ max_ℓ Φ ≥ ℒ*.
- If λ > ℒ*, the closed set {Φ ≤ λ} has a left–right continuum, so {Φ < λ + ε} has a left–right path. That gives inf max ≤ ℒ*.
- Hence "zero drop inside a window": sup_ℓ Φ − inf_Γ Φ ≤ 2ε′.
- The named open problems (gluing and regularity) are correctly identified. F7 shows that gluing is where the αL-growth goes.

### 3.9 Numerics (item 9)

| check | how | result |
|---|---|---|
| E15 | re-ran `r6_step.py` in full (arb, default precision) | `diff` against `out_r6_step.txt`: **identical**, 20 rows |
| N-O4 | re-ran `r6_lemmaO4.py` | 0.1992: **identical** |
| N-S2 | re-ran `r6_S2constants.py` | **identical** to `out_r6_S2constants.txt`; the dense-τ correction is F9 |
| E16 | `referee/review_r6/mine/e16_check.py`: seed-1 sets regenerated exactly, with inv added | small grid: d = 0.4930, 6.7596 (s = 0, near-boundary, exp μ = 0.1, 0.25), 0.0557 (s = 2, 2c), 1.8203 (s = 2, exp μ = 0.25): **identical** to `out_r6_holoCT.txt`; large grid (N = 2048, X = 96): 0.103, 0.323, 0.0557, 0.559, all **below** the Lemma S1 bound (U4) |
| E17 | not re-run; the author's job finished during my review | the 6 αL = 160 rows and 2 new αL = 80 rows are read in F7 |
| E15 extension | `referee/review_r6/mine/step_Q.py`: averaged drop Q and the full Theorem 3.4 bound on the step, αL = 20–160 | F6 table |

**Does the E16 grid caveat undermine the claim? No, but E16 proves little.**
- Lemma S1 is an exact algebraic identity once HΘ = Θ. Every violation of d ≤ x_P/(1 − x_P) comes with a large invariance defect: inv = 0.064 and 0.31 for the seed-1 violations I measured, against ≤ 0.016 elsewhere. So the violations are discretisation failures, not counterexamples.
- The same fact limits E16's evidential value. It tests Lemma S1 plus invariance, both of which I verified by hand. It does not test the analytic bounds of Lemmas S3–S4.
- On the full grid space the defect ‖1 − HH^{−*}‖ is 0.78 (s = 2) and 17.9 (s = 3.5) at ε = 0.05, against the analytic bound x₂ = 0.40. The discretised H is therefore not faithful at s ≥ 2 away from the tested 25-dimensional ranges.
- "d is the same for all configurations" is automatic, since x does not see Λ.
- The [P] status of S5–S7 rests on the proof, which holds (§3.1–3.2), not on E16.
- s = 3.5 has no inv data and no proof.

### 3.10 Probability arithmetic (item 10): holds

- 0.75·0.85·0.7·0.8 = 0.357, and 0.357·0.55·0.567·0.4 = **0.0445**.
- The Sobolev cluster 0.75·0.97·0.78 = 0.5675.
- Sensitivity: 0.0316–0.0597.
- Conditional: 0.357·1·0.567·0.4 = 0.081.
- Gap O: 0.2 + 0.8·0.44 = 0.552.

All as stated.

---

## 4. Are the factor changes justified?

- **Gap O, 0.55 → 0.55.**
  - The "up" part (α < 2/d closed) applies only to the instances α < 2/d (F8).
  - The "down" part (O3) applies only to abstract zero sets, and is empty for d ≤ 16 (F3).
  - The curve framework (O4–O6) is proved, but E17's support is weaker than claimed (F7).
  - For the row as stated, only the large-α branch counts. Taking the author's own 0.44 for it, the product is 0.357·0.44·0.567·0.4 = **0.036**.
- **P(Gap S), 0.6 → 0.75.** Partly justified: the Λ-free Combes–Thomas theorem is a real advance, and I verified it. But Theorem S8 has F1 and U1, F2 affects the S8 weights, and Lemma C_s is still [S]. I would put **0.70**.
- **P((H_s) | Gap S), 0.9 → 0.97.** Justified for s ∈ (1, 2] ∪ 2ℕ (with U2). Lean quantifies over all s > 1, and non-even s > 2 needs the commutator lemma [M] [audit note: not checked against a source, later proved as Lemma S12 of round 8]. I would put **0.93**.
- **P(Gap B | …), 0.75 → 0.78.** Justified: Theorem S7 covers boundary zeros.
- **Formalisation, 0.4.** Unchanged. For the α < 2/d instances it should go down slightly, because O2 needs a formal RvM (U3).

**My probability.**
- **Row as stated (all α ≥ 0, all s > 1): ≈ 0.033** (plausible range 0.02–0.05).
  - Gap O for all α ≈ 0.45: the abstract obstruction does not transfer, and the band confinement is an unused resource.
  - Sobolev cluster 0.70·0.93·0.78 = 0.51.
  - 0.357 × 0.45 × 0.51 × 0.4 = 0.033.
- **For comparison, the instances α < 2/d alone:** ≈ 0.06 (Gap O ≈ 0.9, formalisation 0.35 because of RvM: 0.357 × 0.9 × 0.51 × 0.35).

These are judgements, not results.

---

## 5. What the author should do next

1. **Use the actual zero geometry in Gap O.** This is the highest-value item.
   - Nontrivial zeros satisfy |Im ζ_m − c| < ½ [M], so for α ≥ 1 they fill a band of width < 1. They are also symmetric about Im ζ = c [M].
   - Redo Prop 3.8 and Prop O2 on the line c with the infimum restricted to the band, where Lemma 3.6a(b)'s uniform-in-v bound is very lossy.
   - Determine whether the exponent becomes α-independent, and whether it is < 1 for small d.
   - Redo Prop O3 under both constraints, and state for which (d, α) an obstruction survives. If none survives for d ≤ 16, say so and revise §0.2 item 6, the status table and §3.
2. **Treat α (and s) as universally quantified.** Remove the "α < 2/d admissible downstream" branch, and report two numbers: the row as stated, and the instances α < 2/d (closed on the Gap O side by Prop O2). Note that O2 needs a formal RvM with the sharp constant d/2π, which Lean lacks.
3. **Fix the exponential weight.**
   - Use a := max(3α/2, 1).
   - Use the correct modulus bound log|h| ≥ tanh(1)·min(μ|y−t|, Λ) − O(μα), with cap Λ := 2|Φ̃(t_i)| and κ ≤ 0.9αμ.
   - Recompute x₂ with the *true* sup over the centre at α ∈ {0.05, …, 10}.
4. **Localise β in Lemma C_s,** to a sup over |Re ζ − t_i| ≤ W, or write the order-s height-truncation estimate. Then write Lemma C_s out at s = 2. It is now the last [S] in Gap S at s = 2.
5. **Write the repaired S4″ step 6** with kernel weights (U2). State the corrected crossing lemma (F5) and the corrected Q bound in O3 (F4). Correct δ_X to 0.153 (F9) and the tanh inequality (F10).
6. **Numerics.**
   - E15: report Q and the Theorem 3.4 bound, not e^{D} (F6).
   - E17: implement per-cluster line choice as the script header says, report all αL = 160 rows, and add a variant that places cuts at the passes of Φ (F7).
   - E16: report the seed-1 large-grid run, measure inv at s = 3.5, and fix the footnote (F11).
   - Add a faithful discretisation (y-space, periodic weights with a cap) that actually tests the analytic bound of Lemma S4 at s = 2. The present x-space grid cannot (full-space defect 0.78 > x₂ = 0.40).
