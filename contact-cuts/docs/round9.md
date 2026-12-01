# Round 9: the round-8 repairs, a wide-strip interpolant for Gap B, the (Z1) link in Lean, the #7871 interfaces, and sources

**Issue #7406, row "clusters of zeros at strip width α > 0".** Round 9, 2026-12-01. This round follows `round8.md`, `review_r8.md` and `sources_SD.md`. The earlier documents are unchanged. References "Thm 3.4", … are to `writeup.md`; "S1–S12, O1–O14, C2.1–C5.3, B1–B2" are to rounds 6–8. New results are numbered B3–B5 and C2.2′.

**Markers.**
- [P]: proved here on paper.
- [N]: numerical only; the script is named.
- [S]: sketch; the gap is named.
- [M]: from memory.
- [C]: cited from a source read in this work. Here that means checked in `sources_SD.md` or by the round-8 referee; the exact place is named.

New scripts are in `num/` with the prefix `r9_`. No sources were fetched and no web access was used. Nothing from the November 2026 RH formalisation was used. The checkouts were read with `git grep`, `git show` and `sed` only. No Lean was run.

---

## 0. Results

| # | item | result | tag |
|---|---|---|---|
| F1 | Lemma C2.2, the localisation weight | Repaired with the two-centred weight at a finite cap Λ = 100μT and the bound tanh x ≥ x − x³/3. The cap is large enough that the weight is never saturated where it matters. On \|y\| ≤ T/4 the gain is e^{−0.46μT} for the χ_E piece and ≥ e^{−0.22μT} overall (§1.1). No cap limit is needed, so the repair holds at every s | [P] |
| F2 | Remark C5.2 | Reworded as an upper-bound argument. Frozen (a) and (c) choose clusters existentially and are unaffected. (a1) `LocalNormBound` and (a2) `CornerBound` are restated as (a1′) and (a2′), indexed by selected cuts. A new interface point: #7871's grid has T k ∈ [2k, 2k+1], not [k, k+1] (§1.2) | [P] (bounds); [S] (Lean shapes) |
| F3 | (S) from the fourth moment | Grid step redone one-sidedly. The bad set has measure ≪ T(log T)^{A+1−2k}(log log T)^kε^{−2k}. Windows (log T)^A are allowed for A < 2k − 1 (§1.3) | [P] given the moment bound |
| F4 | Lemma S12, kernel bound | \|G_β^{(k)}(u)\| ≤ C(1 + \|u\|^{β−1−k} + [k = 0, β = 1] log(2 + 1/\|u\|))e^{−\|u\|/2}. The β = 1 log case is also missing from the referee's version. The conclusion is unchanged (§1.4) | [P] |
| U4 | Lemma C_{2m} (s > 2) | Written out: loss C(α, m, δ₀)η^{−m−1/2} (§1.5). It is superseded by Theorem B3, which needs no depth | [P], constants are explicit integrals |
| M | commutator and multiplier lemmas (memory audit) | Every use at non-even s is settled by proof: Lemma S12 (refereed r8) and two new lemmas. Lemma M1 bounds smooth multipliers on L²_s at every s > 0. Lemma M2 bounds the conjugated Poisson multiplier at every s. Eight [M] statements ("standard symbol calculus") are superseded, P1-18 and P1-23 included (§1.6) | [P] |
| E | errata (memory audit) | C_S = 0.111 (Trudgian Thm 1), so α\* = 14.3555, recomputed (round 7's 0.112 and 13.97 are wrong). The strict-strip clause is dropped. The 0.1038 column is dropped. Prop O7 rests on an unchecked crossing lemma and is out of the summary (§1.7) | [C], [N] |
| **B3** | **Gap B: the wide-strip idempotent** | For **every** zero set in the closed strip (boundary zeros and every depth included), Π′^{(s)}_K u = P′_s(Ξ_K U). Here Ξ_K is a bounded holomorphic function on the wider strip S″ = {\|Im\| < α + η₀}, equal to 1 on K and to 0 on Λ ∖ K with full multiplicity. It is built from the S″-Blaschke product and its two vertical cut integrals. Consequently: ‖Π′^{(s)}_K‖ ≤ Cη₀^{−J_s}L₀(1 + e^{μ(t₁)} + e^{μ(t₂)}); the line-c bound holds with the drop Q̂_c = Φ̃ − inf_vΦ″ in place of q_c; the order-s tail holds (§2.2–2.3) | [P] |
| C2.2′ | A kills localised cluster projections, for every zero set | ‖AΠ′^{(s)}_E‖, ‖Π′^{(s)}_E A‖ = O(T^{−N}) once e^{μ(u_i)} ≤ T^{C₀} and η₀ ≥ (log T)^{−C₀}. So Cor C2.3, Lemma C5.1 and C5.3 step 6 hold without depth (§2.4) | [P] |
| B4 | the price of the wide strip | D(η₀) := sup_w∫sup_v(G″ − G) → 0 (Dini), so every averaged-cut bound for q_c (Props O2, O10, O12, O13) holds for Q̂_c with an o(log T) loss once η₀ → 0. Numerically D(η₀) ≈ η₀(1.9 log(1/η₀) + 4.5) at α = 1 (§2.5) | [P]; rate [N] |
| B5 | the edge case \|a − ½\| = α | Given (D) and the upper count alone, there are cuts with Q̂ ≤ ε log T for every ε > 0, so exponent → 0. This covers ζ and Dirichlet L-functions, where (D) is checked [C] (§2.5) | [P] given (D) |
| B6 | grid heights of #7871 in S″ | F3 division in S″ with #7871's ϑ gives e^{μ(g)} ≤ (Y_ω + \|k\| + 1)^{n}/c, for every zero set (§2.5) | [P] |
| N | numerics | Ξ interpolates to 10⁻¹⁵. The residue and contour forms agree to 7·10⁻¹⁴. As the depth δ → 0 (δ = 0 included), sup\|Ξ\| and the true ‖Π_K‖_{W²_max} converge (69.2 and 101.3). The bound ‖Π_K‖ ≤ √2(sup\|Ξ\| + sup\|Ξ′\|) holds in every case. The vertical form Ξ_K − 1 stays at a constant fraction (0.02–0.17) of the decay envelope of B3.2(ii). The residue form is small in the middle of a wide cluster but sits up to 3700 times above Ξ_K − 1 there (§2.7) | [N] |
| U1 | (Z1) in Lean | `explicitFormulaCompletedHeckeL χ` and `continuedCompletedHeckeL χ` are both defined as `(completedHeckeL_exists_continuation χ).choose`, so they are **definitionally equal**. `Ch01_Introduction/Sec4.lean:6243` and `:6703` already use this silently. The linking lemma is `rfl`. The order-form statement the frozen file needs is written out, with its proof route through public lemmas (§3) | [P] by reading the definitions; not compiled |
| U3 | who builds ϑ | Main's `exists_uniform_heckeMultiplier_rectBoundary` (`Ch10_TraceSpectral/Sec3_TraceClass.lean:409`, no `sorry` in the file). ϑ vanishes to at least the **full** L-function order at every point, which is ≥ `coshStripMult` and is exactly the multiplicity B carries at interior zeros. So F3 division holds in S and in S″ (§4) | [P] from the source |
| U5 | C5.3 step 6 | Holds. `spectralSobolevDualEmbedding` is an isometry Λ ↦ T(Λ ∘ q). An SVD of Π_K A gives ‖Σ D(f_j ∘ A_q) ⊗ S x_j‖_π ≤ ‖Π_K A‖_{S₁(W)}, and absolute summability gives `SpectralKernelSumsTendstoAlong` (§4) | [P] given the definitions quoted |
| Src | sources | Per `sources_SD.md`. Round 8's two Selberg-1946 citations for Dirichlet L-functions are withdrawn. (D) for Dirichlet L-functions is Montgomery Thm 1 [C, primary]. (S) for Dirichlet L-functions is Fujii (V) quoting Fujii (I) [C, secondary] plus a Minkowski step [P]. Hecke L-functions of degree ≥ 2 have no (S) and no (D) near ½ (§5) | [C] |
| Prob | probabilities | Mine: row ≈ **0.055** (range 0.035–0.07), instances α < 2/d ≈ **0.09** (range 0.06–0.12). Referee r9 [revised after review r9]: row ≈ **0.06** (0.045–0.075), instances ≈ **0.10** (0.075–0.13) (§6) | judgement |

**Gap B verdict.**
- Gap B, as round 8 posed it ("an order-s cut correction that is not built from the s = 0 projection"), is **constructed (Theorem B3, [P])**, not refuted.
- The correction is Ξ_K U − χU, with Ξ_K the order-0 idempotent of a slightly wider strip. Every zero of the closed strip is at depth ≥ η₀ in the wider strip, so no derivative ever sees δ_p. Prop B1's δ_p^{−1/2} is replaced by η₀^{−J_s}, a polylog factor for η₀ ≥ (log T)^{−1}.
- What remains in the Gap B range is the **cut selection** for the modified drop Q̂_c, i.e. **Gap O**.
  - Q̂_c differs from q_c by o(log T) on average (B4).
  - In the edge case it is controlled by (D) alone (B5).
- So Gap B is no longer a separate obstruction. [revised after review r9] The round-9 referee checked Theorem B3 and found that it holds, with only the rewording F1 and the constant-factor cap repair F2.
- I found no counterexample, and Theorem B3 rules out one for the polynomial bound: at cuts with μ(t) ≤ C log T, which exist for every zero set satisfying the upper count, ‖Π′^{(s)}_K‖ ≤ T^{C′}.

---

## 1. The referee's repairs

### 1.1 F1: Lemma C2.2 with a non-saturating weight [repaired after review r8]

Lemma C2.2 is restated with step 3 replaced. Everything else in round 8's proof is unchanged.

**Step 3′ (localisation) [P].**
- *The weight.* For the two cluster ends u₁ < u₂ in [T/2, 8T] put
  h_cl := h^Λ_{μ,u₁}h^Λ_{μ,u₂}/h^Λ_{μ,u₁}(u₂),  Λ := 100μT,
  where h^Λ_{μ,u}(ζ) = exp(Λ tanh(μ s_u(ζ)/Λ)) and s_u(ζ) = ((ζ − u)² + A²)^{1/2} (Lemma S9). The cap is per factor. h_cl ∈ 𝔐, and its defect is that of Lemma S9 with 2μ in place of μ. So Theorem S5 applies with x ≤ 0.27 for 2μ ≤ μ₀(α), uniformly in Λ [P, S9(c), S11 step 6].
- *The modulus.* Write y := Re ζ, |Im ζ| ≤ α, and D(y) := dist(y, [u₁, u₂]). Three bounds are needed.
  - Upper: log|h^Λ_{μ,u}(ζ)| ≤ μ|s_u(ζ)| ≤ μ(|y − u| + α + A).
  - Lower: log|h^Λ_{μ,u}(ζ)| ≥ Λ tanh(μ|y − u|/Λ) ≥ μ|y − u|(1 − (μ|y − u|/Λ)²/3). This combines S9(b), first inequality, with tanh x ≥ x − x³/3 for x ≥ 0.
  - Normaliser: log h^Λ_{μ,u₁}(u₂) lies between μ(u₂ − u₁)(1 − (7.5/100)²/3) and μ(u₂ − u₁ + A), because u₂ − u₁ ≤ 7.5T and s_{u₁}(u₂) ∈ [u₂ − u₁, u₂ − u₁ + A].
- *Consequences.* Use |y − u₁| + |y − u₂| = (u₂ − u₁) + 2D(y).
  - On |y| ≤ T/4: here |y − u_i| ≤ 9T, so (μ|y − u_i|/Λ)²/3 ≤ 0.0027. Then
    log|h_cl| ≥ 0.9973·(u₂ − u₁ + 2D)μ − (u₂ − u₁ + A)μ ≥ 0.9973·μT/2 − 0.0203μT − μA ≥ 0.478μT − μA.
  - On [u₁, u₂] (D = 0): log|h_cl| ≤ 2μ(α + A) + 0.0019·7.5μT ≤ 2μ(α + A) + 0.0143μT.
  - Outside: log|h_cl| ≤ 2μD(y) + 2μ(α + A) + 0.0143μT.
- *The localisation inequality.* Since |χ_E| ≤ Ce^{−σD} and σ > 2μ, Theorem S5 gives
  ‖h_clG′_s(χ_EU)‖_{H_s} ≤ (1 − x)⁻¹‖h_clχ_EU‖_{H_s} ≤ Ce^{0.0143μT}‖u‖.
  - Here ‖h_clχ_E‖_{mult(H_s)} is bounded by Lemma B3.3 below. Its derivatives are controlled by S9(c), which is Λ-free.
- *The cut-correction pieces.* For ψ_iC_E use the single-centred weights h^Λ_{μ,u_i} with the same cap Λ = 100μT.
  - Lemma C₂ is unchanged by the cap, because |h^Λ| ≤ e^{O(μα)}|h^∞|.
  - On |y| ≤ T/4: log|h^Λ_{μ,u_i}| ≥ 0.997μT/4.

**Step 4, with the new numbers.** On |y| ≤ T/4 every piece carries a weight ≥ e^{0.24μT − μA}, while the pieces themselves are ≤ e^{0.0143μT}T^{C₁}‖u‖. So
‖φ̂_{near}·Π′_Eu‖ ≤ Ce^{−0.22μT}T^{C₁}‖u‖.
The far part is unchanged. The conclusion ‖AΠ′_E‖, ‖Π′_EA‖ ≤ C_NT^{−N} stands [P].

*Remarks.*
- Why this form. The referee's first repair, the uncapped weight with Fatou on the left and dominated convergence on the right, is fine at s ∈ 2ℕ. At non-integer s the H_s norm is non-local, and the right-hand limit needs an extra argument. Lemma M3 (§1.6) supplies it through the multiplier Lemma M1, so the uncapped repair also holds at every s. The finite cap used here avoids the limit altogether. [revised after review r9] For gains at logarithmic distances (Theorem B3(c)) a cap proportional to μT is not enough, because the capped normaliser then costs e^{cμ(u₂−u₁)} inside the cluster. A larger finite cap does work: the normaliser loss is ≤ (μs₀)³/(3Λ²) with s₀ = ((u₂ − u₁)² + A²)^{1/2}, so Λ ≥ (μ(u₂ − u₁ + W + A))^{3/2} + 1 keeps it ≤ ⅓ and keeps the gain 2μD(y) − O(1) out to distance W (review_r9 F1). Either that cap or the uncapped weight with Lemma M3 proves B3(c).
- The referee's second repair, a cap Λ ≥ μ(u₂ − u₁ + T), is not enough with S9(b)'s lower bound tanh(1)·min(μr, Λ): the factor tanh 1 = 0.76 loses 0.24μ(u₂ − u₁) ≤ 1.8μT, which exceeds the gain 0.5μT. The cubic bound tanh x ≥ x − x³/3 with Λ ≥ 100μT is what makes it work.
- §2.4 gives an independent proof (Lemma C2.2′) that needs neither the cut correction C_E nor depth.

### 1.2 F2: Remark C5.2, reworded [repaired after review r8]

**Remark C5.2′ (what this route does not prove).**
- *Setting.* Let F be a fringe: the zeros with heights between a good cut t and a #7871 grid height g, with |t − g| ≤ 3/2 [revised after review r9: one value throughout]. Consecutive #7871 heights T k ∈ [2k, 2k + 1] are 1 to 3 apart, so the nearest one is within 3/2 (U5(ii)).
- *The split.* By Lemma C2.1, B_F = G′AΠ′_F + (middle) + AGM_eΠ′_F. The first two terms are O(T^{−N}): Lemma C5.1 for the first, Cor C2.3 for the middle, now for every zero set by Lemma C2.2′.
- *The corner term.* The route gives only the **upper bound**
  ‖AGM_eΠ′_F‖_{S₁} ≲ (|F|(|t − g| + W))^{1/2}T^{−2}‖R_c(F)‖ + |F|T^{−4}  (Thm 5.7 at order s),
  with ‖R_c(F)‖ ≤ C(log T)^{C}(1 + e^{Q̂_c(t)} + e^{Q̂_c(g)}) (Thm B3(b)).
- *At the grid height.* The #7871 lower bound gives Q̂_c(g) ≤ μ(g) ≤ n log T + O(1) (§2.5, B6). So the corner term of a fringe is ≲ T^{n−2}(log T)^C.
- **No lower bound is proved.** It is not shown that the fringe corner term is large, only that this route does not show it to be small [P, for the upper bound].
- Round 8's "false in general" is **withdrawn**.

*Summability.* With two fringes per dyadic range, Σ_j T_j^{C−2} converges for C < 2. So the fringe corner terms are harmless whenever Q̂_c(g) ≤ (2 − ε)log T. Only the grid-indexed (a2), which needs a bound for **every** unit cluster, fails to sum for C ≥ 1.

**Scope in the frozen file** (`scope_7406_poswidth2/Frozen.lean`, read this round).
- **(a) and (c) are unaffected.**
  - `clusters_of_regularCuts` (line 270) and `spectralStripGeometricBlocks_clusters_bddAbove_of_pos_width_of_regularCuts` (line 297) conclude "∃ K : PontryaginDual C₁ × ℤ → Finset Z(χ)", disjoint and covering.
  - The clusters of Theorem C5.3, between selected cuts, are an admissible choice.
- **(a1) `LocalNormBound` (lines 192–204) must be restated.**
  - It asks, at `IsRegularCut` cuts and for **every** β > 0, for `clusterLocalNorm … K ≤ (|t₁| + |t₂|)^β`.
  - The route proves a bound at **selected** cuts, which are not `IsRegularCut` cuts, with an exponent β₀ fixed by Gap O:
    - d/4 + o(1) at a = ½ under (S);
    - o(1) at a = ½ under (S) + (D);
    - o(1) in the edge case under (D) (B5);
    - αd/2 + o(1) from the upper count alone (O2).
  - The restatement, with Lean names as in Frozen.lean [S: shape only, not elaborated]:
    ```
    /-- (a1′) Local norms at selected cuts, with exponent β₀. -/
    def LocalNormBoundAtCuts (β₀ : ℝ) : Prop :=
      ∃ χ, IsSpectralBasepointChoice χ ∧ ∀ x f, Bases(χ, x, f) → ∀ ω : PontryaginDual C₁,
        ∃ (t : ℤ → ℝ) (j₀ : ℕ) (C : ℝ), StrictMono t ∧
          (∀ j, ∀ z : Z(χ), z.val.1 = ω → z.val.2.2 ≠ t j) ∧
          (∀ j : ℕ, j₀ ≤ j → t j ∈ Icc (2 ^ j) (2 ^ (j + 1)) ∧
                             t (-(j : ℤ) - 1) ∈ Icc (-(2 ^ (j + 1))) (-(2 ^ j))) ∧
          ∀ (j : ℤ) (K : Finset Z(χ)),
            (∀ z, z ∈ K ↔ z.val.1 = ω ∧ t j < z.val.2.2 ∧ z.val.2.2 < t (j + 1)) →
            clusterLocalNorm a hα hs χ x f K ≤ C * (1 + |t j| + |t (j + 1)|) ^ β₀
    ```
    - The index ranges of t are only indicative: t must be strictly increasing on ℤ, with the central range (|t| < 2^{j₀}) covered by finitely many clusters.
    - The assembly needs β₀ < 1.
    - The constant C may depend on ω.
    - χ is chosen existentially, because #7871 needs a section-trivial basepoint (§4).
- **(a2) `CornerBound` (lines 208–221) becomes (a2′), indexed by the same cuts t.**
  - The block of the cluster between t j and t (j+1) is bounded by the sum of three terms:
    - the cosh part, Σ of #7871's summable b over the #7871 clusters in that range plus two fringe terms C_N T^{−N};
    - the middle term C_N T^{−N};
    - the corner term C(t_{j+1} − t_j + W_j)^{1/2}|K|^{1/2}(1 + |t_j| + |t_{j+1}|)^{β₀}T_j^{−2} + C|K|T_j^{−4}, with W_j ≍ log T_j. This is Theorem 5.7 at order s, with ‖R_c‖ bounded at the selected cuts by Theorem B3(b) and the tail by B3(c).
  - **The frozen factor (1 + λ_K) cannot stay.** Lemma 3.3 at order s gives λ^{(s)}_K ≤ C(α, s, c)‖R_c‖: ‖M_ef‖²_{H_s} ≤ C_s∫|f|²e^{−2cx} = (C_s/2π)‖F(· + ic)‖², since e^{−6α|x|}⟨x⟩^s ≤ C_se^{−2cx} for |c| < α. The converse fails, because e^{−2cx} is not bounded by e^{−6α|x|}. The corner term needs ‖R_c‖ (writeup §5.5 already noted the replacement), so (a2′) carries the cut bracket directly.
  - (a1′) follows from the same input (Theorem B3(b) and Lemma 3.3), but (a3′) does not need it.
- **(a3′)** takes (a2′) with β₀ < 1 and sums: Σ_j(2^j)^{1/2 + 1/2 + β₀ − 2}(log 2^j)^C < ∞.
- (b) `RegularCuts` is not used on this route. Cut existence is part of (a1′), proved from the Gap O inputs.

### 1.3 F3: (S) from the fourth moment, the grid step [repaired after review r8]

**Lemma (S from moments) [P given the moment bound].**
- *Hypothesis.* Let L be an L-function with RvM in the form N(t) = M(t) + S(t) + O(1/t) for t ≥ 1, one sign of γ.
  - Here N is nondecreasing and counts 0 ≤ γ ≤ t.
  - M is C¹ with 0 ≤ M′(t) ≤ C log(2 + t).
  - Assume ∫_T^{2T}|S(t)|^{2k}dt ≤ C_kT(log log T)^k for one integer k ≥ 1.
- *Conclusion.* For every ε > 0 and A < 2k − 1, the set
  E := {t ∈ [T, 2T] : |S(u)| > ε log T for some |u − t| ≤ (log T)^A}
  has measure ≪_{k,ε} T(log T)^{A+1−2k}(log log T)^k = o(T).

*Proof.*
1. **One-sided steps.** Let h := 1/log T. For u ≤ u′ ≤ u + h:
   S(u′) − S(u) = [N(u′) − N(u)] − [M(u′) − M(u)] + O(1/T) ≥ −C − O(1/T),
   since N is nondecreasing and M changes by ≤ Ch log(2 + 2T) = O(1) over a step h. So S can drop by at most C₀ := C + 1 over any interval of length h, going right.
2. **An adjacent bad interval.** Suppose |S(u)| > ε log T.
   - If S(u) > ε log T: by step 1, S ≥ S(u) − C₀ on [u, u + h].
   - If S(u) < −ε log T: step 1 applied to [u′, u] gives S(u′) ≤ S(u) + C₀ for u′ ∈ [u − h, u].
   - Either way, there is an interval J_u of length h adjacent to u on which |S| ≥ ε log T − C₀ ≥ (ε/2)log T, for large T.
3. **Counting cells.** Cut ℝ into cells of length h/2. Every interval of length h contains a whole cell. Call a cell *bad* if |S| ≥ (ε/2)log T on all of it. By Chebyshev,
   #bad cells in [T − (log T)^A − 1, 2T + (log T)^A + 1] ≤ (2/h)∫|S|^{2k}/((ε/2)log T)^{2k} ≪ log T · T(log log T)^k(ε log T)^{−2k}.
   The hypothesis covers the slightly larger range up to a factor 1 + o(1).
4. **Covering E.** If t ∈ E, step 2 gives a bad cell within distance (log T)^A + h of t. So E lies in the union of the bad cells enlarged by (log T)^A + h on each side, and
   |E| ≤ #bad·(2(log T)^A + 3h) ≪ T(log T)^{A+1−2k}(log log T)^kε^{−2k}. ∎

**Application.**
- ***ζ*** [C + P]. Selberg's zeta paper, **Theorem 6, CP vol. I p. 253** (`sources_SD.md` §2.6), gives every even moment, k ≥ 1, with H = T. With k = 2, windows (log T)^A are allowed for A < 3, and Prop O12 uses A = 2. Larger k gives every A. Ghosh's Corollary, p. 95 [C-ref], agrees. The RvM form for ζ is classical [M]; an explicit version is Trudgian, arXiv:1208.5846, Cor. 1 [C].
- ***Dirichlet, primitive χ, real or complex*** [C secondary + P].
  - The moment bound is ∫_T^{2T}|S(t, χ)|^{2k} ≪_{k,χ} T(log log T)^k. It comes from Fujii (V), Acta Arith. 28, **p. 397, eqs. (1) and (3)**, which quote Fujii (I), TAMS 196 (not read), combined by Minkowski as Fujii does on p. 398 (`sources_SD.md` §2.2).
  - RvM for primitive χ: Fujii (V) **p. 399, §3.1** [C] ("as is well known"), and Selberg's Dirichlet paper **(1.3), CP p. 283** [C] for prime modulus.
  - The negative-t side uses S(−t, χ) = −S(t, χ̄) [M].
  - **Status: secondary (Fujii V quoting Fujii I)**, until Fujii (I) is read.
- ***Hecke L-functions of degree n ≥ 2:*** **no source** for the moment bound.

**Corrected citations** [repaired after the sources check]. round8.md:257 ("Selberg proved the same moment bounds for Dirichlet L-functions") and round8.md:262 ((D) for Dirichlet "also Selberg") are **wrong as citations**. Selberg's 1946 Dirichlet paper averages over the characters mod a prime k at fixed |t| ≤ k^{1/4−ε} (Theorems 4 and 9, CP pp. 321 and 338 [C]), and says nothing about one fixed χ as T → ∞ (`sources_SD.md` §1). The replacements are Fujii (S) and Montgomery (D), as above and in §5.

### 1.4 F4: the Bessel-kernel bound in Lemma S12, step 4 [repaired after review r8]

For β ∈ (0, 2) and k ≥ 0, and u ≠ 0:
  |G_β^{(k)}(u)| ≤ C_{β,k}(1 + |u|^{β−1−k} + 1_{k=0, β=1}·log(2 + 1/|u|))e^{−|u|/2}.

[P, from the subordination formula of round 6, step 1:]
- G_β(u) = Γ(β/2)⁻¹∫_0^∞t^{β/2−1}e^{−t}(4πt)^{−1/2}e^{−u²/4t}dt.
- Differentiating k times gives terms with t^{(β−1−k)/2 − 1 + j/2}|u|^je^{−u²/4t}, j ≤ k.
- The t-integral over t ≤ u² is ≍ |u|^{β−1−k} when β − 1 − k < 0.
- It is O(1) when β − 1 − k > 0, which is the referee's case k = 0, β > 1.
- It is log(1/|u|) when β − 1 − k = 0. For k ≥ 0 and β < 2 that happens only at k = 0, β = 1, where G₁(u) = π⁻¹K₀(|u|) [M].
- The e^{−|u|/2} comes from t ≥ |u|/2.

The referee's replacement C(1 + |u|^{β−1−k})e^{−|u|/2} misses the logarithm at β = 1, i.e. at s = 2σ with σ = 2m + 1. In step 4 the remainder kernel always carries the factor |u|^{N+1−l} with N + 1 − l ≥ 1. So |u|·log(1/|u|) is bounded, the products are integrable, and Schur's test applies unchanged. Lemma S12 and its consequences stand.

### 1.5 U4: Lemma C_{2m} for s ∈ (2m − 2, 2m], written out [repaired after review r8]

This is the round-7 route, which needs uniform depth. Theorem B3 (§2) supersedes it. It is written out here because the referee asked for it, and because it gives an independent check of Theorem S11 for α > |c| + ½ at every s.

**Lemma C_{2m} [P; C(·) are explicit integrals of the kernels k̃^{(d)} against exponential weights, not evaluated].**
- *Hypotheses.* Those of round 7 §2.4:
  - depth ≥ δ₀;
  - upper count A_N;
  - cuts t₁ < t₂ with D := t₂ − t₁;
  - η := min(δ₀/2, 1/(2β_T));
  - μ ≤ σ/4, h_i := h_{μ,t_i};
  - u ∈ H_0; and an integer m ≥ 1.
- *Claim.* For i = 1, 2:
  ‖h_iψ_iC‖_{H_{2m}} ≤ C(α, m, δ₀)·η^{−m−1/2}·(1 + e^{−m_η(t_i)} + e^{−σD/4}e^{−m_η(t_{i′})})·‖u‖_{H_0}.
  Since 1 + β_T ≤ η⁻¹, this implies round 8's form (1 + β_T)^mη^{−m−1/2}. For δ₀ fixed the loss is (log T)^{m+1/2}.

*Proof.*
1. **Norm.** On ∂S, ‖f‖²_{H_{2m}} = (1/2π)Σ_±Σ_{j≤m}binom(m, j)‖f_±^{(j)}‖², from ⟨x⟩^{2m} = Σ_j binom(m, j)x^{2j}. Write C = B(R₁ + R₂) (Lemma C.1). It suffices to bound ‖(h_iψ_iBR_l)^{(k)}‖_{L²(∂S)} for k ≤ m and l = 1, 2.
2. **Leibniz.** (h_iψ_iBR_l)^{(k)} = Σ_{a+b+c+e=k} k!/(a!b!c!e!)·h_i^{(a)}ψ_i^{(b)}B^{(c)}R_l^{(e)}.
3. **The factors on ∂S.**
   - *The weight.* h_i is holomorphic on |Im ζ| < A, with A ≥ 3α/2. On discs of radius r₀ := min(1, α/4), Cauchy estimates and S9(c) give |(log h_i)^{(j)}| ≤ C_j(α)μ. Faà di Bruno then gives |h_i^{(a)}| ≤ C_a(α)|h_i| for μ ≤ 1.
   - *The partition.* ℓ′ = σℓ(1 − ℓ), so ℓ^{(b)} = σ^bP_b(ℓ) with P_b divisible by ℓ(1 − ℓ) for b ≥ 1. Hence |ψ_i^{(b)}| ≤ C_bσ^b|ψ_i| on |Im ζ| ≤ α, because |ℓ|, |1 − ℓ| ≤ √2 there. The bookkeeping of round 7 §2.4a therefore applies to every term.
   - *The Blaschke product.* L := B′/B is holomorphic on the band α − δ₀/2 < |Im ζ| < α + δ₀/2 after Schwarz reflection, and |L| ≤ β(y) there (Lemma S10). On discs of radius ρ₀ := δ₀/4, |L^{(j)}| ≤ j!ρ₀^{−j}β(y) on ∂S. Since B^{(c)} = B·Y_c(L, …, L^{(c−1)}) (complete Bell polynomial) and |B| = 1 on ∂S,
     |B^{(c)}| ≤ C_c(β(y) + ρ₀⁻¹)^c.
   - *The kernels.* R_l^{(e)} has the kernels (−1)^ek̃^{(e)}(w − ζ). For |Im u| ≤ 2α − η one has |k̃^{(e)}(u)| ≤ C_e(α)min(|u|^{−e−1}, e^{−σ|Re u|}), because the other poles 4αiℤ∖{0} are at distance ≥ 2α. Hence
     N_e := ‖e^{(μ+σ/2)|x|}k̃^{(e)}(x − iη)‖_{L¹} ≤ C_e(α)η^{−e} for e ≥ 1 (and C(1 + log(α/η)) for e = 0),
     N′_e := sup_{η≤η′≤2α−η}‖e^{(μ+σ/2)|x|}k̃^{(e)}(x − iη′)‖_{L²} ≤ C_e(α)η^{−e−1/2}.
4. **Each term.** Run steps 3–5 of Lemma C₂ with the extra factors C_aC_bσ^bC_c(β(y) + ρ₀⁻¹)^c, and with N_e, N′_e in place of N₀, N₁, N₀′, N₁′. The growth β(y)^c ≤ (β_T + C_βA_N log(1 + |y − t_j|))^c is a power of a logarithm, and the factor e^{−(σ/2 − μ)|Re w − t_j|} of step 4 absorbs it. Each term is
   ≤ C(α, m, δ₀)(1 + β_T)^c(η^{−e} + η^{−e−1/2})(1 + e^{−m_η(t_i)} + e^{−σD/4}e^{−m_η(t_{i′})})‖u‖_{H_0}.
5. **Sum.** c + e ≤ m and 1 + β_T ≤ 1 + 1/(2η) ≤ η⁻¹ (η ≤ ½), so (1 + β_T)^cη^{−e−1/2} ≤ η^{−m−1/2}. ∎

**Theorem S11 at s ∈ (2m − 2, 2m]** [P given (Z1), for α > |c| + ½]. The proof of round 7 §2.5 goes through with:
- Lemma C_{2m} in place of Lemma C₂, using H_{2m} ⊂ H_s;
- Theorem S5 at order s (Lemma S12);
- the multiplier bound for χ and ψ_i on H_s (Lemma B3.3).

The bound is λ^{(s)}_K ≤ C(α, s)(log T_*)^{m+1/2}(1 + e^{q_c(t₁)} + e^{q_c(t₂)}).

### 1.6 The commutator and multiplier lemmas: what Lemma S12 covers [repaired after the memory audit]

Earlier rounds called the relative commutator bound for J^σ at non-integer σ > 1, and the boundedness of smooth multipliers on L²_s at non-even s, "standard facts of the symbol calculus" [M] (`memory_audit.md` rows P1-01, P1-18, P1-22, P1-23, P1-26, P1-37, P1-46, P1-68). No source was found for them. This section settles every use **by proof**. No literature input remains.

**The tool.** Lemma S12 (round 8; checked by the round-8 referee, with F4 of §1.4). Its proof uses only the following properties of a function h on one boundary line:
- h is smooth and zero-free;
- ε_j := sup|h^{(j)}/h| < ∞ for 1 ≤ j ≤ 4m + 6, where σ ∈ (2m, 2m + 2];
- ε₁ ≤ ¼, which gives |h(y′)/h(y)| ≤ e^{ε₁|y−y′|}.

It does not use holomorphy or a sign. Its conclusion: the relative commutators h⁻¹[J^{±σ}, h]J^{∓σ} and [J^{±σ}, h]J^{∓σ}h⁻¹, and the same with h⁻¹ in place of h, have L² norm ≤ C_σΣ_{j≤4m+6}ε_j.

**Lemma M1 (smooth multipliers at every order) [P].**
- *Hypotheses.* Let s > 0, J_s := 4⌈s/4⌉ + 2, and let g be a complex-valued function on ℝ with bounded derivatives up to order J_s.
- *Conclusion.* ‖gf‖_{L²_s(ℝ)} ≤ C_sΣ_{j≤J_s}‖g^{(j)}‖_∞‖f‖_{L²_s(ℝ)}, where ‖f‖_{L²_s} = ‖J^{s/2}f‖.

*Proof.* Steps 2–4 of Lemma B3.3 (§2.2), which use nothing but the list above:
- h := g + λ with λ := 2‖g‖_∞ + 4Σ_{1≤j≤J_s}‖g^{(j)}‖_∞;
- Lemma S12 with σ = s/2;
- J^{s/2}hJ^{−s/2} = h(1 + E(h)), and then g = h − λ. ∎

**Lemma M2 (the conjugated Poisson multiplier at every order) [P].**
- *Hypotheses.* Let h ∈ 𝔐 satisfy the hypotheses of S12 on both boundary lines, and σ := s/2. Put e₁ := ‖Ẽ(h)‖ and e₂ := ‖E(h⁻¹)‖, both bounded by S12. Let δ_M^h := ‖hM̃_eh⁻¹ − M̃_e‖_{L²(∂S)}, the s = 0 quantity of Cor S6, step 2.
- *Conclusion.* ‖hM̃_eh⁻¹ − M̃_e‖_{L²_s(∂S)} ≤ δ_M^h + (1 + δ_M^h)(e₁ + e₂ + e₁e₂).

*Proof.*
1. M̃_e commutes with J.
2. J^σhJ^{−σ} = (1 + Ẽ(h))h and J^σh⁻¹J^{−σ} = h⁻¹(1 + E(h⁻¹)). Both are direct from the definitions E(g) = g⁻¹[J^σ, g]J^{−σ} and Ẽ(g) = [J^σ, g]J^{−σ}g⁻¹.
3. With X := hM̃_eh⁻¹, J^σ(X − M̃_e)J^{−σ} = (X − M̃_e) + Ẽ(h)X + XE(h⁻¹) + Ẽ(h)XE(h⁻¹), and ‖X‖_{L²} ≤ 1 + δ_M^h. ∎

**Lemma M3 (uncapped exponential weights at every order) [P].**
- *Hypotheses.* Let h_∞ be an uncapped exponential weight: h^∞_{μ,t} = exp(μs_t), or the two-centred h_cl^∞ of Theorem B3(c). Let h_Λ be its capped version (cap Λ per factor, the normaliser capped too). Let μ ≤ μ_s(α), so that x(h_Λ) ≤ 0.27 uniformly in Λ (S9(c), which is Λ-free, together with S12). Let f ∈ H_s with ‖h_∞f‖_{H_s} < ∞.
- *Conclusion.* ‖h_∞G′_sf‖_{H_s} ≤ C_s(α)(1 − x)⁻¹‖h_∞f‖_{H_s}.

*Proof.*
1. **The ratio r_Λ := h_Λ/h_∞.** It is holomorphic on |Im| < A, and log r_Λ is a sum of terms Λ tanh(μs/Λ) − μs, minus the same at the normaliser.
   - *Size.* For w = μs/Λ = X + iY with X ≥ 0 and |Y| ≤ μα′/Λ, Re tanh w ≤ tanh X + CY² ≤ X + CY². So each term has real part ≤ C(μα′)²/Λ.
   - *The normaliser term.* The bracket at the normaliser is real and ≤ 0. It enters with a minus sign, so it contributes a factor ≥ 1, which tends to 1 as Λ → ∞.
   - Hence |r_Λ| ≤ 3 for Λ ≥ Λ₀ (Λ₀ depends on the cluster).
   - *Derivatives.* (log r_Λ)′ = Σμs′(sech²(μs/Λ) − 1) is bounded by 2.2μ uniformly in Λ, and its higher derivatives are bounded by Cauchy estimates, uniformly in Λ.
   - So ‖r_Λ‖_{mult(L²_s)} ≤ C_s uniformly for Λ ≥ Λ₀ (M1).
2. **The capped bound.** Theorem S5 for h_Λ ∈ 𝔐 gives ‖h_ΛG′_sf‖ ≤ (1 − x)⁻¹‖r_Λh_∞f‖ ≤ C_s(1 − x)⁻¹‖h_∞f‖.
3. **The limit.** h_ΛG′_sf → h_∞G′_sf pointwise on S̄, and the family is bounded in H_s. A subsequence converges weakly in H_s; its limit is h_∞G′_sf, because point evaluations in S are continuous on H_s. The norm is weakly lower semicontinuous. ∎

This also gives the referee's first repair of F1 (the uncapped weight) at non-integer s. It settles review_r7 F6 at every s.

**Coverage, use by use.**

| use (where) | needed for | settled by |
|---|---|---|
| Theorem S5 at non-even s > 2: ‖hP₊h⁻¹‖_{L²_s} and ‖N_h‖_{L²_s} (round 6 §1.6, round 7 §2.3 step 4) | (H_s), Key Lemma, every exponential/two-centred weight | **S12** (left- and right-relative) |
| Lemma S2 at non-even s: H, H⁻¹ bounded on H_s (round 6 §1.3, step 1, which covered only s ∈ 2ℕ ∪ (0, 2)) | Theorem S5 | **M1** for h and h⁻¹ |
| Cor S6(a), the M̃_e part, at non-even s ("Lemma S4′/S4″ handle the other s", round 6 §1.7, step 2) | (H_s)(a) | **M2** |
| Cor S6(b): ‖φ̂σ_R‖_{mult(L²_s)} (round 6 §1.7, step 3) | (H_s)(b) | **M1** |
| P1-18: ρ_{ε,τ}^{±1} bounded on L²_s at non-integer s/2 (writeup.md l.661) | the real-weight (H_s)(a) | **M1**: ρ^{±1} is smooth and bounded with \|∂^iρ^{±1}\| ≤ C_iε^iρ^{±1}. It is also **no longer used**: Theorem S7 conjugates by the holomorphic weight on H_s and uses ρ only in L²(∂S) |
| P1-23: smooth multipliers on L²_s, s non-integer outside (0, 2) (round6.md l.569) | χ, ψ_i, φ̂ in S11, C2.2, C2.2′, B3 | **M1** |
| Prop 6.1 / Thm S7, step 4 | Key Lemma | nothing needed: it uses L²_{2m} with 2m ≥ s |
| Lemma C_{2m}, S11 at s > 2 (§1.5) | Gap S, α > \|c\| + ½ | S12 + M1 |
| Theorem B3, Lemma B3.3, Lemma C2.2′ (§2) | Gap B, C2 | M1 + Cauchy estimates |

**Superseded [M] statements.** Each is now [P]: S12 (refereed in r8), M1 and M2 (new, this round).
- round6.md l.194–197 ("standard fact of the symbol calculus [M]") and l.568–569 (the [M] list);
- writeup.md l.661 ("needs the symbol calculus [M]");
- round7.md l.36, 287, 533, 581 ("the commutator lemma of round 6 §1.5 [M]");
- review_r6.md l.261, 365 and review_r7.md l.255 (the same, as open items);
- the contact-cuts README l.58 ("one commutator lemma from memory");
- `comment_7406_contactcuts_v2.md` l.27 ("One standard commutator estimate is missing"). In the posted text this should become "proved (Lemma S12 and Lemma M1, rounds 8–9)", without "standard".

### 1.7 Errata from the memory audit [repaired after the memory audit]

1. **C_S and α\*** (P1-27, WRONG). round7.md l.46, 72, 360, 391, 397, 531 and 576 use "C_S = 0.112 (Trudgian)" and α\* = 13.97.
   - Trudgian, arXiv:1208.5846, Theorem 1 (p. 1) and Corollary 1 (p. 2), has **0.111** [C, `sources_SD.md` and audit P1-05].
   - Recomputed here (`r9_alphastar.py` → `out_r9_alphastar.txt`, mpmath, the exact integral of Prop O10): **α\* = 14.3555** with C_S = 0.111. With 0.112 it is 13.969, which reproduces round 7's figure and its formula.
   - So Prop O10 closes Gap O for ζ at a = ½ for **every α < 14.35**. review_r7 F1 rounded this to 14.36; the package README's 14.35 is the correct truncation.
   - As review_r7 noted, the threshold is asymptotic: the lower-order terms of Trudgian's bound set an astronomically large T₀.
2. **The strict strip** (P1-25). round7.md l.15 says "in fact 0 < β < 1". That clause is **dropped**: it needs non-vanishing on Re s = 1 for Hecke L-functions, for which no local text source was checked, and only the closed strip 0 ≤ β ≤ 1 is used anywhere in rounds 7–9. §3 accordingly states the Lean lemma in the closed form.
3. **C_S = 0.1038** (P1-02, P1-41). The column "0.1038 [M: a later bound]" in review_r7.md l.47 and the package README l.72 has no source here. It is **dropped**, and nothing in rounds 7–9 uses it.
4. **The crossing (Hex) lemma** (P1-21, P1-30, P1-32, P1-45). Round 7's F5 form (round7.md l.438) is [M] with no local source, and no proof is given here. **Prop O7 (round 6 §2.6, region cuts) therefore rests on an unchecked lemma.** No result of rounds 7–9 uses O7. It is kept out of the summary and the status table.
5. **Selberg 1946 for Dirichlet L-functions** (P2-02, P2-04, WRONG as citations). Corrected in §1.3 and §5: (D) is from Montgomery 1969, (S) is secondary from Fujii (V). The audit adds that Fujii (I), p. 225 (the only page it saw), states its Main Theorem only for differences S(t + h, χ) − S(t, χ). So the single-χ moment bound rests on Fujii (V)'s quotation "(1)" of [1], plus our Minkowski step, until Fujii (I) is read in full.

---

## 2. Gap B: an order-s interpolant for every zero set

Throughout §2:
- α > 0 and s > 1;
- c := a − ½ with |c| ≤ α;
- Λ is a zero set in the closed strip S̄ with multiplicities m(ρ), satisfying (Z) and the upper count (N);
- boundary zeros carry N_s(ρ) = min(m(ρ), ⌈(s−1)/2⌉) jets (round 6, Definition 1.1);
- the cuts t₁ < t₂ are not zero heights, and K := K(t₁, t₂), boundary zeros included.

**Nothing is assumed about the depth of the zeros.**

### 2.1 What a correction must beat (Prop B1, read as a design constraint)

- Round 7 built the order-s interpolant as χU + C, with C = Π′^{(0)}_KU − P′_0(χU) taken from the **s = 0 projection in S**.
- Prop B1 shows the cost. A zero at depth δ_p next to a cut puts the residue term (χ − 1)(ζ_p)·U(ζ_p)·K(·, ζ_p)/B′(ζ_p) into C, with H_2 norm ≍ δ_p^{−1/2}/|B_{≠p}(ζ_p)| [P, round 8; N, referee: 4 digits]. Two factors are responsible:
  - the Szegő kernel K(·, ζ_p) of S, whose derivative on ∂S has L² norm ≍ δ_p^{−3/2};
  - the size 1/|B′(ζ_p)| ≍ 2δ_p/|B_{≠p}(ζ_p)|.
- So any correction that **contains the Szegő kernel of S at ζ_p**, or more generally any derivative of B on ∂S near ζ_p, inherits a negative power of δ_p.
- What a correction must do is interpolate the jets at ζ_p using only functions that are **smooth on ∂S uniformly in δ_p**.

The construction below interpolates with functions that are holomorphic in a fixed neighbourhood of S̄. It does not use B at all. U enters only as a factor, never under a contour integral, so U is never evaluated at ζ_p.

### 2.2 The wide-strip idempotent

Fix 0 < η₀ ≤ α/2 and put:
- α″ := α + η₀, S″ := {|Im ζ| < α″} and σ″ := π/(4α″);
- k̃″(u) := σ″/sinh(σ″u);
- B″ := the Blaschke product of S″ (F3, with α″ in place of α) of **all** of Λ, with full multiplicities m(ρ), boundary zeros of S included;
- Φ″ := log|B″| ≤ 0 on S″.

Every zero is at depth ≥ η₀ in S″. B″ converges by (B) for S″, which follows from the polynomial counts. Further:
- **Comparison.** Φ″ ≤ Φ on S, where Φ = log|B| is the potential of the interior zeros of S [P]: G″(·, ζ_ρ) − G(·, ζ_ρ) is harmonic and bounded on S and ≥ 0 on ∂S, and boundary zeros have no G-term.
- **The S″-depth of a cut.** μ(t) := −inf_{|v|<α″}Φ″(t + iv) < ∞ for t not a zero height. By Lemma O8 in S″ the infimum is attained in |v| ≤ max_ρ|Im ζ_ρ| ≤ α.

**Definition.** For ζ ∈ S″ with Re ζ ∉ {t₁, t₂}, put
  Ξ_K(ζ) := 1_{(t₁,t₂)}(Re ζ) − B″(ζ)·[I₂(ζ) − I₁(ζ)],  I_i(ζ) := (1/2πi)∫_{−α″}^{α″} k̃″(t_i + iv − ζ)/B″(t_i + iv) · i dv.
I_i is the integral over the full vertical segment V″(t_i) of S″, oriented upwards.

**Lemma B3.1 (holomorphy and interpolation) [P].**
- (a) Ξ_K extends to a holomorphic function on S″.
- (b) Ξ_K − 1 vanishes to order ≥ m(ρ) at ζ_ρ for every ρ ∈ K. Ξ_K vanishes to order ≥ m(ρ) at ζ_ρ for every ρ ∈ Λ ∖ K. This includes the boundary zeros of S, which are interior points of S″.
- (c) Ξ_K = Ξ^{res}_K + B″H_K, with:
  - Ξ^{res}_K(ζ) := −B″(ζ)Σ_{p∈K}Res_{w=ζ_p}[k̃″(w − ζ)/B″(w)];
  - H_K(ζ) := (1/2πi)∫ k̃″(w − ζ)/B″(w)dw over the two horizontal sides of ∂R″, R″ = (t₁, t₂) × (−α″, α″), oriented as ∂R″.
  
  H_K is holomorphic on S″, so both forms interpolate the same data. For simple zeros,
  Ξ^{res}_K(ζ) = Σ_{p∈K} [cos(σ″·2Im ζ_p)/cosh(σ″(ζ − ζ̄_p))]·B″_{≠p}(ζ)/B″_{≠p}(ζ_p),
  where cos(σ″·2Im ζ_p) = cos(π Im ζ_p/2α″).

*Proof.*
- (a) Off the two segments V″(t_i), Ξ_K is holomorphic.
  - The density 1/B″ is real-analytic on the open segment V″(t_i): no zero has height t_i, and |Im ζ_ρ| ≤ α < α″.
  - k̃″(u) = 1/u + r(u), with r holomorphic on |Im u| < 4α″.
  - So I_i is the Cauchy integral of an analytic density plus a function holomorphic across V″(t_i). By the Sokhotski–Plemelj formula for analytic densities, I_i continues analytically across V″(t_i). Its two one-sided branches differ by 1/B″: the left value minus the right value is 1/B″(ζ) for upward orientation.
  - Across V″(t₂) the indicator drops from 1 (left) to 0 (right), and −B″I₂ jumps by −B″·(−1/B″) = +1. The jumps cancel.
  - Across V″(t₁) the indicator rises from 0 to 1, and +B″I₁ jumps by −1. The jumps cancel.
  - So Ξ_K continues holomorphically across both segments. The segments end on ∂S″, outside S″.
- (b) Near ζ_ρ (|Im ζ_ρ| ≤ α), the indicator is constant: 1 if ρ ∈ K, 0 otherwise. I₁ and I₂ are holomorphic there, and B″ vanishes to order m(ρ).
- (c) Apply the residue theorem on R″_ε := (t₁, t₂) × (−α″ + ε, α″ − ε), with ε < η₀, and let ε → 0.
  - B″ is continuous up to ∂S″ on bounded boxes, since no zero is within η₀ of ∂S″, and |B″| = 1 there.
  - The poles of k̃″(· − ζ) other than w = ζ lie at |Im w| ≥ 3α″.
  - Splitting ∂R″ into its vertical and horizontal parts, (1/2πi)∮_{∂R″}k̃″(w − ζ)/B″(w)dw = I₂ − I₁ + H_K = 1_{R″}(ζ)/B″(ζ) + Σ_{p∈K}Res_p. Multiplying by −B″(ζ) gives Ξ_K = Ξ^{res}_K + B″H_K.
  - The closed form follows from F4 in S″: b″_p(ζ)k̃″(ζ_p − ζ) = −σ″/cosh(σ″(ζ − ζ̄_p)). ∎

**Lemma B3.2 (size) [P].** Put L₀ := log(2 + α/η₀) and ℓ(x) := 1 + log(1 + α/x). There is C = C(α) such that:
- (i) |Ξ_K(ζ)| ≤ 1 + CL₀(e^{μ(t₁)} + e^{μ(t₂)}) for |Im ζ| ≤ α + η₀/2;
- (ii) |Ξ_K(ζ) − 1_{(t₁,t₂)}(Re ζ)| ≤ CL₀Σ_i e^{μ(t_i)}e^{−σ″|Re ζ − t_i|} for |Im ζ| ≤ α + η₀/2 and |Re ζ − t_i| ≥ η₀/2 (i = 1, 2);
- (iii) on a line |c′| < α, for y ∉ {t₁, t₂}:
  |Ξ_K(y + ic′) − 1_{(t₁,t₂)}(y)| ≤ CΣ_i e^{Φ″_{c′}(y) + μ(t_i)}ℓ(|y − t_i|)e^{−σ″|y − t_i|}.

*Proof.*
- **The pointwise bound.** Off the segments, |B″(ζ)| = e^{Φ″(ζ)} ≤ 1 and |1/B″| ≤ e^{μ(t_i)} on V″(t_i). With |k̃″(x + iy)| = σ″(sinh²(σ″x) + sin²(σ″y))^{−1/2}, x := t_i − Re ζ and X := σ″x,
  ∫_{|v|<α″}|k̃″(x + i(v − Im ζ))|dv ≤ ∫_{−π/2}^{π/2}(sinh²X + sin²b)^{−1/2}db ≤ min(π arcsinh(1/|X|), 2.4π e^{−|X|}).
  - For |X| ≤ 1 use sinh²X ≥ X² and sin|b| ≥ 2|b|/π: 2∫_0^{π/2}(X² + 4b²/π²)^{−1/2}db = π arcsinh(1/|X|).
  - For |X| ≥ 1 use sinh|X| ≥ (1 − e^{−2})e^{|X|}/2.
  
  Since arcsinh(1/|X|) ≤ log(1 + 2/|X|) ≤ Cℓ(|x|) (as 1/|X| = 4α″/(π|x|) ≤ 2α/|x|), and e^{−|X|} ≤ e·e^{−σ″|x|} for |X| ≤ 1, this is ≤ Cℓ(|x|)e^{−σ″|x|}. That gives (iii) (with |B″| = e^{Φ″_{c′}}). It also gives (ii), since ℓ(η₀/2) ≤ CL₀.
- **(i): averaging over a disc.** For (i) near the segments, take the disc D := D(ζ, η₀/4) ⊂ {|Im| ≤ α + 3η₀/4} ⊂ S″. |Ξ_K| is subharmonic, so |Ξ_K(ζ)| ≤ (16/πη₀²)∫_D|Ξ_K|dA. The pointwise bound holds a.e. on D, and the disc average of log(1/|Re ζ′ − t_i|) is ≤ log(4/η₀) + 1. ∎

**Lemma B3.3 (multipliers) [P, from Lemma S12].**
- *Hypotheses.* Let g be bounded and holomorphic on S_{α+η₀/2} := {|Im ζ| < α + η₀/2}, with 0 < η₀ ≤ 1. Let s > 0 and J_s := 4⌈s/4⌉ + 2.
- *Conclusion.* Multiplication by g is bounded on H_s, with
  ‖g‖_{mult(H_s)} ≤ C_sΣ_{j≤J_s}sup_{∂S}|g^{(j)}| ≤ C′_sη₀^{−J_s}sup_{S_{α+η₀/2}}|g|.

*Proof.*
1. **Setup.** gU is holomorphic on S with boundary values gU_±, so only the L²_s norm on each line needs a bound. Put σ := s/2 and fix one line.
2. **A zero-free shift.** If g ≢ 0, put λ := 2‖g‖_∞ + 4Σ_{1≤j≤J_s}‖g^{(j)}‖_∞ (sup norms on the line) and h := g + λ.
   - Then |h| ≥ λ − ‖g‖_∞ ≥ 4‖g^{(j)}‖_∞, so ε_j(h) := sup|h^{(j)}/h| ≤ ¼ for 1 ≤ j ≤ J_s.
   - Also |h(y′)/h(y)| ≤ e^{ε₁|y−y′|}.
   - These are the only properties of the weight that Lemma S12's proof uses.
3. **The commutator bound.** Lemma S12 (σ ∈ (2m, 2m + 2] uses ε_j for j ≤ 4m + 6 ≤ J_s) gives ‖h⁻¹[J^σ, h]J^{−σ}‖ ≤ C_σ. Hence J^σhJ^{−σ} = h(1 + E(h)) has norm ≤ (λ + ‖g‖_∞)(1 + C_σ).
4. **Back to g.** g = h − λ, so ‖g‖_{mult(L²_s)} ≤ (1 + C_σ)(λ + ‖g‖_∞) + λ ≤ C_sΣ_{j≤J_s}‖g^{(j)}‖_∞.
5. **Cauchy estimates.** On discs D(ζ, η₀/2) ⊂ S_{α+η₀/2}, |g^{(j)}(ζ)| ≤ j!(2/η₀)^j sup|g|. ∎

### 2.3 Theorem B3: the order-s cluster projection for every zero set

**Theorem B3 [P, given Theorem S5 at order s (Lemma S12, refereed) and Lemma S9].** Under the standing assumptions of §2, let 0 < η₀ ≤ min(α/2, 1), u ∈ H_s, and J_s, L₀ as above. Then:

- **(a) Representation and size.** Π′^{(s)}_K u = P′_s(Ξ_KU), and
  ‖Π′^{(s)}_K‖_{H_s→H_s} ≤ C_s(α)·η₀^{−J_s}L₀·(1 + e^{μ(t₁)} + e^{μ(t₂)}).
- **(b) Line bound.** Let |c′| < α, κ ≤ 0.9αμ_w and μ_w ≤ min(μ_s(α), σ″/4), where μ_s(α) is the rate for which the exponential weights have x ≤ 0.27 at order s (S9, S12). With Φ̃ the envelope of Φ on the line c′ (write-up §3.2), put
  **Q̂_{c′}(t) := Φ̃(t) + μ(t) = Φ̃(t) − inf_{|v|<α″}Φ″(t + iv).**
  Then
  ‖(Π′^{(s)}_KU)(· + ic′)‖_{L²(dy)} ≤ C(α, s, c′)·η₀^{−J_s}L₀·(1 + e^{Q̂_{c′}(t₁)} + e^{Q̂_{c′}(t₂)})·‖u‖_{H_s},
  and λ^{(s)}_K ≤ C′(α, s, c′) times the same bracket.
  - C(α, s, c′) ≲ (α − |c′|)^{−1/2} as |c′| → α.
- **(c) Tail.** For |y − [t₁, t₂]| ≥ W, the integrand of (b), restricted to those y, is ≤ T_*^{−4}‖u‖_{H_s} as soon as
  2μ_wW ≥ 4 log T_* + max_iμ(t_i) + C log(η₀⁻¹L₀) + μ_wA.

*Proof.*
- **(a)** We check three things.
  - Ξ_K is bounded and holomorphic on S_{α+η₀/2} (B3.1(a), B3.2(i)). So Ξ_KU ∈ H_s (B3.3).
  - *Jets.* At interior zeros, by B3.1(b) and Leibniz, (Ξ_KU)^{(r)}(ζ_ρ) = U^{(r)}(ζ_ρ) for ρ ∈ K and = 0 for ρ ∉ K, for r < m(ρ). At boundary zeros, Ξ_K is holomorphic across ∂S, so round 6 Lemma S2 step 3 gives ev_{ρ,r}(Ξ_Ku) = Σ_{j≤r}binom(r, j)(−i)^{r−j}Ξ_K^{(r−j)}(ζ_ρ)ev_{ρ,j}(u). This equals ev_{ρ,r}(u) or 0 for r < N_s(ρ) ≤ m(ρ).
  - *Projection.* Hence Ξ_KU − Π′^{(s)}_Ku ∈ Θ_s. P′_s kills Θ_s and fixes V′_s, so P′_s(Ξ_KU) = Π′^{(s)}_Ku. This also proves that the element of V′_s with the prescribed jets exists. Finally ‖P′_s‖ = 1.
- **(b)** Write Π′U = Ξ_KU − G′_s(χU) − Σ_iG′_s(ψ_i(Ξ_K − χ)U). Here χ, ψ_i are as in round 7, with σ = π/4α, and holomorphic on |Im| < 2α.
  1. **The term Ξ_KU on the line c′.**
     - B3.2(iii), with Φ″_{c′} ≤ Φ_{c′} ≤ Φ̃(t_i) + (κ/α)|y − t_i| and κ/α ≤ σ″/4, gives |Ξ_K − 1_{(t₁,t₂)}| ≤ CΣ_ie^{Q̂(t_i)}ℓ(|y − t_i|)e^{−(3/4)σ″|y−t_i|}.
     - |U(y + ic′)| ≤ ‖u‖_{H_0}K(ic′, ic′)^{1/2} (F2), and ℓe^{−(3/4)σ″|·|} ∈ L².
     - So ‖(Ξ_KU)(· + ic′)‖ ≤ C(α, c′)(1 + Σ_ie^{Q̂(t_i)})‖u‖. This term has no η₀-loss.
  2. **G′_s(χU).** It equals Bφ₀ with ‖φ₀‖_{H²} ≤ ‖χ‖_{mult(H_s)}‖u‖_{H_s}. Since |B| ≤ 1 on the line, F0 bounds it by √(2πM)‖χ‖_{mult}‖u‖.
  3. **G′_s(ψ_i(Ξ_K − χ)U) = Bφ_i.**
     - [revised after review r9] Take h_i := h_{μ_w,t_i}, capped at max(1, 2|Φ̃(t_i)|). The floor 1 keeps the cap inside Lemma S9's range Λ ≥ 1, so h_i ∈ 𝔐 and B3.3 applies on S_{α+η₀/2}.
       - If |Φ̃(t_i)| ≥ ½, round 7 step 4, which is exact, gives e^{Φ_{c′}(y)}/|h_i(y + ic′)| ≤ e^{Φ̃(t_i)}.
       - If |Φ̃(t_i)| < ½, then log|h_i| ≥ 0, so e^{Φ_{c′}}/|h_i| ≤ 1 ≤ e^{½}e^{Φ̃(t_i)}.
       - So the bracket bound holds with an extra factor e^{½}, absorbed into C below. Round 7 §2.5 step 4 (cap 2|Φ̃(t_i)|) has the same gap, and the same repair applies there.
     - Theorem S5 gives ‖h_iφ_i‖_{H²} ≤ (1 − x)⁻¹‖g_i‖_{mult(H_s)}‖u‖, with g_i := h_iψ_i(Ξ_K − χ).
     - g_i is holomorphic on S_{α+η₀/2}, since h_i is holomorphic on |Im| < A with A ≥ 3α/2.
     - **Its sup** uses |Ξ_K − χ| ≤ |Ξ_K − 1_{(t₁,t₂)}| + |1_{(t₁,t₂)} − χ| and B3.2(i)–(ii). The three regions of round 7 §2.4a, with the Ξ-part decaying at rate σ″ from t_{i′}, give these exponents (r := |y − t_{i′}|, μ_w ≤ σ″/4):
       - beyond t_{i′}: μ_w(D + r) − σ(D/2 + r) − σ″r ≤ −σD/4;
       - between t_m and t_{i′}: (μ_w − σ/2)D + (σ − μ_w − σ″)r ≤ D(μ_w − σ″/2) ≤ −σ″D/4;
       - on t_i's side: (μ_w − σ″)r ≤ −σ″D/4.
       
       The t_i-part has exponent (μ_w − σ″)|y − t_i| ≤ 0. Hence sup|g_i| ≤ CL₀(1 + e^{μ(t_i)} + e^{−σ″D/4}e^{μ(t_{i′})}).
     - B3.3 turns this into ‖g_i‖_{mult} ≤ Cη₀^{−J_s}L₀(…).
     - Multiplying by e^{Φ̃(t_i)} ≤ 1, and using Φ̃(t_i) ≤ Φ̃(t_{i′}) + κD/α with κ/α ≤ σ″/4, the contribution is ≤ Cη₀^{−J_s}L₀(1 + e^{Q̂(t_i)} + e^{Q̂(t_{i′})}).
  4. **λ^{(s)}.** Lemma 3.3 at order s (§1.2) gives the bound for λ^{(s)}_K, and Prop 3.9 gives the max-weight version.
- **(c)** Two pieces.
  - Ξ_KU: on the line, B3.2(iii) gives decay e^{−(3/4)σ″W}e^{max Q̂}, and Q̂ ≤ μ since Φ̃ ≤ 0.
  - G′_s(Ξ_KU): use the **uncapped** two-centred weight h_cl^∞ := h^∞_{μ_w,t₁}h^∞_{μ_w,t₂}/h^∞_{μ_w,t₁}(t₂).
    - By §1.1, 2μ_wD(y) − μ_wA ≤ log|h_cl^∞| ≤ 2μ_wD(y) + 2μ_w(α + A) exactly, with no loss inside the cluster. [revised after review r9] A cap ∝ μ_wT would cost e^{cμ_w(t₂−t₁)} there, which a gain at logarithmic distance W cannot absorb. A finite cap Λ ≥ (μ_w(t₂ − t₁ + W + A))^{3/2} + 1 loses at most e^{1/3} inside and keeps the gain to distance W, so it also works, with Theorem S5 applied directly and no M3 (review_r9 F1). The uncapped weight is used here for its exact bounds.
    - B3.2(ii) and 2μ_w < σ″ give sup_{S_{α+η₀/2}}|h_cl^∞Ξ_K| ≤ CL₀(1 + e^{max μ}).
    - Lemma M3 (§1.6) gives ‖h_cl^∞G′_s(Ξ_KU)‖_{H_s} ≤ C(1 − x)⁻¹‖h_cl^∞Ξ_K‖_{mult}‖u‖.
    - It gains e^{−2μ_wW + μ_wA} at distance ≥ W. ∎

*Remarks.*
1. **What replaced δ_p.** No derivative of B, and no S-kernel at a zero, appears anywhere. The only zero-dependent quantities are:
   - μ(t_i), the depth of the S″-potential on the cut segments;
   - Φ̃(t_i), the S-envelope on the evaluation line.
   
   A shallow zero at horizontal distance d from a cut costs ≈ log₊(η₀/d) in μ(t_i), whatever its depth δ_p. Prop B1's δ_p^{−1/2} is gone.
2. **The deep case is covered as well.** For α > |c| + ½, Theorem B3 is a second proof of Theorem S11 at every s > 1, without Lemma C₂, Lemma C_{2m} or β_T. Q̂_c ≥ q_c, and the difference is controlled on average (§2.5).
3. **The edge case c = ±α.** The line c is ∂S, where |B| ≡ 1 and the bracket of step 3 gives nothing. As in Theorem B (write-up §7.2), evaluate on c′ = c ∓ 1/log T. Theorem 5.5, Theorem 5.7 and Lemma 3.3 hold uniformly for |c′| < α. Their constants grow at most like (α − |c′|)^{−1/2} and log(1/(α − |c′|)), i.e. polylog in T.
4. **Why the vertical form.** Inside the cluster, Ξ^{res}_K − 1 = (Ξ_K − 1) − B″H_K. The only available bound for B″H_K is |B″|·O(L₀), which carries no factor e^{−σ″|Re ζ − t_i|}. The vertical form Ξ_K has that factor (B3.2(ii)), and step 3 of (b) and part (c) need it. [N, `r9_xi3.py`] In the middle of a cluster of width 50:
   - |Ξ_K − 1| sits at a constant fraction (0.024–0.13) of the envelope Σe^{μ(t_i)−σ″d_i};
   - |Ξ^{res}_K − 1| is small (10⁻⁴–10⁻³) but 13–3700 times larger than |Ξ_K − 1|, and at η₀ = 0.1 it lies above the envelope.
   
   This is not evidence that Ξ^{res}_K fails a decay bound with a different constant. It is the reason the proof uses Ξ_K.

### 2.4 Lemma C2.2′: A kills localised cluster projections, for every zero set

**Lemma C2.2′ [P].**
- *Hypotheses.* Let E be the cluster between u₁ < u₂ in [T/2, 8T], which are not zero heights, with e^{μ(u_i)} ≤ T^{C₀} and (log T)^{−C₀} ≤ η₀ ≤ min(α/2, 1).
- *Conclusion.* For every N, ‖AΠ′^{(s)}_E‖_{H_s} + ‖Π′^{(s)}_EA‖_{H_s} ≤ C_N(α, s, φ, C₀)T^{−N}.

*Proof.* Π′_Eu = Ξ_EU − G′_s(Ξ_EU) (Theorem B3(a)).
1. **φ̂Ξ_EU.** sup over S_{α+η₀/2} of |φ̂Ξ_E| is ≤ CL₀T^{C₀}e^{−σ″T/4} on |Re ζ| ≤ T/4, by B3.2(ii) (the indicator vanishes there), and ≤ C_nT^{−n}(1 + CL₀T^{C₀}) elsewhere. Then B3.3 gives ‖φ̂Ξ_E‖_{mult} ≤ C_NT^{−N}(log T)^{C₀J_s}.
2. **φ̂G′_s(Ξ_EU).** Split φ̂ at |y| = T/4, smoothly at scale 1.
   - Near part: ‖(φ̂_{near}/h_cl)‖_{mult(L²_s)}·‖h_clG′_s(Ξ_EU)‖. The weight h_cl is that of §1.1, Theorem S5 applies, and sup|h_clΞ_E| ≤ CL₀T^{C₀}e^{0.0143μT}. This is ≤ Ce^{−0.46μT}T^{C₀}(log T)^C.
   - Far part: ‖φ̂_{far}‖_{mult} ≤ C_nT^{−n}, and ‖Ξ_EU‖ ≤ CL₀η₀^{−J_s}T^{C₀}‖u‖.
3. **Π′_EA.** Π′_E(Au) = P′_s(Ξ_Eφ̂U), and ‖Ξ_Eφ̂‖_{mult} is bounded as in step 1. ∎

*Consequences* [P, under the same cut hypotheses, for every zero set]:
- Cor C2.3 (the middle term is super-polynomially small);
- Lemma C5.1 (the cosh fringe);
- step 6 of Theorem C5.3 (absolute convergence of the kernel sums).

This repairs F1 a second time, independently of §1.1.

### 2.5 Where the cuts come from

**Lemma B4 (the price of the wide strip) [P].**
- *The quantity.* With G := G_S, the Green function of S, and G″ := G_{S″}, put
  D(η₀) := sup_{|w|≤α}∫_ℝ sup_{|v|≤α}(G″ − G)(x + iv, iw)dx.
  Set G(·, ±iα) := 0, since boundary zeros have no S-Green function.
- *Claim.* D(η₀) → 0 as η₀ → 0.
- *Also.* m(δ) := sup_{α−δ≤|w|≤α}M_V(w) → 0 as δ → 0, where M_V(w) := ∫sup_{|v|≤V}G(x + iv, iw)dx.

*Proof.*
1. **Monotone.** S_{α+η} ⊂ S_{α+η′} for η < η′, so G_{α+η} ≤ G_{α+η′}. Hence f_η(w) := ∫sup_v(G_{α+η} − G)(x + iv, iw)dx decreases as η ↓ 0.
2. **Pointwise limit.** For fixed x ≠ 0 the modulus formula (F3) makes (v, w, η) ↦ (G_{α+η} − G)(x + iv, iw) continuous on [−α, α]² × [0, α/2]. The denominators are ≥ sinh²(πx/4(α + η)) > 0. It vanishes at η = 0, so sup_v → 0 as η → 0, uniformly in w.
3. **Domination.** 0 ≤ G_{α+η} − G ≤ G_{α+η} ≤ −log tanh(π|x|/(6α)) for η ≤ α/2. This is Lemma 3.6a(b) in the wide strip, and the right side is in L¹.
4. **Uniformity.** Dominated convergence gives f_η(w) → 0 for each w. It also makes f_η continuous in w, because the integrand is continuous in w for x ≠ 0. Dini's theorem on the compact [−α, α] makes the convergence uniform, so D(η₀) → 0.
5. **m(δ).** The same argument applies. G(x + iv, iw) → 0 as |w| → α for x ≠ 0, uniformly in v: at w = ±α the two terms of the modulus formula coincide, so G ≡ 0. The same dominating function applies. ∎

[N] (`r9_D.py` → `out_r9_D.txt`, α = 1):

| η₀ | 0.3 | 0.1 | 0.03 | 0.01 | 0.003 | 0.001 |
|---|---|---|---|---|---|---|
| D(η₀) | 2.020 | 0.865 | 0.328 | 0.131 | 0.0465 | 0.0177 |
| D/η₀ | 6.7 | 8.7 | 10.9 | 13.1 | 15.5 | 17.7 |

- The fit D(η₀) ≈ η₀(1.9 log(1/η₀) + 4.5) holds to within 3% on the whole range.
- The maximiser is always w = α, a boundary zero.

**Corollary B4.1 (the cut transfer) [P].**
- *The pointwise comparison.* For every t,
  Q̂_c(t) − q_c(t) = inf_{|v|<α}Φ(t + iv) − inf_{|v|≤α}Φ″(t + iv) ≤ sup_{|v|≤α}(Φ − Φ″)(t + iv) ≤ Σ_ρ sup_{|v|≤α}(G″ − G)(t + iv, ζ_ρ).
  This uses Lemma O8 in S″ and inf f − inf g ≤ sup(f − g).
- *The average.* Average over any window I = [x, x + H] with H ≥ (log T)², x ∈ [T, 2T]. Zeros within R := log log T of I contribute ≤ D(η₀) each. Farther zeros contribute ≤ Ce^{−πR/3α} each, by step 3 of B4. With the RvM upper count:
  (1/H)∫_I(Q̂_c − q_c) ≤ ((d/2π)D(η₀) + o(1))log T.
  With only (N), the factor is A_N in place of d/2π.
- *Consequences.* Props O2, O10, O12 and O13 hold with q_c replaced by Q̂_c, with the exponent raised by (d/2π)D(η₀). Choosing the cut below average for Q̂_c and for −Φ_c at once (Markov twice), one also gets μ(t) = Q̂_c(t) − Φ̃(t) ≤ Q̂_c(t) + C log T.
- *The choice of η₀.* Take η₀ = η₀(T) → 0 with η₀ ≥ 1/log log T (for instance). Then:
  - the loss (d/2π)D(η₀) is o(1) in the exponent;
  - Theorem B3's factor η₀^{−J_s}L₀ is (log log T)^{O(1)};
  - Lemma C2.2′ applies.

So **every Gap O result proved for q_c holds for Q̂_c with an o(1) change of exponent.** In particular:
- at a = ½ under (S): d/4 + o(1);
- at a = ½ under (S) + (D): o(1).

O13 needs only near-band zeros, so it also applies when |c| < α < |c| + ½ (review_r8 §3.4).

[N] (`r9_D.py`, part B). On a random configuration with density 4, 20% of zeros shallow (depth < 10⁻³) and 5% on ∂S:
- the average of inf Φ − inf Φ″ over cuts is 3.70, 1.24, 0.37, 0.13 at η₀ = 0.3, 0.1, 0.03, 0.01;
- the bound density·D(η₀) is 8.1, 3.5, 1.3, 0.52.

**Prop B5 (the edge case |c| = α) [P given (D), (N) and Lemma B4].**
- *Hypotheses.* Let |a − ½| = α. The critical line is then a boundary line of S, and the S-depth of a zero ρ ∈ Λ is |β_ρ − ½|. Assume (D) for the L-function.
- *Conclusion.* For every ε > 0 and T ≥ T₀(ε) there is a cut t ∈ [T, 2T], not a zero height, with
  Q̂_{c′}(t) ≤ μ(t) ≤ ε log T, on every line c′ with |c′| < α.

*Proof.*
1. **Reduction.** Φ̃ ≤ 0, so Q̂ ≤ μ.
2. **Per-zero contributions.** μ(t) ≤ Σ_ρ sup_vG″(t + iv, ζ_ρ). Averaged over [T, 2T], a zero contributes ≤ M″_V(w_ρ)/T, plus tails. M″_V(w) ≤ M_V(w) + D(η₀) ≤ m(δ) + D(η₀) for S-depth ≤ δ, and ≤ πα″ always.
3. **Counting.** By (N) at most A_NT log T(1 + o(1)) zeros have heights near [T, 2T]. By (D), O(T^{1−c(δ)}log T) of them have |β − ½| > δ.
4. **Average and Markov.** avg_{[T,2T]}μ ≤ (A_N(m(δ) + D(η₀)) + o(1))log T. Choose δ and η₀ small, then apply Markov. ∎

*Reading.*
- In the edge case, (D) alone gives an exponent → 0. No (S) and no lower count is needed, because the critical-line zeros are boundary zeros of S and cost only O(η₀ log(1/η₀)) each in Φ″.
- (D) is checked for ζ (Selberg, zeta paper, Theorem 1, CP p. 232 [C]) and for Dirichlet L-functions (Montgomery 1969, Theorem 1 [C, primary]).
- So the edge case is closed for these families modulo the remaining factors: the #7871 port, the formalisation, and C5.

**B6 (grid heights in S″) [P, from the #7871 source and main].**
- *The function.* Let ϑ be the entire function of `exists_uniform_heckeMultiplier_rectBoundary` for the type ω (§4). It satisfies:
  - |ϑ(u)| ≤ 1 for |Re u| ≤ X + 2, with X > α;
  - ord_uϑ ≥ (full order of the completed L-function at a + u), for every u;
  - |ϑ| ≥ c/(Y_ω + |k| + 1)^n on the boundary of [−X, X] × [T k, T(k + 1)].
- *Change of variable.* ϑ̃(ζ) := ϑ(iζ) (u = iζ = b + iγ). Take η₀ ≤ X − α.
- *F3 division in S″.* ϑ̃/B″ ∈ H^∞(S″) with norm ≤ sup_{S″}|ϑ̃| ≤ 1. Hence |B″| ≥ |ϑ̃| on the grid segment {Re ζ = T k, |Im ζ| < α″}. This segment lies on a horizontal side of the u-rectangle, since α″ ≤ X.
- *Conclusion.* e^{μ(T k)} ≤ (Y_ω + |k| + 1)^n/c, a polynomial in T, for **every** zero set, shallow zeros included.

This is what Lemma C2.2′ needs at the grid ends of the fringes in Theorem C5.3, step 2.

### 2.6 Prop B2 revisited: the precise extra input

Prop B2 asked that the shallow zeros near the cuts satisfy
  Σ_p e^{−(σ−μ)|γ_p−t_i|}δ_p^{−1/2}/|B_{≠p}(ζ_p)| ≤ T^C.

Theorem B3 removes the condition entirely:
- The factors δ_p^{−1/2} disappear (§2.1).
- The individual factors 1/|B_{≠p}(ζ_p)| are replaced by one contour quantity, e^{μ(t_i)}. The residue form of Ξ_K contains them, but the contour form shows that they cancel down to e^{μ(t_i)}, exactly as at s = 0 (Theorem 3.2).

**The precise extra input is therefore none beyond the cut selection:**
- for polynomial bounds (Lemma C2.2′, C2, C5 cosh): cuts with μ(t) ≤ C log T. These exist for every zero set with the upper count (N), by averaging, as in Prop 3.7 step 2 with S″;
- for the corner term C3: cuts with Q̂_c(t) ≤ (1 − δ)log T. This is Gap O with Q̂_c in place of q_c, which transfers with an o(1) loss (B4.1). In the edge case it follows from (D) alone (B5).

### 2.7 Numerics [N]

The scripts are `r9_xi.py` → `out_r9_xi.txt`, `r9_xi2.py` → `out_r9_xi2.txt` (with `r9_xi2c.py` → `out_r9_xi2c.txt` for two rows its time limit cut off) and `r9_xi3.py` → `out_r9_xi3.txt`.

*Model.*
- α = 1, s = 2.
- 48 zeros on [−12, 12]: a jittered lattice of spacing 0.5 (jitter ±0.12, one site within 0.4 of t₂ removed), with offsets uniform in ±0.6 and every third zero on the centre line.
- Five extra zeros at depth δ: two next to the right cut (at t₂ − 0.2 inside and t₂ + 0.25 outside, on opposite boundary lines), two next to the left cut, one inside.
- Cuts t₁ = −3.05, t₂ = 3.0.
- The true projection norm ‖Π_K‖_{W²_max} (max weight, s = 2) is computed from the exact Gram matrix in arb at 200 bits (`kl.Lam`, weight `maxs2`, which admits boundary zeros).

The rigorous inequality checked is ‖Π_K‖_{W²_max} ≤ ‖Ξ_KU‖_{max}/‖u‖_{max} ≤ √2(sup_{∂S}|Ξ_K| + sup_{∂S}|Ξ′_K|). It holds because:
- the max-weight projection onto Θ^⊥ has norm 1;
- ‖·‖_max ≤ ‖·‖_cosh ≤ √2‖·‖_max;
- multiplication by g on H_2 has norm ≤ sup|g| + sup|g′|.

**Table 1** (residue form Ξ^{res}, η₀ = 0.3, `out_r9_xi.txt`):

| δ | max\|Ξ(ζ_p) − 1_K\| | sup_{\|Im\|≤α+η₀/2}\|Ξ\| | sup_{∂S}\|Ξ\| | sup_{∂S}\|Ξ′\| | μ(t₁), μ(t₂) | true ‖Π_K‖ | √2(sup\|Ξ\| + sup\|Ξ′\|) |
|---|---|---|---|---|---|---|---|
| 0.5 | 1.1·10⁻¹⁶ | 227.5 | 78.1 | 542.7 | 9.87, 7.06 | 456.6 | 878.0 |
| 0.2 | 1.1·10⁻¹⁶ | 106.7 | 36.9 | 254.5 | 9.02, 6.10 | 195.2 | 412.1 |
| 0.05 | 1.1·10⁻¹⁶ | 76.6 | 27.2 | 182.7 | 8.65, 5.68 | 125.2 | 296.9 |
| 10⁻² | 1.1·10⁻¹⁶ | 70.6 | 25.4 | 168.4 | 8.55, 5.57 | 107.8 | 274.0 |
| 10⁻⁴ | 1.1·10⁻¹⁶ | 69.2 | 24.9 | 165.1 | 8.53, 5.55 | 101.5 | 268.8 |
| 10⁻⁸ | 6.7·10⁻¹⁶ | 69.2 | 24.9 | 165.1 | 8.53, 5.55 | 101.3 | 268.7 |
| 0 (on ∂S) | 1.1·10⁻¹⁶ | 69.2 | 24.9 | 165.1 | 8.53, 5.55 | 101.3 | 268.7 |

- At η₀ = 0.15 the same configuration gives sup|Ξ| = 63.5, 40.0, 39.9 for δ = 0.2, 10⁻³, 0. The true ‖Π_K‖ values are as above, and the bound is 427, 258, 257.
- The ratio sup|Ξ|/(1 + e^{μ(t₁)} + e^{μ(t₂)}) is 0.006–0.027 in every run, consistent with B3.2(i).
- The residue form agrees with the contour form (mpmath quadrature over ∂R″) at five points to ≤ 7.1·10⁻¹⁴.
- The largest single residue term is ≤ 3.4·10², so double precision loses at most 10⁻¹³ to cancellation.

*Reading.*
- **Depth-uniformity.** Every quantity converges as δ → 0, and δ = 0 (boundary zeros, which carry one jet at s = 2) is the continuous limit. This holds for Ξ, for the bound and for the true ‖Π_K‖.
- Prop B1's correction would grow like δ^{−1/2}: by a factor (0.5/10⁻⁸)^{1/2} ≈ 7·10³ between δ = 0.5 and δ = 10⁻⁸.
- The bound holds in every row, within a factor 1.9–2.7 of the true norm.
- The cut t₁ is poor (μ(t₁) ≈ 8.5), which is why ‖Π_K‖ ≈ 10². That is deliberate: it tests the inequality, not the cut selection.

**Straddling boundary pair** (same boundary line, at t₂ ± d, δ = 0, η₀ = 0.3).

| d | 0.25 | 0.1 | 0.04 | 0.016 |
|---|---|---|---|---|
| μ(t₂) | 5.57 | 5.61 | 6.98 | 8.79 |
| true ‖Π_K‖ | 101.30 | 101.30 | 101.30 | 101.30 |
| bound | 268.5 | 268.5 | 268.4 | 268.2 |

The left cut dominates both the true norm and the bound at these distances, so this test is inconclusive about the d^{−1/2} growth expected from the pair. It only confirms that μ(t₂) grows like log(η₀/d) per zero, as §2.3 Remark 1 says.

**Table 2** (vertical form Ξ_K, the one Theorem B3 uses, η₀ = 0.3, `out_r9_xi2.txt`).
- *Decay ratio* = max over |Re ζ − t_i| > η₀ and |Im ζ| ≤ α + η₀/2 of |Ξ_K − 1_{(t₁,t₂)}| / Σ_ie^{μ(t_i)−σ″|Re ζ−t_i|} (Lemma B3.2(ii)).
- *Line 0* = sup_y|Ξ_K(y) − 1_{(t₁,t₂)}(y)| against e^{Q̂₀(t₁)} + e^{Q̂₀(t₂)} (Lemma B3.2(iii)), with κ = 0.6.

| cuts | δ | μ(t₁), μ(t₂) | Q̂₀(t₁), Q̂₀(t₂) | sup\|Ξ_K\| | decay ratio | line 0 vs e^{Q̂₁} + e^{Q̂₂} | sup_{∂S}\|Ξ′_K\| | true ‖Π_K‖ | true λ_K | √2(sup\|Ξ_K\| + sup\|Ξ′_K\|) |
|---|---|---|---|---|---|---|---|---|---|---|
| (−3.05, 3.00) | 0.2 | 9.02, 6.09 | 4.01, 2.35 | 106.7 | 0.121 | 0.825 vs 65.6 | 254.3 | 195.17 | 0.4067 | 510.5 |
| (−3.05, 3.00) | 10⁻³ | 8.53, 5.55 | 3.96, 2.42 | 69.4 | 0.127 | 0.823 vs 63.6 | 165.2 | 102.36 | 0.4066 | 331.8 |
| (−3.05, 3.00) | 0 | 8.53, 5.55 | 3.96, 2.42 | 69.2 | 0.127 | 0.823 vs 63.6 | 164.9 | 101.30 | 0.4066 | 331.1 |
| best Q̂: (−4.21, 4.02) | 0.2 | 7.04, 6.08 | 2.30, 2.19 | 42.5 | 0.166 | 0.538 vs 18.9 | 99.0 | 70.14 | 0.4623 | 200.2 |
| best Q̂: (−4.20, 3.74) | 10⁻³ | 6.82, 5.67 | 2.32, 2.24 | 35.7 | 0.171 | 0.566 vs 19.6 | 83.1 | 54.03 | 0.4561 | 168.0 |
| best Q̂: (−4.20, 3.74) | 0 | 6.82, 5.67 | 2.32, 2.24 | 35.7 | 0.171 | 0.566 vs 19.6 | 83.0 | 53.79 | 0.4561 | 167.8 |

The last two rows come from `r9_xi2c.py` (candidate step 0.02 instead of 0.01; r9_xi2's 20-minute limit stopped after the first best-Q̂ row).

*Reading.*
- The decay ratio is 0.12–0.17 in every case, a constant as Lemma B3.2(ii) says. It does not change as δ → 0 (δ = 0 included).
- The line bound of B3.2(iii) holds with a large margin (factor 35–80).
- The rigorous bound on ‖Π_K‖ holds (factor 2.6–3.3).
- Choosing the cuts by Q̂ lowers the bound and the true norm together.
- λ_K = ‖M_eΠ_K‖ is 0.41–0.46 throughout, although ‖Π_K‖ is 54–195. The corner term sees λ_K and the line norm, not ‖Π_K‖, and the line bound e^{Q̂} is what Theorem B3(b) controls.

---

## 3. U1: (Z1) for the frozen zero sets

**What is in the repository** (read-only, `rm-7406f` at 42b57ac8; `rm-7616`, `rm-walls` and `riemann-masullo` agree on these lines).

- `RiemannMasullo/Ch06_LocalGlobal/Sec3.lean:270`:
  `abbrev continuedCompletedHeckeL (χ : U) : ℂ → ℂ := (completedHeckeL_exists_continuation χ).choose`,
  with `local notation "U" => PontryaginDual C𝔽` and `C𝔽 = IdeleClassGroup (𝓞 F) F` (lines 28–32). The spec is at line 276.
- `RiemannMasullo/AppB_AnalyticNT/Sec4b.lean:8164`:
  `def explicitFormulaCompletedHeckeL (χ : U[F]) : ℂ → ℂ := (completedHeckeL_exists_continuation χ).choose`,
  with `U[F] = PontryaginDual C[F]` and `C[F] = IdeleClassGroup (𝓞 F) F` (lines 51–52).
- Both files are `module` files whose declarations sit in `@[expose] public noncomputable section`, in `namespace RiemannMasullo`. So both bodies are visible to importers.
- `completedHeckeL_exists_continuation` is `Ch03_IdelicZeta/Sec2.lean:3724`:
  ∃ L, MeromorphicNFOn L univ ∧ ∀ s : halfPlane, L s = completedHeckeL χ s.

**Conclusion [P, by reading the definitions].** The two functions are the same term, `Classical.choose` of the same proposition. The linking lemma is
```lean
theorem explicitFormulaCompletedHeckeL_eq_continuedCompletedHeckeL
    (χ : PontryaginDual (IdeleClassGroup (𝓞 F) F)) :
    explicitFormulaCompletedHeckeL χ = continuedCompletedHeckeL χ := rfl
```
It belongs in any file importing both `RiemannMasullo.AppB_AnalyticNT.Sec4b` and `RiemannMasullo.Ch06_LocalGlobal.Sec3`. The repository already relies on this definitional equality without naming it:
- `Ch01_Introduction/Sec4.lean:6243` applies `explicitFormulaCompletedHeckeL_zero_re_mem χ hz` to `hz : 0 < MeromorphicOn.divisor (continuedCompletedHeckeL χ) univ z`;
- `:6703` does the same with `zeroOrder(χ, z)`, which is defined at line 73 through `continuedCompletedHeckeL`.

So the elaborator accepts the identification. I did not run Lean.
- My grep finds no `sorry` in `Ch03_IdelicZeta/Sec2.lean`, `AppB_AnalyticNT/Sec4b.lean`, `Ch06_LocalGlobal/Sec3.lean` or `Ch01_Introduction/Sec4.lean`; the matches of `admit` are in docstrings.
- The memory audit (`memory_audit.md`, method and P1-03) computed the import closure of the (Z1) files from their `import` lines: 178 project modules, none of them among the seven project files that contain `sorry`. `lake build --no-build` reports them up to date. Its `#print axioms` probe had not run when it was written.

**The form the frozen file needs.** `Frozen.lean` defines the zeros by `0 < meromorphicOrderAt (continuedCompletedHeckeL χ) z` (lines 79, 169–170), not by the divisor. Only the **closed** strip is used in rounds 7–9 (§1.7, item 2). The statement needed is
```lean
theorem continuedCompletedHeckeL_order_pos_re_mem
    (χ : PontryaginDual (IdeleClassGroup (𝓞 F) F)) {z : ℂ}
    (hz : 0 < meromorphicOrderAt (continuedCompletedHeckeL χ) z) :
    z.re ∈ Set.Icc (0 : ℝ) 1
```

*Proof sketch* (not compiled).
1. **The order is finite.** Show `meromorphicOrderAt (continuedCompletedHeckeL χ) z ≠ ⊤`. If it were ⊤, `MeromorphicOn.meromorphicOrderAt_eq_top_of_isPreconnected` (on `univ`) would make the order ⊤ at s = 2. But there the function equals the completed Euler product, which is non-zero. This is the pattern of `AppB_AnalyticNT/Sec4b.lean:1010–1012`, which uses `hasSum_heckeAsymptoticResidue_order_right` (`:964`, private). The non-vanishing for Re s > 1 is also the second case of the public `completedHeckeL_continuation_zeros` (`Ch03_IdelicZeta/Sec2.lean:5634–5645`); copy that argument.
2. **To the divisor.** `MeromorphicOn.divisor_apply` (with `(continuedCompletedHeckeL_spec χ).1.meromorphicOn`) turns `0 < order` into `0 < MeromorphicOn.divisor (continuedCompletedHeckeL χ) univ z`.
3. **Conclude.** Apply `explicitFormulaCompletedHeckeL_zero_re_mem χ`, through the `rfl` above, as `Ch01_Introduction/Sec4.lean:6243` already does.

In frozen coordinates it reads |a + z.val.2.1 − ½| ≤ ½ for every `z : Z(χ)`: the closed band of round 7.

*Not needed, recorded for completeness.* The repository also proves the open strip for positive divisor, in `Ch01_Introduction/Sec4.lean:7854` (`introTrace_positive_divisor_in_critical_strip`, private). It uses `completedHeckeL_continuation_zeros`, whose Re s = 1 case rests on the private `completedHeckeL_order_nonpos_on_one_line` (`Ch03_IdelicZeta/Sec2.lean:5534`). Its axiom closure was not checked, and nothing here uses it.

---

## 4. U3 and U5: the #7871 port

All references are to `research_poswidth/pr_src/` (the #7871 source copy) and to main (`rm-7406f`).

**U3(i). Who constructs ϑ.**
- Main constructs it, in `exists_uniform_heckeMultiplier_rectBoundary` (`Ch10_TraceSpectral/Sec3_TraceClass.lean:409`; the file contains no `sorry`).
  - It gives β, X with α < β < X, and for every conductor bound A₀ constants c > 0 and n.
  - For every unitary ψ that is trivial, or non-trivial on the norm-one classes with `heckeLogDiscriminantConductor ψ ≤ A₀`, and every archimedean bound Y ≥ 1, it gives an entire ϑ and heights T k ∈ [2k, 2k + 1] with:
    - (∗) `((meromorphicOrderAt (continuedCompletedHeckeL ψ) (a + u)).untop₀.toNat : ℕ∞) ≤ analyticOrderAt ϑ u` for **every** u : ℂ;
    - ‖ϑ u‖ ≤ 1 for |Re u| ≤ X + 2;
    - c/(Y + |k| + 1)^n ≤ ‖ϑ w‖ on `rectBoundary (−X) X (T k) (T (k + 1))`.
  - Its docstring says that ϑ is built from Λ(s, ψ)Λ(s, ψ⁻¹) over shifted Γ-factors (`Sec3_HeckeMultipliers`).
- #7871 calls it in `coshSpectralStripGeometricBlocks_clusters_summable_of_section` (`Sec4b_CoshClustersb_Isolated.lean:871`, `hrect_exists` at 913, the choice of ϑ at 977).
  - It does so for each type ω in some S_j, i.e. the types on which the radial pieces ψ_j of φ do not vanish, with A₀ := Σ_j max(A₀ j, 0) and Y := Y_ω.
  - For the other types the cluster blocks are 0 (lines 952 and 956: the bound is 0 when ω ∉ S_j), and T ω k := 2k.
- **For the port.** Lemma C2.2/C2.2′ need ϑ at the grid ends only for types where A acts non-trivially. These are exactly the types #7871 covers.

**U3(ii). Is `coshStripMult` at least the multiplicity B carries?**
- The question does not arise in this form: (∗) bounds ϑ's order below by the **full** order of the completed L-function at every point. That is ≥ `coshStripMult` (`Sec4b_CoshClustersa_Isolated.lean:116`), which is `spectralStripMultiplicity α s b (order.untop₀.toNat)` ≤ the full order.
- B (in S) carries the interior zeros with their full multiplicity, the same `order.untop₀.toNat` that the frozen `mult(χ, z)` uses. Boundary zeros are not in B.
- B″ (in S″) carries every zero of S̄ with full multiplicity.
- So ϑ̃/B and ϑ̃/B″ are holomorphic, and F3 division applies in both strips [P]. The hypothesis `hϑ_ord` (lines 547–548), stated with `coshStripMult`, is the weaker consequence that #7871 itself uses (lines 1021–1023).
- The zero sets agree: #7871's `CoshStripZero` (`ClustersA:108`) and the frozen `Z(χ)` (`Frozen.lean:169–170`) are the same predicate on `continuedCompletedHeckeL`.

**U3(iii). The summable bounds b.**
- The theorem's conclusion is `Summable (fun p ↦ traceNorm ⟨coshGeometricClusterBlock … (K p), _⟩)` over p = (ω, k) ∈ PontryaginDual C₁ × ℤ, together with the spectral analogue.
- The clusters are K(ω, k) = {zeros of type ω with T ω k ≤ γ < T ω (k + 1)}.
- The per-piece bound (`hpiece`, lines 947–956) is D_j(1 + κ_j(χ ω) + |k|)^{−(d_j + 4)} on S_j.
- So b(ω, k) := Σ_j[ω ∈ S_j]D_j(1 + κ_j + |k|)^{−(d_j+4)} is summable jointly in (ω, k).
- `coshGeometricClusterBlock` = `coshGeometricProjection ∘ coshTestAction ∘ coshClusterProj` (lines 163–172), and `coshClusterProj` = `coshIsometricSection ∘ Φ⁻¹ ∘ quotClusterProj ∘ Φ ∘ coshQuotMk` (`ClustersA:859–866`). With Φ = `coshQuotientEquiv`, an isomorphism of the cosh and max quotients of the same W/Θ, this is S′P_Kq = Π′_K. So the cosh term of the transfer identity is G′AΠ′_K, as Theorem C5.3 step 2 assumes [P from the definitions quoted]. The trace norm is in `CoshIntervalSobolev`; §5.1 of the write-up converts it to W(α, s) at a factor ≤ 2.
- **The basepoint.** The theorem requires χ with χ 1 = 1, trivial on a norm section τ. `exists_sectionTrivial_basepointChoice` (line 268) supplies one. The frozen (a), (c) and (a1′) choose χ existentially, so this is compatible. The frozen (b) quantifies over all χ, but this route does not use it.

**U5(i). Interface matching in Theorem C5.3, step 6.**

The definitions, read in `rm-7616` at commit bd4089b8 (the working tree there has moved on):
- `SpectralKernelSumsTendstoAlong K hd N jet u v κ` (`Sec4b_ClusterGeometric.lean:82`) is
  Tendsto (C ↦ spectralKernelSum (C.disjiUnion K …) N jet u v) atTop (𝓝 κ),
  over finite sets C of cluster indices, in the completed projective tensor product Π(W′, W).
- `spectralSobolevDualEmbedding F a hI hs` (`rm-7616 Ch10_TraceSpectral/Sec2.lean:566`) is Λ ↦ T(Λ ∘ q). Here T : StrongDual W ≃ₗᵢ W′ is a linear isometric equivalence and q the quotient map. The private lemma that follows (line 572) shows that Λ ↦ T(Λ ∘ q) is an isometry onto the annihilator.
- In the frozen kernel, u_j = D((f j).comp Aq) and v_j = S(x j).

*Claim [P].*
‖spectralKernelSum K N jet u v‖_π ≤ ‖Π_KA‖_{S₁(W(α,s))} ≤ 2·rank·‖Π′_KA‖_{H_s}.

*Proof.*
1. **The operator.** The algebraic tensor Σ_j(f_j ∘ A_q ∘ q) ⊗ Sx_j ∈ W* ⊗ W defines the operator w ↦ Σ_jf_j(qAw)Sx_j = SP_KqAw = Π_KAw. This uses A_qq = qA and `Bases`, i.e. biorthogonality and f_j = the jets.
2. **SVD.** Π_KA has finite rank. Write its singular value decomposition Σ_nσ_n⟨·, e_n⟩g_n with orthonormal e_n, g_n. Then Σ_j(f_j ∘ A_q ∘ q) ⊗ Sx_j = Σ_nσ_nλ_n ⊗ g_n in W* ⊗ W, with λ_n := ⟨·, e_n⟩ and ‖λ_n‖ = 1. Both sides define the same finite-rank operator, and W* ⊗ W → Hom(W, W) is injective on algebraic tensors.
3. **Apply T ⊗ id.** Σ_jD(f_j ∘ A_q) ⊗ Sx_j = Σ_nσ_nTλ_n ⊗ g_n. The projective norm is ≤ Σ_nσ_n‖Tλ_n‖‖g_n‖ = ‖Π_KA‖₁.
4. **The last inequality** is round 8 step 6 (Prop 3.9).
5. **Convergence.** Lemma C2.2′ makes the right side O(T^{−N}) per dyadic cluster. So Σ_i‖κ_i‖_π < ∞. In the complete space Π(W′, W), additivity over disjoint unions (`Finset.sum_disjiUnion`) and absolute summability give convergence of the net of finite unions. ∎

*Lean-level gaps, named:*
- a lemma bounding the projective norm of a finite tensor by the nuclear norm of its operator through an SVD (I did not search for one);
- additivity of `spectralKernelSum` over `disjiUnion`.

**U5(ii). New interface point: the grid spacing.**
- #7871's heights satisfy T ω k ∈ [2k, 2k + 1] (spacing 2; consecutive heights 1 to 3 apart).
- The frozen `CornerBound` asks for `T ω k ∈ Icc k (k + 1)`.
- So even the cosh part of the frozen (a2) does not match #7871's index set. It needs the restatement (a2′) of §1.2 in any case.
- In Theorem C5.3 step 2 the nearest grid height is within 3/2 of t_j, not 1. This is the value used throughout, including §1.2 [revised after review r9]. Lemma C5.1 and Lemma C2.2′ do not depend on the fringe width, so nothing else changes.

---

## 5. Sources and the status table

**Sources per family** (from `sources_SD.md`; [C] = read on the page or in the text layer in that check, [C-ref] = checked by the round-8 referee only).

| family | (S) | (D) | RvM main term |
|---|---|---|---|
| ζ | Selberg, zeta paper, **Thm 6, CP p. 253** [C]; Ghosh 1983 Cor. p. 95 [C-ref] | Selberg, zeta paper, **Thm 1, CP p. 232** [C], c(δ) = δ/4; Montgomery 1969 **Thm 1 (4)**, Q = 1 [C], c(δ) = 4δ/(3 − 2δ) − ε; Tsang (2.15) [C-ref] | classical [M]; Trudgian arXiv:1208.5846 **Cor. 1** [C]; Palojärvi **Thm 5.2** [C] |
| Dirichlet, primitive χ (real or complex) | **secondary (Fujii V quoting Fujii I)**: Fujii (V), Acta Arith. 28, **p. 397, (1) and (3)** [C], plus Minkowski [P]. Not in Selberg 1946 | Montgomery, Invent. Math. 8 (1969), **Thm 1 (4)–(5), p. 346** [C, primary]: c(δ) = 4δ/(3 − 2δ) − ε. Not in Selberg 1946 | Fujii (V) **p. 399 §3.1** [C] (one sign); Selberg 1946 **(1.3), CP p. 283** [C] (prime modulus); Trudgian arXiv:1206.1844 **Thm 1** [C] (both signs); Palojärvi **Lemma 5.1 / Thm 5.2** [C], per sign, given Selberg-class membership [M] |
| Hecke, field of degree n ≥ 2 | **no source** | **only δ > ½ − 1/(2n)**: Hinz 1976 **Satz A(b), p. 168** [C], finite-order characters of the narrow ray class group; nothing near δ = 0 | Palojärvi **Thm 5.2** [C], given Selberg-class membership [M]; Dedekind ζ_K: Trudgian **Thm 2** [C] |
| ζ_K, K/ℚ abelian | from the Dirichlet row by the factorisation ζ_K = Π_χL(s, χ\*) [M] | same [M + P] | same |

**Status table** (each row names what it rests on).

| piece | status | rests on |
|---|---|---|
| (Z1) for `Z(χ)`, closed strip | the Lean theorem exists for the same function | `explicitFormulaCompletedHeckeL_zero_re_mem` (Sec4b:8901) + `rfl` (§3). The order form is stated, with a proof route through order ≠ ⊤, `MeromorphicOn.divisor_apply` and that theorem. Not compiled. The memory audit finds the import closure free of `sorry`; its `#print axioms` probe is pending |
| C0: port of #7871 | interfaces identified (U3, U5) | #7871 source; main's `exists_uniform_heckeMultiplier_rectBoundary` |
| C1: transfer identity | [P] | Lemma C2.1 (refereed r8) |
| C2: middle term | [P] for every zero set | Lemma C2.2 (F1 repaired, §1.1) and Lemma C2.2′ (§2.4), given cuts with μ ≤ C log T |
| C5: assembly | [P] modulo the port and the cuts | Thm C5.3 with Q̂; frozen (a1), (a2) restated as (a1′), (a2′); spacing-2 grid (U5) |
| Gap S: λ^{(s)}, tail | [P] at every s > 1 for every zero set | Theorem B3 (new, not refereed); independently S11 + Lemma C_{2m} for α > \|c\| + ½ |
| (H_s), Key Lemma | [P] every s > 0 | Lemma S12 (refereed), F4; Lemmas M1, M2 for the multiplier and M̃_e parts at non-even s (§1.6). No literature input |
| **Gap B** | **constructed: reduced to cut selection** | Theorem B3, Lemma B4 (new, not refereed) |
| Gap O, ζ, a = ½, RvM alone (Prop O10) | every α < 14.35 | C_S = 0.111: Trudgian arXiv:1208.5846 Thm 1 [C]; α\* = 14.3555 recomputed [N, `r9_alphastar.py`]. Asymptotic only: T₀ is astronomically large (review_r7 F1) |
| Gap O, ζ, a = ½ | exponent ¼ + o(1) for every α; o(1) with (D) | (S): Selberg Thm 6 [C]; (D): Selberg Thm 1 [C]; RvM [M] / Trudgian [C]; transfer to Q̂ by B4.1 [P] |
| Gap O, Dirichlet, a = ½ | the same | (S): **secondary**, Fujii (V) [C] + [P]; (D): Montgomery Thm 1 [C, primary]; RvM: Fujii (V) p. 399 [C] |
| Gap O, ζ_K abelian | the same | factorisation [M] + the Dirichlet row |
| Gap O, Hecke deg ≥ 2 | only α < 2/d (Prop O2, upper count) | no (S); (D) only for δ > ½ − 1/(2n) [C, Hinz], which is useless here; RvM via Palojärvi given Selberg class [M] |
| Gap O, edge case \|a − ½\| = α | exponent o(1) | Prop B5: (D) + upper count. So ζ [C] and Dirichlet [C]; not degree ≥ 2 |
| Gap O, Gap B range \|c\| < α < \|c\| + ½ | at a = ½: O2 for α < 2/d; O13 (→ 0) with (S) + (D). For a ≠ ½: (d/2π)X(α, c) + o(1) | as the a = ½ rows; U6 (near-edge a ≠ ½, large dα) still open |
| formalisation | not started | (S), (D) would enter as `Classical input:` hypotheses, like the frozen (b) |

### 5.1 Limits [revised after review r9]

These are the referee's unclear points U1–U5 (review_r9 §2). None affects a conclusion, but each is a limit of what this round establishes.
- **U1. The order-form (Z1) lemma is a sketch.** The `rfl` link is settled. `continuedCompletedHeckeL_order_pos_re_mem`, the form `Frozen.lean` needs, is not compiled. The referee checked its route: the order ≠ ⊤ step copies `hasSum_heckeAsymptoticResidue_order_ne_top` (Sec4b:1006, private) with the public `heckeGammaFactor_ne_zero_of_re_pos` (Ch03/Sec2:386) and `finiteHeckeL_ne_zero_of_one_lt_re` (:4834), and the Mathlib lemmas exist with the signatures used.
- **U2. Axiom closure of main's ϑ-theorem.** `Sec3_TraceClass.lean` has no `sorry`. But its import closure (307 modules) contains `Ch10_TraceSpectral/Sec2.lean` and `Sec3.lean`, which have four `sorry`-proved private theorems (Sec2:8587, 8599, 8611; Sec3:1843). Whether `exists_uniform_heckeMultiplier_rectBoundary` reaches them needs `#print axioms`. The (Z1) closure (AppB/Sec4b ∪ Ch06/Sec3 ∪ Ch03/Sec2, 272 modules) has no `sorry`.
- **U3. (a1′), (a2′), (a3′) are shapes.** They are not elaborated, and they change frozen intermediate statements, which is the coordinator's decision. The frozen half-open convention t₁ ≤ γ < t₂ differs from (a1′)'s strict inequalities; this is harmless, because cuts are not zero heights.
- **U4. (S) for Dirichlet L-functions is still secondary.** It rests on Fujii (V) quoting Fujii (I), which is unread, plus the Minkowski step. This affects Gap O for Dirichlet L-functions at a = ½ in the interior case, not B5.
- **U5. Constants at non-even s are unevaluated.** μ_s(α) and B3's C_s(α) rest on S12's C_σ, which is not evaluated for s > 2. This does not affect the T-dependence.

---

## 6. Probabilities

Same correlation model as rounds 5–8. Base factors C0 0.75, C1 0.85. Starting point: the referee's r8 values.

| factor | r8 referee | now | reason |
|---|---|---|---|
| C2 | 0.85 | **0.87** | F1 repaired at every s with a finite cap; a second, depth-free proof (C2.2′) |
| C5 | 0.8 | **0.82** | U3 and U5 answered from the sources. The ϑ order is the full multiplicity, and step 6 holds with D isometric. (a1)–(a3) still need restating, and the spacing-2 grid is a new interface point |
| Gap S | 0.8 | **0.85** | Lemma C_{2m} is written out, and Theorem B3 gives a second, depth-free route at every s |
| (H_s) | 0.97 | 0.97 | F4 is cosmetic. Lemmas M1–M3 settle the multiplier, M̃_e and uncapped-weight steps at non-even s by proof, removing the last [M] input but adding new, unrefereed proofs |
| Gap B | 0.72 | **0.85** | Theorem B3 constructs the order-s interpolant without depth, and B4/B5 reduce the rest to cut selection. Not 0.95: B3 is new and unrefereed, and the referee may find a gap in the bracket step or the multiplier lemma |
| Gap O (row) | 0.5 | 0.5 | Sources sharpen ζ and Dirichlet (Montgomery primary). Degree ≥ 2 is unchanged (no (S), no (D) near ½), and U6 is open. The edge case is new and positive (B5), but only for the families where (D) is known |
| formalisation | 0.37 / 0.33 | 0.37 / 0.33 | U1 is `rfl` plus one short lemma, but that is a small part of the total |

- Sobolev cluster: 0.85 · 0.97 · 0.85 = 0.70.
- **Row as stated:** 0.75 · 0.85 · 0.87 · 0.82 · 0.5 · 0.70 · 0.37 = 0.059.
- **Instances α < 2/d:** 0.75 · 0.85 · 0.87 · 0.82 · 0.95 · 0.70 · 0.33 = 0.100.

Discounting for Theorem B3 being unrefereed, I report:
- **row ≈ 0.055 (range 0.035–0.07)**;
- **instances α < 2/d ≈ 0.09 (range 0.06–0.12)**.

The ranges cover Gap B ∈ [0.72, 0.9] together with C5 ∈ [0.78, 0.85]. These are modelled judgements, not results.

**The referee's figures** (review_r9 §4) [revised after review r9]. The referee checked Theorem B3 and raised C2 to 0.88, Gap S to 0.87 and Gap B to 0.88, keeping the other factors.

| scope | product | referee r9 | mine |
|---|---|---|---|
| Row as stated | 0.75·0.85·0.88·0.82·0.5·(0.87·0.97·0.88)·0.37 | **≈ 0.06** (range 0.045–0.075) | ≈ 0.055 (0.035–0.07) |
| Instances α < 2/d | 0.75·0.85·0.88·0.82·0.95·0.743·0.33 | **≈ 0.10** (range 0.075–0.13) | ≈ 0.09 (0.06–0.12) |

The difference is my discount for B3 being unrefereed, which the referee's check removes.

---

## 7. Files

| script → output | content |
|---|---|
| `num/r9_xi.py` → `num/out_r9_xi.txt` | residue-form Ξ_K: interpolation, sup bounds, depth-uniformity δ → 0, contour cross-check, true ‖Π_K‖_{W²_max} vs the Ξ bound, η₀ = 0.3 and 0.15, straddling pair |
| `num/r9_xi2.py` → `num/out_r9_xi2.txt` | vertical-form Ξ_K: decay away from the cuts, line-0 bound vs e^{Q̂}, cuts minimising Q̂, ‖Π_K‖ and λ_K |
| `num/r9_alphastar.py` → `num/out_r9_alphastar.txt` | α\* for ζ at a = ½ (Prop O10) with C_S = 0.111 and 0.112: 14.3555 and 13.969 (§1.7) |
| `num/r9_xi3.py` → `num/out_r9_xi3.txt` | a cluster of width 50 (203 zeros): \|Ξ_K − 1\| and \|Ξ^{res}_K − 1\| in the middle and near the cuts, against the envelope of B3.2(ii) |
| `num/r9_xi2c.py` → `num/out_r9_xi2c.txt` | the two rows of r9_xi2 part (c) cut off by the time limit (δ = 10⁻³, 0), on a coarser candidate grid |
| `num/r9_D.py` → `num/out_r9_D.txt` | D(η₀) for η₀ from 0.3 down to 10⁻³, and the averaged inf Φ − inf Φ″ on a random configuration with shallow and boundary zeros |

Nothing was committed, pushed or posted. No checkout and no round 1–8 file was modified. No Lean was run.
