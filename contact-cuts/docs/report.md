# KL attack (α > 0 clusters): report saved by the main session from the agent's hand-back

Numerics: num/ (kl.py, e1–e6b, out_*.txt). Markers: [P] proved by the agent on paper (not checked by me), [M] from memory.

## Headline
Choose each cut as a *contact cut*: a height t, not a zero height, where the Blaschke potential
Φ = log|B| of the zeros (on the real line, strip model) touches its κ/α-Lipschitz upper envelope,
Φ(y) ≤ Φ(t) + (κ/α)|y − t| for all real y (0 < κ < π/4). In the one-type Hardy model M₀ (cosh
weight, s = 0, = H²(S_α)) this gives λ_K ≤ A₀ + 2A₁ ≈ 4.6 (κ = 0.6) for centre-line zeros,
uniformly in T, with NO regularity hypothesis. Contact cuts exist in every dyadic range from the
Jensen upper count alone (already in Lean).

## Results
- Thm 1 [P given F1, F2]: contour formula Π_K U = 1_R U − (B/2πi)∮_{∂R} U(w) k̃(w−ζ)/B(w) dw,
  k̃(u) = (π/4α)/sinh(πu/4α), R = (t₁, t₂) × (−α, α). Matches arb Gram computations to 15 digits.
- Thm 2 [P]: λ_K ≤ A₀ + A₁(e^{q₁} + e^{q₂}), q_i = sup_y[Φ(y) − (κ/α)|y − t_i|] − inf_v Φ(t_i + iv).
  A₀ = 1 + c₁/π = 2.18; A₁ = 0.85, 1.02, 1.19, 1.62 for κ = 0.3, 0.5, 0.6, 0.7.
- Thm 3 [P]: centre-line zeros at contact cuts: q = 0, λ_K ≤ ≈ 4.6.
- Prop 4 [P]: contact cuts in [T, 2T] from N(x, x+1) ≤ A log(2+|x|).
- Prop 5 [P, RvM from memory]: any Hecke L of degree d, cuts by averaging: λ ≤ A₀ + 2A₁ T^{αd/2+ε};
  gives (E) for α < 2/d, multiplicity counts, no assumption on real parts.
- Prop 6 [P]: λ(max weight) ≤ 2√2 λ(cosh weight).
- (N1): per-zero KL "ℓ_j ≤ T^{ψ+C/D}" false as stated; λ_K is the right object.
- (N2): IsRegularCut not sufficient for the potential proof (q grows like αL on a period-1
  configuration); exact λ there stays ≤ 1.04 up to αL = 80, undecided.
- F1 [P isometry, M onto]: Paley–Wiener for strips. F2 [M]: Blaschke products in the strip
  (Duren Thm 2.5; Garnett Ch. II). [Audit note: checked only in part. Garcia–Ross, arXiv:1312.5018, §2.4, p. 7, treats the disc only. There the Blaschke condition is necessary and sufficient for convergence, and every Blaschke product is inner, which they cite as Theorem 2.4 of Duren's book. The transfer to the strip is the notes' own step. Duren and Garnett were not read.]

## Numerics
Contact cuts: λ = 0.21–0.44 in every tested case (lattice gaps 4–12 spacings at αL 30–60; Poisson;
CUE; off-line zeros; s = 2 within 10% of s = 0). Cuts next to irregularities: up to 2·10⁴.
E5 (potential only, αL ≤ 160): a contact cut with q ≤ 0.3 found in every scenario.

## Remaining gaps
- (S) transfer to Sobolev weight s > 1: control of A⁻¹, A_{jk} = (𝒦_s ∗ U_k)(ζ_j). P ≈ 0.45.
- (O) off-line zeros, height clusters, α ≥ 2/d: Conjecture O (a contact cut with vertical drop
  ≤ β′ log T in every dyadic range). Deterministic. P ≈ 0.4. Alternative: region cuts
  (unconditional, but rework #7871's rectangle contours).
- Assembly: contact cuts are pointwise; need near-contact cuts intersected with #7871's grid heights.
- Chain pieces C2 (0.5), C3 (0.35) unchanged.
Updated P(α > 0 cluster row) ≈ 0.015 (was 0.01 with (b) as classical input; ≲ 0.002 for general
Hecke after the regular-cuts check).

## Lean plan (agent's estimate)
L2 strip Paley–Wiener 400–700; L3 Blaschke products 1500–2500; L4 rectangle residues 300–600;
L5 Thm 1 + Lemma 2 600–900; L6 Thm 2, Lemma 3, Thm 3 400–700; L7 Prop 4 400–700. Total 4–6k, P ≈ 0.25.
Next steps proposed: Gap S; C2/C3 numerics at contact cuts; Lean pilot of Lemma 3 and Prop 4.

## Round 2 (agent hand-back, summarised by the main session)
- Gap S (s > 1): numerics close it (λ at contact cuts for s = 2, 3, 4 within 10% of s = 0 up to αL = 60).
  Proof sketch with loss (log T)^{s/2}: decomposition Π^{(s)} = P_{V_s}M_χ + P_{V_s}C [P]; Combes–Thomas
  for 𝒯 = P₊B̄Λ^sBP₊ ≥ 1 with weight e^{ψ} commuting with B, so the rate is configuration-free [key point P,
  commutator estimates S]; boundary bound with corner averaging [S]. Boundary zeros not covered (numerically benign).
- Gap O: (O1) exact drop bound at contact cuts q ≤ Σ e_m, ∫e_m = π|b_m| [P]; (O2) averaged vertical cuts
  λ ≤ CT^β, β = 4C_S(1 + log(αd/(π²C_S))) + (d/2)⟨|b|⟩ + ε [P given RvM]; for ζ β < 1 only for α < 3.8;
  (O3) region cuts via planar duality of level sets of Φ, unconditional T^{o(1)} [S]; (O4) fringe lemma:
  #7871's height clusters plus a super-polynomially small fringe cover any cluster shape [S].
- F1 proved by the agent; F2 proved under δ₀ (zeros at distance ≥ δ₀ from ∂S); without δ₀ from memory [audit note: checked only in part, see the note on F2 under Results].
  Sources (arXiv 1504.00287, math/0601728 Thm 7.8, 2407.21123) not read: the agent's fetches failed.
  Main session check: curl https://arxiv.org/... returns 200; export.arxiv.org is blocked (403).
- C2/C3 at contact cuts (grid model, αL ≤ 28): corner ≈ 8–10 λ_K/T², middle term ≤ 0.005/T², total
  T²‖GASΠ‖₁ → 4.3 at contact cuts vs up to 5.5·10⁴ at bad cuts.
- E6b at αL = 100: IsRegularCut configuration gives exact λ up to 93.5 at regular cuts, 0.35 at contact cuts.
- P(α > 0 cluster row) ≈ 0.025. Lean on top of the #7871 port: 9–14k lines plus C2/C3.
- Next: write out Combes–Thomas for s = 2; write out the fringe lemma; region cuts numerically.

## Round 3 (summarised by the main session)
- Sources read (curl arxiv.org, in dl/): Monguzzi 1504.00287 §2 (strip Paley–Wiener Thm 2.1, kernel Thm 2.2,
  Szegő projection (2.4)); Gindikin–Krötz–Ólafsson math/0601728 Thm 7.8 (isometric isomorphism onto); Adamo–Neeb–
  Schober 2407.21123 §2 (unitaries H²(D) ≅ H²(C₊) ≅ H²(S)); Garcia–Ross 1312.5018 §2.4, §5.2 (Blaschke products,
  division, K_B = span of kernels). F1 [C]; F2 without δ₀ [C + transfer P].
- Gap S at s = 2 proved [P] under (A1): zeros at distance ≥ δ₀ from ∂S and β₁ = sup|B′/B| on the δ₀/2-band finite.
  Lemma CT (Combes–Thomas) with explicit constants c₁ = 3.6, c₂ = 4.8 (Schur bounds by quadrature).
  CORRECTION of round 2: decay rate μ₀ ≍ 1/(1 + αβ₁) depends on the zeros; harmless (loss stays polylog).
  (A1) fails globally for real zero sets (β₁ ~ log|y|): fix not done [S].
- Step 5 proved [P] with a shrunken contour (no corner averaging). λ^{(2)}_K ≤ C(1+β₁)^{3/2}(1/η + log(α/η))(1 + e^{q₁} + e^{q₂}).
- Fringe lemma proved in M₀ [P]; polynomial bounds on e^{−m_F} at #7871 grid heights, contact cuts, region cuts.
- Region cuts vs vertical cuts [N]: gain ≤ e^{1.5} in adversarial door configurations, exact λ agrees to 3 digits.
- P(α > 0 row) ≈ 0.03. Bottlenecks: C3 corner recursion (no proof), formalisation volume.
- Ready to freeze: stripPotential, IsContactCut, verticalDrop; exists_contactCut (500–700 lines, from
  sum_divisor_le_log_height_window); cosh0_clusterLocalNorm_le; fringe_traceNorm_le; sobolev2_clusterLocalNorm_le (with A1).
- Not ready: general s > 1; (A1) for log-growing density; boundary zeros; Conjecture O; C2, C3 proofs.

## Round 4 (summarised by the main session)
- C3 reduced [P] to one single-bump estimate: 𝒦 = A G M_e S′Π_K = 𝒥∘R with p_s = (1/2π)e^{−4α|x|}e^{−isx};
  Key Lemma ‖A G p_s‖ ≲ log(2+β₁)/s². Parts: (i) ‖A p_s‖ ≤ C/s² [P]; (ii) G = G′(1 + M_eP′)⁻¹ [P, checked to 1e-11];
  (iii) A G p_s = Ψ′(s) − ∫Y_sΨ′ [P]; (iv) ‖Ψ′(s)‖ ≲ log(2+β₁)/s² [S] and localisation of y_s via Jaffard-type
  inverse-closedness [M: Jaffard 1990, Baskakov, Gröchenig–Klotz, not read]. [Audit note: Gröchenig–Klotz, arXiv:0904.0386, p. 1, (1.1), states Jaffard's theorem, that off-diagonal decay (1 + |k − l|)^{−r} with r > 1 passes to the inverse matrix. Their Corollary 3.10 gives the inverse-closedness of J_{r+k} in J_r. Both statements are qualitative, as writeup §5.6 says.] Numerics E11: inside zeros
  ‖A G p_s‖ = ½‖A p_s‖ as predicted.
- (A1) fixed by truncation [P-sketch]: Π^{Λ′}_K = Π^{Λ_T}_K − Π^{Λ′}_{far}Π^{Λ_T}_K [P, checked to 7e-8], correction
  ≤ T^C e^{−πT/8α}. Weight absorption does not close.
- Lemma CT for even s = 2m [P-sketch]; non-even s still [S].
- P(α > 0 row) ≈ 0.04. Main risks: formalisation volume (inverse-closedness, Hardy/Blaschke, Combes–Thomas),
  zeros on or near the strip boundary.
- New freezable: maxProjection_eq_cosh_mul_inv (cheap), clusterProj_truncation (cheap), corner_traceNorm_le_of_bump,
  bump_corner_le (needs inverse-closedness).
