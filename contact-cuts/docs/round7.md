# Round 7: Gap S at s = 2 written out, and Gap O with the geometry of the zeros

**Issue #7406, row "clusters of zeros at strip width α > 0".** Round 7, 2026-12-01. This document answers the referee report `review_r6.md` on `round6.md` and the coordinator's six requests. `writeup.md`, `review.md` and `round6.md` are unchanged. References "Thm 3.4", "Prop 6.1", … are to `writeup.md`; "S1–S8, O1–O7" are to `round6.md`. New results are numbered S9–S12 and O8–O12.

**Erratum (added after review).** This round used C_S = 0.112 for the coefficient in the bound on |S(t)| and called it Trudgian's constant. Trudgian's constant is 0.111 (review_r7 F1). With 0.111 the threshold of Prop O10 is α\* = 14.3555, so every statement below that uses 13.97 remains true, with room to spare. The value 13.97 was also rounded up from 13.9692. The text below is left as it was reviewed, and `../README.md` has the corrected table.

Markers as before: [P] proved here, completely; [C] cited from a source read in this work; [M] from memory; [S] sketch, the gap named; [N] numerical only, the script named. New scripts are in `num/` with prefix `r7_`. No sources were fetched. Nothing from the November 2026 RH formalisation was used.

**The setting, as supplied by the coordinator.** In the Lean statement α and s are universally quantified (`variable (a : ℝ) {α s : ℝ} (hα : 0 ≤ α) (hs : 1 < s)`, `(ha : 0 < a)`), and the theorem is stated for each α separately. A proof for some α proves exactly those instances. The row as stated needs every α ≥ 0 and every s > 1.

---

## 0. Summary

### 0.1 The two facts about the zeros [M]

- **(Z1) Critical strip.** The nontrivial zeros ρ = β + iγ of a Hecke L-function L(s, ω) satisfy 0 ≤ β ≤ 1 (Euler product and functional equation). Only the closed form is used below. [Audit note: the clause "in fact 0 < β < 1" was removed after the memory audit. It needs the non-vanishing of the L-function on Re s = 1, which was not checked against a source.]
- **(Z2) Symmetry.** The zero multiset is invariant under ρ ↦ 1 − ρ̄ (functional equation; L(s, ω̄) has the conjugate zeros). At each height γ the real parts are symmetric about ½.
- The identification of the Lean zero sets `Z(χ)` with these zeros is taken from the scope documents, as before.

In the strip coordinate ζ = γ − ib (b = β − a) the evaluation line is Im ζ = c = a − ½, and (Z1) says
  **|Im ζ_ρ − c| ≤ ½ for every zero** (the band B_c),
while (Z2) says the zeros are symmetric about the line Im ζ = c. Two consequences are used throughout:
- **Uniform depth.** If α > |c| + ½, every zero has depth α − |Im ζ_ρ| ≥ δ₀ := α − |c| − ½ > 0. No zero is shallow, and Gap B (zeros near ∂S) is void for these α.
- **Band.** For α ≥ |c| + ½ all nontrivial zeros lie in the strip, so the Riemann–von Mangoldt count is also a *lower* count for Λ.

### 0.2 What is proved this round

**Gap S.**
1. **The exponential weight is repaired (Lemma S9) [P, with numerically evaluated constants].** With A := max(3α/2, 1), the modulus bound log|h| ≥ tanh(1)·min(μ|y − t|, Λ) holds exactly, with no O(μα) term. The Lemma S4 defect is x₂ ≤ 0.27 for μ ≤ μ₀(α) := 0.02·min(1, 2/α), uniformly in the cap Λ, for α ∈ [0.05, 4], and by monotonicity for all α. So the rate is ≍ min(1, 1/α) (F1, F2).
2. **δ_X = 0.153** at α = 1 with a dense scan of the centre; still < ¼ (F9, `out_r7_deltaX.txt`).
3. **Lemma S4″ step 6 repaired (U2) [P].** Both the right- and the left-relative commutators are bounded by Schur's test on absolute kernels.
4. **β is localised (Lemma S10) [P]** and **Lemma C₂ is written out in full (§2.4) [P; constants are explicit integrals, not evaluated].**
5. **Theorem S11 [P given (Z1)].** For α > |c| + ½ and s ∈ (1, 2], at every pair of cuts:
   - λ^{(s)}_K ≤ C(α, s)(log T)^{5/2}(1 + e^{q_c(t₁)} + e^{q_c(t₂)}), with κ ≤ 0.9αμ₀(α);
   - the order-s tail of C3 is ≤ T⁻⁴ outside a window W = O(log T + max q).
   - Combined with the order-s Key Lemma (Thm S7), **Gap S is closed for α > |c| + ½ and s ∈ (1, 2], given (Z1).**
   - For s = 2m the same proof applies with Leibniz to order m [P, constants not tracked]. Non-even s > 2 still needs the commutator lemma of round 6 §1.5 [M]. [Audit note: not checked against a source. Round 8 proves it as Lemma S12, and review_r8 found that it holds.]
6. **A faithful y-space test of Lemma S4 (E18) [N].** In a periodic two-line model with inputs below the aliasing band, the three measured norms sit 1.1–5.6 times below the analytic bounds of Lemma S4 in all eight cases. Without the band restriction, two exponential-weight cases exceed the bound through Nyquist aliasing; this is a model artefact, explained in §2.6.

**Gap O.**
7. **The infimum lives in the band (Lemma O8) [P].** |b_m(t + iv)| is nondecreasing in |v| for |v| ≥ |Im ζ_m|, so inf_{|v|<α}Φ(t + iv) = inf_{|v|≤V}Φ(t + iv), with V := max_m|Im ζ_m| ≤ |c| + ½.
8. **Prop 3.8 on line c with the band (Prop O9) [P; N for c ≠ 0].** The averaged vertical drop per zero is ≤ π|v_m − c| + πcv_m/α. At a = ½ this is ≤ π/2, independent of α.
9. **Prop O2 redone (Prop O10) [P given RvM and (Z1)] — main result on Gap O.** For α ≥ |c| + ½, averaging the cut gives
     q_c(t) ≤ (β(α, c, d) + o(1))log T,  β = (d/2π)K(α, c) + (d/π)∫_0^{X₀}g_c,  X₀ = 2πC_S/d.
   - At a = ½: **K = π/2 exactly, for every α ≥ ½ [P]**, so the main term is d/4, independent of α.
   - The rest is the Riemann–von Mangoldt error term, ≤ 2C_S log cot(π/8α), which grows like 2C_S log α.
   - For ζ (C_S = 0.112 [M]): β < 1 for all α < **α\* = 13.97**, against α < 2 from Prop O2. [Erratum: Trudgian's constant is 0.111, which gives α\* = 14.3555; see the erratum at the top.]
   - For α < |c| + ½, Prop O2 (exponent αd/2) applies. At a = ½ it covers α < ½ for every d ≤ 3.
10. **What O3 says for ζ (Prop O11) [P given (Z1), (Z2)].**
    - Its configurations violate (Z1) for α ≥ 1 and violate (Z2) always. For d ≤ 16 the range α ≥ 16/d contains no admissible configuration.
    - Under (Z2) with a = ½, the collective (tent) part of the line-0 drop vanishes identically: the horizontally averaged potential is even and convex in v.
    - For a ≠ ½ the collective tilt is at most (d/4)(|c|/α)log T.
    - So **for ζ, O3 says nothing**: no obstruction to horizontal lines is known for any d ≤ 3. For d ≥ 4, symmetric steps between on-line zeros and pairs at the band edges are an admissible candidate obstruction (E17″, §3.7) [N].
11. **Repairs.**
    - Q ≥ e^{αL/16 − C log L}/(CL) in O3 (F4).
    - The correct crossing lemma in O7 (F5).
    - −log tanh a ≤ 2.32e^{−2a} for a ≥ 1 (F10).
12. **Numerics.**
    - E15′ (`r7_E15Q.py`): with the averaged drop Q, the Theorem 3.4 bound is 3.3–8.4 on every E15 cluster at αL = 20, 30, against exact λ′ = 0.20–0.56. At αL = 40 the exact λ′ on the step is 0.50 (new, `r7_step40.py`), against the bound ≈ 27 from the referee's computation.
    - E17′ (`r7_chain.py`): per-cluster lines with cuts at the passes, and E17 restated from the finished αL = 160 output (§3.7). Lines stay ≤ 0.8 on blocks and random configurations; on step and ramp (valleys that move, inadmissible under (Z1)+(Z2) at a = ½) they grow like αL/10.
    - E17″ (`r7_chain_sym.py`): on configurations satisfying (Z1) and (Z2) at a = ½ the drop at the passes is 0.00, except for a symmetric step, where q/log T rises to 0.19 at αL = 160. That approaches the main term ¼ of Prop O10, which suggests ¼ is sharp. For d ≥ 4 the same mechanism is a candidate obstruction to horizontal lines [N].

### 0.3 Status table (changes against round 6)

| piece | round 6 | now |
|---|---|---|
| exponential weights, rate min(1, 1/α) | [P] claimed; wrong modulus (F1), rate unproved for α < 1 (F2) | **[P]** with A = max(3α/2, 1), exact modulus bound, μ₀ = 0.02 min(1, 2/α) (Lemma S9) |
| Lemma S4″ (0 < s < 2) | [P] with a gap in step 6 (U2) | **[P]** (§2.3) |
| β in Lemma C_s | global sup, infinite for L-functions (U1) | **localised [P]** (Lemma S10) |
| Lemma C_s | [S] | **[P] at s = 2** (§2.4), hence s ≤ 2; s = 2m same proof, constants not tracked |
| λ^{(s)} and C3 tail at order s | [P mod C_s] | **[P given (Z1)] for α > \|c\| + ½, s ∈ (1, 2]** (Thm S11); Gap B only for α ≤ \|c\| + ½ |
| Gap O, α < 2/d | [P given RvM] | unchanged (Prop O2), tanh constant fixed |
| Gap O at a = ½, α ≥ ½ | open | **[P given RvM, (Z1)] for α < α\*(d)**; ζ: α\* = 13.97 (Prop O10); main term d/4 for all α |
| Prop O3 | "lines fail for α ≥ 16/d" | **an abstract obstruction only**; vacuous for d ≤ 16; collective drop 0 at a = ½ (Prop O11) |

### 0.4 The two probabilities (§4)

- **Row as stated (every α ≥ 0, every s > 1): ≈ 0.035** (range 0.02–0.05).
- **Instances α < 2/d alone (every s > 1): ≈ 0.065** (range 0.045–0.09).

The "α < 2/d admissible downstream" branch of round 6 is dropped (F8).

---

## 1. Response to the referee (`review_r6.md`)

| item | response | where |
|---|---|---|
| F1 modulus of the exponential weight | corrected: log\|h\| ≥ tanh(1)·min(μ\|y−t\|, Λ), exact; cap Λ := 2\|Φ̃(t_i)\|; κ ≤ 0.9αμ | Lemma S9, Thm S11 step 4 |
| F2 rate for α < 1 | corrected: A := max(3α/2, 1); x₂ ≤ 0.27 for μ ≤ μ₀(α) | Lemma S9 |
| F3 O3 not admissible | accepted; O3 restated as an abstract statement; its content for ζ is nil | Prop O11 |
| F4 Q ≥ e^q/(CL) | corrected to Q ≥ e^{αL/16 − C log L}/(CL) | §3.6 |
| F5 crossing lemma | corrected (closed set, continuum; open set, path) | §3.6 |
| F6 E15 reading | redone with Q and the Theorem 3.4 bound | E15′, §3.7 |
| F7 E17 reading | withdrawn; E17 restated from the finished output; per-cluster lines and passes added | E17′, §3.7 |
| F8 α < 2/d branch | dropped; two probabilities reported | §4 |
| F9 δ_X | 0.153 (dense τ), reproduced | §2.2 |
| F10 tanh inequality | −log tanh a ≤ 2.32e^{−2a} for a ≥ 1 | §3.4 |
| F11 E16 footnote | corrected below | §2.6 |
| U1 β global | localised; for L-zeros with α > \|c\| + ½ the depth is uniform by (Z1) | Lemma S10, Thm S11 |
| U2 S4″ step 6 | written out | §2.3 |
| U3 O2 needs sharp RvM | accepted; counted in the formalisation factor | §4 |
| §3.2 wording | the real-weight hypothesis (H_s) of the write-up is **not** proved; the conclusion of Prop 6.1 is proved by the modified proof (Thm S7). The round-6 status row should have said so | — |

**F11, corrected.** In round 6, the footnote's d = 1.82 belongs to the seed-1 zero set of `r6_holoCT.py`. The inv = 0.026 and the large-grid 0.57 belong to the seed-3 set of `r6_holoCT_b.py`, whose small-grid d is 1.24. The seed-1 small-grid violations at s = 0 (d = 0.49 vs 0.24, 6.76 vs 0.91, with inv = 0.064 and 0.31) disappear on the large grid (0.103, 0.323), by the referee's re-run (`referee/review_r6/mine/out_e16_check.txt`). As the referee notes, E16 tests only Lemma S1 plus invariance. The analytic bounds of Lemma S4 are tested by E18 (§2.6).

---

## 2. Gap S

### 2.1 The exponential weight (F1, F2)

For t ∈ ℝ, μ > 0, cap Λ ≥ 1 and A := max(3α/2, 1), put
  s(ζ) := ((ζ − t)² + A²)^{1/2} (principal branch), h_{μ,t}(ζ) := exp(Λ tanh(μ s(ζ)/Λ)).

**Lemma S9 [P; the numerical constants are evaluations of explicit formulas, `r7_weights.py` → `out_r7_weights.txt`].**
- (a) h_{μ,t} ∈ 𝔐 for μ ≤ 1/(4α).
  - The branch points t ± iA have |Im| = A ≥ 3α/2 > α.
  - For |Im ζ| ≤ α one has Re((ζ − t)² + A²) ≥ A² − α² > 0, so Re s ≥ ((Re ζ − t)² + A² − α²)^{1/2} ≥ |Re ζ − t| and |Im s| ≤ α.
  - Hence |Im(μs/Λ)| ≤ μα/Λ ≤ ¼, which keeps tanh away from its poles.
- (b) **Modulus, exact.** For |Im ζ| ≤ α:
  log|h_{μ,t}(ζ)| ≥ Λ tanh(μ|Re ζ − t|/Λ) ≥ tanh(1)·min(μ|Re ζ − t|, Λ).
  - *Proof.* For X ≥ 0, Re tanh(X + iY) = sinh 2X/(cosh 2X + cos 2Y) ≥ sinh 2X/(2cosh²X) = tanh X.
  - Apply this with X = μ Re s/Λ ≥ μ|Re ζ − t|/Λ and use that tanh is increasing.
  - Then use tanh z ≥ tanh(1)·min(z, 1), which holds by concavity on [0, 1] and monotonicity beyond.
  - [N] The minimum over y of log|h| − tanh(1)min(μ|y−t|, Λ) on Im ζ ∈ {0, ±α} is ≥ 0 in all 72 runs of `r7_weights.py`.
- (c) **Λ-free derivative bounds.**
  - (log h)′ = μ s′ sech²(μs/Λ). On the strip |s|² ≥ (Re ζ − t)² + A² − α² and |ζ − t|² ≤ (Re ζ − t)² + α², so |s′| = |ζ − t|/|s| ≤ 1 because A² ≥ 9α²/4.
  - (log h)″ = μ(A²/s³)sech² − 2(μ²/Λ)s′² sech² tanh.
  - |sech²(X + iY)| ≤ sec²Y with |Y| ≤ μα/Λ ≤ μα, and A²/|s|³ ≤ A²/(A² − α²)^{3/2} ≤ (9/5)^{3/2}/A ≤ 2.41/A.
  - Hence, for μα ≤ ¼ and uniformly in Λ ≥ 1: ε₁ ≤ μ sec²(μα) ≤ 1.07μ, and ε₂′ ≤ |(log h)″| + ε₁² ≤ 2.6μ/A + 3.3μ².
  - |Im tanh(X + iY)| = |sin 2Y|/(cosh 2X + cos 2Y) ≤ |tan Y|, so |arg h| ≤ Λ tan(μα/Λ) ≤ 1.03μα and sup|ω − 1| ≤ 2.1μα.
- (d) **The constant of Lemma S4.** x₂(μ, α) ≤ 0.27 for μ ≤ μ₀(α) := 0.02·min(1, 2/α).
  - Measured values (cap Λ = 20, the largest; the dependence on Λ is below 3%): x₂ = 0.13, 0.16, 0.20, 0.25, 0.27 at α = 0.05, 0.25, 0.5, 1, 2 (μ = 0.02), and x₂ = 0.17 at α = 4 (μ = 0.01).
  - For α > 4 every term of x₂ is a function of μα = 0.04 (which is fixed) or of μ/A and μ (which decrease), so x₂ ≤ 0.17. For α < 0.05, A = 1 and the terms decrease with α.
  - The round-6 choice a = 3α/2 gives ε₂ ≍ μ/α and fails for α < 1 (F2). With A ≥ 1, ε₂ ≲ μ.

**Consequence.** Theorem S5 holds for h_{μ,t} with x ≤ 0.27 and rate μ₀(α) ≍ min(1, 1/α), uniformly in the cap and in the zero set. Since |h_Λ| increases with the cap, the inequality ‖HG′_sf‖ ≤ (1 − x)⁻¹‖Hf‖ passes to the uncapped weight by monotone convergence whenever the right side is finite.

### 2.2 δ_X at s = 2 (F9) [P + numerical evaluation]

With a dense scan of τ (`r7_deltaX.py` → `out_r7_deltaX.txt`), ε₁/ε = 1 exactly, and
- δ_X = 0.0179, 0.0545, **0.1531**, 0.1453, 0.1426 at α = 0.05, 0.3, 1, 3, 10 (ε = 10⁻³min(1, 1/α)).
- This reproduces the referee's values. Corollary S6 stands with δ_X ≤ 0.154 < ¼.

### 2.3 Lemma S4″ step 6, repaired (U2) [P]

Let σ := s/2 ∈ (0, 1) and β := 2 − σ ∈ (1, 2). For g ∈ {h, h⁻¹} define
- the left-relative commutator E(g) := g⁻¹[J^σ, g]J^{−σ},
- the right-relative commutator Ẽ(g) := [J^σ, g]J^{−σ}g⁻¹.

**Claim.** ‖E(g)‖, ‖Ẽ(g)‖ ≤ C_β(ε₁ + ε₂)·∫G_σ(u)e^{ε₁|u|}du, with C_β := ∫(|u||G_β″| + 2|G_β′| + G_β(1 + |u|))e^{2ε₁|u|}du, finite for ε₁ < ½.

*Proof.*
1. **Splitting.** Since J^σ = (1 − ∂²)J^{−β}, one has [J^σ, g]J^{−σ} = (1 − ∂²)[J^{−β}, g]J^{−σ} + [1 − ∂², g]J^{−2}.
2. **Ẽ(g).** Its kernel is the composition of k₁(y, y′) := (1 − ∂_y²)[G_β(y − y′)(g(y′) − g(y))] with G_σ(y′ − y″) and with g(y″)⁻¹, plus the term −(g″ + 2g′∂)J^{−2}g⁻¹.
   - Use the absolute-value bounds |g(y′) − g(y)|/|g(y″)| ≤ |g(y′)/g(y″)|·|1 − g(y)/g(y′)| ≤ e^{ε₁|y′−y″|}·ε₁|y − y′|e^{ε₁|y−y′|}, together with |g′/g| ≤ ε₁ and |g″/g| ≤ ε₂.
   - Every kernel is then bounded by an integrable convolution kernel, with the factors e^{ε₁|·|} absorbed into the e^{−|u|} decay of G_β and G_σ (subordination formula, round 6 step 2).
   - Schur's test gives the claim.
   - The term (g″ + 2g′∂)J^{−2}g⁻¹ is handled as in Lemma S4.
3. **E(g).** The same computation with g(y)⁻¹ on the left; this was round 6, step 4.
4. **The two operator norms.** Since P₊ commutes with J^σ,
   J^σhP₊h⁻¹J^{−σ} = (1 + Ẽ(h))·hP₊h⁻¹·(1 + E(h⁻¹)),
   so ‖hP₊h⁻¹‖_{L²_s} ≤ (1 + ‖Ẽ(h)‖)(1 + δ_h)(1 + ‖E(h⁻¹)‖).
   - For N_h = hJ^{−s}h̄⁻¹J^s − 1: J^σN_hJ^{−σ} = (J^σhJ^{−σ})(J^{−σ}h̄⁻¹J^σ) − 1, and J^{−σ}h̄⁻¹J^σ = (J^σh⁻¹J^{−σ})* (L²-adjoint) = ((1 + Ẽ(h⁻¹))h⁻¹)* = h̄⁻¹(1 + Ẽ(h⁻¹)*). Hence
     J^σN_hJ^{−σ} = (1 + Ẽ(h))·ω·(1 + Ẽ(h⁻¹)*) − 1 = (ω − 1) + Ẽ(h)ω + ωẼ(h⁻¹)* + Ẽ(h)ωẼ(h⁻¹)*,
     where ω = h/h̄ is unimodular. So ‖N_h‖_{L²_s} ≤ sup|ω − 1| + ‖Ẽ(h)‖ + ‖Ẽ(h⁻¹)‖ + ‖Ẽ(h)‖‖Ẽ(h⁻¹)‖.
   - The only point of U2 was that hE(h)h⁻¹ ≠ Ẽ(h) is not controlled by ‖E(h)‖. Here both relative commutators are bounded directly by absolute-kernel Schur, so no conjugation by h is needed. ∎

### 2.4 Lemma C₂ in full

**Standing assumptions for §2.4.**
- All zeros have depth ≥ δ₀ ∈ (0, α]: |Im ζ_m| ≤ α − δ₀.
- The upper count holds: #{m : γ_m ∈ [x, x + 1]} ≤ A_N log(3 + |x|) for all x.
- Cuts t₁ < t₂ are not zero heights; D := t₂ − t₁; T_* := max|t_i| + 3.
- σ := π/(4α); ℓ(z) := (1 + e^{−σz})⁻¹; χ(ζ) := ℓ(ζ − t₁) − ℓ(ζ − t₂), holomorphic on |Im ζ| < 4α.
- u ∈ H₀ = M₀ with transform U.
- C := Π′^{(0)}_K U − P′_0(χU) ∈ K_B, the cut correction.

**Lemma S10 (localised β) [P].** Extend B across ∂S by Schwarz reflection (B(ζ*) := 1/\overline{B(ζ)}, ζ* the reflection of ζ in the nearer boundary line). For y ∈ ℝ put
  β(y) := sup{|B′/B(ζ)| : |Re ζ − y| ≤ 1, α − δ₀/2 ≤ |Im ζ| ≤ α + δ₀/2}.
Then β(y) ≤ C_β A_N log(3 + |y|), with C_β = C_β(α, δ₀) ≲ (1 + α/δ₀)/α.

*Proof.*
1. (log b_m)′(ζ) = (π/4α)[coth(π(ζ − ζ_m)/4α) − tanh(π(ζ − ζ̄_m)/4α)].
2. In the region, |ζ − ζ_m| ≥ δ₀/2, and |Im(ζ − ζ̄_m)| ≤ 2α − δ₀/2, which stays away from the poles of tanh at Im = 2α(2k + 1).
3. Writing X := π Re(ζ − ζ_m)/4α: for |X| ≥ 1 the two terms cancel to within 4.7e^{−2|X|}; for |X| < 1 they are bounded by C(1 + α/δ₀). Hence |(log b_m)′(ζ)| ≤ C(π/4α)(1 + α/δ₀)e^{−2(|X|−1)₊}.
4. Sum over zeros using the upper count. B is holomorphic across ∂S after reflection and the bound is symmetric under reflection. ∎

Consequently, with β_T := C_βA_N log T_*, for all y
  β(y) ≤ β_T + C_βA_N log(1 + |y − t_i|)  (i = 1, 2).

**Lemma C.1 (representation of the cut correction) [P].** Let 0 < η ≤ δ₀/2. On ∂S, C = B·R with R = R₁ + R₂, where
- R₁(ζ) := (1/2πi)[∫_{∂S_η} e₁(w)(U/B)(w)k̃(w − ζ)dw − ∫_{V_η(t₁)↓}(U/B)(w)k̃(w − ζ)dw],
- R₂(ζ) := (1/2πi)[−∫_{∂S_η} e₂(w)(U/B)(w)k̃(w − ζ)dw − ∫_{V_η(t₂)↑}(U/B)(w)k̃(w − ζ)dw],
- e_i(w) := ℓ(w − t_i) − 1_{Re w > t_i};
- ∂S_η is oriented as the boundary of S_η := {|Im| < α − η}, and V_η(t) := {t + iv : |v| ≤ α − η} is oriented as in ∂R_η: up at t₂, down at t₁.

*Proof.*
1. **The cluster projection.** By Theorem 3.2 with the shrunken rectangle R_η (K ⊂ R_η since η < δ₀), for ζ ∈ ∂S:
   B̄Π′_KU(ζ) = −I_η(ζ), with I_η := (1/2πi)∮_{∂R_η}(U/B)k̃(· − ζ).
2. **The Szegő part, Q(B̄χU) = −Ψ on ∂S, with Ψ(ζ) := (1/2πi)∫_{∂S_η}(χU/B)(w)k̃(w − ζ)dw.** Write F := χU/B. It is holomorphic on the closed η-bands, which contain no zeros. On ∂S_η, |F| ≤ |χ||U|e^{ηβ(·)}, which is integrable because |χ| decays like e^{−σ|y|} and e^{ηβ} grows at most polynomially (Lemma S10).
   - (i) **Ψ|_{∂S} ∈ (H²)^⊥.** Ψ is a Bochner superposition of the functions k̃(w − ·), w ∈ S, which lie in (H²)^⊥ by F4.
   - (ii) **A holomorphic function G.** For 0 < η′ ≤ η let Ψ_{η′} be the same integral over ∂S_{η′}. For ζ in the region between ∂S_η and ∂S_{η′}, the residue theorem gives Ψ_{η′}(ζ) − Ψ(ζ) = F(ζ): the integrand is holomorphic there except for the simple pole w = ζ with residue F(ζ), and the vertical connections vanish by decay. For ζ ∈ S_η, Ψ_{η′} = Ψ.
   - So G(ζ) := Ψ_{η′}(ζ), for any η′ < α − |Im ζ|, is well defined and holomorphic on S, and G = F + Ψ on ∂S.
   - Its horizontal L² norms are uniformly bounded, so G ∈ H².
   - Hence F = G − Ψ with G ∈ H² and Ψ ∈ (H²)^⊥, i.e. P₊F = G and QF = −Ψ.
3. **Assembly.** B̄P′_0(χU) = B̄χU − P₊(B̄χU) = Q(B̄χU) = −Ψ. So B̄C = −I_η + Ψ, and splitting ∂R_η into its horizontal parts and V_η, with χ − 1_{(t₁,t₂)} = e₁ − e₂, gives R₁ + R₂. ∎

**Lemma C.2 (the split) [P].** Let ψ₁(ζ) := 1 − ℓ(ζ − t_m) and ψ₂ := ℓ(ζ − t_m), with t_m := (t₁ + t₂)/2. Then C = ψ₁C + ψ₂C, each ψ_iC ∈ H_2 (ψ_i is holomorphic with bounded derivatives on S̄), and G′_sC = G′_s(ψ₁C) + G′_s(ψ₂C).

**Lemma C₂ [P; C(α) denotes explicit integrals of the kernels k̃, k̃′ against exponential weights, not evaluated].**
- *Choices.*
  - η := min(δ₀/2, 1/(2β_T)).
  - μ ≤ σ/4.
  - h_i := h_{μ,t_i} (Lemma S9), uncapped.
  - i′ := the other index.
- *Claim.* For i = 1, 2,
  ‖h_iψ_iC‖_{H_2} ≤ C(α)·(1 + β_T)η^{−3/2}·(1 + e^{−m_η(t_i)} + e^{−σD/4}e^{−m_η(t_{i′})})·‖u‖_{H_0},
  where m_η(t) := min_{|v|≤α−η}Φ(t + iv). In particular ‖C‖_{H_2} < ∞, and the loss is (1 + β_T)η^{−3/2} ≲ (log T_*)^{5/2} when δ₀ is fixed.

*Proof.* On ∂S, ‖f‖²_{H_2} = (1/2π)Σ_±(‖f_±‖² + ‖f_±′‖²), and |B| = 1, |B′| ≤ β(y). Hence
  ‖h_iψ_iBR_j‖_{H_2} ≤ ‖h_iψ_iR_j‖ + ‖h_iψ_iR_j′‖ + ‖h_iψ_i′R_j‖ + ‖β·h_iψ_iR_j‖,  j ∈ {1, 2},
all norms in L²(∂S). We bound these.

1. **Size of the factors.**
   - |e_j(w)| ≤ e^{−σ|Re w − t_j|} for |Im w| ≤ α: |1 + e^{−σz}| ≥ max(1, e^{σ|Re z|}) because |Im σz| ≤ π/4.
   - |1/B| ≤ e^{ηβ(Re w)} ≤ e^{1/2}(1 + |Re w − t_j|)^{1/2} on ∂S_η, by the choice of η and Lemma S10.
   - |1/B| ≤ e^{−m_η(t_j)} on V_η(t_j).
   - |h_i(ζ)| ≤ e^{μ(A + α)}e^{μ|Re ζ − t_i|}, since log|h| ≤ μ|s|.
   - |ψ_i|, |ψ_i′/σ| ≤ √2.
   - β(y) ≤ β_T + C_βA_N log(1 + |y − t_j|).
2. **The kernels.** For ζ ∈ ∂S and w on the same-side line of ∂S_η, w − ζ = x ∓ iη, and
   |k̃(x − iη)| = (π/4α)(sinh²(πx/4α) + sin²(πη/4α))^{−1/2},  |k̃′(x − iη)| ≤ (π/4α)²cosh(πx/4α)/(sinh²(πx/4α) + sin²(πη/4α)).
   On the opposite line the vertical separation is 2α − η ≥ 3α/2, so the kernels are bounded with decay e^{−σ|x|}. For w ∈ V_η(t_j) the vertical separation from ∂S is ≥ η.
   - Since μ + σ/2 < σ, the weighted norms
     N₀ := ‖e^{(μ+σ/2)|x|}k̃(x − iη)‖_{L¹}, N₁ := ‖e^{(μ+σ/2)|x|}k̃′(x − iη)‖_{L¹}, N₀′ := sup_{η ≤ η′ ≤ 2α−η}‖e^{(μ+σ/2)|x|}k̃(x − iη′)‖_{L²}, N₁′ (the same with k̃′)
     satisfy N₀ ≤ C(α)(1 + log(α/η)), N₁ ≤ C(α)/η, N₀′ ≤ C(α)η^{−1/2}, N₁′ ≤ C(α)η^{−3/2}.
3. **The weight transfer.**
   - For j = i: |h_i(ζ)| ≤ C e^{μ|Re ζ − Re w|}e^{μ|Re w − t_i|}.
   - For j = i′: in each of the three regions (beyond t_{i′}, between t_m and t_{i′}, on t_i's side of t_m), |h_i(ζ)ψ_i(ζ)| ≤ C e^{−σD/4}e^{(μ+σ/2)|Re ζ − t_{i′}|}, by the exponent bookkeeping of §2.4a below.
4. **Horizontal parts.** Young's inequality with the kernel bounds of step 2 and ‖U(· ± i(α − η))‖_{L²(dy)} ≤ (2π)^{1/2}‖u‖ (F0). The factor e^{−(σ−μ−σ/2)|Re w − t_j|}(1 + |Re w − t_j|)^{1/2}(1 + log(1 + |Re w − t_j|)) is bounded, and it absorbs the growth of 1/B and of β. This gives
   ‖·‖ ≤ C(α)(1 + β_T)(N₀ + N₁)(1 + e^{−σD/4}[j = i′])‖u‖.
5. **Vertical parts.** ∫_{|v|≤α−η}|U(t_j + iv)|dv ≤ (π/4α)^{1/2}αs₀‖u‖ (F2). Minkowski with |1/B| ≤ e^{−m_η(t_j)} and the L² kernel norms gives
   ‖·‖ ≤ C(α)(1 + β_T)(N₀′ + N₁′)e^{−m_η(t_j)}(1 + e^{−σD/4}[j = i′])‖u‖.
6. **Collect.** (1 + β_T)(N₀ + N₁ + N₀′ + N₁′) ≤ C(α)(1 + β_T)η^{−3/2}. ∎

**§2.4a (exponent bookkeeping for step 3, j = i′).** Write r := |y − t_{i′}|.
- *Beyond t_{i′}:* |y − t_i| = D + r, |y − t_m| = D/2 + r, and |ψ_i| ≤ √2e^{−σ|y−t_m|}. The exponent is μ(D + r) − σ(D/2 + r) = (μ − σ/2)D + (μ − σ)r ≤ −σD/4 + (μ + σ/2)r, since μ ≤ σ/4.
- *Between t_m and t_{i′}:* |y − t_i| = D − r, |y − t_m| = D/2 − r, and r ≤ D/2. The exponent is μ(D − r) − σ(D/2 − r) = (μ − σ/2)D + (σ − μ)r. The required inequality ≤ −σD/4 + (μ + σ/2)r is equivalent to (μ − σ/4)D + (σ/2 − 2μ)r ≤ 0, and for r ≤ D/2 the left side is ≤ (μ − σ/4)D + (σ/4 − μ)D = 0 (using σ/2 − 2μ ≥ 0).
- *On t_i's side of t_m:* r ≥ D/2, |y − t_i| ≤ r and |ψ_i| ≤ √2. The exponent is μ|y − t_i| ≤ μr = (μ + σ/2)r − σr/2 ≤ (μ + σ/2)r − σD/4.

### 2.5 Theorem S11 (λ^{(s)} and the order-s tail) [P given (Z1); P for any zero set of depth ≥ δ₀]

**Statement.** Assume the hypotheses of §2.4, and in addition:
- s ∈ (1, 2];
- μ := min(μ₀(α), σ/4), and the exponential weights have x ≤ 0.27 (Lemma S9);
- κ ≤ 0.9αμ;
- |c| < α.

Then for u ∈ H_s:
- (a) ‖(Π′^{(s)}_KU)(· + ic)‖_{L²(dy)} ≤ C(α, s)[1 + (A₀(c) + A₁(c, κ)(Q₁ + Q₂)) + (1 + β_T)η^{−3/2}Σ_i e^{q_c(t_i)}]‖u‖_{H_s}. Hence λ^{(s)}_K ≤ C(α, s)(log T_*)^{5/2}(1 + e^{q_c(t₁)} + e^{q_c(t₂)}) when δ₀ is fixed.
- (b) Outside the window, for |y − [t₁, t₂]| ≥ W, the same quantity is ≤ T_*⁻⁴‖u‖_{H_s} as soon as
  tanh(1)μW ≥ 4 log T_* + max_i(−m_η(t_i)) + C log(1 + β_T + 1/η).
  At the contact cuts of Prop 3.7 this gives W = O(log T_*).

For L-function zeros, (Z1) supplies the depth δ₀ = α − |c| − ½ whenever α > |c| + ½. Then β_T ≲ log T_*, and this is the order-s input that C3 and (a1) need.

*Proof.*
1. **Decomposition.** χU + C has the jets of Π′^{(0)}_KU. It lies in H_s: χU ∈ H_s because χ is a multiplier of H_s, and C ∈ H_2 ⊂ H_s by Lemma C₂ and |h_i| ≥ 1. So Π′^{(s)}_Ku = P′_s(χU) + C − G′_s(ψ₁C) − G′_s(ψ₂C).
2. **The first two terms.** As in round 6 (F0, ‖χ‖_{mult(H_s)}, Theorem 3.4's proof). ‖·‖_{H_s} ≤ ‖·‖_{H_2} for s ≤ 2.
3. **G′_s(ψ_iC) = Bφ_i**, with ‖h_iφ_i‖_{H²} ≤ ‖h_iG′_s(ψ_iC)‖_{H_s} ≤ (1 − x)⁻¹‖h_iψ_iC‖_{H_2}. This uses Theorem S5 at order s (Lemma S4 at s = 2, Lemma S4″ with §2.3 for s ∈ (1, 2)) and monotone convergence in the cap.
4. **The bracket (F1 repaired).** Let F := |Φ̃(t_i)|, d := |y − t_i|, θ := κ/(αμ) ≤ 0.9, and use log|h_i(y + ic)| ≥ 2F tanh(μd/(2F)), which is Lemma S9(b) with the cap 2F. Then
   e^{Φ_c(y)}/|h_i(y + ic)| ≤ e^{Φ̃(t_i)} for all y.
   - If (κ/α)d ≤ F: Φ_c(y) ≤ Φ̃(t_i) + (κ/α)d, and (κ/α)d = 2Fθv ≤ 2F tanh v with v := μd/(2F) ≤ 1/(2θ). Here θv ≤ tanh v holds because tanh v/v is decreasing and tanh(1/(2θ)) ≥ ½ for θ ≤ 0.91.
   - If (κ/α)d > F: Φ_c ≤ 0, and μd > F/0.9, so 2F tanh(μd/(2F)) ≥ 2F tanh(0.555) ≥ F = −Φ̃(t_i).
   - So the bracket is ≤ e^{Φ̃(t_i)}, exactly.
5. **Cross terms.** By F0, ‖G′_s(ψ_iC)(· + ic)‖ ≤ e^{Φ̃(t_i)}√(2πM)(1 − x)⁻¹‖h_iψ_iC‖_{H_2}. Lemma C₂ gives the factors e^{Φ̃(t_i) − m_η(t_i)} ≤ e^{q_c(t_i)} and e^{Φ̃(t_i) − σD/4 − m_η(t_{i′})}.
   - The envelope Φ̃ is (κ/α)-Lipschitz, so Φ̃(t_i) ≤ Φ̃(t_{i′}) + κD/α.
   - κ/α ≤ 0.9μ ≤ 0.225σ < σ/4.
   - So the cross term is ≤ e^{q_c(t_{i′})}.
6. **(b).** For |y − [t₁, t₂]| ≥ W:
   - The term G′_s(χU) is localised with the weight h_{cl} := h_{μ,t₁}h_{μ,t₂}/h_{μ,t₁}(t₂), which has |h_{cl}| ≳ e^{tanh(1)·2μ·dist(y,[t₁,t₂])}. Since |χ| ≤ e^{−σ dist} and σ > 2μ, ‖h_{cl}χU‖ ≲ ‖u‖. The defect of h_{cl} has ε₁ ≤ 2.2μ, so Lemma S9's bound applies with 2μ in place of μ; take μ ≤ μ₀/2.
   - G′_s(ψ_iC) is localised by h_i as in step 3.
   - C and χU are small there directly.
   - The weights gain e^{−tanh(1)μW}, which gives the condition on W. ∎

**Other s.** For s = 2m the same proof applies, with Leibniz to order m and |B^{(k)}| ≤ C_k(β + 1/δ₀)^k from Cauchy estimates for the reflected B′/B [P, constants not tracked]; the loss is (1 + β_T)^mη^{−m−1/2}. For non-even s > 2, Theorem S5 needs the round-6 commutator lemma [M]. [Audit note: not checked against a source. Round 8 proves it as Lemma S12, and review_r8 found that it holds.]

### 2.6 A faithful test of Lemma S4 (E18) [N]

`r7_S4test.py` → `out_r7_S4test.txt`.
- *Model.* A periodic two-line model of L²_2(∂S) (period P, N grid points per line, α = 1):
  - P₊ is the exact pointwise 2×2 symbol at each discrete frequency ξ_k = 2πk/P;
  - J = ⟨ξ⟩;
  - the weights are made periodic by composing with m(z) := (P/2π)sin(2πz/P), which is holomorphic and P-periodic.
- *Measured.* Operator norms on the discretised L²_2, with inputs restricted to |ξ| ≤ 8 (Nyquist 20.1). Products with the slowly varying h then do not alias, so the discrete operators agree with the continuum ones on these inputs and the measured norms are lower bounds for the continuum norms.
- *Bounds.* Lemma S4's B1 = (1 + δ_h)(1 + 2ε₁), n₂ and x₂, with ε₁, ε₂′ and ω taken as sups on the same grid.

| P, N | weight | ‖hP₊h⁻¹‖ ≤ B1 | ‖N_h‖ ≤ n₂ | ‖hP₊h⁻¹N_h‖ ≤ x₂ |
|---|---|---|---|---|
| 160, 1024 | 2c, ε = 0.05, τ = 10 | 1.001 ≤ 1.116 | 0.068 ≤ 0.150 | 0.067 ≤ 0.168 |
| 160, 1024 | 2c, ε = 0.15, τ = 10 | 1.028 ≤ 1.955 | 0.405 ≤ 1.143 | 0.403 ≤ 2.234 |
| 160, 1024 | exp, μ = 0.02, Λ = 5 | 1.001 ≤ 1.093 | 0.055 ≤ 0.212 | 0.055 ≤ 0.232 |
| 160, 1024 | exp, μ = 0.05, Λ = 5 | 1.004 ≤ 1.248 | 0.138 ≤ 0.548 | 0.137 ≤ 0.684 |
| 320, 2048 | 2c, ε = 0.05, τ = 10 | 1.001 ≤ 1.118 | 0.068 ≤ 0.152 | 0.068 ≤ 0.170 |
| 320, 2048 | 2c, ε = 0.15, τ = 10 | 1.029 ≤ 1.974 | 0.411 ≤ 1.160 | 0.408 ≤ 2.290 |
| 320, 2048 | exp, μ = 0.02, Λ = 5 | 1.001 ≤ 1.096 | 0.058 ≤ 0.216 | 0.057 ≤ 0.236 |
| 320, 2048 | exp, μ = 0.05, Λ = 5 | 1.004 ≤ 1.254 | 0.143 ≤ 0.556 | 0.142 ≤ 0.697 |

- *Reading.* Every analytic bound holds, with a margin of 1.1–5.6 (the ‖hP₊h⁻¹‖ bound is the tightest, the N_h and x₂ bounds have a factor 2.2–5.6). Unlike E16, this tests the analytic estimates of Lemma S4, not only Lemma S1.
- *Aliasing.* Without the input restriction, the P = 320 exponential-weight cases give ‖hP₊h⁻¹‖ = 1.106 and 1.732, above B1. The cause is aliasing at the Nyquist frequency, where the symbol of P₊ jumps from one boundary line to the other (ξ ≈ ±20): it is a model artefact, not a counterexample. The N_h columns are unchanged by the restriction.

---

## 3. Gap O with the geometry of the zeros

Notation as in the write-up §3.2. G(ζ, w) := −log|b_w(ζ)| is the Green function of S, and v_m := Im ζ_m. By (Z1), every zero lies in the band B_c := {|Im ζ − c| ≤ ½} ∩ S̄. Put V := max_m|v_m| ≤ min(α, |c| + ½).

### 3.1 The infimum lives in the band

**Lemma O8 [P].** For every zero ζ_m and every y, v ↦ |b_m(y + iv)| is nondecreasing on [|v_m|, α) and nonincreasing on (−α, −|v_m|]. Consequently
  inf_{|v|<α}Φ(t + iv) = inf_{|v|≤V}Φ(t + iv)  for all t.

*Proof.* In the modulus formula |b_m|² = (S + sin²(π(v − v_m)/4α))/(S + cos²(π(v + v_m)/4α)) with S = sinh²(π(y − γ_m)/4α):
- for v ≥ |v_m|, π(v − v_m)/4α ∈ [0, π/2), so the sine term increases;
- π(v + v_m)/4α ∈ [0, π/2), so the cosine term decreases.

The case v ≤ −|v_m| follows by the symmetry (v, v_m) ↦ (−v, −v_m) of the formula. Each factor of B is therefore nondecreasing in |v| beyond V. ∎

This generalises Lemma 3.6a(a), which is the case v_m = 0. The same formula is symmetric under v ↔ v_m, so G(x + iv, iw) = G(x + iw, iv). This identity is used in §3.3.

### 3.2 Prop 3.8 on line c, with the band

**Prop O9 [P; N for the constant at c ≠ 0].** For each zero put
  e^{(c)}_m(t) := log|b_m(t + ic)| − inf_{|v|≤V}log|b_m(t + iv)|.
Then:
- D_c(t) := Φ_c(t) − inf_{|v|<α}Φ(t + iv) ≤ Σ_m e^{(c)}_m(t);
- ∫_ℝe^{(c)}_m dt = M_V(v_m) − 2πG₁(c, v_m) ≤ π|v_m − c| + πcv_m/α,
  where M_V(w) := ∫_ℝ sup_{|v|≤V}G(x + iv, iw)dx.

**At a = ½ (c = 0):** the integral is ≤ π|v_m| ≤ π/2 for every zero, independently of α.

*Proof.*
- The first item is Lemma O8 together with inf(Σ) ≥ Σ inf.
- The integral identity holds because ∫_ℝ G(x + ic, iw)dx = 2πG₁(c, w) (write-up Prop 3.8, proof step 2).
- The bound uses M_V(w) ≤ ∫_ℝ −log tanh(π|x|/4α)dx = πα (Lemma 3.6a(b, c)) and the algebra πα − 2πG₁(c, w) = π|c − w| + πcw/α.
- The band gives |v_m| ≤ ½ when c = 0. ∎

*Numerics* (`r7_band.py` → `out_r7_band.txt`): sup over the band of M_V(w) − 2πG₁(c, w) is 0.71, 0.94, 1.26, 1.45, 1.51, 1.55 at α = 0.75, 1, 2, 5, 10, 30 (c = 0, bound π/2). For c = 0.25 it is 1.10–1.56, and for c = 1, α = 1.75 it is 2.11 (bound 4.26).

*Quadrature caveat.* At α ≥ 100 the x-grid of the script is too coarse: the computed value exceeds the proved bound π/2 (1.61 and 1.92). Rows with α ≥ 100 are discarded.

### 3.3 The averaged cut with the band and a lower count

**Prop O10 [P given (Z1) and Riemann–von Mangoldt, M].**
- *Hypotheses.*
  - (Z1), and α ≥ |c| + ½, so that every nontrivial zero lies in the strip and V = |c| + ½.
  - [M] For x ≥ 3 and H ≥ 1,
    |#{ρ : x ≤ γ ≤ x + H} − (d/2π)H log x| ≤ 2C_S log x + C₂H + o(log x),
    where |S(t)| ≤ C_S log t + o(log t). For ζ, C_S = 0.112 (Trudgian) [M]. [Erratum: Trudgian's constant is 0.111; see the top.]
- *Notation.* g_c(x) := inf_{w ∈ B_c} G(x + ic, iw), X₀ := 2πC_S/d, and
  K(α, c) := sup_{w∈B_c}M_V(w) − ∫_ℝ g_c(x)dx,  β(α, c, d) := (d/2π)K(α, c) + (d/π)∫_0^{X₀}g_c(x)dx.
- *Conclusion.* For large T there is a cut t ∈ [T, 2T], not a zero height, with
  q_c(t) ≤ (β(α, c, d) + o(1))log T,  and hence Q_c(t) ≤ T^{β+o(1)}.
- **At a = ½:** K(α, 0) = π/2 exactly for every α ≥ ½, and
  β(α, 0, d) = d/4 + (d/π)∫_0^{X₀}G(x, i/2)dx ≤ d/4 + 2C_S log cot(π/8α).

*Proof.*
1. **Vertical part (upper count).** By Lemma O8, −inf_{|v|<α}Φ(t + iv) ≤ Σ_m sup_{|v|≤V}G(t + iv, ζ_m).
   - Average over I := [x, x + H] with H := (log T)².
   - A zero with γ_m within R := (4α/π)log log T of I contributes at most M_V(v_m) ≤ sup_{B_c}M_V.
   - A zero at distance r ≥ R contributes ≤ (4.64α/π)e^{−πr/2α}, using −log tanh a ≤ 2.32e^{−2a} for a ≥ 1 (§3.6).
   - The upper count gives (1/H)∫_I(−inf_vΦ(t + iv))dt ≤ (d/2π)log T·sup_{B_c}M_V + o(log T).
2. **Envelope (lower count).** For every y, G(y + ic, ζ_m) ≥ g_c(|y − γ_m|), because v_m ∈ B_c. So Φ_c(y) ≤ −Σ_m g_c(|y − γ_m|).
   - g_c is nonincreasing in |x|: by Lemma O8 and the symmetry of the formula, G(x + ic, iw) is nonincreasing in |x| for fixed w, since cos(π(v + w)/4α)² − sin(π(v − w)/4α)² = cos(πv/2α)cos(πw/2α) ≥ 0. An infimum of nonincreasing functions is nonincreasing.
   - Write N_y(r) := #{m : |γ_m − y| ≤ r}. By the hypothesis (all zeros are in Λ because α ≥ |c| + ½),
     N_y(r) ≥ (d/π)r log(y/2) − 2C_S log(2y) − 2C₂r − o(log y) for r ≤ y/2.
   - Hence Σ_m g_c(|y − γ_m|) = ∫_0^∞(−g_c′(r))N_y(r)dr ≥ (d/π)log y·∫_{X₀}^∞ g_c − O(α) − o(log y) = (d/2π)log y·[∫_ℝ g_c − 2∫_0^{X₀}g_c] − O(α) − o(log y).
     The middle step integrates by parts with B := (d/π)log y and A := 2C_S log y, so that BX₀ = A and ∫_0^∞min(A, Br)(−g′) = B∫_0^{X₀}g.
   - For y ≥ T/2 this bounds Φ_c(y) from above. For y < T/2 the penalty κ|y − t|/α ≥ κT/(2α) dominates.
   - So Φ̃(t) ≤ −(d/2π)log T·[∫g_c − 2∫_0^{X₀}g_c] + o(log T) for every t ∈ [T, 2T].
3. **Combine.** The average of q_c(t) = Φ̃(t) − inf_vΦ(t + iv) over I is ≤ (β + o(1))log T. Choose t ∈ I, not a zero height, below the average. Then Q_c ≤ e^{q_c}.
4. **c = 0.**
   - sup_{B_0}M_V ≤ πα by Prop O9, with equality at w = 0, since Lemma 3.6a(a) puts the vertical sup at v = 0 and ∫G(x, 0)dx = πα.
   - By Lemma O8 and the symmetry of the formula, G(x + i0, iw) = G(x + iw, i0) is nonincreasing in |w|. So g_0(x) = G(x, i/2) and ∫g_0 = 2πG₁(0, ½) = π(α − ½).
   - Hence K = πα − π(α − ½) = π/2.
   - Finally G(x, i/2) ≤ G(0, i/2) = log cot(π/8α), and (d/π)X₀ = 2C_S. ∎

**Numbers** (`r7_band.py`, `r7_band_threshold.py` → `out_r7_band.txt`, `out_r7_band_threshold.txt`).

| a = ½, ζ (d = 1, C_S = 0.112) | α = 0.5 | 1 | 2 | 5 | 10 | 13 | 15 | 20 |
|---|---|---|---|---|---|---|---|---|
| β(α, 0, 1) (exact integral) | 0.250 | 0.406 | 0.564 | 0.770 | 0.925 | 0.984 | 1.016 | 1.080 |
| closed form ¼ + 2C_S log cot(π/8α) | 0.250 | 0.447 | 0.612 | 0.819 | 0.975 | 1.034 | 1.066 | 1.130 |
| Prop O2 exponent αd/2 | 0.25 | 0.5 | 1.0 | 2.5 | 5 | 6.5 | 7.5 | 10 |

- **Threshold.** For ζ at a = ½, β < 1 for all α < **α\* = 13.97**. Together with Prop O2 for α < ½, **Gap O is closed for ζ at a = ½ for every α < 13.97** [P given (Z1) and Trudgian's constant, M]. [Erratum: with Trudgian's constant 0.111 the threshold is 14.3555.]
- **Other degrees** (illustrative, since C_S for d ≥ 2 is not known to me [M]): with C_S = 0.112 the threshold is α\* = 3.95 for d = 2 and 1.28 for d = 3; with C_S = 0.2 it is 1.67 and 0.85. [Audit note: these illustrative values have no source and should not be used. Where the zeros are symmetric under γ ↦ −γ, Trudgian, arXiv:1206.1844, Theorems 1 and 2, with the halving step checked in `referee/checks/contact_cuts_checks.md` §1, gives C_S = 0.1585·d. That gives α\* = 1.21 for Dedekind zeta functions of degree 2 and 0.69 for degree 3 (package README). Palojärvi's constant for general Hecke L-functions was not evaluated.] The main term d/4 is ≥ 1 for d ≥ 4, so the method closes nothing for d ≥ 4 beyond Prop O2.
- **a ≠ ½.** K(α, c) ≤ π/2 + π|c|(|c| + ½)/α in every case computed [N]. Examples: K = 2.15, 1.86, 1.69, 1.63 for c = 0.25 at α = 1, 2, 5, 10; equality holds at c = 0.5. So β(10, 0.5, 1) = 0.949 and β(10, 1, 1) = 0.986.
  - For α ∈ [|c|, |c| + ½) only Prop O2 applies (exponent αd/2). This leaves the range |c| ≤ α < |c| + ½ open when |c| ≥ 2/d.

**What the α-growth is, and what would remove it.**
- The main term (d/2π)K is α-independent because the Green-function mass πα appears on both sides of q and cancels: once in the vertical sup, once in the lower count.
- The remaining growth 2C_S log cot(π/8α) ≈ 2C_S log(8α/π) comes from the Riemann–von Mangoldt error. Up to 2C_S log T zeros may be missing near some height y*. That raises Φ_c(y*) by the *full* Green function, which contains log α from the far boundary. The envelope Φ̃ then carries this rise to cuts at distance ≫ α, where the vertical segment does not see it.
- A cut placed within O(α) of such a y* sees the same boundary term on its vertical segment, so the log α would cancel there. Making that precise means combining averaging with a contact-type choice of the cut. **This is the precise remaining gap for a = ½ and d ≤ 3** (α ≥ α\*).

### 3.4 What Prop O3 says for ζ

**Prop O11 [P given (Z1), (Z2)].**
- (a) **Admissibility.** The O3 configurations have zeros at Im ζ = ±α/2, i.e. Re w = a ∓ α/2.
  - Under (Z1) both values must lie in [0, 1], which forces α ≤ 2min(a, 1 − a) ≤ 1.
  - A step is never symmetric about Im ζ = c at each height, so (Z2) fails for every α.
  - Hence O3 contains no zero set of a Hecke L-function. Even as an abstract statement, its exponent αd/16 is < 1 whenever α ≤ 1 and d ≤ 16. **For ζ, O3 gives no obstruction.**
- (b) **No collective drop at a = ½.** Under (Z2) with c = 0, for every y the function v ↦ Φ(y + iv) is even: |b(y + iv; w)||b(y + iv; −w)| is even in v by the symmetry of the modulus formula. So the line c = 0 is a critical point of every vertical section.
  - The horizontal average over a window, Φ̄(v) = −(2π/|I|)Σ_m G₁(v, v_m) + O(edges), is even and convex in v (a sum of negative tents), so it is minimal at v = 0.
  - Hence the collective (tent) part of D₀ vanishes identically, and any vertical drop on the line 0 comes from local fluctuations only.
- (c) **Collective tilt for a ≠ ½.** Under (Z1), (Z2), a symmetric pair at c ± u (u ≤ ½) contributes the tent f(v) = G₁(v, c + u) + G₁(v, c − u), which has slope −c/α on (c − u, c + u) and is concave. So max_v f − f(c) = |c|u/α ≤ |c|/(2α).
  - With pair density (d/4π)log T per unit height, the collective drop on the line c is ≤ (d/4)(|c|/α)log T + o(log T) < (d/4)log T.

So for d ≤ 3 no obstruction to horizontal lines is known. Prop O10 shows lines suffice for α < α\*(d).

*What (Z2) does not pin.* Prop O11(b) concerns the vertical drop D₀. The envelope excess Φ̃(t) − Φ₀(t) is not controlled by symmetry. A symmetric "step" (pairs at ±½ on one side of a height, double zeros on Im ζ = 0 on the other) changes the depth of Φ₀ by ≈ (d/4)log T across the step (2πn[G₁(0,0) − G₁(0, ½)] = πn·½ with n = (d/2π)log T). A cut within distance ≈ (α/κ)(d/4)log T of the step on the deep side pays this through Φ̃ (E17″). This is exactly the main term d/4 of Prop O10, which is therefore of the right size. For ζ it is ¼ < 1.

### 3.5 Prop O2, corrected constant (F10)

In the proof of Prop O2 (round 6 §2.2), replace "−log tanh a ≤ 2e^{−2a} for a ≥ 1" by **−log tanh a ≤ 2.32e^{−2a} for a ≥ 1**.
- Proof: −log tanh a = 2 artanh(e^{−2a}) ≤ 2e^{−2a}/(1 − e^{−2a}) and 1/(1 − e^{−2}) < 1.16.
- The far-zero contribution becomes ≤ (4.64α/π)e^{−πr/2α}. Nothing else changes; the referee's remark that the error is O(1) rather than O(log log T) is right.

### 3.6 The other repairs (F4, F5)

**F4.** In Prop O3, replace "Q ≥ e^{q}/(CL)" by **Q_c(t) ≥ e^{ℓ₀ − C}/(CL) with ℓ₀ := αL/16 − C log L**.
- The proof's lower bound is for the tent: Φ_c(t) − Φ(t + iv) ≥ ℓ₀ − (2π/h)(3/4)|v − v₀| − log 2 − o(1) for |v − v₀| ≤ h, where v₀ is the valley line.
- The upper fluctuation of a lattice potential near its own line is ≤ log 2 + o(1).
- Integrating e^{Φ̃ − Φ(t+iv)} ≥ e^{ℓ₀ − ⋯} against W_c over |v − v₀| ≤ h/(2π) gives the bound.
- Near a zero height e^{q} → ∞ while Q grows only like (distance)^{−1/2}, so the round-6 form was false there; this form is not affected.

**F5 (crossing lemma, corrected) [M].** [Audit note: not checked against a source. Round 9 §1.7 item 4 keeps Prop O7, which uses this lemma, out of its summary.] Let f be continuous on a closed rectangle R̄ with values in [−∞, 0], and λ ∈ ℝ. Then either
- the open set {f > λ} contains a path joining the two horizontal sides, or
- the closed set {f ≤ λ} contains a continuum meeting both vertical sides, and then for every ε > 0 the open set {f < λ + ε} contains a polygonal path joining the vertical sides.

With this form Prop O7 holds as stated, with ε′. The crossing curves can be taken polygonal, hence rectifiable, as Theorem 3.2 for curved regions needs.

### 3.7 Numerics E15′, E17′

**E15′: the averaged drop Q and the Theorem 3.4 bound** (`r7_E15Q.py` → `out_r7_E15Q.txt`; exact λ′ from `out_r6_step.txt` and, at αL = 40, `r7_step40.py` → `out_r7_step40.txt`). Best line per cluster among c ∈ {0, ±0.25, ±0.5}; A₀(0) = 2.1803, A₁(0, 0.6) = 1.1924.

| config | αL | cuts | best c | Q₁, Q₂ | e^{q₁}, e^{q₂} | Thm 3.4 bound | exact λ′ |
|---|---|---|---|---|---|---|---|
| step | 20 | (−4, 4) | 0 | 1.16, 1.16 | 9.7, 9.7 | 4.94 | 0.503 |
| step | 20 | (−4, 0) | +0.25 | 0.45, 0.96 | 2.8, 2.0 | 4.02 | 0.336 |
| step | 20 | (−1, 1) | 0 | 1.02, 1.02 | 7.3, 7.3 | 4.61 | 0.257 |
| step | 30 | (−4, 4) | 0 | 2.24, 2.24 | 25, 25 | 7.52 | 0.499 |
| step | 30 | (−4, 0) | 0 | 2.24, 0.47 | 25, 1.0 | 5.41 | 0.332 |
| step | 30 | (−1, 1) | 0 | 2.17, 2.17 | 27, 27 | 7.36 | 0.199 |
| step | 40 | (−4, 4) | 0 | 10.6, 10.6 (referee) | 673 (referee) | 27.3 (referee) | **0.500** |
| step | 40 | (−1, 1) | 0 | 6.38 (referee) | 156 (referee) | 17.4 (referee) | **0.090** |
| step | 40 | (−4, 0) | — | — | — | — | **0.332** |
| blocks1 | 20 | (−4.25, 3.75) | 0 | 0.80, 0.62 | 19, 2.8 | 3.86 | 0.503 |
| blocks1 | 30 | (−3.5, 3.5) | 0 | 1.09, 1.09 | 12, 12 | 4.79 | 0.557 |
| randv | 20 | (−3.3, 3.6) | 0 | 1.40, 0.67 | 237, 6.6 | 4.65 | 0.469 |
| randv | 30 | (−5.1, 2.2) | 0 | 1.34, 3.90 | 11.5, 959 | 8.42 | 0.498 |

- *Reading.*
  - At αL ≤ 30 the full Theorem 3.4 bound is 3.3–8.4 on every cluster. Of that, 4.57 at c = 0 is the constant floor A₀ + 2A₁. The bound is within a factor 7–40 of the exact λ′.
  - The drop-dependent loss becomes large on the step only from αL = 40 (bound 27 against exact 0.50). It reaches 962 at αL = 80 (referee's computation), while λ′ is not computed there.
  - The new exact value λ′ = 0.500 at αL = 40 on the straddling cluster supports "λ′ stays O(1) on the step" one step further, but it remains an extrapolation beyond αL = 40.
  - e^{q} is much larger than Q (up to 959 against 3.9). The order-s bound (Thm S11) is in e^{q}, so it is the more lossy one.

**E17, restated from the finished output** (`out_r6_curves_b.txt`, all rows; entries are best cut per window of length 8, worst window, one global line / one global curve).

| config | αL = 40 | 80 | 160 |
|---|---|---|---|
| step | 4.43 / 0.12 | 9.42 / 0.29 | 19.31 / **∞** (3 contact cuts only) |
| blocks1 | 0.13 / 0.13 | 0.17 / 0.17 | 0.31 / 0.72 |
| blocks4 | 0.34 / 0.31 | 0.73 / 0.31 | 2.75 / 0.40 |
| ramp | 2.59 / 0.00 | 6.29 / 0.08 | 11.61 / 1.61 |
| randv | 0.01 / 0.05 | 0.08 / 0.03 | 0.00 / 0.16 |
| pm-rand | 0.07 / 1.23 | 0.35 / 1.47 | 0.40 / 8.63 |

Round 6's reading ("curves keep the drop at 0.0–0.3") is **withdrawn**.
- The curve drop grows with αL on step, ramp, blocks1 and pm-rand.
- On pm-rand the curve is worse than the best line.
- As the referee explains, along any left–right path Φ must cross the pass at the step. The curve turns the vertical drop into a horizontal excursion of Φ_ℓ that grows like αL, and the ℓ-contact cuts are pushed away from the pass.

**E17′: per-cluster lines, cuts at the passes** (`r7_chain.py` → `out_r7_chain.txt`).
- *Method.* Windows of length 6 on [−18, 18]. Candidate cuts are the local maxima ("passes") of m(t) := min_vΦ(t + iv), up to 12 per window. Each cluster (consecutive windows) chooses its own line c ∈ {−0.8, …, 0.8}.
- *Value.* The bottleneck value min over cut sequences of max over clusters of min_c max(q_c(t_j), q_c(t_{j+1})), computed by dynamic programming. The one-global-line and global-valley-curve values use the same pass candidates.

| config | αL = 40: per cluster / one line / curve | αL = 80 | αL = 160 |
|---|---|---|---|
| step | 3.01 / 4.43 / 1.69 | 5.66 / 9.40 / 2.47 | 15.75 / 19.18 / 12.56 |
| ramp | 3.39 / 4.12 / 1.56 | 7.24 / 8.88 / 3.68 | 17.10 / 18.77 / 8.39 |
| blocks1 | 0.00 / 0.00 / 0.00 | 0.02 / 0.02 / 0.02 | 0.05 / 0.05 / 0.05 |
| blocks4 | 0.02 / 0.02 / 0.02 | 0.04 / 0.04 / 0.04 | 0.13 / 0.13 / 0.13 |
| randv | 0.78 / 0.78 / 0.85 | 0.76 / 0.76 / 0.73 | 0.29 / 0.52 / 0.33 |
| pm-rand | 0.05 / 0.05 / 0.29 | 0.14 / 0.20 / 0.15 | 0.19 / 0.21 / 1.73 |

- *Reading.*
  - Cutting at the passes (instead of at ℓ-contact points) removes the ∞ and most of the growth on blocks4. Choosing the line per cluster helps on the step and ramp (5.66 vs 9.40 at αL = 80), but there the value still grows linearly in αL (≈ αL/10 per cluster line).
  - On blocks and random configurations, lines give ≤ 0.8 at every αL tested. The curve with cuts at the passes beats the lines on step and ramp (by a factor 1.3–2.3) but also grows linearly, and is worse on pm-rand at αL = 160.
  - Step and ramp move the valley by Θ(α) (between Im ζ = ±α/2, or along 0.8α sin(γ/3)). Under (Z1) such a move must stay inside the band of width 1. Under (Z2) with a = ½ the valley of the averaged potential is pinned at Im ζ = 0 (Prop O11(b)). So neither configuration is admissible for an L-function with a = ½. E17′ does not impose (Z1) or (Z2); E17″ below does.

**E17″: the same test on configurations satisfying (Z1) and (Z2) at a = ½** (`r7_chain_sym.py` → `out_r7_chain_sym.txt`). Zeros lie in |Im ζ| ≤ ½ and are symmetric about Im ζ = 0 at each height, with α = 1 and the same total density.
- sym-rand: pairs at ±v, v uniform in (0, ½).
- sym-step: pairs at ±½ below height 0, double zeros on Im ζ = 0 above.
- sym-blocks: the same alternation on blocks of length 1.

| config | αL = 40: per cluster / one line / curve | αL = 80 | αL = 160 |
|---|---|---|---|
| sym-rand | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| sym-blocks (length 1) | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| sym-step | 5.26 / 5.26 / 5.26 | 11.55 / 11.55 / 11.55 | 30.08 / 30.08 / 30.08 |

- *Reading.*
  - On admissible random and short-block configurations the drop at the passes is 0 to two digits at every αL: the vertical drop is pinned (Prop O11(b)), and Φ₀ has no depth contrast at scales ≫ α.
  - The symmetric step is the admissible configuration that hurts. The depth of Φ₀ differs by πn/2 = (L/4) across the step, and cuts forced to lie within 6 of the step pay a part of it through the envelope. The measured q/L is 0.13, 0.14 and 0.19 at αL = 40, 80 and 160, approaching the main term ¼ of Prop O10. This is a numerical indication that d/4 is the sharp main term for cuts near such a step.
  - For ζ (L = log T) this is an exponent ≤ ¼, harmless.
  - For d ≥ 4, symmetric blocks of length ≍ (α/κ)(d/4)log T would put every cut near a step, at a cost ≈ (d/4)log T ≥ log T. This is the natural *admissible* candidate obstruction to horizontal lines for d ≥ 4 [N, not tested at block length ≍ log T].

---

## 4. Probabilities

Same correlation model as the write-up's §10 and round 6 §3. Unchanged factors: C0 port #7871 0.75, C1 transfer identity 0.85, C2 middle term 0.7, C5 assembly 0.8; product 0.357.

### 4.1 The row as stated (every α ≥ 0, every s > 1, every admissible a)

| factor | round 6 | referee | now | reason |
|---|---|---|---|---|
| Gap O, all α | 0.55 | 0.45 | **0.45** | Closed for α < 2/d (Prop O2) and, at a = ½, for α < α\*(d) (Prop O10; ζ: 13.97). Open for larger α, for d ≥ 4 beyond Prop O2, and for \|a − ½\| ≥ 2/d with α ∈ [\|c\|, \|c\| + ½). The α-independent main term d/4 and the pinning of the valley under (Z2) are new positives; but the remaining log α term needs a new idea (§3.3), and no Gap O argument covers d ≥ 4 at large α. |
| Gap S | 0.75 | 0.70 | **0.80** | λ^{(s)} and the C3 tail are now [P given (Z1)] for α > \|c\| + ½, s ∈ (1, 2] (Thm S11). Lemma C₂ is written out, β is localised, and the exponential weight is repaired. Remaining: s = 2m constants, non-even s > 2. |
| (H_s) \| Gap S | 0.97 | 0.93 | **0.93** | proved for s ∈ (1, 2] ∪ 2ℕ; non-even s > 2 needs the commutator lemma [M] [audit note: not checked against a source, later proved as Lemma S12 of round 8] |
| Gap B \| … | 0.78 | 0.78 | **0.78** | now needed only for α ≤ \|c\| + ½ (shallow zeros), but those instances are part of the row |
| formalisation | 0.4 | 0.4 | **0.37** | (Z1) in Lean; Riemann–von Mangoldt with the sharp constant d/2π and an explicit C_S for Props O2 and O10 (U3) |

- Sobolev cluster: 0.80 × 0.93 × 0.78 = 0.580.
- **Row: 0.357 × 0.45 × 0.580 × 0.37 = 0.0345 ≈ 0.035.**
- Sensitivity: Gap O ∈ [0.35, 0.55] and Gap S ∈ [0.7, 0.85] give 0.024–0.049.

### 4.2 The instances α < 2/d alone (every s > 1)

| factor | value | reason |
|---|---|---|
| Gap O | **0.95** | Prop O2 [P given RvM], for every a and every \|c\| < α; the residual risk is the RvM input itself |
| Sobolev cluster | **0.58** | as above. For α < 2/d one often has α ≤ \|c\| + ½ (e.g. d ≥ 2 and a = ½ gives α < 1), so shallow zeros and Gap B are still needed |
| formalisation | **0.33** | Prop O2 needs Riemann–von Mangoldt with the sharp constant d/2π, which Lean lacks (U3) |

- **Instances α < 2/d: 0.357 × 0.95 × 0.58 × 0.33 = 0.065.**
- Sensitivity: Sobolev cluster ∈ [0.48, 0.66] and formalisation ∈ [0.28, 0.4] give 0.045–0.09.

Both figures are modelled judgements, not results.

---

## 5. Scripts and outputs (new this round)

| id | script → output | content |
|---|---|---|
| N-S9 | `r7_weights.py` → `out_r7_weights.txt` | exponential weight, A = max(3α/2, 1): ε₁, ε₂′, \|ω − 1\|, δ_h, n₂, x₂ for α ∈ [0.05, 4], μ ∈ [0.01, 0.1], Λ ∈ {1, 5, 20}; modulus check ≥ 0 in all 72 runs |
| N-δ | `r7_deltaX.py` → `out_r7_deltaX.txt` | δ_X with a dense τ scan: 0.153 at α = 1 |
| E18 | `r7_S4test.py` → `out_r7_S4test.txt` | faithful y-space test of Lemma S4 (all bounds hold on alias-free inputs) |
| N-O10 | `r7_band.py` → `out_r7_band.txt`; `r7_band_threshold.py` → `out_r7_band_threshold.txt` | M_V, g_c, K(α, c), Prop O9 constants, β(α, c, d), threshold α\* = 13.97 for ζ |
| E15′ | `r7_E15Q.py` → `out_r7_E15Q.txt`; `r7_step40.py` → `out_r7_step40.txt` | Q and the Theorem 3.4 bound on all E15 clusters; exact λ′ at αL = 40 on the step |
| E17′ | `r7_chain.py` → `out_r7_chain.txt` | per-cluster lines, cuts at passes, bottleneck chain |
| E17″ | `r7_chain_sym.py` → `out_r7_chain_sym.txt` | the same on (Z1)+(Z2)-admissible configurations at a = ½ |

Nothing was committed, pushed or posted, and no repository checkout was edited. `writeup.md`, `review.md` and `round6.md` are unchanged.

---

## 6. Short report

**Proved this round.**
- Gap S at s = 2, in full and given (Z1), for α > |a − ½| + ½: Lemma C₂ with β localised, Theorem S11 (λ^{(s)} and the order-s C3 tail at s ∈ (1, 2]), the repaired exponential weight (Lemma S9) and Lemma S4″ (§2.3). δ_X = 0.153.
- Gap O: Lemma O8 (the vertical infimum lives in the band); Prop O9 (Prop 3.8 on line c: per-zero cost ≤ π/2 at a = ½); Prop O10 (averaged cuts with a lower count: exponent d/4 + 2C_S log cot(π/8α), so for ζ at a = ½ Gap O is closed for every α < 13.97, given (Z1) and Riemann–von Mangoldt with Trudgian's constant [M]); Prop O11 (O3 is vacuous for ζ, and at a = ½ the symmetry pins the valley to the critical line). Repairs F4, F5, F10.

**Open.**
- Gap O for α ≥ α\*(d) at a = ½ (the C_S log α term of the averaged cut, which a contact-type choice of the cut should remove), for d ≥ 4 at any α ≥ 2/d (where admissible symmetric steps make horizontal lines doubtful, E17″), and for |a − ½| ≥ 2/d with α ∈ [|a − ½|, |a − ½| + ½).
- Gap B for α ≤ |a − ½| + ½.
- Non-even s > 2 (one commutator lemma [M]). [Audit note: not checked against a source, later proved as Lemma S12 of round 8.]
- C2, C5 and the fringe lemma, as before.

**Probabilities.** Row as stated ≈ 0.035 (0.024–0.049); instances α < 2/d ≈ 0.065 (0.045–0.09).
