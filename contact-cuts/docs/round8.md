# Round 8: C2 and C5 re-derived, the commutator for every s, Gap O from classical inputs, and the Gap B obstruction

**Issue #7406, row "clusters of zeros at strip width α > 0".** Round 8, 2026-12-01. This round follows `round7.md`, `review_r7.md`, and the referee's check file `contact_cuts_checks.md` (in the package as `referee/checks/`). The earlier documents are unchanged. References "Thm 3.4", … are to `writeup.md`; "S1–S11, O1–O11" are to rounds 6–7. New results are numbered C2.1–C5.3, S12, B1–B2 and O12–O14.

**Erratum (added after review).** This round attributes (S) and (D) for Dirichlet L-functions to Selberg (§0, §4 and the status table). Those citations are wrong. Selberg's 1946 paper on Dirichlet L-functions proves averages over the characters of a prime modulus k, at heights |t| ≤ k^{1/4−ε}, and says nothing about one fixed χ as T → ∞ (`sources_SD.md` §1). For a fixed Dirichlet L-function, (D) follows from Montgomery, Invent. Math. 8 (1969), Theorem 1, p. 346. (S) has only a secondary source, Fujii (V), Acta Arith. 28, p. 397, (1) and (3), which quotes Fujii (I), together with a Minkowski step (`sources_SD.md` §2.2, round 9 §1.3). For ζ, (S) and (D) were later checked against Selberg's zeta paper, Theorems 6 and 1 (`sources_SD.md` §2.6, review_r8 §3.4). The text below is left as it was reviewed, with notes where these corrections apply.

Markers as before: [P] proved here; [C] cited from a source read in this work; [M] from memory; [S] sketch, the gap named; [N] numerical only. New scripts are in `num/` with prefix `r8_`. No sources were fetched. Nothing from the November 2026 RH formalisation was used. The round-7 status of (Z1) is superseded by the verified Lean theorem `explicitFormulaCompletedHeckeL_zero_re_mem` (see the package README). It is still written (Z1) below.

---

## 0. Summary

**Target 1: C2 (middle term) and C5 (assembly), including the fringe lemma.**
- Both are re-derived from the start at s ∈ (1, 2], for α > |a − ½| + ½, given (Z1) and the ported #7871 bounds (§1).
- **C2 is super-polynomially small [P].** It equals −G M_e P′ A Π′_K, and A Π′_K = O(T^{−N}) for every N (Lemma C2.2).
- **C5 holds [P, modulo the #7871 port and the Gap O cuts] with a corrected design (Theorem C5.3).**
  - The clusters must be the ones between good cuts. The grid heights of the frozen `CornerBound` are used only to match the *cosh* term to #7871's clusters.
  - The kernel sums converge absolutely, because ‖Π_K A‖ = O(T^{−N}).
- **One error found in how the earlier rounds can be read.** The fringe lemma holds for the cosh block only. For the project's block it is false in general: a fringe's corner term decays only like T⁻² times a possibly polynomially large line norm (Remark C5.2).
  - So the frozen (a2) `CornerBound`, which is indexed by grid heights, is not what the route proves, and (a3) must be restated with clusters between good cuts.
  - The write-up's §9 already proposed this restatement. The new point is that matching to the grid is possible for the cosh term only.

**Target 2: Gap B.**
- **The obstruction is identified exactly [P] (Prop B1).** For a zero at depth δ_p in the band near ∂S, the s = 0 cut correction C of Lemma C₂ picks up a residue term whose H_2 norm is ≍ δ_p^{−1/2}. So no shrinking of the contour makes C uniformly bounded in H_2, and the round-7 interpolant cannot reach shallow zeros.
- **A conditional extension (Prop B2) [S].** Theorem S11 holds when the shallow zeros satisfy an explicit weighted summability condition near the cuts.
- Gap B remains **open** for α ≤ |a − ½| + ½. It does not affect the instances α ∈ (|a − ½| + ½, 2/d).

**Target 3: non-even s > 2. Closed [P] (Lemma S12).**
- The relative commutator bound ‖h⁻¹[J^σ, h]J^{−σ}‖ ≤ C_σ Σ_{j≤4m+6} ε_j is proved for every σ > 0, as are the right-relative and negative-order versions. The proof is a Taylor expansion of the commutator kernel against the Bessel kernel. The Taylor terms are Fourier multipliers of order −β − j, and the remainder vanishes to high order on the diagonal.
- Consequently Theorem S5, (H_s) and the Key Lemma (Theorem S7) hold for every s > 0.
- Theorem S11 for s > 2 reduces to Lemma C_{2m} (the same proof as C₂, with Leibniz to order m; constants not tracked).
- [N, `r8_commutator.py`] ‖E(h)‖/ε ≈ 0.2, 0.5, 0.6, 0.7, 1.0 at s = 1, 2.5, 3, 3.5, 5, linear in ε.

**Target 4: Gap O in the open cases, from classical inputs [P given M].**
- **Prop O12 (Selberg-type control of S(t), "(S)").** The C_S·log α term of Prop O10 disappears. The exponent becomes (d/2π)K(α, c) + o(1), which equals **d/4 for every α at a = ½**.
  - For ζ, (S) is Selberg's moment theorem [M], so **Gap O is closed for ζ at a = ½ for every α**, not only α < 14.35.
  - The same holds for every d ≤ 3, given (S) for that L-function.
- **Prop O13 (Selberg-type control plus a Selberg-type zero-density estimate, "(D)").** The main term shrinks to (d/2π)X(α, c) + O(δ) for every δ > 0, where X(α, c) is the averaged excess of a zero on the evaluation line.
  - **X(α, 0) = 0 exactly**, so at a = ½ the exponent tends to 0 for **every degree d and every α**.
  - For a ≠ ½, X(α, c) is small: exponent 0.0005–0.08 for d = 1 at |c| ≤ ½α (`r8_band_c.py`). It grows like 0.04dα near the edge |c| → α, which is Gap B territory.
- **Complex Dirichlet characters** need no one-sided explicit count on this route. Selberg's results for L(s, χ) [M] supply (S) and (D). [Erratum: wrong as a citation. See the erratum at the top.]
- **What remains open in Gap O.**
  - (S) and (D) for Hecke L-functions of degree d ≥ 2. I do not know whether they are in the literature for every Grössencharacter [M]. [Audit note: checked only in part. For degree n ≥ 2, (D) is known only near σ = 1. Hinz, Acta Arith. 31 (1976), Satz A, p. 168, saves a power of T only for σ > 1 − 1/(2n), and the Kaczorowski–Perelli bound for the Selberg class, as quoted by Pintz, arXiv:2408.00617, (1.6) and (1.7), concerns only σ > 3/4. No source for (S) was found.]
  - The near-edge cases a ≠ ½ with |a − ½| close to α.
  - Removing the classical inputs, i.e. proving the cut selection from RvM alone.

**Probabilities (§5).** Row as stated ≈ 0.045 (range 0.03–0.06). Instances α < 2/d ≈ 0.085 (range 0.06–0.11). These rest on this round's own re-derivations, which are not yet refereed.

---

## 1. C2 and C5

Throughout §1: s ∈ (1, 2], α > |c| + ½ (c = a − ½), so every zero has depth ≥ δ₀ = α − |c| − ½ by (Z1). The objects are those of the write-up, at order s:
- G, G′: the max-weight and cosh-weight projections onto Θ_s;
- S, S′: the corresponding lifts H → W^s;
- P′ := 1 − G′;
- q: the quotient map;
- A_q: the quotient action, with A_q q = q A (A preserves Θ_s);
- P_K := Σ_{z∈K,m} f_{z,m} ⊗ x_{z,m}, the block projection of the Markushevich basis;
- Π_K := S P_K q and Π′_K := S′P_K q.

### 1.1 The transfer identity, re-derived [P]

**Lemma C2.1.**
- (a) G A S = G′ A S′ + G S′ A_q − A(S′ − S).
- (b) S′ − S = G S′ = −G M_e S′.
- (c) S′ A_q = P′ A S′.

Hence, for every cluster K,
  B_K := G A S P_K q = G′ A Π′_K + G S′ A_q P_K q + A G M_e Π′_K,
and the middle term equals G S′ A_q P_K q = −G M_e P′ A Π′_K.

*Proof.*
1. **(b).** S′ − S ∈ Θ_s, since both lift the same class, and G S = 0. So G S′ = S′ − S. The second equality is Prop 3.9, which holds at every s.
2. **(c).** (1 − G′)w is the element of V′_s with the class of w. Applied to w = A S′v it gives S′ q A S′ v = S′ A_q q S′ v = S′ A_q v.
3. **(a).** A S = A S′ − A(S′ − S), and A(S′ − S) ∈ Θ_s is fixed by G. So G A S = G A S′ − A(S′ − S). By (c), A S′ = S′A_q + G′AS′, and G G′ = G′. Hence G A S′ = G S′ A_q + G′ A S′.
4. **The block.** Multiply (a) on the right by P_K q. For the middle term, (c) gives S′A_q P_K q = P′ A S′ P_K q = P′ A Π′_K. Then G S′A_q P_K q = G(S′A_q P_K q) with S′A_qP_Kq ∈ V′_s = range S′, and (b) gives G S′ w = −G M_e S′ w for every w. ∎

This agrees with `research_poswidth/report.md` §1 (not included), which was checked numerically to 2·10⁻¹¹ at s = 0 and s = 2.

### 1.2 A kills localised cluster projections

**Lemma C2.2 [P, given Lemmas C.1, C₂ and Theorem S5 at order s].**
- *Hypotheses.* Let E be a cluster between two heights u₁ < u₂ in [T/2, 8T] that are not zero heights, with e^{−m_η(u_i)} ≤ T^{C₀} at both ends (m_η as in Lemma C₂).
- *Conclusion.* For every N there is C_N = C_N(α, s, φ, C₀) with
  ‖A Π′_E‖_{H_s→H_s} ≤ C_N T^{−N}  and  ‖Π′_E A‖_{H_s→H_s} ≤ C_N T^{−N}.

*Proof.*
1. **Representation.** Π′_E u = P′_s(χ_E U + C_E), where χ_E is the logistic cutoff of (u₁, u₂) and C_E the cut correction of Lemma C.1. Write P′_s f = f − G′_s f, and split C_E = ψ₁C_E + ψ₂C_E as in Lemma C.2.
2. **Sizes.**
   - ‖χ_EU‖_{H_s} ≤ C‖u‖.
   - ‖h_iψ_iC_E‖_{H_2} ≤ C(1 + β_T)η^{−3/2}(1 + T^{C₀})‖u‖ ≤ T^{C₁}‖u‖, by Lemma C₂ with η ≍ 1/log T.
3. **Localisation.**
   - Let h_cl be the cluster weight of Theorem S11 step 6. It is ≍ 1 on [u₁, u₂] and ≥ e^{tanh(1)·μ·dist(y,[u₁,u₂])} outside, capped at Λ = μT/8.
   - Theorem S5 gives ‖h_cl G′_s(χ_EU)‖ ≤ (1 − x)⁻¹‖h_cl χ_E U‖ ≤ C‖u‖, since |χ_E| ≤ e^{−σ dist} and σ > 2μ. The same holds with h_i for the pieces G′_s(ψ_iC_E), with the bound T^{C₁}.
   - So every piece f of Π′_E u satisfies ‖h f‖_{H_s} ≤ T^{C₁}‖u‖ for the appropriate weight h, and |h| ≥ e^{c μ T} on |y| ≤ T/4.
4. **Multiplying by φ̂.** On boundary values A is multiplication by φ̂, and |φ̂^{(j)}(ζ)| ≤ C_{n,j}⟨Re ζ⟩^{−n} on S̄ (§1.4 of the write-up, differentiated). Split φ̂ = φ̂·1_{|y|≤T/4} + φ̂·1_{|y|>T/4}, smoothly at scale 1.
   - The near-zero part sees the weight: ‖φ̂_{near} f‖_{H_s} ≤ ‖φ̂_{near}/h‖_{mult}‖hf‖ ≤ C e^{−cμT}T^{C₁}.
   - The far part is small itself: ‖φ̂_{far}‖_{mult(H_s)} ≤ C_n T^{−n}.
   - Together ‖AΠ′_E u‖ ≤ C_N T^{−N}‖u‖.
5. **Π′_E A.** The jets of A u are the jets of the function with transform φ̂U. So Π′_E A u = P′_s(χ_E φ̂U + C_E(φ̂U)), where C_E(φ̂U) is the cut correction built from φ̂U.
   - The factor φ̂ appears in every integrand of Lemma C.1, all of which are localised within distance O(log T) of u₁, u₂, where |φ̂| ≤ C_nT^{−n}.
   - Also |χ_Eφ̂| ≤ C_nT^{−n} on S̄ near the cluster, and χ_E is exponentially small elsewhere.
   - The same splitting gives the bound. ∎

**Where the hypothesis e^{−m_η(u_i)} ≤ T^{C₀} comes from.**
- At a cut t with q_c(t) ≤ log T: e^{−m_η(t)} ≤ e^{q_c(t) − Φ̃(t)} ≤ T·e^{|Φ̃(t)|}, and |Φ̃(t)| ≤ |Φ_c(t)| ≤ Σ_m −log tanh(·) = O(log T) at the cuts of Prop 3.7, O2, O10 and O12.
- At a grid height g of #7871: |B| ≥ |ϑ| on the segment {g} × [−α, α], because ϑ/B ∈ H^∞(S) with ‖ϑ/B‖_∞ ≤ ‖ϑ‖_∞ ≤ 1 (F3 division). In #7871 (`Sec4b_CoshClustersb_Isolated.lean`, hypothesis `hϑ_low` on `rectBoundary (-X) X τ₁ τ₂`, X > α), |ϑ| ≥ c_rect/(Y_ω + |k| + 1)^{n_rect}, so e^{−m_η(g)} ≤ T^{n_rect}/c_rect.

**Corollary C2.3 (the middle term) [P under the same inputs].** For a cluster K between cuts of the kind above,
  ‖G S′ A_q P_K q‖_{S₁} = ‖G M_e P′ A Π′_K‖_{S₁} ≤ rank·C·‖AΠ′_K‖ ≤ |K|_mult·C_N T^{−N}.
Over dyadic clusters this is summable. The rank is the number of jets of K, |K|_mult ≲ T log T by (N). G, M_e and P′ have norms ≤ 1 up to the max/cosh factor √2 (Prop 3.9).

*Comparison with round 2.* Round 2 reported "C2 ≈ λ_K·φ̂ near T" and T²·C2 ≤ 5·10⁻³, falling with T (E9). That agrees.

### 1.3 The fringe lemma, and its correct scope

**Lemma C5.1 (fringe lemma, cosh block) [P under the inputs of C2.2].** Let t be a good cut (q_c(t) ≤ log T), g a #7871 grid height with |t − g| ≤ 1, and F the set of zeros with heights between t and g. Then
  ‖G′ A Π′_F‖_{S₁} ≤ |F|_mult·C_N T^{−N}.

*Proof.* The rank is |F|_mult, ‖G′‖ ≤ 1, and Lemma C2.2 applies with E = F, u₁, u₂ = {t, g}. ∎

**Remark C5.2 (what the fringe lemma does not give) [P].** The *project's* block of a fringe, B_F = G A S P_F q, is in general **not** super-polynomially small.
- By Lemma C2.1, B_F = G′AΠ′_F + (middle) + A G M_e Π′_F. The first two terms are O(T^{−N}).
- The corner term factors as 𝒥_c∘R_c(F) (§5.2 of the write-up). There M_e carries the height-T content of Π′_F to height 0 through the bumps p_τ, τ ≍ T, and ‖A G p_τ‖ ≍ τ⁻² exactly.
  - Theorem 5.5 is sharp: E12 gives τ²‖AGp_τ‖ ≈ 0.45–0.50 inside the zeros.
- The line norm ‖R_c(F)‖ is controlled only by the drop at the two ends. At a grid height that drop is only O(log T), so ‖R_c(F)‖ can be T^{C}.
- Hence ‖A G M_e Π′_F‖_{S₁} can be of order T^{C−2}, which is not summable for C ≥ 1.
- **Consequence for the frozen statements.** Matching a good-cut cluster to #7871's grid clusters works for the cosh term only. The frozen (a2) `CornerBound`, indexed by grid heights with λ_K of the grid cluster, is not what this route proves. The assembly (a3) must take its clusters between good cuts. The write-up's §9 item 3 already proposed indexing by contact cuts; this remark shows that the fringe-lemma alternative it mentions is not available for the project's block.

### 1.4 The assembly

**Theorem C5.3 (assembly) [P, modulo (i) the port of #7871's cosh cluster bounds and (ii) Gap O cuts].**
- *Hypotheses.* s ∈ (1, 2], α > |a − ½| + ½, (Z1), and:
  - (i) for each type ω, #7871's grid heights τ_k(ω) and its summable cosh bounds b_k(ω) for the clusters between consecutive grid heights (`Sec4b_CoshClustersb_Isolated.lean`, ported);
  - (ii) for each type ω, cuts t_j(ω) with |t_j| ∈ [2^j, 2^{j+1}], on both sides of 0, with q_c(t_j) ≤ (1 − δ)log|t_j|.
- *Conclusion.* With the clusters K_j := zeros with heights between t_j and t_{j+1}, plus one finite central cluster, the conclusion of the frozen theorem (c) holds:
  - the trace norms of the blocks of finite unions of clusters are bounded;
  - the kernel sums converge along the clusters.

*Proof.*
1. **Splitting.** By Lemma C2.1, B_{K_j} = G′AΠ′_{K_j} + middle + corner, and each piece is linear in the cluster.
2. **Cosh term.**
   - Let g_j be the grid height nearest to t_j, so |t_j − g_j| ≤ 1 after choosing the grid index.
   - K_j differs from the union K′_j of #7871 clusters between g_j and g_{j+1} by the two fringes F_j and F_{j+1}, with signs.
   - Hence ‖G′AΠ′_{K_j}‖₁ ≤ Σ_{k: τ_k ∈ [g_j, g_{j+1})} b_k + Σ_± |F|C_N T_j^{−N} (Lemma C5.1). The max/cosh comparison costs a factor 2 (§5.1 of the write-up).
3. **Middle term.** Corollary C2.3.
4. **Corner term.**
   - Theorem 5.7 at order s holds through the factorisation of §5.2 and Prop 6.1.
   - It uses the order-s Key Lemma (Theorem S7), the line-c bound of Theorem S11(a), and the tail S11(b).
   - Its value is ≲ (log T_j)^{C}T_j^{−1}e^{q_c(t_j)} + (same at t_{j+1}) ≤ (log T_j)^C T_j^{−δ}.
5. **Summation.** Σ_j of the three bounds is finite, because Σ_k b_k < ∞, the other terms are O(T_j^{−δ}(log T_j)^C), and T_j ≍ 2^j. The trace norm of a finite union is at most the sum.
6. **Kernel sums.**
   - The kernel of K in the frozen statement is Σ_{z∈K,m} D(f_{z,m}∘A_q) ⊗ S x_{z,m} ∈ W^{s′} ⊗̂_π W^s.
   - Its projective norm equals the nuclear norm of the operator u ↦ Σ f_{z,m}(A_q q u)S x_{z,m} = S P_K q A u = Π_K A u. On Hilbert spaces the projective tensor norm is the trace norm, and ⟨D f, u⟩ = f(q u).
   - Π_K A = Π′_K A + G M_e Π′_K A by Prop 3.9.
   - So ‖Π_K A‖₁ ≤ 2·rank·‖Π′_K A‖ ≤ |K|_mult C_N T^{−N} (Lemma C2.2).
   - The kernel sums therefore converge absolutely along the clusters, in any order. ∎

**What C5.3 does not cover.**
- α ≤ |a − ½| + ½: Lemma C₂ needs depth. This is Gap B, §2.
- s > 2: Lemma C_{2m} with Leibniz, §3.
- The Lean-level definitions `SpectralKernelSumsTendstoAlong` and the #7871 interfaces. These were read only as far as quoted, and their exact hypotheses must be matched in the port.
- **Status:** C2 is re-derived [P]. C5 is re-derived [P modulo the port and the Gap O cuts], with the correction of Remark C5.2.

---

## 2. Gap B: zeros near the edge, α ≤ |a − ½| + ½

**Where depth is used.** Theorems S5–S7 (the Combes–Thomas estimate, (H_s), the Key Lemma) are uniform in the zero set, boundary zeros included. Depth enters only through Lemma C.1/C₂, the H_2 bound on the s = 0 cut correction C = Π′^{(0)}_K U − P′_0(χU), and hence through Theorem S11, Lemma C2.2 and Theorem C5.3.

**Prop B1 (the obstruction) [P].**
- *Setting.* Let ρ_p be a zero at depth δ_p < η inside the η-band, with U ∈ H_s, s > 1.
- *Claim.* Lemma C.1 then holds with an extra term in B̄C:
  r_p(ζ) := (χ − 1_{(t₁,t₂)})(ζ_p)·Res_{w=ζ_p}[(U/B)(w)k̃(w − ζ)],
  and its contribution B r_p to C has
  ‖B r_p‖_{H_2} ≍ |(χ − 1_{(t₁,t₂)})(ζ_p)|·|U(ζ_p)|·δ_p^{−1/2}/|B_{≠p}(ζ_p)|  as δ_p → 0.
- *Proof.*
  1. The residue terms of I_η and Ψ at ζ_p combine with the coefficient (χ − 1_{(t₁,t₂)})(ζ_p), by linearity of the two contour integrals.
  2. For a simple zero, Res = U(ζ_p)k̃(ζ_p − ζ)/B′(ζ_p), and B(ζ)k̃(ζ_p − ζ) = −K(ζ, ζ_p)B_{≠p}(ζ) by F4.
  3. |B′(ζ_p)| = |b_p′(ζ_p)||B_{≠p}(ζ_p)|, with |b_p′(ζ_p)| = (π/4α)/sin(πδ_p/2α) ≍ 1/(2δ_p).
  4. ‖K(·, ζ_p)B_{≠p}‖_{H_2} ≍ ‖∂_ζK(·, ζ_p)‖_{L²(∂S)} ≍ δ_p^{−3/2}, because the Szegő kernel at depth δ has width δ on the near boundary line.
  5. |U(ζ_p)| stays bounded for u ∈ H_s, s > 1 (Lemma 7.1). The product is ≍ δ_p^{−1/2}. ∎

**Consequence.**
- The coefficient decays like e^{−σ dist(γ_p, {t₁, t₂})}, but nothing bounds δ_p from below for zeros near the line Re w = a ± α inside the critical strip.
- So C ∉ H_2 uniformly in the depth, and no choice of η or of the cuts repairs the round-7 interpolant.
- The true object Π′^{(s)}_K is continuous in the depth (Corollary 7.1′ for finite sets). The divergence is an artefact of building the order-s interpolant from the s = 0 projection.

**Prop B2 (conditional extension) [S].** Theorem S11 and Lemma C2.2 remain true if the zeros of depth < δ₀ satisfy, near each cut t_i,
  Σ_{p: depth < δ₀} e^{−(σ−μ)|γ_p − t_i|}·δ_p^{−1/2}/|B_{≠p}(ζ_p)| ≤ T^{C}.
- *Sketch.* Add the residue terms of Prop B1 to Lemma C.1. Bound each by the right side of Prop B1 times the weight e^{μ|γ_p − t_i|}. Run Lemma C₂ for the rest, with η := δ₀/2 and β taken over the deep zeros only.
- *Gap.* The factor 1/|B_{≠p}(ζ_p)| is not controlled when shallow zeros cluster. The weighted sum is not known to be finite for L-function zeros.
- *Note.* Under a zero-density estimate (D) [M] such zeros are rare in count but not excluded near a given height, and a single zero with δ_p = e^{−T} breaks the condition.

**Status.** Gap B is **open** for α ≤ |a − ½| + ½. The remaining task is precise: an order-s cut correction that is not built from the s = 0 projection.
- One candidate: the order-s cluster projection of the shallow zeros alone, which are polynomially conditioned (Prop 7.4).
- Its coupling to the deep zeros would go through the Λ-free Combes–Thomas estimate (Theorem S5).
- This was not carried out.

---

## 3. Non-even s > 2: Lemma S12

Notation as in round 7 §2.3: J := ⟨D_y⟩, G_β := the kernel of J^{−β} (positive, ∫ = 1, subordination formula), and ε_j := sup|h^{(j)}/h| on the boundary lines. For the two-centred weight ε_j ≤ C_jε^j, and for the exponential weight (A ≥ 1) ε_j ≤ C_jμ.

**Lemma S12 [P].** Let σ > 0, write σ ∈ (2m, 2m + 2] with m ≥ 0, and put β := 2m + 2 − σ ∈ [0, 2). Then, for ε₁ ≤ ¼,
  ‖h⁻¹[J^σ, h]J^{−σ}‖_{L²} ≤ C_σ Σ_{j=1}^{4m+6} ε_j.
The same bound holds for the right-relative operator [J^σ, h]J^{−σ}h⁻¹, for the negative-order versions h⁻¹[J^{−σ}, h]J^{σ} and [J^{−σ}, h]J^{σ}h⁻¹, and with h⁻¹ in place of h.

*Proof (left-relative; the others are the same with the Taylor expansion taken around the other variable).*
1. **Reduction.** If β = 0, J^σ = (1 − ∂²)^{m+1} is differential, and the claim is Leibniz:
   h⁻¹[J^σ, h]J^{−σ} = Σ_{1≤l≤2m+2} c_l (h^{(l)}/h)∂^{2m+2−l}J^{−σ},
   each term with norm ≤ c_lε_l. Otherwise write J^σ = (1 − ∂²)^{m+1}J^{−β}, so that
   [J^σ, h] = (1 − ∂²)^{m+1}[J^{−β}, h] + [(1 − ∂²)^{m+1}, h]J^{−β}.
   The second piece gives h⁻¹[(1 − ∂²)^{m+1}, h]J^{−(2m+2)}, bounded by Leibniz as above.
2. **Taylor expansion of the first piece.** [J^{−β}, h] has kernel G_β(y − y′)(h(y′) − h(y)). With N := 2m + 2, write
   h(y′) − h(y) = Σ_{j=1}^{N} h^{(j)}(y)(y′ − y)^j/j! + R_N(y, y′).
3. **Taylor terms.** The j-th term is the operator h^{(j)}·K_j, where K_j is convolution by G_β(u)(−u)^j/j!. This is the Fourier multiplier m_j(ξ) = (i∂_ξ)^j⟨ξ⟩^{−β}/j!, of order −β − j: |m_j(ξ)| ≤ C⟨ξ⟩^{−β−j}. Hence
   h⁻¹(1 − ∂²)^{m+1}h^{(j)}K_jJ^{−σ} = Σ_{l≤2m+2} c_l (h^{(j+l)}/h)∂^{2m+2−l}K_jJ^{−σ}.
   The multiplier ∂^{2m+2−l}K_jJ^{−σ} has order 2m + 2 − l − β − j − σ = −l − j ≤ −1. So the j-th term has norm ≤ C Σ_l ε_{j+l}.
4. **Remainder.** Its kernel is h(y)⁻¹(1 − ∂_y²)^{m+1}[G_β(y − y′)R_N(y, y′)].
   - ∂_y R_N = −h^{(N+1)}(y)(y′ − y)^N/N! (differentiate the Taylor polynomial in its centre).
   - So |∂_y^l R_N|/|h(y)| ≤ C Σ_{i≤l} ε_{N+i}|u|^{N+1−l}e^{ε₁|u|}, and |R_N|/|h(y)| ≤ ε_{N+1}|u|^{N+1}e^{ε₁|u|}/(N+1)!.
   - The derivatives of G_β are |G_β^{(k)}(u)| ≤ C|u|^{β−1−k}e^{−|u|/2} for u ≠ 0 (round 7, step 2).
   - The worst product |u|^{β−1−k}|u|^{N+1−l} with k + l ≤ 2m + 2 has exponent ≥ β + N − 2m − 2 ≥ β ≥ 0. It is integrable, and the function is C^{2m+1} with an integrable derivative of order 2m + 2, so the distributional derivative is the pointwise one.
   - Schur's test, with e^{ε₁|u|} absorbed by e^{−|u|/2}, bounds the remainder by C Σ_{N+1≤j≤N+2m+3} ε_j. Composition with J^{−σ}, of norm ≤ 1, is harmless.
5. **The other versions.** For [J^σ, h]J^{−σ}h⁻¹, expand around y′, divide by h(y′), and let (1 − ∂²)^{m+1} act on the first variable. The terms become multiplier∘(h^{(j)}/h)-type operators with the same orders. For the negative order, (1 − ∂²)^{m+1} is moved to the right of the kernel by J^{σ} = J^{−(2m+2−σ)}(1 − ∂²)^{m+1}, and the same expansion applies. ∎

**Consequences.**
- Round 7 §2.3, step 4, uses only the left- and right-relative bounds. So Lemma S4″ and **Theorem S5 hold for every s > 0**, with x = O(Σ_j ε_j(1 + α)).
- **Corollary S6 ((H_s)) and Theorem S7 (the Key Lemma at order s) hold for every s > 0** [P].
- For Theorem S11 at s ∈ (2m − 2, 2m], use H_{2m} ⊂ H_s and Lemma C_{2m}: Lemma C₂ with Leibniz to order m, |B^{(k)}| ≤ C_k(β + 1/δ₀)^k on ∂S (Cauchy estimates for the reflected B′/B), and the kernels k̃^{(j)} with norms ≲ η^{−j−1/2}. The loss is (1 + β_T)^mη^{−m−1/2} [P, constants not tracked].
- **Numerics** (`r8_commutator.py` → `out_r8_commutator.txt`). Periodic y-model (P = 320, N = 2048), alias-free inputs |ξ| ≤ 8, two-centred weights, sup over three centres:

| s | ‖E(h)‖ at ε = 0.01, 0.02, 0.05 | ‖E(h)‖/ε at ε = 0.05 |
|---|---|---|
| 1 | 0.0012, 0.0038, 0.0101 | 0.20 |
| 2.5 | 0.0031, 0.0094, 0.0254 | 0.51 |
| 3 | 0.0037, 0.0113, 0.0304 | 0.61 |
| 3.5 | 0.0043, 0.0132, 0.0355 | 0.71 |
| 5 | 0.0061, 0.0188, 0.0507 | 1.01 |

The right-relative norms agree to 4 digits. The growth is linear in ε, with constant ≈ σ/2.5, consistent with the leading symbol σξ⟨ξ⟩⁻²·h′/h. (At ε = 0.01 the periodisation lowers the effective ε.)

---

## 4. Gap O from classical inputs

Notation of round 7 §3. Fix a type and its L-function L, of degree d, and let S_L(t) be the argument term of its Riemann–von Mangoldt formula for one sign of γ.

**Hypothesis (S) (Selberg-type control of S).** For every ε > 0 and A > 0 the set
  {t ∈ [T, 2T] : |S_L(u)| > ε log T for some |u − t| ≤ (log T)^A}
has measure o(T).
- [M] For ζ this follows from Selberg's moment theorem, ∫_T^{2T}|S(t)|^{2k}dt ≪_k T(log log T)^k.
  - Put a grid of spacing 1/log T on the window.
  - Between grid points S changes by O(1), because N is monotone.
  - A union bound with k = 2 over the grid points of the window leaves a bad set of measure ≪ T(log T)^{A+1}(log log T)²/(ε log T)⁴, which is o(T) for A < 3. The proofs below use A = 2.
- [M] Selberg proved the same moment bounds for Dirichlet L-functions, real or complex. [Erratum: wrong as a citation. See the erratum at the top.]
- [M] For Hecke L-functions of degree d ≥ 2 I do not know a reference. [Audit note: checked only in part, see the note in §0 on degree d ≥ 2.]

**Hypothesis (D) (Selberg-type zero density).** For every δ > 0 there is c(δ) > 0 with
  #{ρ : |β − ½| > δ, T ≤ γ ≤ 2T} ≪ T^{1−c(δ)}log T.
- [M] For ζ: Selberg, N(σ, T) ≪ T^{1−(σ−½)/4}log T. Dirichlet L-functions: also Selberg [M]. Hecke L-functions of degree ≥ 2: not known to me. [Erratum: the Dirichlet citation is wrong, see the erratum at the top. Audit note: for degree ≥ 2 see the note in §0.]

**Prop O12 [P given (Z1), (S) and the main term of RvM].** Let α ≥ |c| + ½. For large T there is a cut t ∈ [T, 2T] with
  q_c(t) ≤ ((d/2π)K(α, c) + o(1))log T.
At a = ½ this is (d/4 + o(1))log T for every α ≥ ½. For α < ½, Prop O2 gives αd/2 < d/4.

*Proof.* Prop O10, with the lower count replaced.
1. **The good set.** Put ρ := (α/κ)(C log T) and let t range over the good set I_g ⊂ I = [x, x + (log T)²]. Here I_g consists of the t for which |S_L(u)| ≤ ε log T for all |u − t| ≤ ρ + (log T)². By (S), |I∖I_g| = o(|I|) for most windows I.
2. **The lower count.** For y within ρ of a good t and r ≤ ρ, N_y(r) ≥ (d/π)r log T − 2ε log T − O(r). Step 2 of Prop O10 then gives Φ_c(y) ≤ −(d/2π)log T·[∫g_c − 2∫_0^{X_ε}g_c], with X_ε := 2πε/d.
3. **Far y.** For |y − t| > ρ the penalty κ|y − t|/α exceeds the O(log T) depth.
4. **Average.** Average q_c over I_g. The vertical part is at most |I|/|I_g| = 1 + o(1) times the full average (step 1 of Prop O10). Let ε → 0. ∎

**Corollary O12.1 [P given (Z1) and Selberg's moment theorem, M].**
- For ζ at a = ½, Gap O holds for **every α > 0**, with exponent ¼ + o(1). This replaces the threshold α\* = 14.35 of Prop O10.
- The same holds for Dirichlet L-functions (Selberg [M]). [Erratum: wrong as a citation. See the erratum at the top.]
- It also holds for every L-function of degree d ≤ 3 that satisfies (S).

**Prop O13 [P given (Z1), (S) and (D)].** Let α > |c| and δ ∈ (0, α − |c|). For large T there is a cut t ∈ [T, 2T] with
  q_c(t) ≤ ((d/2π)X_δ(α, c) + o(1))log T,  X_δ(α, c) := sup_{|w−c|≤δ}M_V(w) − ∫_ℝ g^δ_c,
with g^δ_c(x) := inf_{|w−c|≤δ}G(x + ic, iw) and V as in Lemma O8 (V ≤ min(α, |c| + ½)).
- At c = 0: X_δ(α, 0) = πα − π(α − δ) = πδ, so the exponent is dδ/2 + o(1) for every δ: **it tends to 0, for every d and α > 0.**
- For c ≠ 0, X_δ → X(α, c) := M_V(c) − 2πG₁(c, c) as δ → 0. This is the averaged excess of a zero on the line, and X ≤ πc²/α.

*Proof.* As in Prop O12, with two changes.
1. **Lower count.** Only zeros with |Im ζ − c| ≤ δ are counted. For t outside a set of measure 2ρ·#(off-band)/ε log T = o(T) (by (D)), the off-band zeros within ρ of t number at most ε log T. So the narrow-band count satisfies the same lower bound up to 3ε log T.
2. **Vertical part.** Off-band zeros contribute at most πα each and are o(log T) per unit height on average. Near-band zeros contribute ≤ sup_{|w−c|≤δ}M_V(w).
3. **c = 0.** M_V(w) ≤ πα, with equality at w = 0. By Lemma O8 and the symmetry of the modulus formula, g^δ_0(x) = G(x, iδ), and ∫G(x, iδ)dx = 2πG₁(0, δ) = π(α − δ). ∎

**Numbers for c ≠ 0** (`r8_band_c.py` → `out_r8_band_c.txt`; exponent for d = 1 is X/2π).

| α | c = 0.1 | 0.25 | 0.5 | 1 | 2 | near edge (c = 0.9α) |
|---|---|---|---|---|---|---|
| 1 | 0.0011 | 0.0065 | 0.0240 | — | — | 0.040 |
| 2 | 0.0005 | 0.0033 | 0.0131 | 0.0479 | — | 0.079 |
| 5 | 0.0002 | 0.0014 | 0.0054 | 0.0211 | 0.0803 | 0.198 |
| 10 | 0.0002 | 0.0007 | 0.0027 | 0.0108 | 0.0423 | 0.396 |

X is about a fifth of its bound πc²/α. Near the edge it grows like 0.25α, i.e. an exponent of ≈ 0.04dα. That case has zeros of the line Re w = ½ close to the boundary of the strip, which is Gap B.

**Complex Dirichlet characters.** No one-sided explicit count is needed on this route. (S) and (D) for L(s, χ) [M, Selberg] suffice. [Erratum: wrong as a citation. See the erratum at the top.] An explicit one-sided count (Palojärvi, arXiv:1709.07170, Theorem 5.2, as quoted in the package README) would give Prop O10 with a numerical threshold, but its constant was not evaluated.

**Degree d ≥ 4 with α ≥ 2/d.** Prop O13 closes these cases at a = ½ given (S) and (D) for the L-function. Without (D), Prop O12's main term d/4 ≥ 1 gives nothing. E17″ (round 7) indicates that d/4 is the right size for cuts near symmetric steps, so (D), or another input on the real parts, is genuinely needed for d ≥ 4.

**Prop O14 (what remains) [P as a statement of the inputs].** On this route, Gap O for a type of degree d at a = ½ and every α > 0 holds given (Z1), (S) and (D) for its L-function. With (S) alone it holds for d ≤ 3. With RvM alone it holds for α < α\*(d, C_S) (Prop O10). The inputs (S) and (D) are classical for ζ and for Dirichlet L-functions [M]. [Audit note: checked only in part. For ζ both are checked (`sources_SD.md` §2.6). For Dirichlet L-functions (D) is Montgomery 1969, Theorem 1, and (S) has only a secondary source, Fujii (V), p. 397 (`sources_SD.md` §2.2).] They are the same kind of input as the frozen statement (b) (`regularCuts`), which already carries a `Classical input:` docstring citing Selberg. For Hecke L-functions of degree ≥ 2 a source has to be found. [Audit note: see the note in §0 on degree d ≥ 2.]

---

## 5. Status table and probabilities

| piece | before this round | now |
|---|---|---|
| C2 (middle term) | sketch, never rechecked | **[P]** super-polynomially small at s ∈ (1, 2] (any s with Lemma C_{2m}), α > \|a − ½\| + ½ (Cor C2.3) |
| C5 (assembly) incl. fringe lemma | sketch, never rechecked | **[P] modulo the #7871 port and the Gap O cuts** (Thm C5.3). The fringe lemma is valid for the cosh term only (Remark C5.2). Frozen (a2)/(a3) need restating with clusters between good cuts |
| Gap S, (H_s), Key Lemma | s ∈ (1, 2] ∪ 2ℕ | **every s > 0** (Lemma S12) |
| λ^{(s)}, C3 tail | s ∈ (1, 2], α > \|a − ½\| + ½ | the same, plus s > 2 with constants not tracked (Lemma C_{2m}) |
| Gap B, α ≤ \|a − ½\| + ½ | open | **open**. Obstruction identified (Prop B1), conditional extension (Prop B2, sketch) |
| Gap O, ζ at a = ½ | α < 14.35 from RvM | **every α**, given Selberg's moment theorem [M] (Cor O12.1) |
| Gap O, complex Dirichlet | open | **every α at a = ½**, given (S) and (D) [M, Selberg] [Erratum: wrong as a citation. See the erratum at the top.] |
| Gap O, d ≥ 4 | open | at a = ½ **given (S) and (D)** for the L-function. These inputs are not known to me for Hecke L-functions |
| Gap O, a ≠ ½ | numerical K only | exponent (d/2π)X(α, c) + o(1) given (S), (D). Small except near the edge |

**Probabilities** (same correlation model; base factors C0 0.75 and C1 0.85 unchanged; C2 0.7 → 0.9, C5 0.8 → 0.85).

| scope | Gap O | Sobolev cluster (Gap S × (H_s) × Gap B) | formalisation | product |
|---|---|---|---|---|
| **Row as stated** (every F, ω, α ≥ 0, s > 1) | 0.45 (classical inputs for degree ≥ 2 not located) | 0.82 × 0.97 × 0.75 = 0.597 | 0.37 | 0.75·0.85·0.9·0.85·0.45·0.597·0.37 = **0.048** |
| **Instances α < 2/d** | 0.95 | 0.597 (Gap B still needed for α ≤ \|c\| + ½) | 0.33 | 0.75·0.85·0.9·0.85·0.95·0.597·0.33 = **0.091** |

Accounting for this round's results being unrefereed (C2, C5 and S12 are new derivations), I report **≈ 0.045 (range 0.03–0.06)** for the row and **≈ 0.085 (range 0.06–0.11)** for the instances α < 2/d.

**Scripts this round.**

| script → output | content |
|---|---|
| `r8_commutator.py` → `out_r8_commutator.txt` | relative commutators of J^σ for s = 1, 2.5, 3, 3.5, 5 (Lemma S12) |
| `r8_band_c.py` → `out_r8_band_c.txt` | the per-zero excess X(α, c) for on-line zeros at c ≠ 0 (Prop O13) |

Nothing was committed, pushed or posted. No repository checkout was edited, and the earlier documents are unchanged.
