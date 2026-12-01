# Referee report on BS22 (symmetric-pass cuts at a = ½)

Adversarial referee, 1 December 2026. I read `docs/round10_symmetric_pass.md` (512 lines) in full, its scripts and outputs, and the background it rests on: `writeup.md` §1–3 and §5 (F0–F4, Theorems 3.2 and 3.4, Prop 3.7, Prop 3.8, the factorisation of §5.2, Theorem 5.7), `round9.md` §1.2 and §2–5 (B3.1–B3.3, Theorem B3, C2.2′, B4, B5, B6, U3, U5, the status table), `review_r9.md` in full, `round7.md` §2.1 and §2.4 (Lemma S9, the three-region bookkeeping §2.4a), `round8.md` §1.3–1.4 (Lemma C5.1, Theorem C5.3), and `ideas2.md` BS22–BS27 (not included).

**Markers.** [C] checked by me, line by line or in the source named. [M] from memory. [N] numerical, script named.

**What I ran.** All under `nice -n 10 python3 -I`, at most two processes, each under 20 minutes, at load average 16–30 on 4 cores. Work files are in `referee/review_r10/`.
- `referee/review_r10/run/`: unchanged copies of BS22's `num/r10_pot.py`, `num/r10_dip_adversary.py`, `num/r10_dip_refine.py`, re-run at L = 240 and L = 480.
- `referee/review_r10/mine/wg_indep.py`: my own code for the well + guard family. It imports nothing from BS22. It evaluates the strip Green function through complex exponentials, a different code path from BS22's squared-modulus formula. The two agree to 1.7·10⁻¹³ at test points. The script refines the vertical supremum by golden section, and computes the curved drop by a Dijkstra minimax path.

**Repository.** `rm-7406f`, read with `git grep`, `grep` and `sed` only. HEAD is now `d2bcdae5`, one commit after the `f95c2c52` that BS22 read. That commit touches none of the files cited below. No Lean was run. No web access. I met no material on any 2026 proof of RH, GRH or ERH.

---

## 0. Verdict table

| # | claim (BS22 section) | verdict |
|---|---|---|
| 1 | Lemma 2.1: at a = ½, Λ̄ = Λ with multiplicities, boundary zeros included, so U″ and U are symmetric under ζ ↦ ζ̄ (§2) | **holds** [C] |
| 2 | Lean form of (Z2): private `introTrace_single_character_reflected_order` at `Ch01_Introduction/Sec4.lean:11547` | **holds** [C]. Statement and line as cited. A public wrapper is needed, as BS22 says |
| 3 | Lemma P: 0 ≤ U″(x) − U(x) ≤ C(α)Aη₀ log(3 + \|x\|) on the evaluation line (§3) | **holds** [C] |
| 4 | Theorem SP, Step 3: barrier, maximum modulus on the component C of {U″ + h < λ}, a boundary point q with h(q) < λ | **holds** [C] |
| 5 | Theorem SP, Step 4: reflection gives a second boundary point on the other line | **holds** [C] |
| 6 | Theorem SP, Steps 2 and 5: coarea and Sard choice of λ, the crossing in C̄, bounds (i)–(iv), piecewise analytic | **holds**, after a one-line repair of the justification in Step 5.1 (**F1**) |
| 7 | Theorem SP, Step 6: I₀, I₁ ≤ C(α)[A(X + 3)log(3 + \|p\| + X) + (X + 1)Λ_p] = O(A·X·log T) under (N) | **holds** [C] |
| 8 | The [M] facts of Theorem SP (maximum modulus, Sard, coarea, Jordan, connected boundaries, arcs in paths) | **each is used in a form that is true** [M] |
| 9 | Row 3′: the four repairs of the scout's sketch | **holds** [C] |
| 10 | Corollary 5.1: curved drop Q̂₀(Γ) = O(log log T), e^{Q̂₀} ≤ C(log T)^{4κα″/πα}, 4κα″/πα ≤ 0.225 | **holds** [C] |
| 11 | The drop Q̂(Γ) = sup_Γ[Φ̃(Re w) + U″(w)] is what B3′(b′), Theorem 5.7′ and C5.3′ consume | **holds** [C]. B3′(b′) also carries e^{(κ/α)X}, so the factor that enters is ≤ C(log T)^{0.45}. Still polylog |
| 12 | "Exponent 0 for every d, α > 0, s > 1" | **holds** [C], given B3′ (rows 13–18) and round 9's C5 port |
| 13 | B3′ step 1: Ξ_K holomorphic on S″ by local contour deformation, and interpolation (a′) | **holds** [C] |
| 14 | B3′ steps 3–5: kernel bound, sup bound with (1 + L/η₀), decay from the shadow | **holds**. Step 5 is stated only when ζ is far from both shadows, while step 8 needs it per cut (**F2**, presentational) |
| 15 | B3′ step 6: the line bound through the weighted length W_{c′}(Γ) | **holds** [C]. The weighted length is what this step needs. The bound fails for a crossing with a segment on the line |
| 16 | B3′ step 8: three-region bookkeeping with reference heights x_i, factor ρ_i, Φ̃(x_i) + μ_i ≤ Q̂(Γ_i) + (κ/α)X_i | **holds** [C] |
| 17 | B3′ steps 7 and 9: (a′) and the tail (c′) | **holds** [C] |
| 18 | Remark 6.1: Ξ_K depends on the cut only through K and the endpoints | **holds** [C] |
| 19 | §6: the factorisation of writeup §5.2 does not depend on the cuts | **holds** [C] |
| 20 | Theorem 5.7′, window N = [x₁ − X₁ − W, x₂ + X₂ + W] | **holds** [C] |
| 21 | C2.2′ for curved and mixed cuts, and C5.3′ with curved fringes | **holds** [C], modulo the #7871 port as in round 9 |
| 22 | §6.4: (a1″)/(a2″) for fuzzy height clusters | **unclear** (**U1**). Legitimate as an existential intermediate statement. (a2″) is not written, and the frozen (a1), (a2) as stated stay unproved |
| 23 | Does the restatement change what #7406 asks? | **unclear** (**U2**). It leaves the cluster-form target unchanged. The Lean open statement of #7406 asks for more. The repository proves that at α > 0 that stronger form implies a zero-spacing bound which its docstring calls unknown |
| 24 | §7: every vertical cut fails in the well + guard family (q/L = 0.99, 1.48, 2.02·10⁻³ at L = 120, 240, 480) | **holds** [N], robust under every variation I tried (§6). The step to "fails for d ≳ 600" extrapolates beyond L = 480 and is [S] |
| 25 | §7: the scout's "drop ≈ 0 at argmin of the vertical maximum" is false in general | **holds** [N] |
| 26 | §8: the a = ½ rows of round 9's Gap O table close | **holds** at status [P], refereed here, for Gap O itself. The rows of the full theorem remain conditional on C0 (the port), the restated (a1″)/(a2″) (U1), uniformity over types (**U5**) and formalisation (**U3**, **U4**) |
| 27 | §8: Lean citations for (N) | **hold** [C] as line numbers and statements, with one correction (**U3**): the Hecke instantiation in `Sec4b` uses a private copy with a √t window, so the log window needs a new lemma |
| 28 | §9: one-sided pass (Prop 9.1) | **holds** [C] |
| 29 | §9: c-centred strip (Prop 9.2), \|a − ½\| ≤ c₁(α)/A | **holds as a sketch** [C for the structure]. The constant is not evaluated, as BS22 says |
| 30 | §10: re-runs and numerics | **reproduced** [N] where I re-ran (`dip_refine` at L = 240 and 480, identical). The numerics use κ = 0.15, outside the range κ ≤ 0.9αμ_w that B3 needs (**F3**). This is harmless for every conclusion |

**Count.** 3 failures, all minor (F1 and F2 presentational, F3 a parameter range in the numerics). 5 unclear points, none of them in the mathematics of B3′ or Theorem SP.

**Bottom line.** Gap O at a = ½ closes, for every α > 0, every s > 1 and every degree, with polylogarithmic cut bounds, from (Z2) and the upper count (N). B3′ and Theorem SP both hold. What remains for the a = ½ instances of the row is what round 9 already listed (the #7871 port C0, the C5 assembly with restated intermediate statements, the Sobolev cluster, formalisation), plus two points this report adds: uniformity over infinitely many types (U5) and the Lean cost of the regularity step of Theorem SP (U4).

---

## 1. Failures

### F1. Theorem SP, Step 5.1: the finiteness argument covers {u∘σ ≥ λ} only

BS22 shows that s ↦ u(σ(s)) takes the value λ finitely often, and concludes that σ⁻¹(ℂ ∖ C) is a finite union of closed intervals. A point σ(s) with u < λ can still lie outside C, in another component of {u < λ}. So the stated reason does not cover all of σ⁻¹(ℂ ∖ C).

**Repair.** σ⁻¹(C) is open in (−α″, α″). Each of its components is an open interval whose finite endpoints map into ∂C ∩ S″ ⊂ {u = λ}. That set of parameters is finite, so σ⁻¹(C) has finitely many components, and its complement in (−α″, α″) is a finite union of closed intervals (possibly points) with endpoints in ∂C. The rest of Step 5 goes through unchanged. [C]

### F2. B3′ step 5 is stated for both cuts at once

Step 5 assumes dist(Re ζ, [x_i − X_i, x_i + X_i]) ≥ η₀/2 for i = 1 **and** 2. Step 8 needs the decay of the Γ_{i′}-part alone, at points that may be close to Γ_i.

**Repair.** Each term B″I_i satisfies |B″(ζ)I_i(ζ)| ≤ C(L_i/η₀)e^{μ_i}e^{−σ″ dist(Re ζ, shadow_i)} whenever dist(Re ζ, shadow_i) ≥ η₀/2, and the disc-average bound of step 4 gives |Ξ_K(ζ)| ≤ 1 + CΣ_iρ_ie^{μ_i}e^{−σ″|Re ζ − x_i|} everywhere on S_{α+η₀/2}, since ∫_{Γ_i}e^{−σ″|Re w − Re ζ|}|dw| ≤ L_ie^{σ″X_i}e^{−σ″|Re ζ − x_i|}. These per-cut bounds are what the bookkeeping uses, and they follow from the same lines. [C]

### F3. The numerics use κ = 0.15, outside the range of B3(b)

B3(b) needs κ ≤ 0.9αμ_w with μ_w ≤ min(μ_s(α), σ″/4). BS22 §1 states this correctly. At s = 2, Lemma S9(d) (round 7 §2.1) gives μ_s(1) = μ₀(1) = 0.02, so at α = 1 the admissible range is κ ≤ 0.018. The scout's remark that κ′ = 0.15 "respects round 9's κ/α ≤ 0.9σ″/4" forgets μ_s. BS22's §10 uses κ = 0.15 throughout.

**Effect.** None on the conclusions.
- In §7 the vertical drop q(t) = Φ̃_κ(t) + sup_vU(t + iv) decreases in κ, so the failure of vertical cuts only gets worse at the admissible κ. [N] At L = 240, κ = 0.018 gives min_t q = 0.3610 against 0.3536 at κ = 0.15 (`referee/review_r10/mine/wg_indep_L240_a.out`).
- In Corollary 5.1 a smaller κ lowers the exponent 4κα″/πα (to about 0.023 at α = 1).
- Prop 3.7 needs D = (α/κ)(C₁A log(3 + 2T) + 1), which is still O(log T).

**Repair.** State the admissible κ in §10 and §7, or rerun at κ = 0.018.

---

## 2. Unclear points

### U1. (a1″) and (a2″) are shapes, and (a2″) is not written

- (a1″) as displayed is an existential statement: a partition of the zeros of each type into finite clusters with fuzzy height bounds and a local-norm bound. The cluster-form target (`research_poswidth/lean/PosWidthFrozen.lean:78`) and the frozen (a), (c) (`scope_7406_poswidth2/Frozen.lean:270`, `:297`) choose `K : PontryaginDual C₁ × ℤ → Finset Z(χ)` existentially, so curved clusters are admissible there. [C]
- The frozen (a1) `LocalNormBound` (`Frozen.lean:192–204`) quantifies **universally** over height-interval clusters between `IsRegularCut` cuts, for every β > 0. The frozen (a2) `CornerBound` (`:208–221`) is indexed by grid heights in [k, k + 1] and carries the factor (1 + λ_K). This route proves neither as stated. Round 9 already replaced them by (a1′)/(a2′), and BS22 replaces those again. That is a change of frozen intermediate statements, the coordinator's decision, as round 9 U3 already said. [C]
- (a2″) is announced as "(a2′) with the same partition and the corner bound of Theorem 5.7′". With curved clusters the cosh part is no longer a sum over #7871 unit clusters contained in the cluster. By C5.3′ it is Σ_{unit clusters in K′_j}b + (fringe F_j) − (fringe F_{j+1}), with curved fringes bounded through C2.2′. (a2″) must be written with these two fringe terms.
- **Repair.** Write (a2″) with explicit fringe terms, elaborate (a1″)/(a2″)/(a3″) against the frozen file, and have the coordinator accept the change. A cheaper variant is available in many cases: by Remark 6.1 the certificate need not be the cluster's boundary. Whenever the SP crossing does not separate two zeros of interleaved heights, its cluster is a height interval and the frozen-style height indexing survives with a curved certificate. In general it does separate them, so the fuzzy form is the safe one.

### U2. The scope of "what #7406 asks"

- In `rm-7406f` the open statement of #7406 is `spectralStripGeometricKernel_blocks_bddAbove` (`Ch10_TraceSpectral/Sec4b_Isolated.lean:1256`, `sorry`). It asks for a trace-norm bound on Σ_{z∈K} R_z over **arbitrary** finite sets K of zeros. [C]
- The same file proves `spectralStripGeometricKernel_blocks_bddAbove_pos_width_spacing` (docstring at `:1353`, commit `4c722f65` of 29 November). At α > 0 the open statement implies a bound |M′(z)| ≤ C|z′ − z| for a simple zero z and a nearby zero z′ of the same type, which its docstring says is not known. [C]
- `git grep` finds no cluster statements of Theorem 10.4.3.5(2) in `rm-7406f`: no `LocalNormBound`, `CornerBound`, `regularCuts`, `clusterLocalNorm` or `PosWidthFrozen`. The cluster form lives in internal files that are not included (`scope_7406_poswidth2/Frozen.lean`, `research_poswidth/lean/PosWidthFrozen.lean`), elaborated against `rm-7616`. [C]
- So BS22's restatement does not change the cluster-form target, which is what rounds 7–9 and BS22 attack. Neither BS22 nor round 9 delivers the Lean open statement as written. "Rows close" in BS22 §8 means the cluster form.
- **Repair.** Say this in §8 and §11.7, and let the coordinator confirm that the cluster form is the accepted reading of #7406 at positive width.

### U3. The log-window count for Hecke L-functions is a new lemma

- `sum_divisor_le_log_height_window` (`ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean:313`) is public and has the log form K(1 + log(1 + \|t\|)) for \|t\| ≥ T. [C]
- `explicitFormulaCompletedHeckeL_summable_divisor_div_sq` (`AppB_AnalyticNT/Sec4b.lean:9293`) does **not** use it. `Sec4b` does not import `VerticalStripZeros` (comment at `:8911`), and its private copy `explicitZeroCount_window_at_height` (`:9137`) has the weaker bound K(1 + \|t\|)^{1/2}. The private `explicitZeroCount_companion` (`:9253`), `explicitZeroCount_line_two` (`:9278`) and `finiteHeckeL_continuation_isBigO_rpow` (`AppB_AnalyticNT/Sec1.lean:2511`) are as cited. [C]
- So the hypotheses that the log lemma needs are all produced in `Sec4b`, and a new file importing both `Sec4b` and `VerticalStripZeros` can instantiate the log window. BS22's "a short lemma copying that proof" is right in substance. The proof to copy is the hypothesis-gathering part of `:9293`, with the public log lemma in place of the private √ copy. The companion and line-two lemmas are private, so they must be copied too. Low risk.

### U4. The Lean cost of Theorem SP is underestimated

BS22 adopts BS27's 0.6–1.2k lines for SP. BS27 sized a lemma with maximum modulus and path-connectedness only. The proof that BS22 needs also uses the coarea formula, Sard's theorem for ℝ² → ℝ, the boundary-connectedness of complementary components (unicoherence), the cross-cut form of the Jordan curve theorem, and the structure of compact analytic level sets. To my knowledge [M] Mathlib has none of the first four in the form used. The length and weighted-length bounds are not optional: ρ_i enters B3′(b′) linearly, so a crossing of length T^{c} would cost T^{c} in Gap O.

**Repair.** Re-estimate, or look for a discrete regularity argument: an adaptive grid near the zeros, with cell size comparable to the distance to the nearest zero, gives a polygonal crossing in {u ≤ λ + ε} whose length is polylog, because the excluded discs have radius ≥ T^{−C} and there are O(X log T) zeros in the window. I have not written this out [S].

### U5. Uniformity over types

Gap O is per type ω. The cluster-form target bounds trace norms of unions of clusters over **all** types (finite sets of (ω, k)). #7871 handles this with bounds b(ω, k) that decay in the conductor κ(χω) (round 9 U3(iii)). BS22's constants (A, T₀(α, κ, A, ε), e^{C(α)A}, the central cluster below T₀) are per type, and round 9's (a1′) already allows "C may depend on ω". The assembly over infinitely many types needs these constants to grow at most polynomially in the analytic conductor of χω, against the rapid decay of the test in the type. With (N) in the form Σm ≤ C log(q_ω(3 + \|x\|)), every bound in BS22 is polylogarithmic in q_ωT, so this is likely routine. It is not stated anywhere in rounds 7–9 or BS22. Not specific to BS22.

---

## 3. B3′, line by line

**Definition.** Ξ_K = 1_R − B″(I₂ − I₁), with I_i the Cauchy integral of k̃″(w − ζ)/B″(w) over Γ_i oriented upwards.

**Step 1 (holomorphy and interpolation).** [C]
- For ζ₀ interior to Γ_i, Γ_i avoids Λ, so f = 1/B″ is holomorphic on a disc D₀. For piecewise C¹ arcs whose pieces have non-vanishing derivative, |γ(t) − ζ₀| is strictly monotone on each side of t₀ near t₀, so small discs meet Γ_i in one sub-arc that splits them into two parts. This holds at corners. Level arcs at regular values and segments have non-vanishing derivative, so the SP crossings qualify.
- The loop Γ_i − Γ′ runs up along Γ_i and down along the right arc of ∂D₀, i.e. clockwise round the right part. The residue of k̃″(w − ζ)f(w) at w = ζ is f(ζ). So I_{Γ_i} = I_{Γ′} − f·1_{right}, and left value minus right value is f = 1/B″, as in round 9's Plemelj step.
- 1_R = 1_{right(Γ₁)} − 1_{right(Γ₂)} jumps by +1 (left minus right) across Γ₂ and by −1 across Γ₁. −B″I₂ jumps by −1 and +B″I₁ by +1. On D₀ ∖ Γ₂ one gets Ξ_K = 1 − B″I₂′ + B″I₁, which is holomorphic on D₀. The same holds at Γ₁.
- Near a zero, 1_R is locally constant (1 iff ρ ∈ K) and I_i is holomorphic. So Ξ_K − 1 or Ξ_K vanishes to order m(ρ), boundary zeros of S included (they are interior points of S″).
- [N, read] `num/r10_curved_xi.out`: the Γ₂-part changes by 0.637 at normal offset 10⁻³ and by 0.0637 at 10⁻⁴, linear in the offset, while the indicator alone jumps by 1. That is continuity.

**Step 3 (kernel).** |k̃″(u)| ≤ C(α)(1 + 1/|u|)e^{−σ″|Re u|} for |Im u| < 2α″ + 3η₀/4. The only zero of sinh(σ″u) with |Im u| < 4α″ is u = 0. [C]

**Step 4 (sup).** |Ξ_K| is subharmonic, the disc D(ζ, η₀/4) stays in |Im| ≤ α + 3η₀/4, and avg_D|w − ζ′|⁻¹ ≤ 2/(η₀/4) = 8/η₀ (largest at the centre). The e^{−σ″|Re(w − ζ′)|} factor changes by at most e^{σ″η₀/4} over D. With |B″| ≤ 1 and |1/B″| ≤ e^{μ_i} on Γ_i this gives the stated bound, and also the decaying form used in F2. [C]

**Step 5 (decay).** Correct, with F2's per-cut form. [C]

**Step 6 (line bound).** [C]
- |B″(y + ic′)/B″(w)| ≤ e^{Φ″_{c′}(y) + U″(w)} ≤ e^{Φ_{c′}(y) + U″(w)}, using Φ″ ≤ Φ on S (round 9 §2.2). Then Φ_{c′}(y) ≤ Φ̃(t) + (κ/α)|y − t| for every t, by the definition of Φ̃. With t = Re w this gives e^{Q̂_{c′}(Γ_i)}e^{(κ/α)|y − Re w|}.
- Minkowski in L²(dy) and dist(y, shadow) ≤ |y − Re w| give the weight e^{(κ/α + σ″/2)|x|} ≤ e^{(3/4)σ″|x|}, since κ/α ≤ σ″/4.
- ∫e^{(3/2)σ″|x|}σ″²(sinh²(σ″x) + sin²(σ″v))⁻¹dx converges at infinity (integrand ≍ e^{−σ″|x|/2}) and is ≍ π/|v| near x = 0. So the L² norm is ≤ C(1 + |v|^{−1/2}) for 0 < |v| < 2α″, and integrating over Γ_i gives C(L_i + W_{c′}(Γ_i)).
- If W_{c′}(Γ_i) < ∞ then H¹(Γ_i ∩ {Im = c′}) = 0, so the pointwise representation holds for a.e. y. BS22's remark that a curve running along the line would destroy the bound is right. F_i is then infinite on that segment. The weighted length (iv) of Theorem SP is exactly what is needed.
- At a = ½ the evaluation line is c′ = 0, which is the line (iv) controls. For a ≠ ½ (§9) the c-centred version of (iv) is needed, and Theorem SP in S_c supplies it after a translation.

**Step 8 (three regions).** [C]
- I redid round 7 §2.4a and round 9's version with x_i in place of t_i. The Γ_{i′}-part is bounded by Cρ_{i′}e^{μ_{i′}}e^{−σ″|Re ζ − x_{i′}|} on all of S_{α+η₀/2} (F2), with the shadow factor absorbed in ρ_{i′} ⊇ e^{σ″X_{i′}}. The three exponents are those of round 9.
  - Beyond x_{i′} the exponent is ≤ −σD/4.
  - Between x_m and x_{i′} its maximum is (μ_w − σ″)D/2 ≤ −σ″D/4, as review_r9 also found.
  - On x_i's side it is ≤ −σ″D/4.
- The middle term 1_R − 1_{(x₁,x₂)}∘Re vanishes outside the two shadow bands, because {Re ζ > x₁ + X₁} ∩ S″ is connected, misses Γ₁ and contains points far to the right, so it lies in right(Γ₁). On the bands it is ≤ 1 ≤ e^{σ″X_{i′}}e^{−σ″|Re ζ − x_{i′}|}. So it enters the bookkeeping with the same exponents and no e^{μ}.
- The bracket e^{Φ_{c′}(y)}/|h_i(y + ic′)| ≤ e^{½}e^{Φ̃(x_i)} uses only the envelope at the real number x_i and the cap max(1, 2|Φ̃(x_i)|). It holds verbatim.
- Φ̃(x_i) + μ_i ≤ Q̂_{c′}(Γ_i) + (κ/α)X_i: take w* ∈ Γ_i with U″(w*) = μ_i (Γ_i is compact and U″ is continuous on it). Then Φ̃(x_i) ≤ Φ̃(Re w*) + (κ/α)X_i, because Φ̃ is κ/α-Lipschitz. Correct.
- The cross term uses Φ̃(x_i) ≤ Φ̃(x_{i′}) + (κ/α)D ≤ Φ̃(x_{i′}) + σ″D/4, as in round 9.

**Step 9 (tail).** Outside the hull [x₁ − X₁, x₂ + X₂], 1_R = 0 on the line. The Ξ_KU part decays by step 6 with e^{−σ″W/2}, and Q̂ ≤ μ since Φ̃ ≤ 0. The G′_s part uses the uncapped two-centred weight (or review_r9's finite cap). Inside the shadow bands |h_cl| ≤ e^{2μ_wX} ≤ e^{σ″X/2}, which ρ absorbs. [C]

**Verdict.** B3′ holds, with F2 as a presentational repair. Every estimate of round 9's B3 survives the change from vertical to curved cuts with the factor ρ_i = (1 + L_i/η₀ + W_{c′}(Γ_i))e^{2σ″X_i}. For a vertical cut ρ ≍ 1/η₀, as BS22 says.

---

## 4. Theorem SP

**Step 0.** The poles of b″_m lie at height −Im ζ_m ± 2α″, so at |height| ≥ α″ + η₀. B″ is holomorphic on S‴ = {|Im| < α″ + η₀}, U″ = 0 on ∂S″, and U″ extends across ∂S″ by odd Schwarz reflection. [C]

**Step 1.** cosh(a + ib) = cosh a cos b + i sinh a sin b, so h = ε cosh(π(x − p)/4α″)cos(πv/4α″) ≥ (ε/√2)cosh(π(x − p)/4α″) on S̄″. B̃ = B″e^{−ε cosh(π(· − p)/4α″)} has |B̃| = e^{−u}. h is even in v. [C]

**Step 2 (coarea and Sard).** On the interval [U″(p) + 2ε, U″(p) + 3ε], {ū = s} = {u = s} ∩ Ω. The coarea formula for the locally Lipschitz ū (on an exhaustion) gives ∫ H¹({u = s} ∩ Ω)ds ≤ I₀, and the same with the weight. Markov gives two bad sets of measure ≤ ε/4 each, and Sard removes a null set. So a good regular value λ exists. [C, with M for coarea and Sard]

**Step 3 (maximum modulus).** [C]
- U″ ≥ 0, so C ⊂ {h < λ} ⊂ {|x − p| < X}, and C is bounded.
- On ∂C ∩ S″, u ≥ λ.
- If every q ∈ C̄ ∩ ∂S″ had h(q) ≥ λ, then |B̃| ≤ e^{−λ} on all of ∂C, and maximum modulus on the bounded open set C (B̃ continuous on C̄ ⊂ S‴) would give |B̃(p)| ≤ e^{−λ}. But |B̃(p)| = e^{−U″(p) − ε} > e^{−λ}. So some q ∈ C̄ ∩ ∂S″ has h(q) < λ.
- At q, u = h < λ, so a half-disc N_q lies in {u < λ}. It is connected and meets C, so N_q ⊂ C.
- The scout's sketch had a gap here. Maximum modulus alone gives a point of C̄ on ∂S″, and only the hypothesis "h ≥ λ on ∂C ∩ ∂S″" in the contradiction makes that point one with u < λ. BS22's repair (c) is right.

**Step 4 (reflection).** ι(C) is a component of {u < λ} containing ι(p) = p, so ι(C) = C, and q̄ ∈ C̄ lies on the other line with N_{q̄} ⊂ C. This needs U″(ζ̄) = U″(ζ) on all of S″, which holds because B″ runs over all of Λ ⊂ S̄ with full multiplicity, and Lemma 2.1 gives Λ̄ = Λ including boundary zeros (b ↦ −b preserves |b| ≤ α). [C]
- At a ≠ ½ this is exactly the step that fails (BS22 §9). Correct.

**Step 5 (the crossing).** [C, with F1]
- 5.2: ∂E ⊂ ∂C (if x ∈ ∂E were not in ∂C, a connected neighbourhood of x would lie in Ĉ ∖ C and hence in E). Boundaries of distinct E are disjoint since ∂E ⊂ E. Connectedness of ∂E is the unicoherence fact [M].
- 5.3: C̄ ∩ ∂S″ is exactly the two closed segments where h ≤ λ. The open segment where h < λ has a strip neighbourhood inside {u < λ}, which is connected, and that strip contains N_q, so it lies in C. Points with h > λ have u > λ nearby. So ∂C ∩ ∂S″ has length ≤ 4X.
- 5.4: the level set meets ∂S″ transversally, since ∂_xu = ∂_xh ≠ 0 there (U″ ≡ 0 along the line). A level-curve component meets ∂C either entirely or not at all (the {u < λ} side is locally connected along a regular curve). So ∂C is a finite graph of analytic arcs and two segments, and ∂E is a union of whole edges.
- 5.5–5.6: the replacement and truncation are correct. A path-connected Hausdorff space is arc-connected [M], and an arc in a finite graph is a finite union of edges.
- 5.7: on Γ ∩ S″ ⊂ C̄, U″ ≤ u − h ≤ λ ≤ U″(p) + 3ε. The weighted length of σ is ∫_{−α″}^{α″}|s|^{−1/2}ds = 4√α″, and that of the two segments is ≤ 4X/√α″.

**Step 6 (I₀, I₁).** [C]
- |∇_ζG″(ζ, w)| = σ″|coth(σ″(ζ − w)) − tanh(σ″(ζ − w̄))|. The integral over R of the near part is bounded independently of η₀: the pole of tanh is at the reflected point w* at distance ≥ η₀ outside S̄″, and |ζ − w*|⁻¹ is locally integrable in two dimensions.
- With the weight |Im ζ|^{−1/2}, the one-variable rearrangement in v (for fixed x) shows that the worst case is Im w = 0, where ∫_{D(w,1)}|v|^{−1/2}|ζ − w|⁻¹dA = ∫r^{−1/2}dr·∫|sin θ|^{−1/2}dθ < ∞. On-axis zeros, which occur at a = ½, are covered.
- |∇h| ≤ (πε/4α″)cosh(π(x − p)/4α″) ≤ (π/4α″)√2Λ_pe^{π/4α″} on R.
- So I₀, I₁ ≤ C(α)[A(X + 3)log(3 + |p| + X) + (X + 1)Λ_p], and with Λ_p = O(A log T) this is O(A·X·log T) for X ≥ 1.

**The [M] facts.**

| fact | form used | true? |
|---|---|---|
| maximum modulus | f holomorphic on a bounded open set, continuous on its closure: max over the closure is attained on the boundary | yes [M] |
| Sard | critical values of a C² (here real-analytic) function on an open subset of ℝ² have measure zero | yes [M] (C^k with k ≥ n − m + 1 = 2) |
| coarea | ∫_Ω g\|∇f\| = ∫∫_{f=s}g dH¹ ds for locally Lipschitz f and Borel g ≥ 0 | yes [M] (Federer 3.2.12, Evans–Gariepy) |
| Jordan curve | a cross-cut of S″ splits it into exactly two components | yes [M] (θ-curve theorem after a conformal map to the disc) |
| connected boundaries | each component of Ĉ ∖ C has connected boundary when C is a domain | yes [M] (unicoherence of the sphere) |
| arcs in paths | the image of a path contains an arc between its endpoints | yes [M] (path-connected Hausdorff spaces are arc-connected) |

**Verdict.** Theorem SP holds, with F1's one-line repair. The numerics agree. [N, `num/r10_sp_geometry.out`, read] the component reaches both lines with half-width just below X. [N, mine] at L = 240 the minimax crossing level equals the axis minimum to grid accuracy (π\* − A_min = 0.0000).

---

## 5. Corollary 5.1 and the exponent

- The contact property gives Φ̃(x) ≤ −U(p) + η + (κ/α)|x − p| for every x. On Γ, |Re w − p| ≤ X and U″(w) ≤ U″(p) + 3ε. So Q̂₀(Γ) ≤ [U″(p) − U(p)] + η + 3ε + (κ/α)X. [C]
- Lemma P with η₀ = 1/log T makes the first term ≤ C(α)A(1 + o(1)). X ≤ (4α″/π)log(2√2Λ_p/ε) with Λ_p = O(A log T). So e^{Q̂₀} ≤ C(α, A)(log T)^{4κα″/πα}. [C]
- κ/α ≤ 0.9μ_w ≤ 0.9σ″/4 = 0.9π/(16α″) gives 4κα″/πα ≤ 0.225. [C]
- The quantities B3′ consumes are ρ_ie^{(κ/α)X_i}e^{Q̂(Γ_i)} and ρ_ie^{μ_i}. Here e^{2σ″X} = (2√2Λ_p/ε)² = O((log T)²), L and W are O(log T·log log T), η₀⁻¹ = log T and e^{μ} ≤ T^{O(1)}. So ‖R_{c′}‖ is polylog and C2.2′ applies. [C]
- Theorem 5.7′ then gives a corner term ≲ (2^j)^{1/2}(2^j·j)^{1/2}(log 2^j)^C·2^{−2j}, which is summable. "Exponent 0 for every d, α > 0, s > 1" is right. [C]
- Location: Prop 3.7's proof ends within D of its starting interval, so choosing that interval inside [T + D + X̄, 2T − D − X̄] keeps Γ ⊂ [T, 2T] for T ≥ T₀. [C]

---

## 6. §7, the well + guard family [N]

**Re-runs from a copy** (`referee/review_r10/run/`):

| run | output | against BS22 |
|---|---|---|
| `dip_refine.py 240 0.4 0.5 3.2` | `rerun_dip_refine_L240.out` | identical: A_min 120.045, q 0.3544 at t = +0.066, q/L 0.00148 |
| `dip_refine.py 480 0.4 0.5 3.2` | `rerun_dip_refine_L480.out` | identical: A_min 241.459, q 0.9703 at t = −0.071, q/L 0.00202 |

**Independent code** (`referee/review_r10/mine/wg_indep.py`, outputs `wg_indep_L120.out`, `wg_indep_L240_a.out` to `_d.out`, `wg_indep_L480.out`):

| L | variant | best vertical drop min_t q | q/L | at t | curved drop | BS22's value |
|---|---|---|---|---|---|---|
| 120 | base (κ = 0.15, S″ = S) | 0.1187 | 0.00099 | −0.056 | 0.0000 | 0.1192 at −0.056 |
| 240 | base | 0.3536 | 0.00147 | +0.066 | 0.0000 | 0.3544 at +0.066 |
| 480 | base | 0.9703 | 0.00202 | −0.071 | not computed | 0.9703 at −0.071 |
| 240 | κ = 0.018 (the admissible range, F3) | 0.3610 | 0.00150 | +0.066 | 0.0000 | none |
| 240 | wide strip, η₀ = 0.05 (Q̂ with U″, envelope of U) | 8.4674 | 0.0353 | +0.067 | 8.1091 | none |
| 240 | guard spread into m distinct zeros at spacing 0.001 | 0.3573 | 0.00149 | +0.066 | not computed | none |
| 240 | on-line zeros jittered by ±0.3/n (seeded) | 0.3387 | 0.00141 | +0.066 | not computed | none |
| 240 | evaluation line c′ = 0.25 in place of 0 | 22.93 | 0.0956 | +0.066 | not computed | none |

In every row the axis minimum of U sits in the well (at x ≡ 0 mod 3), as BS22 checks. The curved drop is the Dijkstra minimax of env(Re w) + U(w) over crossings in |x| ≤ 0.45, and π\* − A_min = 0.0000 in the rows where it was computed.

**Reading.**
- My code reproduces BS22's drops to 0.4% at L = 120 and 240 and to four digits at L = 480. The small differences come from the finer t-grid and the golden-section refinement.
- The vertical-cut failure is robust. It survives the admissible κ = 0.018 (F3), a guard spread into distinct zeros, a random jitter of the on-line zeros, and a change of evaluation line (c′ = 0.25 makes it much worse).
- In the wide strip (η₀ = 0.05) both drops rise by the wide-strip price U″ − U ≈ 8.1 near the well. That is Lemma P's term, about πη₀ times the local density. The vertical excess over the curved drop stays 0.358, against 0.354 in the one-strip model.
- In the one-strip model the curved drop is 0 to grid accuracy in every case I computed, as Theorem SP predicts.
- What fails is the B3 **certificate** at every vertical cut. Nothing here bounds Π′_K from below. By Remark 6.1 the cluster of a curved crossing that does not separate interleaved heights is also a height-interval cluster. BS22's §7 is about certificates and says so in §6.4. The claim "no proof that straight cuts suffice for every d can exist from these inputs" is correct for proofs through the vertical B3 certificate.
- The step from q/L ≈ 0.0016–0.002 at L ≤ 480 to "fails for d ≳ 600" needs q/L at L = d log T, far beyond 480. q/L rises with L (0.00099, 0.00148, 0.00202), so the extrapolation is plausible, but it is [S], as BS22's own tags say.
- The scout's "q(t\*) ≈ 0 at argmin of the vertical maximum" fails in this family: q(t\*) = min q > 0 (BS22's scout-pipeline run, read, and the table above).

---

## 7. §8, the status table

| round 9 row | BS22's "now" | my verdict |
|---|---|---|
| Gap O, ζ, a = ½, RvM alone (O10, α < 14.35) | superseded, every α > 0 | **agree** [C] |
| Gap O, ζ, a = ½ | exponent 0 for every α, from (Z2) + (N) | **agree**, status [P], refereed here |
| Gap O, Dirichlet, a = ½ | closed for every α, (S) no longer on the path | **agree**, as Hecke characters over ℚ |
| Gap O, ζ_K abelian | closed per Hecke character | **agree** |
| Gap O, Hecke degree ≥ 2 | closed at a = ½ for every α and d | **agree**, subject to U5 |
| Gap O, Gap B range at a = ½ (α < ½) | closed | **agree** |
| Gap O, edge case \|a − ½\| = α | unchanged | **agree** |
| U6 (a ≠ ½) | open except \|a − ½\| ≤ c₁(α)/A | **agree**, the new strip is a sketch with unevaluated constant |
| Gap B | cut selection done at a = ½, B3′ replaces B3 | **agree**. B3′ is now refereed |
| formalisation | no classical input at a = ½, SP 0.6–1.2k lines, B3′ 2–4k | **partly**. "No classical input" is right. The SP estimate is too low (U4). The (N) instantiation is a new lemma (U3) |

So the Gap O rows at a = ½ close at status [P], refereed. The instances of the theorem at a = ½ then rest on C0 (#7871 port), C5 with (a1″)/(a2″)/(a3″) restated and accepted (U1), uniformity over types (U5), the Sobolev cluster (Gap S, (H_s), refereed in rounds 8–9), and formalisation. All of this is for the cluster form of #7406 (U2).

---

## 8. §9 (a ≠ ½)

- Prop 9.1 (one-sided pass) holds. Steps 1–3 and 5 of Theorem SP do not use the symmetry, and the replacement argument works for any path from a point of C to q. [C]
- Prop 9.2 holds as a sketch. Λ_c = Λ ∪ σ_c(Λ), with σ_c(ζ) = ζ̄ + 2ic, consists of zeros of the same L-function (b ↦ −2c − b is the critical-line reflection). Λ_c lies at S_c-depth ≥ η₀. U_c ≥ U″ on S″ by domain monotonicity, the c-centred barrier is σ_c-even, and the boundary masses are ≤ 2π(η₀ + 2|c|). The Poisson-kernel bound at height c with (α − |c|)⁻¹ and the bound for reflected zeros outside S̄ are plausible and only sketched. The constant C(α) is not evaluated, as BS22 says. [C for the structure]

---

## 9. Summary

- **B3′ holds.** Ξ_K with curved crossings is holomorphic on S″ and interpolates with full multiplicity. Every estimate of round 9's B3 survives with the factor ρ_i = (1 + L_i/η₀ + W_{c′}(Γ_i))e^{2σ″X_i}. The weighted length is what the line bound needs (step 6), and the three-region bookkeeping goes through with reference heights (step 8). One presentational repair (F2).
- **Theorem SP holds.** The barrier and maximum modulus give a boundary point with h < λ, the reflection uses (Z2) correctly (boundary zeros included), and the coarea choice gives a piecewise analytic crossing with bounds (i)–(iv). One justification needs a line more (F1). Every [M] fact is used in a true form.
- **Gap O at a = ½ closes** with e^{Q̂} ≤ C(log T)^{0.225}, exponent 0, for every d, α > 0, s > 1, from (Z2) and (N), given round 9's #7871 port for the assembly.
- **§7 holds** numerically and is robust. Vertical certificates fail in the well + guard family. The threshold d ≳ 600 is an extrapolation.
- **Open around it:** the restated (a1″)/(a2″) (U1), the scope of the cluster form against the Lean open statement (U2), the log-window lemma (U3), the Lean cost of SP's regularity (U4), uniformity over types (U5).
