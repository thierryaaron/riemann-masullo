# Referee report on `round9.md` (the wide-strip idempotent for Gap B, the round-8 repairs, Lemmas M1–M3, the errata, the Lean links)

Adversarial referee, round 9. I read `round9.md` (825 lines) in full, and checked every step of Theorem B3, Lemmas B3.1–B3.3, C2.2′, B4, B5, B6, the repairs F1–F4 and U4, and Lemmas M1–M3. I also read `round8.md`, `review_r8.md`, the parts of `writeup.md`, `round6.md` and `round7.md` that B3 rests on (F0–F4, §§3, 6, 7; Definition 1.1, Lemmas S1–S4″, Theorem S5; Lemma S9, Lemma C.1/C₂, Theorem S11), `sources_SD.md`, and the rows of `memory_audit.md` that round 9 claims to settle.

**What I ran.** All six `r9_*.py` scripts, unchanged, under `nice -n 10` with a 20-minute limit each, into `referee/review_r9/run/`. Two new scripts of my own in `referee/review_r9/mine/`:
- `b3_indep.py` (+ `b3_indep_tail.py` for the rows the time limit cut off): an independent test of Theorem B3. It imports nothing from `num/`. It computes Ξ_K in the vertical form by direct quadrature, and the true ‖Π′_K‖ in H_2 = W²_cosh from an exact Gram matrix built from a residue series I derived and checked (`check_F.py`, agreement to 10⁻³⁰ with oscillatory quadrature).
- `b1_vs_b3.py`: the residue term of a near-boundary zero built with the Szegő kernel of S (Prop B1) against the same term built with the kernel of S″ (Ξ_K's residue form).
- `alphastar_indep.py`: α\* recomputed with scipy instead of mpmath.

**Repository.** Read-only, with `git grep`, `git show`, `sed`, `ls` and a short Python import-closure scan, in `rm-7406f` (HEAD b0698617; the five files round 9 cites are byte-identical to its commit 42b57ac8, `git diff` empty) and `rm-7616` at bd4089b8. No Lean was run. No web access. Nothing from the November 2026 RH formalisation was used. Statements from memory are marked **[M]**.

---

## 0. Verdicts at a glance

| claim | verdict |
|---|---|
| **Theorem B3(a)**: Ξ_K exists, is holomorphic on S″, equals 1 on K and 0 off K with full multiplicity, and is bounded on S_{α+η₀/2} by 1 + CL₀(e^{μ(t₁)} + e^{μ(t₂)}) (Lemmas B3.1, B3.2) | **holds** (every step checked; the Plemelj signs, the interpolation at boundary zeros, the disc-average bound) |
| B3(a): Π′^{(s)}_K u = P′_s(Ξ_KU) and ‖Π′^{(s)}_K‖ ≤ C_sη₀^{−J_s}L₀(1 + e^{μ(t₁)} + e^{μ(t₂)}) | **holds**. The argument is three lines once Ξ_K and Lemma B3.3 are in place. The only explicit losses are η₀^{−J_s} (Cauchy estimates) and L₀; δ_p never enters |
| Lemma B3.3 (holomorphic multipliers on H_s at every s) | **holds** (via M1, i.e. via Lemma S12) |
| B3 escapes Prop B1 | **yes**; §3.2 explains why, and `b1_vs_b3.py` shows it: S-kernel term × δ^{1/2} = 1.0000 (B1), S″-kernel term → 0.8431 (η₀ = 0.3) as δ → 0 |
| B3(b), the line bound with Q̂_{c′} = Φ̃ + μ | **holds after a trivial repair** (F2: the cap 2\|Φ̃(t_i)\| must be ≥ 1; constant factor only) |
| B3(c), the order-s tail | **holds**. Lemma M3 is correct, but the claim that *only* the uncapped weight works is wrong (F1); a large finite cap works too |
| Lemma C2.2′ (A kills Π′_E for every zero set) | **holds** |
| Lemma B4 (D(η₀) → 0 by Dini) and Cor. B4.1 (transfer q_c → Q̂_c) | **holds**. D(η₀) reproduced digit for digit |
| Prop B5 (edge case \|a − ½\| = α given (D)) | **holds** given (D) and the upper count |
| B6 (grid heights of #7871 in S″) | **holds** given main's theorem (U2 below for its axiom closure) |
| F1 repair (C2.2 with cap Λ = 100μT and tanh x ≥ x − x³/3) | **holds** (all numbers rechecked; review_r8's second repair indeed fails for wide clusters at Λ = μ(u₂ − u₁ + T), even with the exact tanh) |
| F2 repair (Remark C5.2′) | **holds** as an upper-bound statement; (a1′)/(a2′) are Lean shapes only (U3) |
| F3 repair ((S) from the fourth moment, grid step) | **holds** |
| F4 repair (Bessel-kernel bound with the β = 1 logarithm) | **holds** (G₁ = K₀/π, so the log is real; harmless in S12) |
| U4 (Lemma C_{2m} written out) | **holds** (needs η ≤ ½, true for large T) |
| Lemma M1 (smooth multipliers on L²_s, every s) | **holds** (given S12) |
| Lemma M2 (conjugated Poisson multiplier, every s) | **holds** |
| Lemma M3 (uncapped weights, every s; settles review_r7 F6) | **holds** |
| Errata: C_S = 0.111, α\* = 14.3555 | **holds** (Trudgian text layer; α\* = 14.355513 reproduced by an independent scipy computation) |
| U1: `explicitFormulaCompletedHeckeL χ` and `continuedCompletedHeckeL χ` are the same `choose` | **holds**. Same term, and the built Ch01/Sec4 olean is strong evidence that the elaborator accepts the identification. The order-form lemma is a sketch, not compiled (U1) |
| U3: main's `exists_uniform_heckeMultiplier_rectBoundary` | **holds** as read; the statement matches round 9's description clause by clause. Its transitive axiom closure is unchecked (U2) |
| U5: step 6 of C5.3; the spacing-2 grid | **holds** (given the definitions, which I read) |
| Source table (§5) against `sources_SD.md` | **matches** |
| Re-runs | **identical** for `r9_alphastar`, `r9_D`, `r9_xi`, `r9_xi3`, `r9_xi2c`; `r9_xi2` finished 2 of its rows under load, both identical |
| My independent test of B3 | **B3 confirmed**: as δ → 0 every quantity converges, while the norm of the derivative jet of the double zero grows like δ^{−1/2} (§3.9) |

Count: **3 failures, all minor** (F1 an overstatement, F2 a constant-factor gap inherited from round 7, F3 an internal inconsistency), **5 unclear points**. Theorem B3 holds.

---

## 1. Failures

### F1. "Only the uncapped weight works" for the tail (round9.md:81, :443)

Both places say that a finite cap costs e^{cμ(t₂−t₁)} inside the cluster, so that B3(c) needs the uncapped two-centred weight and Lemma M3.

That is true for caps Λ ∝ μT, such as §1.1's Λ = 100μT, but not for every finite cap.
- Inside the cluster the only loss is the normaliser term μs₀ − Λ tanh(μs₀/Λ) ≤ (μs₀)³/(3Λ²), with s₀ = ((t₂ − t₁)² + A²)^{1/2}.
- With Λ ≥ (μ(t₂ − t₁ + W + A))^{3/2} + 1, this is ≤ ⅓, and the lower bound Λ tanh(x/Λ) ≥ x − x³/(3Λ²) keeps the gain 2μD(y) − O(1) out to distance W.
- Theorem S5 applies to the capped weight uniformly in Λ.

So B3(c) also follows with a finite (cluster-dependent) cap and without M3. **Consequence: none.** M3 is correct (§3.5), and either route proves B3(c). Only the remark should be reworded.

### F2. The cap 2|Φ̃(t_i)| can be below 1 (round9.md:428; inherited from round7 §2.5 step 4)

Lemma S9 requires Λ ≥ 1. That keeps |Im(μs/Λ)| ≤ μα/Λ ≤ ¼ away from the poles of tanh, so that h ∈ 𝔐. For B3.3 it is also needed on S_{α+η₀/2}, where |Im s| ≤ 5α/4.
- When |Φ̃(t_i)| < ½ the cap 2|Φ̃(t_i)| is < 1, and the weight may leave 𝔐.

**Repair.** Cap at max(1, 2|Φ̃(t_i)|). If |Φ̃(t_i)| < ½, then log|h_i| ≥ 0, so e^{Φ_{c′}}/|h_i| ≤ 1 ≤ e^{½}e^{Φ̃(t_i)}. The bracket bound of step 3 holds with an extra factor e^{½}. The review of round 7 did not flag this either.

### F3. Fringe width: 3 or 3/2 (round9.md:88 against :750)

§1.2 sets |t − g| ≤ 3 "(see U5 for the 3)". U5(ii) says the nearest grid height is within 3/2. Both are valid upper bounds, since consecutive heights T k ∈ [2k, 2k + 1] are 1 to 3 apart. Harmless; one value should be used.

---

## 2. Unclear points

### U1. The order-form (Z1) lemma is a sketch

The `rfl` lemma itself is settled (§3.7). `continuedCompletedHeckeL_order_pos_re_mem`, the statement `Frozen.lean` needs, is not compiled. Its route is sound as read:
- the order ≠ ⊤ step copies `hasSum_heckeAsymptoticResidue_order_ne_top` (Sec4b:1006, private) with the public `heckeGammaFactor_ne_zero_of_re_pos` (Ch03/Sec2:386) and `finiteHeckeL_ne_zero_of_one_lt_re` (:4834);
- `MeromorphicOn.divisor_apply` (Mathlib `Divisor.lean:70`) and `meromorphicOrderAt_eq_top_of_isPreconnected` (`Order.lean:814`) exist with the signatures used.

Low risk.

### U2. Axiom closure of main's ϑ-theorem

`Ch10_TraceSpectral/Sec3_TraceClass.lean` contains no `sorry`, as round 9 says. But its import closure (307 project modules, my scan) contains `Ch10_TraceSpectral/Sec2.lean` and `Sec3.lean`, which have four `sorry`-proved **private** theorems (Sec2:8587, 8599, 8611; Sec3:1843).
- The closure of `Sec3_HeckeMultipliers`, which supplies the two strip multipliers the proof uses, is free of `sorry` (275 modules).
- Private theorems can be reached only through public lemmas of those two files.

Whether the proof of `exists_uniform_heckeMultiplier_rectBoundary` reaches them needs `#print axioms`. Low risk.

For (Z1) the same scan finds **no** `sorry` in the closure of `AppB/Sec4b ∪ Ch06/Sec3 ∪ Ch03/Sec2`. I count 272 modules (182 for Sec4b alone); the audit's 178 is a different count of essentially the same closure.

### U3. (a1′), (a2′), (a3′) are shapes, and they change the frozen statement

The restatements are plausible. They are not elaborated, and they alter frozen intermediate statements; that is the coordinator's decision. The half-open cluster convention t₁ ≤ γ < t₂ of the frozen `LocalNormBound` (Frozen.lean:200) differs from (a1′)'s strict inequalities. This is harmless, since cuts are not zero heights.

### U4. (S) for Dirichlet L-functions is still secondary

It rests on Fujii (V) quoting Fujii (I), plus the Minkowski step, as round 9 itself says. Fujii (I) is unread. This affects Gap O for Dirichlet at a = ½ in the interior case, not B5.

### U5. Constants at non-even s are unevaluated

μ_s(α), the rate at which the exponential weights have x ≤ 0.27 at order s, rests on S12's C_σ, which is not evaluated for s > 2. B3's C_s(α) is therefore not explicit there. This is consistent with the labels and does not affect the T-dependence.

---

## 3. What holds

### 3.1 Theorem B3, step by step

**Ξ_K exists and is holomorphic on S″ (B3.1(a)).**
- B″ is the S″-Blaschke product of all of Λ with full multiplicities, boundary zeros of S included. It converges by (B) for S″, and its phase drops out of B″(ζ)/B″(w).
- No zero has height t_i, so 1/B″ is analytic in a neighbourhood of the open segment V″(t_i). On the closed segment |1/B″| ≤ e^{μ(t_i)} < ∞, because the zeros lie at S″-depth ≥ η₀, so B″ is analytic across ∂S″ by reflection.
- k̃″(u) = 1/u + r(u), with r holomorphic on |Im u| < 4α″. For w on the segment and ζ ∈ S″, |Im(w − ζ)| < 2α″.
- By Plemelj for an analytic density, the left limit of I_i minus the right limit is 1/B″ for upward orientation. I redid the signs: across t₂ the indicator jumps by −1 and −B″I₂ by +1; across t₁, +1 and −1.
- Numerically the two shifted-path representations of Ξ_K, one on each side of the cut, agree to ≤ 10⁻¹⁴ (column "cont-jump" in §3.9). That is the residue theorem on the thin box, i.e. the analytic continuation across V″(t_i).

**Interpolation (B3.1(b)).**
- Near ζ_ρ (γ_ρ ≠ t_i) the indicator is constant, I₁ and I₂ are holomorphic, and B″ vanishes to order m(ρ). So Ξ_K − 1_K(ρ) vanishes to full order, also at boundary zeros of S, which are interior points of S″.
- For the vertical form this is automatic. My test checks it at a double zero through Ξ′_K(ζ_{P1}) ≈ 10⁻¹⁵.

**The size bound (B3.2).**
- |k̃″(x + iy)| = σ″(sinh²σ″x + sin²σ″y)^{−1/2}. The v-integral is over a b-interval of length π/2 inside [−π/2, π/2], so it is at most π arcsinh(1/|X|) (all X), or at most π/sinh|X| ≤ 2.31πe^{−|X|} for |X| ≥ 1.
- With the factor 1/2π this gives |I_i| ≤ ½e^{μ(t_i)}·min(arcsinh(1/|X|), 2.4e^{−|X|}).
- The disc-average step works because |Ξ_K| is subharmonic, the disc D(ζ, η₀/4) stays in |Im| ≤ α + 3η₀/4, and the pointwise bound holds off two measure-zero segments.
- (ii) and (iii) follow, using Φ″ ≤ Φ on S, which is domain monotonicity of Green functions with G(·, boundary zero) := 0.

**Multipliers (B3.3).** gU is holomorphic on S and in H² since g is bounded. Its boundary values are gU_±, and H_s = H² ∩ L²_s(∂S) with the L²_s(∂S) norm (I checked the x-picture identity). M1 on each line, then Cauchy estimates on discs of radius η₀/2 ⊂ S_{α+η₀/2}, give the bound.

**The identity and the bound (B3(a)).**
- Ξ_KU ∈ H_s.
- Its jets agree with those of u on K and vanish off K. At interior zeros this is Leibniz. At boundary zeros it is round 6 Lemma S2 step 3: Ξ_K is holomorphic across ∂S, and r < N_s(ρ) ≤ m(ρ).
- So Ξ_KU − Π′_Ku ∈ Θ_s. Since ‖P′_s‖ = 1, ‖Π′^{(s)}_K‖ ≤ ‖Ξ_K‖_{mult(H_s)}.
- This is rigorous for every zero set satisfying (Z) and (B). The existence of Π′_Ku (an element of V′_s with the prescribed jets) comes out of the same line.

**Is η₀^{−J_s} the only loss?** In (a) the explicit losses are:
- η₀^{−J_s}, from the Cauchy estimates. J_s = 4⌈s/4⌉ + 2 is generous; classical multiplier theory needs about s/2 + 1 derivatives [M]. M1 is proved with J_s, so the stated power is what is proved.
- L₀ = log(2 + α/η₀), from the disc average.

μ(t_i) itself increases with η₀, by domain monotonicity. That dependence is the price measured by D(η₀) in B4, and it is accounted for there. Nothing depends on the depths δ_p. In (b) and (c) the further factors are (α − |c′|)^{−1/2} (from K(ic′, ic′)^{1/2}, no η₀) and the log(η₀⁻¹L₀) in the tail condition.

**The line bound (B3(b)).**
- The decomposition Π′U = Ξ_KU − G′_s(χU) − Σ_iG′_s(ψ_i(Ξ_K − χ)U) is right.
- Step 1 uses B3.2(iii) with Φ″_{c′} ≤ Φ_{c′} ≤ Φ̃(t_i) + (κ/α)|y − t_i| and κ/α ≤ 0.9σ″/4. It has no η₀-loss.
- Step 2: Θ_s ⊂ BH², by F3 division with B the S-Blaschke product of the interior zeros.
- Step 3 is the round-7 bracket with F2's cap repair.
- I redid the three-region bookkeeping. Between t_m and t_{i′} the exact maximum is (μ_w − σ″)D/2; the text's D(μ_w − σ″/2) is a weaker but valid upper bound. All three exponents are ≤ −σ″D/4.
- The transfer Φ̃(t_i) ≤ Φ̃(t_{i′}) + κD/α turns the cross term into e^{Q̂(t_{i′})}.
- Lemma 3.3 at order s: e^{−6α|x|}⟨x⟩^s ≤ C_s(α)e^{−2cx} uniformly for |c| < α. Correct.

**The tail (B3(c)).**
- On S_{α+η₀/2}, μ_w(2D(y) − A) ≤ log|h_cl^∞| ≤ μ_w(2D(y) + 2(α + η₀ + A)).
- Since 2μ_w ≤ σ″/2 < σ″, sup|h_cl^∞Ξ_K| ≤ CL₀(1 + e^{max μ}).
- M3 then gives the H_s bound, and the pointwise division by |h_cl^∞(y + ic′)| ≥ e^{2μ_wW − μ_wA} gives the stated W-condition. The 2μ_w ≤ μ_s(α) requirement for the two-centred defect (§1.1's "2μ ≤ μ₀") is implicit in (c); state it.

### 3.2 Why Theorem B3 escapes Prop B1

Prop B1 is a statement about one decomposition, Π′^{(s)}_Ku = P′_s(χU + C) with C = Π′^{(0)}_KU − P′_0(χU). It forms the s = 0 projection **in S**.
- C's residue at a zero ζ_p of S-depth δ_p is (χ − 1)(ζ_p)U(ζ_p)K_S(·, ζ_p)B_{≠p}/B′(ζ_p).
- The Szegő kernel of S at ζ_p has width δ_p on the near boundary line, so ‖∂K_S(·, ζ_p)‖_{L²(∂S)} ≍ δ_p^{−3/2}, while 1/|B′(ζ_p)| ≍ 2δ_p/|B_{≠p}(ζ_p)|. The product is ≍ δ_p^{−1/2}.

B3 never forms that object.
- The jets are transported by **multiplication**, U ↦ Ξ_KU, and P′_s has norm 1.
- Ξ_K is built in S″, where every zero sits at depth ≥ η₀. Its residue form contains the S″ kernel K″(·, ζ_p) = σ″ sech(σ″(· − ζ̄_p)).
  - On ∂S that kernel is analytic in a strip of width 2η₀ around the line, so its derivatives are O(η₀^{−j}).
  - Its coefficient 1/|b″_p′(ζ_p)| = cos(π Im ζ_p/2α″)/σ″ stays bounded (≍ η₀ at δ_p = 0).
- The vertical form, which the proof uses, contains no kernel at ζ_p at all. ζ_p enters only through B″, continuously up to and including δ_p = 0.

Numerically (`b1_vs_b3.py`, H_2 norm on ∂S of the single residue term at ζ_p = −i(α − δ)):

| δ | 0.3 | 0.1 | 10⁻² | 10⁻⁴ | 10⁻⁶ | 0 |
|---|---|---|---|---|---|---|
| S-kernel term (B1) × δ^{1/2} | 1.051 | 1.006 | 1.0001 | 1.0000 | 1.0000 | (∞) |
| S″-kernel term, η₀ = 0.3 | 1.100 | 0.950 | 0.855 | 0.843 | 0.843 | 0.843 |
| S″-kernel term, η₀ = 0.1 | 1.334 | 1.308 | 1.188 | 1.159 | 1.159 | 1.159 |

The B1 column reproduces review_r8's constant 1.0000.

B1 gives no lower bound on Π′^{(s)}_K. review_r8 already said so, and B3(a) now proves the upper bound.

### 3.3 C2.2′, B4, B5, B6

**C2.2′.**
- Step 1: 1_{(u₁,u₂)} = 0 on |Re ζ| ≤ T/4, so B3.2(ii) gives |φ̂Ξ_E| ≤ CL₀T^{C₀}e^{−σ″T/4} there; elsewhere φ̂ decays. B3.3 then gives O(T^{−N}(log T)^{C₀J_s}).
- Step 2: the near/far split of φ̂ on L²_s(∂S) is legitimate (the pieces need not be holomorphic, as review_r8 noted). ‖φ̂_near/h_cl‖_{mult} ≤ Ce^{−0.478μT + μA} by M1, and ‖h_clG′_s(Ξ_EU)‖ ≤ CL₀T^{C₀}e^{0.0143μT} by S5 and B3.3. The net is e^{−0.46μT}.
- Step 3: Π′_EAu = P′_s(Ξ_Eφ̂U).
- The hypotheses e^{μ(u_i)} ≤ T^{C₀} hold at averaged cuts (avg μ ≤ A_Nπα″ log T) and at grid heights (B6).
- Corollary C2.3, Lemma C5.1 and C5.3 step 6 follow for every zero set.

**B4.**
- Step 1: monotonicity in η by domain monotonicity.
- Step 2: for x ≠ 0 the modulus formula is jointly continuous, with denominators ≥ sinh²X > 0, and the difference vanishes at η = 0.
- Step 3: domination by −log tanh(π|x|/(4α″)) ≤ −log tanh(π|x|/6α) (Lemma 3.6a(b) in S″), which is integrable.
- Step 4: dominated convergence gives pointwise convergence and continuity in w, and Dini on [−α, α] makes it uniform.
- At w = ±α, G ≡ 0 because the two angles in the modulus formula coincide; I checked this.
- Cor. B4.1:
  - Q̂_c − q_c = inf Φ − inf Φ″ ∈ [0, sup_v(Φ − Φ″)], using Lemma O8 in S″ and inf f − inf g ≤ sup(f − g).
  - The far-zero tail per unit length is (log T)^{1−π/3α} = o(log T) with R = log log T.
  - The transfer to O2, O10, O12 and O13 works, since each is an average over a window or a good subset of it, followed by Markov.
- The fit D ≈ η₀(1.9 log(1/η₀) + 4.5) is within 2.6% on the table.

**B5.**
- Step 2: M″_V ≤ M_V + D by sup-subadditivity.
- m(δ) → 0 by the same Dini argument.
- Step 3: in the edge case a = ½ + α, a zero of S-depth ≤ δ has β − ½ ≤ δ or β ≥ ½ + 2α − δ. The latter are off-line, so (D) counts them as exceptional, and their contribution, πα″ each, is o(log T) on average.
- Step 4: Markov.
- So in the edge case Q̂_{c′} ≤ μ ≤ ε log T at some cut in [T, 2T], on every line c′. For ζ (Selberg Thm 1 [C]) and Dirichlet L-functions (Montgomery Thm 1 [C]) this is a genuinely new positive result.

**B6.**
- With u = iζ, ζ_ρ = γ − ib becomes u = b + iγ, so the grid segment {Re ζ = T k, |Im ζ| < α″} lies on a horizontal side Im u = T k, |Re u| < α″ ≤ X of `rectBoundary (−X) X (T k) (T (k+1))`. I read the definition: it includes both horizontal sides.
- ϑ̃ vanishes to at least full order at every zero of B″. Zeros of L in α < |Im ζ| < α″ are not in B″, which only helps.
- F3 division in H^∞(S″) gives |B″| ≥ |ϑ̃|, so e^{μ(Tk)} ≤ (Y_ω + |k| + 1)^n/c.

### 3.4 The repairs F1–F4 and U4

**F1.** I rechecked every number of §1.1:
- (9μT/Λ)²/3 = 0.0027;
- 0.9973·T/2 − 0.0027·7.5T = 0.4784T;
- 0.075²/3·7.5 = 0.0141;
- single-centred 0.997/4 = 0.249.

The upper bound log|h^Λ| ≤ μ|s| holds up to a factor sec²(μα/Λ) = 1 + O(T⁻²), which is negligible.

The remark that the referee's second repair (Λ ≥ μ(u₂ − u₁ + T)) is insufficient is **right**, even with the exact Λ tanh rather than S9(b)'s tanh(1)·min. With u₁ = T/2, y = T/4 and D = dT, the gain is T·[(d + 1)(tanh(¼/(d+1)) + tanh((¼ + d)/(d+1))) − d], which is −0.07T at d = 3 and −1.12T at d = 7.5. So review_r8's alternative cap fails for wide clusters at Λ = μ(u₂ − u₁ + T); its first repair (the uncapped weight) and the round's cubic bound with Λ = 100μT both work.

**F2.** The upper-bound wording is right, and frozen (a) and (c) choose clusters existentially (Frozen.lean:270–297, read). The summability count Σ_j(2^j)^{β₀−1}(log)^{C} < ∞ for β₀ < 1 is right.

**F3.** Step 1: S drops by at most C₀ over a step h going right. Step 2: adjacent intervals. Step 3: cells of length h/2 and Chebyshev. Step 4: covering. All correct; the conclusion is |E| ≪ T(log T)^{A+1−2k}(log log T)^kε^{−2k}.

**F4.** G₁(u) = Γ(½)⁻¹∫t^{−1/2}e^{−t}(4πt)^{−1/2}e^{−u²/4t}dt = K₀(|u|)/π [M for the K₀ integral], so the log at k = 0, β = 1 is real. β − 1 − k = 0 has no other solution with k ≥ 0, β < 2. In S12 the remainder carries |u|^{N+1−l}, l ≤ N, so |u| log(1/|u|) is harmless. The F4 entry of review_r8 was incomplete; round 9 is right.

**U4.** The Bell-polynomial bound |B^{(c)}| ≤ C_c(β + ρ₀⁻¹)^c, the kernel norms N_e ≲ η^{−e} and N′_e ≲ η^{−e−1/2}, and c + e ≤ m all check. The inequality 1 + β_T ≤ η⁻¹ needs η ≤ ½, which holds for large T.

### 3.5 Lemmas M1, M2, M3

**M1.**
- With λ = 2‖g‖_∞ + 4Σ_{1≤j≤J_s}‖g^{(j)}‖_∞ and h = g + λ, |h| ≥ λ − ‖g‖_∞ ≥ 4‖g^{(j)}‖_∞, so ε_j(h) ≤ ¼. Integrating |h′/h| ≤ ¼ gives |h(y′)/h(y)| ≤ e^{ε₁|y−y′|}.
- S12 (σ = s/2 ∈ (2m, 2m + 2], with 4m + 6 = 4⌈s/4⌉ + 2 = J_s) uses nothing else: it uses no holomorphy, no reality and no sign. I re-read round8 §3 to confirm.
- J^σhJ^{−σ} = h(1 + E(h)) and g = h − λ give the bound.

**M2.** J^σhJ^{−σ} = (1 + Ẽ(h))h, J^σh⁻¹J^{−σ} = h⁻¹(1 + E(h⁻¹)), and M̃_e commutes with J. The four-term expansion and the bound follow exactly.

**M3.**
- Re tanh(X + iY) = tanh X/(1 − sin²Y/cosh²X) ≤ tanh X + 2Y², so each capped factor costs at most 2(μα′)²/Λ.
- The real normaliser bracket is ≤ 0 and enters with a minus sign, so |r_Λ| ≤ 3 for Λ ≥ Λ₀(cluster).
- (log r_Λ)′ = Σμs′(sech² − 1) is bounded uniformly in Λ, and Cauchy estimates bound its higher derivatives, so M1 gives ‖r_Λ‖_{mult} ≤ C_s.
- The weak-limit step works: the family is bounded in H_s, a subsequence converges weakly, point evaluations in S are continuous on H_s ⊂ H², so the limit is h_∞G′_sf, and the norm is weakly lower semicontinuous.
- This settles review_r7 F6 at every s.

The coverage table's uses (S2 at non-even s; S6(a) M̃_e part; S6(b) ‖φ̂σ_R‖_{mult}, uniform in R because φ̂ decays faster than any power; ρ^{±1} on L²_s) are all covered by M1 and M2. The eight superseded [M] rows of the memory audit (P1-01, 18, 22, 23, 26, 37, 46, 68) are settled by proof, modulo S12, which was refereed in r8.

### 3.6 Errata

- **C_S.** The local text copy of arXiv:1208.5846v2 (not included): abstract, Table 1 and Theorem 1 read "|S(T)| ≤ 0.111 log T + 0.275 log log T + 2.450, for T ≥ e". Corollary 1 has the same constants plus 0.2/T₀. 0.112 does not occur.
- **α\*.** `r9_alphastar.py` re-run gives 14.355513 (0.111) and 13.969181 (0.112). My scipy version (`alphastar_indep.py`) gives 14.355513 and 13.969181, with β(14.35) = 0.99991471 and β(14.36) = 1.00006939. The closed-form bound gives only 11.52. "Every α < 14.35" is correct. "14.36" is the rounded value and "14.35" the truncation, as the round says.
- The strict-strip clause, the 0.1038 column and Prop O7 are handled as the memory audit recommends (P1-25, P1-02/41, P1-21/30/32/45).

### 3.7 Lean (read-only)

**U1.**
- `continuedCompletedHeckeL` (Ch06_LocalGlobal/Sec3.lean:270, `abbrev`) and `explicitFormulaCompletedHeckeL` (AppB_AnalyticNT/Sec4b.lean:8164, `def`) both have body `(completedHeckeL_exists_continuation χ).choose`.
- There is exactly one declaration of that name (Ch03_IdelicZeta/Sec2.lean:3724). Both files fix `{F} [Field F] [NumberField F]` in the same way, and U and U[F] are both `PontryaginDual (IdeleClassGroup (𝓞 F) F)`.
- Both files are `module` files with `@[expose] public noncomputable section`. In Sec4b the definition sits in the nested `section IdelicExplicitFormula` (8160), inside the exposed section.
- `Ch01_Introduction/Sec4.lean:6243` and `:6703` apply `explicitFormulaCompletedHeckeL_zero_re_mem χ` to hypotheses about `MeromorphicOn.divisor (continuedCompletedHeckeL χ) univ`.
- `.lake/build/lib/lean/RiemannMasullo/Ch01_Introduction/Sec4.olean` exists, built 2026-11-29 09:41, and the last commit touching that source is 2026-11-24 (`git status` shows no local change to it). That is strong evidence that the elaborator accepted the identification. I did not run Lean.
- The linking lemma is `rfl`. No `sorry` in the four (Z1) files, and none in their import closure (§2, U2).

**U3.**
- The statement at Sec3_TraceClass.lean:409 matches round 9 exactly: β, X with α < β < X; c > 0 and n; trivial or (non-trivial on norm-one classes and conductor ≤ A₀); Y ≥ 1; ϑ entire; (∗) `untop₀.toNat ≤ analyticOrderAt ϑ u` for every u; ‖ϑ‖ ≤ 1 for |Re u| ≤ X + 2; T k ∈ [2k, 2k + 1]; the lower bound on `rectBoundary`.
- `coshStripMult` (ClustersA:116) is `spectralStripMultiplicity α s b (order.untop₀.toNat)` ≤ the full order.
- `CoshStripZero` (ClustersA:108) and the frozen Z(χ) (Frozen.lean:169–170) are the same predicate.
- The #7871 line numbers are right: call at :871, `hrect_exists` at :913, `hpiece` at :947, choice at :977.

**U5.**
- `spectralSobolevDualEmbedding` (rm-7616@bd4089b8, Sec2.lean:566) is Λ ↦ T(Λ ∘ q). The private lemma after it proves the isometry onto the annihilator.
- `SpectralKernelSumsTendstoAlong` (Sec4b_ClusterGeometric.lean:82) is exactly the stated Tendsto over finite sets.
- The SVD argument is correct: the projective norm is at most Σσ_n‖Tλ_n‖‖g_n‖ = ‖Π_KA‖₁, and V* ⊗ W → Hom(V, W) is injective on algebraic tensors.
- The constant "2·rank" should be 2√2·rank if the max/cosh norm change is included. Immaterial.
- U5(ii) is confirmed: the frozen `CornerBound` asks for `T ω k ∈ Icc k (k + 1)` (Frozen.lean:209), while #7871 has [2k, 2k + 1].

### 3.8 Sources

Every row of round 9's §5 table agrees with `sources_SD.md` §0 and §2:
- ζ: Selberg Thm 6 p. 253 and Thm 1 p. 232; Montgomery Thm 1 with Q = 1; Trudgian Cor. 1; Palojärvi.
- Dirichlet: Fujii (V) p. 397 (1), (3), secondary; Montgomery Thm 1 (4)–(5), p. 346, primary; RvM from Fujii p. 399, Selberg (1.3) p. 283, Trudgian 1206.1844 Thm 1, Palojärvi.
- Hecke of degree n ≥ 2: no (S); (D) only for δ > ½ − 1/(2n) (Hinz Satz A(b)).
- Abelian ζ_K: [M] factorisation.

The withdrawal of round 8's two Selberg-1946 citations matches `sources_SD.md` §1 and audit rows P2-02 and P2-04. The only difference is cosmetic: round 9 tags the Minkowski step [P], and `sources_SD.md` tags it [D].

### 3.9 Numerics

**Re-runs** (`referee/review_r9/run/`, compared with `diff`):

| script | result |
|---|---|
| `r9_alphastar.py` | identical |
| `r9_D.py` | identical (both parts) |
| `r9_xi.py` | identical (all 7 + 3 + 4 rows, the contour check to the last digit) |
| `r9_xi3.py` | identical |
| `r9_xi2.py` | the first two rows (δ = 0.2 and 10⁻³, fixed cuts) are identical. The rest did not finish within the 20-minute limit at load average 20–27 (the original run also hit the limit, after four rows) |
| `r9_xi2c.py` | identical (both rows) |

Every number quoted in round 9 §2.5 and §2.7 that comes from finished rows matches. I also checked the derived ratios: bound/true 1.9–2.7 (Table 1) and 2.6–3.3 (Table 2); decay ratio 0.12–0.17; 0.024–0.13 and 13–3700 in Remark 4.

**My independent test of B3** (`mine/b3_indep.py`, `mine/b3_indep_tail.py` → `out_b3_indep*.txt`).
- *Setting.* α = 1, s = 2, H_2 = W²_cosh. Cuts (−2.6, 2.4). 27 zeros, 7 in K.
- *Special zeros:*
  - P1 ∈ K: a **double** zero at depth δ, mid-cluster. It has 2 jets for δ > 0 and 1 jet at δ = 0.
  - P2 ∈ K: depth δ, at t₂ − 0.15.
  - Q1 ∉ K: depth δ, at t₂ + 0.20, on the other boundary side.
  - Q2 ∉ K: exactly on ∂S, at t₁ − 0.18.
- *Method.*
  - Ξ_K is computed in the vertical form by Gauss–Legendre quadrature (80 × 20 nodes per segment), shifting the path by ±0.08 near the cuts.
  - The true ‖Π′_K‖ is computed from the exact Gram matrix Γ = (∫x^{r+r′}e^{(ρ_q+ρ̄_p)x}/w), via the residue series for F(z) = ∫e^{izx}/(2cosh 2αx·(1 + x²)) (checked to 10⁻³⁰), with diagonal blocks by quadrature. The norm is ‖L⁻¹E_KL‖ with Γ = LL*, in mpmath at 60 and 45 digits; the 10⁻⁴ row agrees between the two precisions.
  - The rigorous comparison is ‖Π′_K‖_{H_2} ≤ ‖Ξ_K‖_{mult(H_2)} ≤ sup_{∂S}|Ξ_K| + sup_{∂S}|Ξ′_K|, both sups sampled.

η₀ = 0.3:

| δ | μ(t₁), μ(t₂) | sup_{\|Im\|≤α+η₀/2}\|Ξ_K\| | sup_{∂S}\|Ξ_K\| | sup_{∂S}\|Ξ′_K\| | sup\|Ξ\|/(L₀(1+e^{μ₁}+e^{μ₂})) | true ‖Π′_K‖_{H_2} | bound | ‖jet′(P1)‖_{H_2*} |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 3.241, 4.978 | 10.07 | 5.48 | 22.63 | 0.0350 | 14.956 | 28.10 | 0.94 |
| 0.1 | 3.215, 4.347 | 6.39 | 3.85 | 12.83 | 0.0370 | 8.103 | 16.69 | 1.97 |
| 0.03 | 3.205, 4.141 | 5.58 | 3.48 | 10.64 | 0.0376 | 6.299 | 14.12 | 3.91 |
| 10⁻² | 3.202, 4.083 | 5.37 | 3.39 | 10.13 | 0.0378 | 5.737 | 13.53 | 6.97 |
| 10⁻³ | 3.201, 4.057 | 5.29 | 3.35 | 9.92 | 0.0379 | 5.397 | 13.27 | 22.3 |
| 10⁻⁴ | 3.201, 4.054 | 5.28 | 3.35 | 9.89 | 0.0379 | 5.338 | 13.24 | 70.7 |
| 10⁻⁶ | 3.201, 4.054 | 5.28 | 3.35 | 9.89 | 0.0379 | 5.327 | 13.24 | 707 |
| 0 (on ∂S) | 3.201, 4.054 | 5.28 | 3.35 | 9.89 | 0.0379 | 5.327 (27 jets) | 13.24 | — (jet not admissible) |

Other checks, in every row:
- interpolation: |Ξ′_K(ζ_{P1})| ≤ 1.2·10⁻¹⁵ (Ξ − 1 vanishes to second order at the double zero, also on ∂S);
- the two shifted-path continuations across the cuts agree to ≤ 10⁻¹⁴.

η₀ = 0.15 (same configuration; the true norm does not depend on η₀):

| δ | 0.3 | 0.1 | 0.03 | 10⁻² | 10⁻³ | 10⁻⁴ | 10⁻⁶ | 0 |
|---|---|---|---|---|---|---|---|---|
| μ(t₁), μ(t₂) | 2.53, 4.09 | 2.51, 3.44 | 2.50, 3.23 | 2.50, 3.17 | 2.50, 3.14 | 2.50, 3.14 | 2.50, 3.14 | 2.50, 3.14 |
| sup_{∂S}\|Ξ\| + sup_{∂S}\|Ξ′\| | 31.13 | 18.55 | 15.09 | 14.11 | 13.67 | 13.63 | 13.62 | 13.62 |
| ratio sup\|Ξ\|/(L₀ bracket) | 0.0464 | 0.0457 | 0.0457 | 0.0456 | 0.0456 | 0.0456 | 0.0456 | 0.0456 |

Halving η₀ lowers μ, as domain monotonicity predicts, and raises sup|Ξ′| relative to sup|Ξ|, as the Cauchy factor predicts. The bound still exceeds the true norm in every row (13.62 ≥ 5.33 at δ = 0).

*Reading.*
- **Nothing blows up as δ → 0.** μ(t_i), the sups of Ξ_K and Ξ′_K, the B3 bracket and the true norm all converge, and δ = 0 is the continuous limit. The true norm with 28 jets at δ = 10⁻⁶ (5.3272) agrees with the 27-jet norm at δ = 0 (5.3269), although the double zero loses a jet in the limit.
- At the same time the derivative jet of the double zero inside the cluster has (W²)*-norm growing exactly like δ^{−1/2} (0.94 → 707). So the configuration is genuinely singular, and continuity (Corollary 7.1′, hypothesis (M)) is not available; yet ‖Π′_K‖ stays bounded, as B3(a) says.
- The rigorous bound holds in every row, within a factor 1.9–2.5.
- The ratio sup|Ξ|/(L₀ bracket) is constant to three digits (0.035–0.038), which is B3.2(i)'s form.

---

## 4. Probabilities

The round's arithmetic is right: 0.059 and 0.100 before its own discount, reported as 0.055 and 0.09.

Factor by factor:
- **C2** to **0.88**. C2.2′ checked; F1 holds with the finite cap.
- **C5** **0.82**, as the round has it. U3 and U5 are checked against the sources. (a1)–(a3) still need restating (U3), and the spacing-2 grid is a real interface point.
- **Gap S** to **0.87**. B3(b), (c) are checked at every s, and S11 with Lemma C_{2m} is an independent route for α > |c| + ½.
- **(H_s)** **0.97**, unchanged (S12 refereed; M1–M3 checked).
- **Gap B** to **0.88**. Theorem B3 holds as stated, with only the cosmetic F1 and the constant-factor F2. The residual risk is in the inputs it shares with everything else (S5/S12 at non-even s, the model identification), plus U5. Gap B is now cut selection for Q̂, which B4.1 transfers to Gap O with an o(1) loss.
- **Gap O (row)** **0.5**, unchanged. B5 closes the edge case for ζ and Dirichlet given (D) [C]. Degree ≥ 2 has neither (S) nor (D) near ½, and U6 (near-edge a ≠ ½, large dα) is open.
- **Formalisation** **0.37 / 0.33**, unchanged.

| scope | product | mine | round 9 |
|---|---|---|---|
| **Row as stated** | 0.75·0.85·0.88·0.82·0.5·(0.87·0.97·0.88)·0.37 | **≈ 0.06** (range 0.045–0.075) | ≈ 0.055 |
| **Instances α < 2/d** | 0.75·0.85·0.88·0.82·0.95·0.743·0.33 | **≈ 0.10** (range 0.075–0.13) | ≈ 0.09 |

These are modelled judgements, not results.

---

## 5. Short summary

- **Theorem B3 holds.**
  - Ξ_K, the S″-idempotent built from the S″-Blaschke product and its two vertical cut integrals, is holomorphic on S″ and interpolates 1 on K and 0 off K with full multiplicity, boundary zeros of S included.
  - It is bounded on S_{α+η₀/2} by 1 + CL₀(e^{μ(t₁)} + e^{μ(t₂)}).
  - Hence Π′^{(s)}_K = P′_s∘(multiplication by Ξ_K), with ‖Π′^{(s)}_K‖ ≤ C_sη₀^{−J_s}L₀(1 + e^{μ(t₁)} + e^{μ(t₂)}) for every zero set.
  - The depths δ_p never enter: B3 transports jets by multiplication by a function analytic at scale η₀ and never forms the S-Szegő kernel at ζ_p, which is the object Prop B1 penalises.
  - The line bound (b) and the tail (c) hold, (b) after a constant-factor cap repair (F2).
- **Also holds:** C2.2′, B4 (D(η₀) → 0, reproduced), B5 (edge case from (D) alone), B6, the repairs F1–F4 and U4, Lemmas M1–M3, the errata (C_S = 0.111, α\* = 14.3555), U1 (the `rfl` link; a built olean already uses it), U3, U5 and the source table.
- **Failures, all minor.**
  - F1: "only the uncapped weight works" is wrong; a cap ≳ (μ(t₂ − t₁ + W))^{3/2} also works.
  - F2: the cap 2|Φ̃| needs a floor of 1.
  - F3: fringe width 3 versus 3/2.
- **Unclear.**
  - U1: the order-form (Z1) lemma is not compiled.
  - U2: the axiom closure of main's ϑ-theorem (its imports include four private `sorry`s).
  - U3: (a1′)–(a3′) are shapes only.
  - U4: (S) for Dirichlet is secondary.
  - U5: constants at non-even s are unevaluated.
- **Numerics.** Every re-run is identical where it finished; `r9_xi2` finished 2 of its 4 printed rows under load. My independent test (a double zero inside the cluster at depth δ → 0, edge zeros at depth δ, a boundary zero, and an exact Gram matrix) confirms B3: everything converges as δ → 0 while the double zero's derivative jet blows up like δ^{−1/2}.
- **Gap B** is reduced to cut selection for Q̂_c, i.e. to Gap O, as round 9 claims.
- **My probabilities.** Row ≈ 0.06, instances α < 2/d ≈ 0.10.
