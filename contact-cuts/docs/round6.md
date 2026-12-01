# Round 6: Gap S and Gap O at strip width α > 0

**Issue #7406, row "clusters of zeros at strip width α > 0".** Round 6, 2026-12-01. This document continues `writeup.md` (round 5, revised) and answers the referee's remaining points in `review.md` (second round, §D). It does not replace the write-up; every reference "Thm 3.4", "Prop 6.1", … is to `writeup.md`. New results are numbered S1–S8 (Gap S) and O1–O7 (Gap O).

Markers as in the write-up: [P] proved here, completely; [C] cited from a source read in this work; [M] from memory; [S] sketch, the gap is named; [N] numerical evidence only, the script is named. New scripts are in `num/` with prefix `r6_`. No new arXiv sources were needed or read this round (§4).

---

## 0. Summary

### 0.1 Gap S

1. **A Combes–Thomas estimate for the order-s projection that does not see the zeros (Theorem S5) [P at s ∈ (0, 2] ∪ 2ℕ; S otherwise].**
   - The mechanism: multiplication by a holomorphic, zero-free function h maps the zero-jet subspace Θ_s onto itself, for *every* zero set, boundary zeros with their admissible jets included (Lemma S2).
   - An abstract lemma (Lemma S1) turns this invariance into the bound ‖H P′_s H⁻¹ − P′_s‖ ≤ x/(1 − x), where x is computed from h, J^s and P₊ alone (Lemma S3). B, its derivatives and the depth of the zeros never enter.
   - This corrects round 3, which had the rate μ₀ ≍ 1/(1 + αβ₁): the rate is μ ≍ min(1, 1/α), uniformly in Λ.
   - Numerics [N, E16, `r6_holoCT.py`, `r6_holoCT_b.py`]: the conjugation defect is 0.02–0.07 at ε = 0.05 and 0.15–0.37 at ε = 0.15, the same (±30%) for interior, near-boundary (depth 0.02α) and tightly clustered zeros, at s = 0, 2 and 3.5. The bound x/(1 − x) holds in every run where the discretisation keeps Θ invariant.
2. **Hypothesis (H_s) of Prop 6.1 holds, in a holomorphic-weight form (Corollary S6) [P for s ∈ (0, 2] ∪ 2ℕ].** Hence the Key Lemma holds at order s, ‖A G_s p^{(c)}_τ‖_{H_s} ≤ C_{KL,s}⟨τ⟩⁻², with C_{KL,s} independent of the zero set, also with boundary zeros (Theorem S7).
   - At s = 2 every constant is explicit: the Neumann condition δ_X ≤ ¼ holds with ε₂ := 10⁻³·min(1, 1/α) (δ_X ≤ 0.143 for α ∈ [0.05, 10]; `out_r6_S2constants_alpha.txt`).
   - For non-even s > 2 one ingredient is missing, a relative commutator bound for J^{s/2} (named in §1.5); numerics at s = 3.5 behave like s = 2.
3. **λ^{(s)}_K and the order-s tail of C3 (referee D2): reduced to one estimate (Theorem S8) [P modulo Lemma C_s, which is S].**
   - Both are bounded by C·(1 + max_i e^{q_c(t_i)}), times the order-s norm of the boundary values of the cut correction C (Lemma C_s, the round-3 shrunken contour).
   - Lemma C_s costs a power of (β + 1/δ₀): polylog after truncation (Lemma 4.2), but it needs zeros at depth ≥ δ₀. The shallow zeros remain Gap B.
   - What is new: the contact slope κ no longer depends on β (κ ≤ c·min(α, 1)), because the localisation of G′_s is now β-free.

### 0.2 Gap O

4. **The target can be weakened [P].** The C3 dyadic sum (§5.5 of the write-up) and hypothesis (E) need only log Q, q ≤ (1 − δ)log T, not T^{o(1)} (§2.1).
5. **For α < 2/d, Gap O is closed [P given RvM] (Proposition O2).** This was already round 1's Prop 5. Here it is restated in the present framework, for every line c and every a.
   - Averaging the cut over windows gives q_c(t) ≤ (αd/2 + ε)log T with no hypothesis on real parts, and that exponent is < 1 exactly when α < 2/d.
   - Whether the row needs α ≥ 2/d depends on how α is fixed downstream; I could not determine this from the scope documents (§2.2).
6. **Horizontal evaluation lines cannot close Gap O for large α (Proposition O3) [S + N].**
   - Take the "step" configuration: a lattice of density L/2π, with zeros on Im ζ = +α/2 below height 0 and on −α/2 above it. For *every* partition into clusters by vertical cuts and *every* choice of one horizontal line per cluster, some cut has q_c ≥ αL/16 − C log L, and Q_c ≥ e^{q_c}/(CL).
   - With L = d log T (the RvM density), this forces Q_c ≥ T^{αd/16 − o(1)}. That exceeds T^{1−δ} once α ≥ 16/d.
   - Yet the exact λ′_K is 0.20–0.50 on the step clusters (0.20–0.56 over all of E15) [N, E15, `r6_step.py`]. So the line-c estimate (Thm 3.4) is inherently lossy, and Gap O as posed (vertical cuts, one horizontal line per cluster) is false for some configurations allowed by RvM. Only the range 2/d ≤ α < 16/d is undecided on lines.
7. **Evaluation curves (Lemma O4, Theorems O5, O6) [P].** Lemma 3.3, Theorem 3.4 and Theorem 5.7 hold with the line Im ζ = c replaced by any Lipschitz graph ℓ = {y + iφ(y)} with |φ| ≤ α − δ. The constants depend only on Lip φ and δ, and the drops are measured on ℓ.
   - Where the valley of the potential moves with height (step, ramp), the best horizontal line has a per-window drop that grows linearly in αL (4.4 → 9.4 and 2.6 → 6.3 at αL = 40 → 80), while a valley-following curve keeps it at 0.0–0.3 [N, E17, `r6_curves.py`].
   - Where the valley is flat (random real parts, short blocks), lines already give per-window drops ≤ 0.17. My crude curve construction is worse on one such case (1.23), so the curve must be chosen adaptively.
8. **What remains of Gap O (Conjecture O_ℓ, §2.5; region cuts, §2.6) [open].** Existence, in each dyadic range, of a Lipschitz curve and contact cuts on it with q_ℓ ≤ (1 − δ)log T, for α ≥ 2/d.
   - A local minimax duality (Proposition O7 [P, topological input M, not checked against a source, see the audit note in §2.6]) gives zero drop inside a window for region cuts with curved evaluation paths.
   - The open part is precisely: (i) gluing the windows into one evaluation path per cluster with the κ-slope condition, and (ii) length and transversality bounds for the minimax paths.

### 0.3 Status table (changes against the write-up)

| piece | write-up | now |
|---|---|---|
| (H_s)(a) and (b), Prop 6.1 | [S] | **[P]** for s ∈ (0, 2] ∪ 2ℕ (holomorphic weights, Cor S6); [S] for other s (one named commutator lemma) |
| Key Lemma at order s | reduced to (H_s) | **[P]** for s ∈ (0, 2] ∪ 2ℕ, uniform in Λ including boundary zeros (Thm S7) |
| Combes–Thomas rate for G′_s | μ₀ ≍ 1/(1 + αβ₁) (round 3, [S]) | **μ ≍ min(1, 1/α), independent of Λ [P]** (Thm S5) |
| λ^{(s)}_K at contact cuts; C3 tail at order s | [S] | **[P] modulo Lemma C_s [S]** (Thm S8); needs depth ≥ δ₀ (Gap B for shallow zeros) |
| Gap O for α < 2/d | implicit (round 1) | **[P given RvM]** (Prop O2) |
| Gap O on horizontal lines | open | **false for α ≥ 16/d** on an RvM-admissible configuration [S + N] (Prop O3); undecided for 2/d ≤ α < 16/d |
| Thms 3.4, 5.7 on Lipschitz curves | — | **[P]** (Thms O5, O6) |
| Gap O on curves, α ≥ 2/d | — | open (Conjecture O_ℓ; minimax duality, Prop O7) |

**Probability that the row closes on this route: ≈ 0.045 (range 0.03–0.06)**, up from 0.032. The derivation is in §3.

### 0.4 How the results plug into the write-up

- §6, Prop 6.1: replace hypothesis (H_s) by Corollary S6. Prop 6.1 then holds unconditionally for s ∈ (0, 2] ∪ 2ℕ, with the modifications listed in §1.7 (ρ is replaced by the holomorphic weight H).
- §6, definition of Θ_s: replace by Definition 1.1 below (referee D3).
- §5.5, Theorem 5.7 at order s: the tail term is Theorem S8(b).
- §3.2 and §5.5: Theorems O5 and O6 are the curve versions of Theorems 3.4 and 5.7. The line versions are their special case φ ≡ c.
- §8: new numerics E15 (step), E16 (holomorphic CT), E17 (curves).
- §10: the probability table is replaced by §3.

---

## 1. Gap S

### 1.1 Setting

Fix s ≥ 0. On each boundary line write J := ⟨D_y⟩ (the y-Fourier multiplier that corresponds to multiplication by ⟨x⟩ in the x-picture). L²_s(∂S) is the space of pairs f = (f₊, f₋) with ‖f‖²_s = (1/2π)Σ_±‖J^{s/2}f_±‖², and ⟨f, g⟩_s = ⟨J^s f, g⟩_{L²(∂S)}. P₊ (the Szegő projection, F2) and M̃_e (Poisson convolution, F2) commute with J. H_s := W^s_cosh ≅ H² ∩ L²_s(∂S), and P₊ is the L²_s-orthogonal projection onto H_s (write-up §6).

**Definition 1.1 (Θ_s, referee D3) [P].** Let Λ be a zero set in S̄ with multiplicities, satisfying (Z).
- For ρ ∈ Λ with offset b_ρ, let N_s(ρ) := `spectralStripMultiplicity α s b_ρ m(ρ)`. This is m(ρ) inside the strip and min(m(ρ), ⌈(s − 1)/2⌉) at b_ρ = ±α.
- Θ_s := {u ∈ W^s : ev_{ρ,r}(u) = 0 for all ρ ∈ Λ and all r < N_s(ρ)}.
- Each ev_{ρ,r} with r < N_s(ρ) is bounded on W^s (Lemma 7.1 at the boundary, trivial inside), so Θ_s is closed. It is the same set for both weights.
- G′_s is the H_s-orthogonal projection onto Θ_s, and P′_s := 1 − G′_s. G_s is the W^s_max-orthogonal projection onto Θ_s.

This replaces "Θ_s := Θ ∩ W^s" of the write-up §6, which mixed the s = 0 kernel (no boundary jets) with the order-s jets.

**Jets as boundary derivatives [P].** For u ∈ W^s and r < N_s(ρ), the integral ∫ u x^r e^{ρx} dx converges absolutely: by Cauchy–Schwarz it is at most ‖u‖_{W^s}(∫x^{2r}e^{2b_ρx}/w dx)^{1/2}, which is finite (Lemma 7.1). Dominated convergence then gives:
- U(ζ) = ∫u e^{iζx}dx and its derivatives up to order r are continuous on {|Im ζ| ≤ |b_ρ|};
- ev_{ρ,r}(u) = (−i)^r U^{(r)}(ζ_ρ), with U^{(r)}(ζ_ρ) the classical one-sided derivative when ζ_ρ ∈ ∂S.

### 1.2 The abstract conjugation lemma

**Lemma S1 [P].** Let ℋ be a Hilbert space, Θ ⊂ ℋ a closed subspace, G the orthogonal projection onto Θ, and P := 1 − G. Let R be bounded and invertible on ℋ with RΘ ⊂ Θ and R⁻¹Θ ⊂ Θ. Write R^{−*} := (R⁻¹)* and
  X := (1 − R R^{−*}) P.
If x := ‖X‖ < 1, then
  R G R⁻¹ = G(1 − X)⁻¹,  ‖R P R⁻¹ − P‖ = ‖R G R⁻¹ − G‖ ≤ x/(1 − x),  ‖R P R⁻¹‖ ≤ 1/(1 − x).

*Proof.*
1. E := RGR⁻¹ is idempotent with range RΘ = Θ.
2. **EG = G.** R⁻¹G maps into Θ, so G R⁻¹ G = R⁻¹ G and EG = R(GR⁻¹G) = RR⁻¹G = G.
3. **A vanishing block.** (1 − G)R⁻¹G = 0, for the same reason. Taking adjoints, G R^{−*}(1 − G) = 0.
4. **The identity.** E − G = E − EG = E(1 − G) = RG R⁻¹P. By step 3, G R⁻¹ P = G(R⁻¹ − R^{−*})P. Hence
   E − G = RG(R⁻¹ − R^{−*})P = (RGR⁻¹)·R(R⁻¹ − R^{−*})P = E X.
5. **Conclusion.** E(1 − X) = G, so E = G(1 − X)⁻¹ and E − G = G((1 − X)⁻¹ − 1), of norm ≤ x/(1 − x).
   - RPR⁻¹ = 1 − E, so RPR⁻¹ − P = −(E − G).
   - ‖RPR⁻¹‖ ≤ ‖P‖ + ‖E − G‖ ≤ 1 + x/(1 − x) = 1/(1 − x). ∎

*Remark.* If R is a positive self-adjoint operator with RΘ = Θ, then R^{−*} = R⁻¹ and X = 0, so Θ is reducing and RGR⁻¹ = G. The lemma measures how far R is from self-adjoint, *relative to R itself* (1 − RR^{−*} = R(R⁻¹ − R^{−*})). That is what makes unbounded-looking weights usable.

### 1.3 Holomorphic multipliers preserve the zero jets

**Definition 1.2 (admissible holomorphic weights).** 𝔐 is the set of functions h such that:
- h is holomorphic and zero-free on a strip S_{α′} := {|Im ζ| < α′} with α′ > α;
- h and 1/h are bounded on S̄;
- on each boundary line, every derivative of h is bounded.

**Lemma S2 [P].** For h ∈ 𝔐, H : U ↦ hU is bounded and invertible on H_s (s ∈ 2ℕ, or s ∈ (0, 2) with Lemma S4″ below), and HΘ_s = Θ_s. No hypothesis on Λ is needed beyond (Z): zeros may lie anywhere in S̄, with any multiplicities and with their admissible jets.

*Proof.*
1. **Boundedness.** hU is holomorphic on S. On ∂S its boundary values are h·U_±, so ‖hU‖_{H²} ≤ ‖h‖_∞‖U‖_{H²}.
   - For s = 2m, ‖h f‖_{L²_s} ≤ C_m max_{j≤m}‖h^{(j)}‖_∞‖f‖_{L²_s} by Leibniz, since ‖f‖²_{L²_{2m}} = (1/2π)Σ_±Σ_{j≤m}binom(m, j)‖f_±^{(j)}‖².
   - For 0 < s < 2 it follows from Lemma S4″.
   - The same holds for 1/h, so H is invertible.
2. **Interior zeros.** If U vanishes to order m at ζ_ρ ∈ S, so does hU.
3. **Boundary zeros.** Let ζ_ρ ∈ ∂S and r < N_s(ρ). By §1.1, U^{(j)} is continuous on S̄ near ζ_ρ for j ≤ r. h is holomorphic across ∂S. Hence (hU)^{(r)} = Σ_{j≤r}binom(r, j)h^{(r−j)}U^{(j)} holds in S and extends continuously to ζ_ρ, so
   ev_{ρ,r}(hu) = Σ_{j≤r}binom(r, j)(−i)^{r−j}h^{(r−j)}(ζ_ρ) ev_{ρ,j}(u).
   This vanishes if all ev_{ρ,j}(u), j ≤ r, vanish.
4. **Conclusion.** HΘ_s ⊂ Θ_s. The same argument for 1/h gives H⁻¹Θ_s ⊂ Θ_s. ∎

### 1.4 The defect operator

**Lemma S3 [P].** Let h ∈ 𝔐 and H as in Lemma S2. In H_s:
- (a) H^{−*} = P₊ J^{−s} h̄⁻¹ J^s on H_s, where h̄⁻¹ is multiplication by 1/h̄ on ∂S;
- (b) 1 − H H^{−*} = −h P₊ h⁻¹ N_h on H_s, with N_h := h J^{−s} h̄⁻¹ J^s − 1, a bounded operator on L²_s(∂S);
- (c) consequently the quantity x of Lemma S1 (with R = H, ℋ = H_s, Θ = Θ_s) satisfies
  x ≤ ‖h P₊ h⁻¹‖_{L²_s} · ‖N_h‖_{L²_s}.

*Proof.*
- (a) For f, g ∈ H_s: ⟨H⁻¹f, g⟩_s = ⟨J^s(h⁻¹f), g⟩_{L²} = ⟨f, h̄⁻¹J^s g⟩_{L²} = ⟨f, J^{−s}h̄⁻¹J^s g⟩_s = ⟨f, P₊J^{−s}h̄⁻¹J^sg⟩_s.
  - The last step uses that P₊ is the L²_s-orthogonal projection onto H_s.
  - J^{−s}h̄⁻¹J^s g ∈ L²_s, because J^s g ∈ L²_{−s} and multiplication by h̄⁻¹ is bounded on L²_{−s} (the dual of L²_s).
- (b) For g ∈ H_s: HH^{−*}g = hP₊(h⁻¹·(hJ^{−s}h̄⁻¹J^s)g) = hP₊h⁻¹(1 + N_h)g = g + hP₊h⁻¹N_hg.
  - Here hP₊h⁻¹g = g, because h⁻¹g ∈ H_s.
- (c) ‖X‖ ≤ ‖1 − HH^{−*}‖_{H_s}‖P′_s‖ ≤ ‖hP₊h⁻¹N_h‖_{L²_s}. ∎

Nothing in Lemma S3 refers to Λ. The zero set enters Lemma S1 only through Θ, and Lemma S2 says that H does not see it.

### 1.5 Bounds for the defect

Notation for h ∈ 𝔐, sup over both boundary lines unless said otherwise:
- ε₁ := sup_{S̄}|h′/h|;
- ε₂′ := sup|m″/m| with m := 1/h̄, which is ≤ sup|h″/h| + 2ε₁²;
- ω := h/h̄ (unimodular on ∂S), with sup|ω − 1| and sup|ω′|;
- δ_h := (1/2π)∫_ℝ[(e^{c|a|} − 1)/sinh|a| + (e^{c|a| + 2αε₁} − 1)sech a]da, with c := 4αε₁/π.

**Lemma S4 (s = 2) [P].** If ε₁ < 1, then
  ‖hP₊h⁻¹‖_{L²_2} ≤ (1 + δ_h)(1 + 2ε₁),  ‖N_h‖_{L²_2} ≤ n₂ := sup|ω − 1| + sup|ω′| + (2 + ε₁)(ε₂′ + 2ε₁)/(1 − ε₁),
and hence x ≤ x₂ := (1 + δ_h)(1 + 2ε₁)n₂.

*Proof.* At s = 2, ‖f‖²_{L²_2} = (1/2π)Σ_±(‖f_±‖² + ‖f_±′‖²) and J² = 1 − ∂². All estimates are line by line, except the 2×2 structure of P₊.
1. **‖hP₊h⁻¹‖_{L²}.**
   - The kernel of hP₊h⁻¹ − P₊ is (h(ζ)/h(ζ′) − 1)k(ζ, ζ′); the δ-parts cancel.
   - Integrating |d log h| ≤ ε₁|dζ| along a horizontal segment, and for opposite lines also a vertical one of length 2α, gives |h(ζ)/h(ζ′) − 1| ≤ e^{ε₁|Δ|} − 1 on the same line and ≤ e^{ε₁(|Δ| + 2α)} − 1 across.
   - Schur's test with the kernel bounds of F2 and the substitution Δ = 4αa/π gives ‖hP₊h⁻¹ − P₊‖ ≤ δ_h, as in Lemma 5.1.
2. **‖hP₊h⁻¹‖_{L²_2}.** P₊ commutes with ∂, so
   (hP₊h⁻¹f)′ = (h′/h)·hP₊h⁻¹f + hP₊h⁻¹f′ + hP₊h⁻¹((h(h⁻¹)′)f).
   - Its L² norm is ≤ (1 + δ_h)(‖f′‖ + 2ε₁‖f‖).
   - Finally (b + 2εa)² + a² ≤ (1 + 2ε)²(a² + b²).
3. **N_h.** With m = 1/h̄ one has m(1 − ∂²)f = (1 − ∂²)(mf) + m″f + 2m′f′, hence
   N_h = (ω − 1) + hJ^{−2}(m″ + 2m′∂).
   - (ω − 1)f has L²_2 norm ≤ (sup|ω − 1| + sup|ω′|)‖f‖_{L²_2}.
   - T := hJ^{−2}(m″ + 2m′∂). J^{−2} has kernel ½e^{−|u|}, and |h(y)m(y′)| = |h(y)/h(y′)| ≤ e^{ε₁|y − y′|} on the same line. Schur's test gives ‖Tf‖ ≤ (1 − ε₁)⁻¹(ε₂′‖f‖ + 2ε₁‖f′‖).
   - (Tf)′ = (h′/h)Tf + h∂J^{−2}(m″f + 2m′f′), and ∂J^{−2} has kernel −½ sgn(u)e^{−|u|}. So ‖(Tf)′‖ ≤ (1 + ε₁)(1 − ε₁)⁻¹(ε₂′‖f‖ + 2ε₁‖f′‖).
   - Adding: ‖Tf‖_{L²_2} ≤ ‖Tf‖ + ‖(Tf)′‖ ≤ (2 + ε₁)(1 − ε₁)⁻¹(ε₂′ + 2ε₁)‖f‖_{L²_2}.
4. Lemma S3(c). ∎

**Lemma S4′ (s = 2m) [P; constants not evaluated].** The same proof, with Leibniz up to order m and the kernels ∂^jJ^{−2m}, j ≤ 2m − 1, of the exponentially decaying functions of order m, gives x ≤ C_m(sup|ω − 1| + Σ_{1≤j≤2m}sup|ω^{(j)}| + Σ_{1≤j≤2m}ε_j)(1 + δ_h), with ε_j := sup|h^{(j)}/h|. For the weights below, ε_j ≤ C_jε^j, so x = O(ε + αε).

**Lemma S4″ (0 < s < 2) [P; constants are explicit integrals, not evaluated].** Put σ := s/2 ∈ (0, 1) and β := 2 − σ ∈ (1, 2). Then
  ‖h⁻¹[J^σ, h]J^{−σ}‖_{L²} ≤ C_β(ε₁ + ε₂),  C_β := ∫(|u||G_β″(u)| + 2|G_β′(u)| + G_β(u)(1 + |u|))e^{ε₁|u|}du,
and the same for h⁻¹. Here G_β is the kernel of J^{−β}. From this, ‖hP₊h⁻¹‖_{L²_s} ≤ (1 + δ_h)(1 + C_β(ε₁ + ε₂))² and ‖N_h‖_{L²_s} = O(ε₁ + ε₂ + sup|ω − 1|).

*Proof.*
1. **The kernel.** G_β(u) = Γ(β/2)⁻¹∫_0^∞ t^{β/2−1}e^{−t}(4πt)^{−1/2}e^{−u²/4t}dt. This follows from ⟨ξ⟩^{−β} = Γ(β/2)⁻¹∫_0^∞t^{β/2−1}e^{−t(1+ξ²)}dt and the heat kernel.
2. **Its derivatives.** Differentiating under the integral: ∫|u|^j|G_β^{(k)}(u)|e^{ε|u|}du ≤ C∫t^{(β+j−k)/2−1}e^{−(1−2ε²)t}dt. This is finite for β + j > k and ε < 2^{−1/2}. The cases used are (k, j) = (2, 1), (1, 0), (0, 0), (0, 1).
3. **The splitting.** J^σ = (1 − ∂²)J^{−β}, so
   [J^σ, h]J^{−σ} = (1 − ∂²)[J^{−β}, h]J^{−σ} + [1 − ∂², h]J^{−2}.
4. **First term.** (1 − ∂²)[J^{−β}, h] has the kernel (1 − ∂_y²)[G_β(y − y′)(h(y′) − h(y))].
   - The function G_β(u)(h(y′) − h(y)) is C¹ in y with an integrable second derivative, so its distributional second derivative is the pointwise one:
     G_β″(u)(h(y′) − h(y)) − 2G_β′(u)h′(y) − G_β(u)h″(y).
   - Divide by h(y), using |h(y′)/h(y) − 1| ≤ ε₁|u|e^{ε₁|u|}, |h′/h| ≤ ε₁, |h″/h| ≤ ε₂. Schur then gives the bound C_β(ε₁ + ε₂), and ‖J^{−σ}‖ ≤ 1.
5. **Second term.** [1 − ∂², h]J^{−2} = −(h″ + 2h′∂)J^{−2}, handled as in Lemma S4.
6. **The two operators.** Write E(g) := g⁻¹[J^σ, g]J^{−σ}, so J^σgJ^{−σ} = g(1 + E(g)) for g ∈ {h, h⁻¹}.
   - P₊ commutes with J^σ, so ‖hP₊h⁻¹‖_{L²_s} = ‖J^σhP₊h⁻¹J^{−σ}‖ = ‖h(1 + E(h))P₊h⁻¹(1 + E(h⁻¹))‖ ≤ (1 + δ_h)(1 + ‖E(h)‖)(1 + ‖E(h⁻¹)‖). Here ‖h(1 + E(h))P₊h⁻¹(·)‖ is bounded by moving h through: h E(h) = [J^σ, h]J^{−σ} and hP₊h⁻¹ has norm ≤ 1 + δ_h.
   - For N_h: J^σN_hJ^{−σ} = (J^σhJ^{−σ})(J^{−σ}h̄⁻¹J^{σ}) − 1, and J^{−σ}h̄⁻¹J^σ = (J^σh⁻¹J^{−σ})*, the L²-adjoint. So J^σN_hJ^{−σ} = h(1 + E(h))(1 + E(h⁻¹))*h̄⁻¹ − 1 = (ω − 1) + h[E(h) + E(h⁻¹)* + E(h)E(h⁻¹)*]h̄⁻¹.
   - The operators E(·) are integral operators whose kernels decay like e^{−(1−ε₁)|u|}·(integrable singularity), by step 4. So conjugation by h(·)h̄⁻¹ = ω·h̄(·)h̄⁻¹ costs at most the factor e^{ε₁|u|} inside the Schur integral. Hence ‖N_h‖_{L²_s} ≤ sup|ω − 1| + C′_β(ε₁ + ε₂). ∎

**Non-even s > 2 [S].** The split J^σ = (1 − ∂²)^kJ^{−(2k−σ)} leaves a kernel singularity |u|^{2k−σ−2k} that is not integrable once σ ≥ 1, so step 4 fails.
- What is missing is the relative commutator bound ‖h⁻¹[J^σ, h]J^{−σ}‖ ≤ C_σ(ε₁ + … + ε_{⌈σ⌉+1}) for non-integer σ > 1.
- This is a standard fact of the symbol calculus for slowly varying multipliers [M]. It is not proved here. [Audit note: not checked against a source. Round 8 proves the bound for every σ > 0 as Lemma S12, and review_r8 found that it holds.]
- Numerically, s = 3.5 behaves like s = 2 (E16).

### 1.6 The holomorphic Combes–Thomas theorem

**The weights.**
- *Two-centred:* h_{ε,τ}(ζ) := ((1 + ε²(ζ − τ)²)/(1 + ε²ζ²))^{1/2}, for 0 < ε ≤ 1/(4α).
  - It is in 𝔐: 1 + ε²z² has real part ≥ 1 − ε²α′² > 0 on S_{α′} for α < α′ < 1/ε, so the principal square root is holomorphic and zero-free.
  - On ∂S, |h_{ε,τ}(y ± iα)| = ρ_{ε,τ}(y)(1 + O(r)) with ρ_{ε,τ} the two-centred weight of §5.3 and r ≤ 5.1·10⁻⁷ at αε = 10⁻³ (`out_r6_S2constants_alpha.txt`).
  - Also ε₁ ≤ ε.
- *Exponential:* h_{μ,t}(ζ) := exp(Λ tanh(μ((ζ − t)² + a²)^{1/2}/Λ)), with a := 3α/2 and cap Λ ≥ 1.
  - It is in 𝔐 for μ ≤ 1/(4α): the branch points t ± ia lie outside S̄, and |Im μ((ζ − t)² + a²)^{1/2}| ≤ μα < πΛ/2 keeps tanh away from its poles.
  - On ∂S, |h_{μ,t}(y ± iα)| = exp(min(μ|y − t|, Λ) + O(μα)).
  - ε₁ ≤ μ(1 + O(μα)).
  - For two cuts t₁ < t₂, use the product h_{μ,t₁}h_{μ,t₂} divided by its value at the midpoint, or treat the two cuts separately (Theorem S8 does the latter).

**Theorem S5 (holomorphic Combes–Thomas) [P for s ∈ (0, 2] ∪ 2ℕ].**
- *Statement.* Let Λ be any zero set in S̄ satisfying (Z), with admissible jets, and let h ∈ 𝔐 have x(h) < 1, where x(h) is the bound of Lemma S3(c). Then
  ‖H P′_s H⁻¹ − P′_s‖_{H_s} ≤ x/(1 − x),  ‖H G′_s f‖_{H_s} ≤ (1 − x)⁻¹‖H f‖_{H_s} for all f ∈ H_s.
- *s = 2, two-centred weights.* x ≤ x₂, with x₂ = 4.8·10⁻³ at ε = 10⁻³, α = 1, and x₂ = 0.40 at ε = 0.05 (`out_r6_S2constants.txt`; the measured x on the discretised model is 0.066 at ε = 0.05, E16).
- *Exponential weights.* x = O(μ + μα) at every s covered by Lemmas S4–S4″. Hence G′_s is exponentially localised at a rate μ ≍ min(1, 1/α), with constants independent of Λ.

*Proof.* Lemmas S1–S4″. For the second inequality, HG′_sf = (HG′_sH⁻¹)Hf and ‖HG′_sH⁻¹‖ ≤ 1 + x/(1 − x). ∎

**Why round 3's β₁ disappears.**
- Round 3 conjugated 𝒯 = P₊B̄J^sBP₊ by a *real* weight e^w. That weight commutes with B but not with J^s or P₊, and commuting J^s past the P₊-commutator produced B′.
- The holomorphic weight commutes with neither B nor P₊, but it preserves Θ_s, and Lemma S1 needs nothing else.
- The defect 1 − HH^{−*} is computed in the ambient space L²_s(∂S), where B does not appear.

**Numerics E16 [N]** (`r6_holoCT.py` → `out_r6_holoCT.txt`, `r6_holoCT_b.py` → `out_r6_holoCT_b.txt`).
- *Model.* α = 1, x-grid of N = 1024 points on [−32, 32] (and N = 2048 on [−96, 96]), H_s ≅ L²(w_cosh⟨x⟩^s dx), H by FFT on both boundary lines, P′_s the projection onto the Riesz vectors e^{ρ̄x}/w.
- *Zero sets.* 25 random interior zeros; 25 zeros at depth 0.02–0.1α; 12 zeros in a tight cluster of diameter 0.6.
- *Measured.* d := ‖HP′_sH⁻¹ − P′_s‖; x_P := ‖(1 − HH^{−*})P′_s‖ (the quantity of Lemma S1); inv := ‖P′_sH(1 − P′_s)H⁻¹‖, which is 0 in the continuum and measures the discretisation error.

| weight | s | d (interior / near-bd / cluster) | x_P | x_P/(1 − x_P) |
|---|---|---|---|---|
| 2c, ε = 0.05 | 0 | 0.041 / 0.024 / 0.034 | 0.043–0.047 | 0.049 |
| 2c, ε = 0.05 | 2 | 0.056 / 0.050 / 0.042 | 0.061–0.067 | 0.070 |
| 2c, ε = 0.05 | 3.5 | 0.066 / 0.061 / 0.050 | 0.076–0.084 | 0.091 |
| 2c, ε = 0.15 | 2 | 0.31 / 0.29 / 0.21 | 0.31–0.40 | ≤ 0.67 |
| exp, μ = 0.1 | 2 | 0.25 / 0.22 / 0.16 | 0.22–0.28 | ≤ 0.39 |
| exp, μ = 0.25 | 2 | 0.63 / 0.57* / 0.43 | 0.54–0.66 | ≤ 2.0 |

- *Table note.* The entry marked * is from the larger grid ([−96, 96], `out_r6_holoCT_b.txt`); on the small grid that case gave d = 1.82 with inv = 0.026, a discretisation artefact of the kind described below.
- *Reading.* d does not depend on the configuration beyond ±30%, including zeros at depth 0.02α, and the bound d ≤ x_P/(1 − x_P) holds.
- *Discretisation caveat.* On the small grid, s = 0 with near-boundary zeros and exponential weights violated the bound (d = 0.39 and 5.5 against 0.24 and 0.90). There inv = 0.05–0.23, i.e. the discretised H does not preserve Θ: Riesz vectors of zeros at depth 0.02 decay like e^{−0.02|x|} and are not resolved on [−32, 32]. On [−96, 96] the violation disappears (d = 0.094 ≤ 0.24, and 0.34 ≤ 1.09).
- *The full-space defect.* ‖1 − HH^{−*}‖ on the whole discretised space is large at s ≥ 2 (0.78 and 17.9). This is a grid-edge artefact. The lemma needs only X = (1 − HH^{−*})P′_s, and that is what is tabulated.

### 1.7 (H_s) and the Key Lemma at order s

**Corollary S6 ((H_s) in holomorphic form) [P for s ∈ (0, 2] ∪ 2ℕ].** Let ε_s ∈ (0, 1/(4α)] be such that, with H := multiplication by h_{ε_s,τ}:
- (a) ‖HP′_sH⁻¹ − P′_s‖_{H_s} ≤ 2δ′ := x/(1 − x), and ‖HM_eH⁻¹ − M_e‖_{H_s} ≤ δ″ := ‖hM̃_eh⁻¹ − M̃_e‖_{L²_s}, with (1 + 2δ′)²(1 + δ″) − 1 ≤ ¼;
- (b) ‖A G′_s p^{(c)}_τ‖_{H_s} ≤ C_s⟨τ⟩⁻² for all τ and |c| < α.

Then (a) and (b) hold for every zero set (Definition 1.1), uniformly in τ and c.
- At s = 2, ε₂ := 10⁻³·min(1, 1/α) works: δ_X ≤ 0.143 at α ∈ {0.05, 0.3, 1, 3, 10} (`out_r6_S2constants_alpha.txt`). All terms increase with αε and with ε, so the same holds for all α.

*Proof.*
1. **(a), the P′_s part.** Theorem S5.
2. **(a), the M_e part.** M_e is M̃_e on H_s, and H preserves H_s. At s = 0 the Lemma 5.3 argument with h in place of ρ applies:
   - near part: |h(y)/h(y′) − 1| ≤ (e^{ε₁/ε} − 1)ε|Δ| for |Δ| ≤ 1/ε;
   - far part: |h(y)/h(y′)| ≤ ((1 + r)/(1 − r))ρ(y)/ρ(y′) and Lemma 5.2.
   The result is
   δ_M^h = (4α/π)ε[(e^{ε₁/ε} − 1)ln(1 + 1/(16α²ε²)) + 2 + ((1 + r)/(1 − r))K₂].
   At s = 2 the derivative terms add 2ε₁(1 + δ_M^h), by the computation of Lemma S4 step 2. Lemma S4′/S4″ handle the other s.
3. **(b).** Let σ_R(ζ) := (1 + ε′²ζ²)/(1 + ζ²/R²), with ε′ := ε_s and R ≥ 1/ε′.
   - σ_R ∈ 𝔐, and its ε₁ is ≤ 2ε′ uniformly in R. Theorem S5 applies to R := σ_R⁻¹ with x ≤ x(2ε′).
   - Then ‖φ̂ G′_s p‖_{H_s} ≤ ‖φ̂σ_R‖_{mult(L²_s)}·(1 − x)⁻¹·‖σ_R⁻¹p‖_{L²_s}.
   - ‖φ̂σ_R‖_{mult} is bounded uniformly in R, because φ̂ and all its derivatives decay faster than any power on S̄ (§1.4 of the write-up).
   - As R → ∞, ‖σ_R⁻¹p^{(c)}_τ‖_{L²_s} → ‖σ⁻¹p^{(c)}_τ‖_{L²_s} ≤ C⟨τ⟩⁻². This is the Step 2 integral of Theorem 5.5, with Leibniz as in Prop 6.1 Step 4. ∎

**Theorem S7 (Key Lemma at order s) [P for s ∈ (0, 2] ∪ 2ℕ].** For every zero set in S̄ (Definition 1.1, boundary zeros included), every τ ∈ ℝ and every |c| < α:
  ‖A G_s p^{(c)}_τ‖_{H_s} ≤ C_{KL,s}(φ, α)⟨τ⟩⁻²,
with C_{KL,s} independent of Λ and c.

*Proof.* Prop 6.1 of the write-up, with the following changes. ρ := ρ_{ε_s,τ} denotes the real two-centred weight, H := h_{ε_s,τ} the holomorphic one.
- **Step 1** is unchanged. It uses Lemma 4.1 at order s, the weak representation of M_e y and the boundedness of A.
- **Step 2** is Corollary S6(b).
- **Step 3.** Apply Lemma 5.4(3), an abstract Hilbert-space statement, in ℋ = H_s with the weight H and with Corollary S6(a). Since 𝒜_s := 1 + P′_sM_eP′_s and y = 𝒜_s⁻¹P′_s p^{(c)}_τ:
  ‖Hy‖_{H_s} ≤ (4/3)(1 + 2δ′)‖h P^{(c)}_τ‖_{L²_s}.
  Then ‖ρy‖_{L²(∂S)} ≤ (1 − r)⁻¹‖hy‖_{L²(∂S)} ≤ (1 − r)⁻¹‖Hy‖_{H_s}, and the real-line step of Theorem 5.5 gives ‖ρY‖_{L²(ℝ)} ≤ 2√π c_K(ε_s)(1 − r)⁻¹‖Hy‖_{H_s}.
- **Step 4.** |∂^j h| ≤ C_jε^j|h| and |h| ≤ (1 + r)ρ on ∂S. Hence ‖hP^{(c)}_τ‖_{L²_s} ≤ C(s, α)(1 + r)·(8π)^{1/2}/(ε_s|τ|), by the Leibniz computation of Prop 6.1 Step 4 with h in place of ρ.
- **Step 5** is unchanged. ∎

*What changed.* Prop 6.1 is now unconditional for s ∈ (0, 2] ∪ 2ℕ. Its hypothesis (H_s) used the *real* weight ρ, for which the P′_s-conjugation is not known to be small. The holomorphic weight H gives the same Neumann series, and only |H| ≈ ρ on ∂S is used at the end. Theorem S7 also covers boundary zeros, which the write-up listed as open (§7.5 item 3).

### 1.8 λ^{(s)}_K and the order-s tail (referee D2)

Fix cuts t₁ < t₂ and the cluster K = K(t₁, t₂). Let χ be the holomorphic logistic cutoff of round 3: χ(ζ) := (1 + e^{−σ(ζ−t₁)})⁻¹ − (1 + e^{−σ(ζ−t₂)})⁻¹, with σ < π/(2α) so that χ is holomorphic on S_{α′}. Put
  C := Π′^{(0)}_K U − P′_0(χU) ∈ K_B  (the cut correction).

**Lemma C_s (order-s size of the cut correction) [S].**
- *Hypotheses.* All zeros at depth ≥ δ₀ (|Im ζ_ρ| ≤ α − δ₀), β := sup_{α − δ₀/2 ≤ |Im ζ| ≤ α}|B′/B| < ∞, and 0 < η ≤ min(δ₀/2, 1/(2β)).
- *Claim.* For h_μ := h_{μ,t_i} with μ ≤ σ/2, and C = C₁ + C₂ split by the two cuts,
  ‖h_μC_i‖_{H_s} ≤ C(s, α, σ)(1 + β + 1/δ₀)^{s/2}η^{−s/2−1/2}(1 + e^{−m_η(t_i)})‖u‖_{H_0},
  where m_η(t) := min_{|v|≤α−η}Φ(t + iv).
- *Sketch.*
  - On ∂S, C = B·R, with R the shrunken-contour integral of round 3: B̄C = (1/2πi)[∫_{∂S_η}(χ − 1_{(t₁,t₂)})(U/B)k̃(· − ζ) − ∫_{V_η}(U/B)k̃(· − ζ)].
  - Derivatives of R cost η⁻¹ each. Derivatives of B on ∂S are bounded by Cauchy estimates for B′/B, which extends across ∂S by Schwarz reflection (|B| = 1 there): |(B′/B)^{(k)}| ≤ k!β(δ₀/2)^{−k}.
  - |1/B| ≤ e on ∂S_η, by the choice of η. On V_η, |1/B| ≤ e^{−m_η}.
  - The weight h_μ is beaten by e^{−σ dist} (the factor χ − 1_{(t₁,t₂)}) and by the decay of k̃ (rate π/4α > μ).
- *What is not written out.* The Leibniz bookkeeping at order s and the constants. Each step is elementary. This lemma is the round-3 Step 5, unchanged in substance.

**Theorem S8 [P modulo Lemma C_s].** Under the hypotheses of Lemma C_s, let μ := c₀min(1, 1/α) be such that the exponential weights have x ≤ ½ (Theorem S5; at s = 2, μ = 0.1 gives x_P ≤ 0.28 in E16), and let κ ≤ αμ. Let |c| < α and u ∈ H_s. Then:
- **(a) Main bound.**
  ‖(Π′^{(s)}_KU)(· + ic)‖_{L²(dy)} ≤ [C_χ + √π(A₀(c) + A₁(c, κ)(Q₁ + Q₂)) + C·(1 + β + 1/δ₀)^{s/2}η^{−s/2−1/2}·Σ_i e^{q_c(t_i)}]·‖u‖_{H_s}.
  Hence λ′^{(s)}_K ≤ C_s × [the same bracket], and λ^{(s)}_K ≤ 2√2 λ′^{(s)}_K by Prop 3.9.
- **(b) Order-s tail of C3.** For |y − [t₁, t₂]| ≥ W the same quantity, restricted to those y, is ≤ T⁻⁴‖u‖_{H_s} as soon as
  W ≥ (1/μ)(4 log T + max_i(−m_η(t_i)) + C log(1 + β + 1/η)).
  This W is O(log T) at contact cuts of Prop 3.7, since −m_η(t) ≤ −Φ_c(t) + q_c(t) ≤ C₁A log T + q_c(t).

*Proof.*
1. **Decomposition.** χU + C has the jets of Π′^{(0)}_KU, which are those of u on K and 0 off K. It lies in H_s by Lemma C_s. So Π′^{(s)}_Ku = P′_s(χU + C) = P′_s(χU) + C − G′_sC.
2. **First term.** ‖(P′_sχU)(· + ic)‖ ≤ √(2πM)‖P′_sχU‖_{H_0} ≤ √(2πM)‖χ‖_{mult(H_s)}‖u‖_{H_s} =: C_χ‖u‖_{H_s}.
3. **Second term.** C(· + ic) = (Π′^{(0)}_KU)(· + ic) − (P′_0χU)(· + ic). The first piece is bounded by the proof of Theorem 3.4 (in terms of ‖u‖_{H_0} ≤ ‖u‖_{H_s}), the second by ‖P′_0‖ = 1 and F0.
4. **Third term.** G′_sC_i = Bφ_i with φ_i ∈ H². With h := h_{μ,t_i}:
   - ‖hφ_i‖_{H²} = ‖hG′_sC_i‖_{L²(∂S)} ≤ ‖hG′_sC_i‖_{H_s} ≤ (1 − x)⁻¹‖hC_i‖_{H_s}, by |B| = 1 on ∂S and Theorem S5.
   - On the line c: |G′_sC_i(y + ic)| = e^{Φ_c(y)}|φ_i(y + ic)| ≤ [e^{Φ_c(y)}/|h(y + ic)|]·|(hφ_i)(y + ic)|.
   - Since |h(y + ic)| ≥ e^{min(μ|y−t_i|, Λ) − O(μα)}, κ/α ≤ μ, and Φ_c(y) ≤ Φ̃(t_i) + (κ/α)|y − t_i|, the bracket is ≤ e^{O(μα)}e^{Φ̃(t_i)} for |y − t_i| ≤ Λ/μ.
   - For |y − t_i| > Λ/μ use Φ_c ≤ 0: the bracket is ≤ e^{−Λ + O(μα)}. Choose the cap Λ := max(0, −Φ̃(t_i)). Then the bracket is ≤ e^{O(μα)}e^{Φ̃(t_i)} for all y. The defect x does not depend on Λ (ε₁ ≤ μ and sup|ω − 1| = O(μα) for every cap).
   - F0 gives ‖(hφ_i)(· + ic)‖ ≤ √(2πM)‖hφ_i‖. Lemma C_s gives ‖hC_i‖_{H_s} ≲ e^{−m_η(t_i)}, and Φ̃(t_i) − m_η(t_i) ≤ q_c(t_i).
5. **(b).** Repeat step 4 with the cap Λ = μW. The weight now gains e^{−μW} beyond distance W, and the first term is handled the same way: G′_s(χU) is localised by Theorem S5 with h_{μ,·} centred on the cluster, since |χ| ≤ e^{−σ dist} and σ > μ. ∎

**Status of Gap S after this round.**
- (H_s) and the Key Lemma at order s: **proved** for s ∈ (0, 2] ∪ 2ℕ, uniformly in the zero set, boundary zeros included.
- λ^{(s)} and the C3 tail: reduced to Lemma C_s, which is a sketch with a polynomial loss in (β + 1/δ₀).
  - For a zero set truncated at depth δ₀ = 1/log T (Lemma 4.2), β ≲ (log T)², so the loss is polylog.
  - The shallow zeros (depth < 1/log T) are not covered: this is Gap B, as before.
  - The β-dependence of the *rate*, which forced κ ~ 1/log T in round 3, is gone.
- Non-even s > 2: one named commutator lemma.

---

## 2. Gap O

Notation as in §3.2 of the write-up: Φ = log|B| ≤ 0, Φ_c(y) = Φ(y + ic), Φ̃(t) = sup_y[Φ_c(y) − (κ/α)|y − t|], q_c(t) = Φ̃(t) − inf_{|v|<α}Φ(t + iv), and Q_c(t) ≤ e^{q_c(t)}.

### 2.1 What Gap O has to deliver (referee D1)

**Proposition O1 [P].** For the C3 dyadic sum (§5.5) and for hypothesis (E) of `research_poswidth/report.md` (λ_K ≤ C T^β with β < 1), it suffices that in every dyadic range [T, 2T] there is a cut t with
  Q_c(t) ≤ C T^{1−δ}  and  q_c(t) ≤ C log T
for one fixed δ > 0. The same holds with c replaced by an evaluation curve ℓ (Theorems O5, O6).

*Proof.*
- **C3.** By Theorem 5.7, a cluster between consecutive cuts in [T, 2T] and [2T, 4T] (width ≍ T, |K| ≲ T log T under (N)) contributes
  ≲ (T + W)^{1/2}(T log T)^{1/2}(1 + Q₁ + Q₂)T⁻² ≲ (log T)^{1/2}T⁻¹(1 + Q₁ + Q₂),
  as long as W ≲ log T + max q ≤ T. For T = 2^i this is ≲ i^{1/2}2^{−δi}, which is summable.
  - The size condition max q ≤ (π/4 − κ)T/(2α) − 4 log T of Theorem 5.7 holds for large T.
  - Narrower clusters give the same total, since the sum of the widths is ≍ T.
- **(E).** Theorem 3.4 gives λ′_K ≤ A₀ + A₁(Q₁ + Q₂) ≤ C T^{1−δ}, and Prop 3.9 gives the max weight. ∎

So the write-up's "T^{o(1)}" is stronger than needed. The precise target is: **log Q, q ≤ (1 − δ)log T.** This resolves the ambiguity of referee D1: "O(log T) in the exponent" suffices exactly when the O-constant is < 1.

### 2.2 Small strip width: closed by averaging

**Proposition O2 [P given the Riemann–von Mangoldt count].**
- *Hypothesis.* The zeros come from an L-function of degree d whose zero count in the critical strip satisfies
  #{ρ : x ≤ γ ≤ x + H} ≤ (d/2π)H log x + C_S log x + C H
  for H ≥ 1 and x ≥ 3. This is Riemann–von Mangoldt with S(T) = O(log T).
- *Conclusion.* For every a, every |c| < α (in particular c = a − ½) and every large T, there is a cut t ∈ [T, 2T] (not a zero height) with
  q_c(t) ≤ (αd/2)log T + C(α, d)log log T,  hence Q_c(t) ≤ T^{αd/2}(log T)^{C}.
- No hypothesis on the real parts and no contact condition is used.
- **For α < 2/d this is the target of Proposition O1, with δ := 1 − αd/2 − ε.** So Gap O is closed for α < 2/d, for every a.

*Proof.*
1. **Drop bound.** Φ ≤ 0, so Φ̃(t) ≤ 0 and q_c(t) ≤ −inf_vΦ(t + iv) ≤ Σ_m −log tanh(π|t − γ_m|/4α), by Lemma 3.6a(b).
2. **Window.** Let I := [x, x + H] ⊂ [T, 2T] with H := (log T)² and R := (2α/π)·2 log log T.
   - A zero with γ_m ∈ [x − R, x + H + R] contributes at most ∫_ℝ −log tanh = πα (Lemma 3.6a(c)).
   - A zero at distance r ≥ R from I contributes at most ∫_r^∞ 2·(2e^{−πu/2α})du ≤ (8α/π)e^{−πr/2α}, using −log tanh a ≤ 2e^{−2a} for a ≥ 1.
   - By the upper count, the far zeros contribute in total ≤ C(α, d) log T·e^{−πR/2α} ≤ C.
3. **Average.** ∫_I(−inf_vΦ(t + iv))dt ≤ πα[(d/2π)(H + 2R)log(2T) + C_S log(2T) + C(H + 2R)] + C. Dividing by H:
   (1/H)∫_I ≤ (αd/2)log T + O(α d R log T/H) + O(1) = (αd/2)log T + O(log log T).
4. **Choice of the cut.** Some t ∈ I, not a zero height, lies below the average. ∎

*Remarks.*
1. This is round 1's Prop 5 in the present notation. It needs neither contact cuts nor the line-c structure, because Φ̃ ≤ 0 is used.
2. **Open question about the setting: is α free downstream?** If the row can be proved with the strip half-width α chosen small (α < 2/d, e.g. α < 2 for ζ, α < 1 for degree 2), Gap O is closed by Proposition O2.
   - I could not determine from `scope_7406_poswidth2/scope.md`, `research_poswidth/report.md` or the write-up whether α is a free parameter of Theorem 10.4.3.5(2), or is fixed (or forced large) by other parts of the chain.
   - This should be checked against the Lean statement before more effort goes into large α.

### 2.3 Horizontal lines are not enough

**Proposition O3 (obstruction) [S: the lattice-sum estimates (i)–(iii) below are routine but not written out; N: E15].**
- *The configuration.* Fix α, L ≥ L₀(α), h := 2π/L. Λ_step consists of the points ζ_k = (k + ½)h + iv_k, k ∈ ℤ, with v_k = +α/2 for k < 0 and v_k = −α/2 for k ≥ 0. It has density L/2π at every height, so it satisfies (N), and with L = d log T any count of Riemann–von Mangoldt type.
- *The claim.* Let 0 < κ < π/4. For every family of cuts …< t_{−1} < t₀ < t₁ < … covering [−X, X] with X ≥ C₀α log L, and every choice of a line c_j ∈ (−α, α) for each cluster (t_j, t_{j+1}), some cut t of some cluster satisfies
  q_{c_j}(t) ≥ αL/16 − C(α, κ)log L,  Q_{c_j}(t) ≥ e^{q_{c_j}(t)}/(C L).

*Sketch.* Write R₁ := C₁α log L and call a cut left-far, central or right-far according as t ≤ −R₁, |t| < R₁ or t ≥ R₁. Three lattice-sum estimates are needed, each by Poisson summation for the half-lattices, using the exponential decay of the strip Green function at horizontal distance ≥ R₁:
- (i) **Left-far cuts.** Φ(t + iα/2) ≤ −(2π/h)G₁(α/2, α/2) + log 2 + o(1), and Φ(t + ic) ≥ −(2π/h)G₁(c, α/2) − o(1) for |c − α/2| ≥ h. Similarly for right-far cuts with −α/2.
- (ii) **The centre line is flat.** Φ(t + i0) = −(2π/h)(α/4) + O(1) for every t. The two half-lattices see the line v = 0 symmetrically, and G₁(0, ±α/2) = α/4.
- (iii) **Far side seen from a central cut.** For y on the far side, |y| ≥ R₁: Φ(y + ic) ≥ −(2π/h)G₁(c, v_far) − O(1).

From these:
- At a left-far cut, q_c ≥ D_c ≥ (2π/h)[G₁(α/2, α/2) − G₁(c, α/2)] − C ≥ (L/4)|c − α/2| − C. The tent v ↦ G₁(v, α/2) has slopes 1/4 and −3/4.
- At a right-far cut, q_c ≥ (L/4)|c + α/2| − C.
- At a central cut, take y := t ± 2R₁ on the side whose zero line v_far satisfies G₁(c, v_far) = (α − |c|)/4. Then
  q_c(t) ≥ Φ_c(y) − 2κR₁/α − Φ(t + i0) ≥ (2π/h)(|c|/4) − C log L = (L/4)|c| − C log L.
- **Chain argument.** Suppose every q ≤ M := αL/16 − C log L − 1. Then a cluster with a left-far cut has |c − α/2| < α/4, one with a central cut has |c| < α/4, and one with a right-far cut has |c + α/2| < α/4. These three conditions are pairwise incompatible. But the cut types along the height axis run left-far, …, central, …, right-far, so the cluster that contains the first change of type has cuts of two types. That is a contradiction.
- **Q.** On the valley line v₀ the tent slope is ≤ 3/4, so e^{−Φ(t+iv)} ≥ e^{−Φ(t+iv₀)}e^{−(2π/h)(3/4)|v − v₀| − C}. Integrating against W_c over |v − v₀| ≤ h gives Q ≥ e^{q}h/(Cα). ∎

**Numerics E15 [N]** (`r6_step.py` → `out_r6_step.txt`).
- *Setup.* Exact λ′_K (cosh weight, s = 0, arb Gram matrices, `kl.Lam`) on the step configuration and two others, with heights in [−34, 34]. Also the vertical drops D_c = Φ_c(t) − min_vΦ(t + iv) at both cuts, on the lines c = +0.5, 0, −0.5. Note D_c ≤ q_c.

| config | αL | cuts | λ′_K | D_{+0.5} | D_0 | D_{−0.5} |
|---|---|---|---|---|---|---|
| step | 20 | (−4, 4) | 0.503 | (0.06, 4.77) | (2.27, 2.27) | (4.77, 0.06) |
| step | 20 | (−4, 0) | 0.336 | (0.06, 0.35) | (2.27, 0.00) | (4.77, 0.35) |
| step | 30 | (−4, 4) | 0.499 | (0.12, 6.97) | (3.22, 3.22) | (6.97, 0.12) |
| step | 30 | (−1, 1) | 0.199 | (0.08, 6.90) | (3.28, 3.28) | (6.90, 0.08) |
| blocks of length 1 at ±α/2 | 30 | (−3.5, 3.5) | 0.557 | (0.05, 5.12) | (2.48, 2.48) | (5.12, 0.05) |
| random v ∈ (−0.9α, 0.9α) | 30 | (−5.1, 2.2) | 0.498 | (4.83, 7.59) | (0.33, 5.08) | (6.00, 7.75) |

- *Reading.*
  - The predicted left-far drops (L/4)|c − α/2| are 2.5 and 5 at αL = 20 (measured 2.27 and 4.77), and 3.75 and 7.5 at αL = 30 (measured 3.22 and 6.97).
  - λ′_K stays 0.2–0.56 on every cluster, against e^{D} ≈ 30–1000 for the best line.
  - The centre line c = 0 is flat on the step (D₀ = 0.00 at the step cut), as (ii) says.

### 2.4 Evaluation curves

Let ℓ := {y + iφ(y)} with φ Lipschitz, Lip φ ≤ L₀ and |φ| ≤ α − δ. Write ‖F‖_ℓ := (∫_ℝ|F(y + iφ(y))|²dy)^{1/2}, Φ_ℓ(y) := Φ(y + iφ(y)), Φ̃_ℓ(t) := sup_y[Φ_ℓ(y) − (κ/α)|y − t|], q_ℓ(t) := Φ̃_ℓ(t) − inf_vΦ(t + iv), and σ_δ := sin(πδ/4α).

**Lemma O4 (M_e is controlled by any Lipschitz graph) [P].** For u ∈ M₀:
  ‖M_e u‖_{M₀} ≤ π^{−1/2}(2/√3)(1 + L₀²)^{1/2}‖U‖_ℓ.

*Proof.*
1. **Reduction to a line.** ‖M_eu‖²_{M₀} ≤ 2∫|u|²e^{−6α|x|}dx ≤ π⁻¹‖(M_{2α}u)^∧|_ℝ‖², where M_{2α} is multiplication by e^{−2α|x|} and F0 gives ‖(M_{2α}u)^∧|_ℝ‖² = 2π∫|u|²e^{−4α|x|}.
2. **Poisson representation.** e^{−2α|x|} = ∫P_{2α}(s)e^{isx}ds with P_{2α}(s) = (2α/π)/(4α² + s²). Hence (M_{2α}u)^∧(y) = ∫_ℝP_{2α}(w − y)U(w)dw, integrating over real w.
3. **Deformation.** w ↦ P_{2α}(w − y)U(w) is holomorphic on S: its poles y ± 2iα lie outside S̄. U is bounded on {|Im w| ≤ α − δ} (F2), and P_{2α} = O(|w|⁻²). So the contour moves from ℝ to ℓ:
   (M_{2α}u)^∧(y) = ∫P_{2α}(y′ + iφ(y′) − y)U(y′ + iφ(y′))(1 + iφ′(y′))dy′.
4. **Schur.** For z = x + iv with |v| ≤ α, |4α² + z²| ≥ 3α² + x², so the kernel is ≤ (1 + L₀²)^{1/2}(2α/π)/(3α² + (y − y′)²). Its Schur constant is (2/√3)(1 + L₀²)^{1/2}. ∎

[N, `r6_lemmaO4.py`] On 40 random u and random curves the ratio of the two sides is ≤ 0.199.

**Theorem O5 (cut estimate on ℓ) [P; A₁^ℓ is finite, value not computed].** For cuts t₁ < t₂ that are not heights of zeros,
  λ′_K ≤ (2/√3)(1 + L₀²)^{1/2}[2c₁(σ_δ)/π + A₁^ℓ(κ, L₀, δ)(Q_ℓ(t₁) + Q_ℓ(t₂))].
Here:
- Q_ℓ(t) := ∫W_ℓe^{Φ̃_ℓ(t) − Φ(t+iαθ)}dθ / ∫W_ℓdθ, with W_ℓ(θ) := sec(πθ/2)^{1/2}J^ℓ_κ(θ);
- J^ℓ_κ(θ) := α^{1/2}‖e^{κ|y−t|/α}k̃(t + iαθ − y − iφ(y))‖_{L²(dy)} ≤ C(κ)(1 + L₀)^{1/2}|θ − φ(t)/α|^{−1/2} + C(κ);
- A₁^ℓ := (2π^{3/2})⁻¹(π/4)^{1/2}sup_t∫W_ℓ dθ.
At ℓ-contact cuts (Φ_ℓ(y) ≤ Φ_ℓ(t) + (κ/α)|y − t| + η), Q_ℓ(t) ≤ e^{η + D_ℓ(t)} with D_ℓ(t) := Φ_ℓ(t) − inf_vΦ(t + iv). The line case φ ≡ c is Theorem 3.4 up to constants.

*Proof.* Lemma O4 reduces the claim to ‖(Π′_KU)|_ℓ‖_ℓ, and Theorem 3.2 is evaluated at ζ = y + iφ(y).
1. **Identity term.** The reproducing kernel from ∂S (F2) gives |K(y′ ± iα, ζ)| ≤ (π/4α)(sinh²(π(y′ − y)/4α) + σ_δ²)^{−1/2}, because sin²(π(α ± v)/4α) ≥ σ_δ² for |v| ≤ α − δ. Young's inequality then gives ‖U‖_ℓ ≤ π^{−1/2}c₁(σ_δ)‖u‖.
2. **Horizontal sides.** The same kernel bound for k̃, as in Theorem 3.4 step 2: ≤ π^{−1/2}c₁(σ_δ)‖u‖.
3. **Vertical sides.**
   - |B(ζ)/B(t + iv)| ≤ e^{(κ/α)|y−t|}e^{Φ̃_ℓ(t) − Φ(t+iv)}.
   - Minkowski as in Theorem 3.4 step 3, with the bound on J^ℓ_κ:
     - |k̃(u + iw)| ≤ (π/4α)((πu/4α)² + (w/2α)²)^{−1/2}, with w = αθ − φ(y).
     - On |y − t| ≤ |b|/(2L₀), where b := αθ − φ(t), one has |w| ≥ |b|/2, and the L² integral is ≤ Cα/|b|.
     - On the complement use (π/4α)/|sinh(π(y − t)/4α)|; its weighted L² norm is ≤ C(κ)(L₀/|b| + 1/α) for κ < π/4.
   - The singularity |θ − φ(t)/α|^{−1/2} is integrable against sec^{1/2}, uniformly in φ(t) ∈ [−α + δ, α − δ]. ∎

**Theorem O6 (corner term through ℓ) [P].** Theorem 5.7 holds with the line c replaced by ℓ:
  ‖AGM_eΠ′_K‖_{S₁(M₀)} ≤ 4√π C_KL(1 + L₀²)^{1/2}(t₂ − t₁ + 2W)^{1/2}|K|^{1/2}·ℛ_ℓ·T⁻² + C′(1 + L₀²)^{1/2}|K|T⁻⁴,
with ℛ_ℓ the bracket of Theorem O5 divided by (2/√3)(1 + L₀²)^{1/2}π^{−1/2}, and W := (α/(π/4 − κ))(4 log T + max_i q_ℓ(t_i)).

*Proof.*
1. **Representation.** As in Lemma O4, (M_ef)^∧(ζ) = ∫_ℓP_{4α}(w − ζ)F(w)dw (the poles ζ ± 4iα lie outside S̄).
   - P_{4α}(w − ζ) is the transform of p^{(Im w)}_{Re w}: with w = τ + ic and z = ζ − τ, (4α/π)/(16α² + (w − ζ)²) = (4α/π)/((4α − c − iz)(4α + c + iz)) = P^{(c)}_τ(ζ).
   - Hence M_ef = ∫F(y + iφ(y))p_{y+iφ(y)}(1 + iφ′(y))dy weakly.
2. **The bump bound.** Theorem 5.5 is uniform in c, so ‖AGp_w‖ ≤ C_KL⟨Re w⟩⁻².
3. **The rest** is the proof of Theorem 5.7 with dτ replaced by (1 + iφ′)dy:
   - main term on N;
   - horizontal tail with |sinh(X + iY)| ≥ |sinh X|;
   - vertical tail with q_ℓ;
   - HS norm ≤ C_KL(1 + L₀²)^{1/2}(π/2)^{1/2}. ∎

*At order s.* Theorem S8 holds verbatim on ℓ [P modulo Lemma C_s]. Its proof used the line c only through F0, and F0 is replaced by step 1 of the proof of Theorem O5 (‖F‖_ℓ ≤ π^{−1/2}c₁(σ_δ)‖F‖_{H²}).

### 2.5 What remains: Conjecture O_ℓ

**Conjecture O_ℓ.**
- *Setting.* Λ ⊂ S satisfies (N) with density ≤ A log T.
- *Claim.* For every T ≥ T₀ there is a Lipschitz graph ℓ (Lip ≤ L₀(α), |φ| ≤ α − δ(α)) and, in each of [T, 2T] and [2T, 4T], an η-contact cut t of Φ_ℓ with D_ℓ(t) ≤ (1 − δ)log T. The curve must be one curve for both cuts.
- *Consequence.* Together with Theorems O5, O6 and Proposition O1, this closes Gap O at s = 0.
- *Order s.* At order s, Theorem S8 on curves adds the Lemma C_s factor.

**Numerics E17 [N]** (`r6_curves.py` → `out_r6_curves_c.txt` (αL = 40, complete), `out_r6_curves_b.txt` (αL = 80, 160), `out_r6_curves.txt` (first run, no per-window column)).
- *Model.* Potential only, α = 1, κ = 0.6, heights in [−60, 60], evaluation in [−18, 18].
- *The curve.* φ := argmin_v of the potential smoothed horizontally by a Gaussian of width α/2, then smoothed again and clipped to |φ| ≤ 0.9α.
- *Columns.*
  - "best line" is min over c ∈ {−0.8, …, 0.8} of the max of q_c over all κ-contact cuts of Φ_c.
  - "curve" is the max (and median) of q_ℓ over all κ-contact cuts of Φ_ℓ.
  - Both maxima are over *all* contact cuts. Gap O needs only one good cut per range, so these are pessimistic.

| config | αL | best line: max q over all cuts | curve: max q (median) | per window of length 8, best cut, worst window: line / curve |
|---|---|---|---|---|
| step | 40 | 8.12 | 0.30 (0.12) | 4.43 / 0.12 |
| step | 80 | 13.60 | 0.49 (0.11) | 9.42 / 0.29 |
| blocks of length 4 at ±0.6α | 40 | 8.04 | 0.38 (0.33) | 0.34 / 0.31 |
| blocks of length 4 at ±0.6α | 80 | 12.49 | 0.48 (0.38) | 0.73 / 0.31 |
| ramp v = 0.8α sin(γ/3) | 40 | 3.74 | 0.00 (0.00) | 2.59 / 0.00 |
| ramp v = 0.8α sin(γ/3) | 80 | 6.73 | 0.08 (0.08) | 6.29 / 0.08 |
| blocks of length 1 at ±α/2 | 40 | 5.66 | 1.95 (0.86) | 0.13 / 0.13 |
| blocks of length 1 at ±α/2 | 80 | 9.98 | 2.40 (0.92) | 0.17 / 0.17 |
| random v ∈ (−0.9α, 0.9α), jittered | 40 | 2.37 | 3.20 (0.11) | 0.01 / 0.05 |
| random v = ±0.6α, jittered | 40 | 5.94 | 5.82 (1.20) | 0.07 / 1.23 |

The αL = 80 rows for the two random configurations and all αL = 160 rows were still running at hand-back. `out_r6_curves_b.txt` receives them.

- *Reading.*
  - **Where the valley moves with height** (step, ramp), the best line fails *per window*: 4.4 → 9.4 and 2.6 → 6.3 from αL = 40 to 80, linear in αL as Prop O3 predicts. The curve stays at 0.0–0.3.
  - **Where the valley is flat at the relevant scale** (blocks of length 1, random v), the best line is already good per window (0.01–0.17), and so is the curve, except on ±0.6α random, where the crude argmin curve is worse (1.23). So the curve has to be chosen better than "argmin of a smoothed potential": constant where the smoothed valley is flat, following it only where it moves.
  - The per-window column (best cut in each window, worst window) is the relevant one for Conjecture O_ℓ. The max-over-all-cuts columns are pessimistic.

### 2.6 Region cuts: zero drop inside a window

**Proposition O7 (local minimax duality) [P given the crossing lemma, M].**
- *Setting.* Let 𝖱 := [x₁, x₂] × [−α, α], and extend Φ continuously to 𝖱̄ with values in [−∞, 0] (Φ = 0 on the horizontal sides).
- *The crossing lemma [M].* For a continuous f on a closed rectangle and any level λ, exactly one of the following holds: {f > λ} contains a path joining the two horizontal sides, or {f ≤ λ} contains a path joining the two vertical sides. This is the Hex lemma, or Alexander duality in the square. [Audit note: from memory, not checked against a source. review_r6 F5 found this form misstated, and the corrected form in round 7 (F5) is also from memory. Round 9 §1.7 item 4 keeps Prop O7 out of its summary, and no result of rounds 7 to 9 uses it.]
- *Consequence.* Put ℒ* := sup_Γ min_ΓΦ over top–bottom crossings Γ, which also equals inf_ℓ max_ℓΦ over left–right crossings. For every ε′ > 0 there is a crossing cut Γ and a left–right path ℓ_𝖱 with
  max_{ℓ_𝖱}Φ ≤ ℒ* + ε′ ≤ min_ΓΦ + 2ε′.
  So **inside one window the drop is zero** for a curved cut combined with a curved evaluation path.
- *Supporting facts.*
  - Theorem 3.2 holds for regions bounded by two crossing curves, with the same residue proof [P].
  - Theorems O5 and O6 need graphs. Their extension to rectifiable left–right paths holds with constants in terms of the local length Λ_ℓ := sup over unit windows of the length of ℓ in the window, and of transversality at the crossing with Γ [S: the Schur bounds along general paths are not written].

**What blocks the rest of Gap O (named precisely).**
1. **Gluing.** One evaluation path per cluster must satisfy the κ-slope condition Φ(ζ) ≤ ℒ*_i + (κ/α)|Re ζ − t_i| + o(log T) with respect to *both* cuts. Proposition O7 is local to a window, and splicing two locally minimax paths can force a vertical move across a ridge.
2. **Regularity.** Length and transversality bounds for minimax paths (round 2 claimed Λ_ℓ = O(αL) by Crofton and Jensen [S]), or a Lipschitz-graph version (Conjecture O_ℓ).
3. **Reconnection with #7871's height clusters for curved cuts.** The fringe lemma of round 3 ([P] in M₀, [S] at order s) is the proposed bridge.

### 2.7 The case a ≠ ½ with zeros on the line c

For zeros all on Im ζ = c ≠ 0 (RH-type configurations when a ≠ ½), the line c is the correct evaluation line: the horizontal average −2πnG₁(v, c) has its valley at v = c.
- E14 gives D_c = 0.05–0.66 at contact cuts.
- A proof would need a lower bound on Φ(t + iv) − Φ(t + ic). Far zeros pull the minimum toward v = 0, with strength ≈ Σ_m cos(πc/2α)(1 − cos(πc/2α))/(2 sinh²(π(γ_m − t)/4α)). Near zeros restore it toward v = c.
- The termwise estimates I tried lose a factor n, because the restoring force needs a lower count of zeros near t, which the contact condition does not supply. Status: [N] only, as before.
- By Proposition O2 this case is in any event covered for α < 2/d.

---

## 3. Probability that the row closes on this route

The same correlation model as in the write-up's §10, with the factors updated.

| factor | write-up | now | reason |
|---|---|---|---|
| C0 port #7871 | 0.75 | 0.75 | unchanged |
| C1 transfer identity | 0.85 | 0.85 | unchanged |
| C2 middle term | 0.7 | 0.7 | unchanged |
| C5 assembly, incl. the contact-cut/grid bridge (fringe lemma) | 0.8 | 0.8 | unchanged; curved cuts (§2.6) would lean harder on the fringe lemma, but vertical cuts with curved evaluation paths (Thms O5, O6) do not |
| Gap O | 0.55 | 0.55 | see below |
| Sobolev cluster: Gap S ∧ (H_s) ∧ Gap B | 0.6 × 0.9 × 0.75 = 0.405 | 0.75 × 0.97 × 0.78 = 0.567 | see below |
| formalisation, given all the mathematics | 0.4 | 0.4 | unchanged |

**Gap O, 0.55 → 0.55.** Two changes, which roughly cancel.
- *Down.* Horizontal lines are proved insufficient for α ≥ 16/d (Prop O3), so the route now needs curves (Conjecture O_ℓ) or region cuts, and those carry the gluing and regularity problems of §2.6.
- *Up.*
  - The curve framework itself is proved (Lemma O4, Theorems O5, O6), and on structured configurations curves remove the drop numerically (E17).
  - The target is weaker than stated before: exponent < 1 suffices, not T^{o(1)} (Prop O1).
  - Gap O is closed for α < 2/d (Prop O2).
- Modelled as P(α < 2/d admissible downstream) ≈ 0.2 (unknown, §2.2 Remark 2) plus 0.8 × P(curve or region route for large α) ≈ 0.8 × 0.44. The total is ≈ 0.55.

**Sobolev cluster, 0.405 → 0.567.**
- P(Gap S) 0.6 → 0.75. The hard part of round 3 (Combes–Thomas with a zero-dependent rate) is replaced by a proved, zero-independent statement (Thm S5). What remains is Lemma C_s, a bookkeeping estimate of the round-3 type with polynomial losses, plus truncation (Lemma 4.2, proved).
- P((H_s) | Gap S) 0.9 → 0.97. (H_s) is proved for s ∈ (0, 2] ∪ 2ℕ; other s need one standard commutator lemma.
- P(Gap B | …) 0.75 → 0.78. Theorem S7 covers boundary zeros in the Key Lemma. The shallow/deep coupling in λ^{(s)} is unchanged.

**Product.** 0.75 · 0.85 · 0.7 · 0.8 · 0.55 · 0.567 · 0.4 = **0.045**.

**Sensitivity.** P(Gap O) ∈ [0.45, 0.65] together with P(Gap S) ∈ [0.65, 0.85] gives 0.032–0.060.

**Conditional figure.** If α < 2/d turns out to be admissible downstream, the Gap O factor becomes ≈ 1 and the product is ≈ 0.08.

---

## 4. Sources

- No new sources were fetched this round. Everything used is either proved here, cited from the write-up (which cites Monguzzi 1504.00287, Gindikin–Krötz–Ólafsson math/0601728, Adamo–Neeb–Schober 2407.21123 and Garcia–Ross 1312.5018, read in earlier rounds and present in `dl/`), or marked [M].
- Items marked [M] this round:
  - the crossing (Hex) lemma used in Prop O7 (not checked against a source);
  - the relative commutator bound for J^σ, σ > 1 non-integer (§1.5, non-even s > 2) [audit note: not checked against a source, later proved as Lemma S12 of round 8];
  - boundedness of smooth multipliers on L²_s for non-integer s outside (0, 2), used only for s > 2 non-even. [Audit note: not checked against a source, later proved as Lemma M1 of round 9.]
- The subordination formula for the Bessel kernel G_β (Lemma S4″) is derived in the text from the Gamma integral and the heat kernel [P].
- Nothing from the November 2026 formalisation of the Riemann hypothesis was used.

---

## 5. Numerics

| id | script → output | what it shows | status |
|---|---|---|---|
| E15 | `r6_step.py` → `out_r6_step.txt` | step / blocks / random-v configurations: exact λ′_K 0.20–0.56, while the best line has D_c up to 7 at one cut | this round |
| E16 | `r6_holoCT.py` → `out_r6_holoCT.txt`; `r6_holoCT_b.py` → `out_r6_holoCT_b.txt` | holomorphic Combes–Thomas: defect d independent of the zero set (interior, depth 0.02α, clusters), s = 0, 2, 3.5; d ≤ x_P/(1 − x_P) wherever the grid keeps Θ invariant (inv ≤ 2·10⁻²) | this round |
| E17 | `r6_curves.py` → `out_r6_curves_c.txt` (αL = 40), `out_r6_curves_b.txt` (αL = 80, 160; partial at hand-back), `out_r6_curves.txt` (first run) | line versus curve drops at contact cuts | this round |
| N-O4 | `r6_lemmaO4.py` → `out_r6_lemmaO4.txt` | Lemma O4 on 40 random u ∈ M₀ and random sinusoidal curves (Lip ≤ 2, amplitude ≤ 0.9α): max ratio ‖M_eu‖/bound = 0.199 | this round |
| N-S2 | `r6_S2constants.py` → `out_r6_S2constants.txt`, `out_r6_S2constants_alpha.txt` | explicit constants of Lemma S4 and Cor S6 at s = 2: x₂ = 4.8·10⁻³, δ_X = 0.143 at ε = 10⁻³ (α = 1); δ_X ≤ 0.143 for α ∈ [0.05, 10] with ε₂ = 10⁻³min(1, 1/α) | this round |

*Precision.*
- E15 uses arb at the default precision of `kl.py` (1.7αL/ln 2 + 124 bits). E16 and E17 are double precision.
- In E16 the discretisation error is monitored by inv. The two runs that violate the bound have inv = 0.05 and 0.23 on the small grid, and the violation disappears on the larger grid (§1.6).
- The table of N-S2 at α = 1 uses ε₂ = sup|h″/h|. The corrected ε₂′ = ε₂ + 2ε₁² changes the fourth significant digit only (`out_r6_S2constants_alpha.txt` uses ε₂′).

---

## 6. The referee's remaining points (review.md, second round, §D)

- **D1** (target of Gap O ambiguous). Resolved by Prop O1: log Q, q ≤ (1 − δ)log T is what is needed and what suffices.
- **D2** (order-s tail of C3). Theorem S8(b): the tail at order s reduces to Theorem S5 (proved) and Lemma C_s (sketch), the same input as the main bound.
- **D3** (Θ_s notation). Definition 1.1: Θ_s is the common kernel in W^s of all jets admissible at order s.
- **D4** (E13 reading at s = 0). Correct. At s = 0 the αL = 20 shadow cut moves by 3.3% (0.3984 → 0.4115), so the write-up's "at most 3%" holds at s = 2 (≤ 2.6%) but should read "at most 3.3%" at s = 0. The write-up is not edited here, as instructed.
- **Trivia.** Lemma 5.3 does not need ε ≤ 1; only Step 4 of Theorem 5.5 does. Round 4's own column multiplies to ≈ 0.020, not 0.0245. Both noted.

Nothing was committed, pushed or posted. No repository checkout was edited. `writeup.md` and `review.md` are unchanged.
