# Contact cuts and the corner estimate at positive strip width

**Issue #7406, Theorem 10.4.3.5(2), p. 472: the row "clusters of zeros at strip width α > 0".**
Round 5 write-up, 2026-11-30, revised 2026-12-01 after the referee report `review.md` (changelog at the end). Self-contained; it replaces `report.md` and the round-1–4 hand-backs as the reference.

## 0. Summary and markers

Markers used on every claim:

| marker | meaning |
|---|---|
| [P] | proved in this document, completely |
| [C] | cited from a source read in this work; the source and the exact place are named |
| [M] | from memory, not checked against a source |
| [S] | sketch; the gap is named |
| [N] | numerical evidence only; the script is named |

**What is new in this round.**

1. **The single-bump Key Lemma is proved, with exponent 2, in the one-type Hardy model M₀** (Theorem 5.5) [P]. The bound is ‖A G p_τ‖ ≤ C(φ, α)⟨τ⟩⁻². It holds uniformly over every zero set in the open strip, with no Jaffard-type input and no dependence on the zeros. Two ingredients do the work:
   - the structural identity P′ = P₊ − B P₊ B̄, whose conjugation by height weights does not see B;
   - a *two-centred* polynomial weight ⟨ε(y−τ)⟩/⟨εy⟩. It turns the ⟨Δ⟩⁻² Cauchy–Poisson tail of M_e into a Hilbert–Schmidt kernel (Lemmas 5.2–5.3).

   Consequently the corner term C3 is proved in M₀, on every evaluation line Im ζ = c with |c| < α (Theorem 5.7) [P]. The bound is
   ‖A G M_e Π′_K‖₁ ≤ 4√π C_KL (t₂ − t₁ + 2W)^{1/2}|K|^{1/2}(A₀(c) + A₁(c,κ)(Q_c(t₁) + Q_c(t₂)))T⁻² + C′|K|T⁻⁴,
   with the window W = (α/(π/4 − κ))(4 log T + max_i q_c(t_i)).
   - **This is a 1/T² law only where the drops Q_c, q_c are controlled.** That is proved for centre-line zeros at contact cuts with c = 0 (Theorem 3.6: Q₀ ≤ e^η, q₀ ≤ η).
   - In general it is Gap O, which is open. For a ≠ ½, the drop measured from the real line grows like a power of T even when every zero is on the critical line (item 3). So the line-c form is the one that has to be used.
2. **Literature.** I read Gröchenig–Klotz (arXiv:0904.0386, §1–2, §3.3 and §5) and Baskakov–Krishtal (arXiv:1103.2748, §1–3, §7–9). Neither gives the quantitative fractional-order polynomial decay needed (§5.6). The proof above does not use them.
3. **Correction to the framing of rounds 1–4.** When a ≠ ½, the zeros on the critical line all lie on the line Im ζ = c := a − ½, not on the centre line.
   - Measured from the real line, the vertical drop then grows like L·|c|(α − |c|)/(2α) ≈ (|c|(α−|c|)/2α)·log T [N, E14]. So e^{drop}, which enters the bounds, is a power of T.
   - The cut estimate must be evaluated on the line Im ζ = c (Theorem 3.4, proved for every |c| < α). From there the drop stays O(1) on lattices and jittered lattices [N, E14].
   - The constants degrade logarithmically as |c| → α, which is the edge case |a − ½| = α, where on-line zeros are boundary zeros.
4. **Zeros on or near the strip boundary (Task 2).**
   - The target statement is formulated (Theorem B, §7.2).
   - Proved:
     - every s = 0 result is uniform in the depth of the zeros;
     - admissible boundary jets, and continuity in the depth;
     - continuity of Π_K and λ_K for finite zero sets up to the boundary, under the multiplicity condition m ≤ ⌈(s−1)/2⌉ for zeros that reach ∂S (Corollary 7.1′);
     - a model theorem for zeros on one boundary line, δ-separated, at s > 1: every cluster projection is polynomially bounded, ‖Π_K‖ ≤ C L^{1/2} δ^{(1−s)/2}, via an elementary Ingham-type inequality proved here.
   - Numerics [N, E13], gap-centre cuts:
     - for a fixed cut, λ_K varies by at most 3% as the depth δ runs from 0.5α to 0 (all values 0.38–0.42), at s = 2;
     - the same holds at s = 0 for δ ∈ [0.002, 0.5]α (δ = 0 is not an M₀ configuration);
     - it changes by at most 5% when the cut is moved 0.01 above a near-boundary zero. That cut lies inside the zero's shadow only for δ ≈ 0.2–0.5α, where the vertical drop D is 0.5–3.1.
   - The general mixed case at s > 1 is open (§7.5).

**Status table.**

| piece | status |
|---|---|
| F1–F3 (strip Hardy space, kernel, Szegő projection, Blaschke division) | [C] Monguzzi; Gindikin–Krötz–Ólafsson; Adamo–Neeb–Schober; Garcia–Ross |
| Thm 3.2 contour formula | [P] |
| Thm 3.4 cut estimate on any line Im ζ = c, \|c\| < α, averaged-drop form | [P] |
| Thm 3.6 centre-line zeros at η-contact cuts: λ′_K ≤ 4.5681e^η (κ = 0.6) | [P] |
| Prop 3.7 contact cuts exist in every dyadic range from the upper count | [P] |
| Prop 3.8 drop bound for off-line zeros, ∫e_m ≤ π\|Im ζ_m\| | [P] |
| Prop 3.9 max weight vs cosh weight, λ ≤ 2√2 λ′ (any s) | [P] |
| Lemma 4.1 push-through formula for G (any s) | [P] + [N] 1.7·10⁻¹¹ |
| Lemma 4.2 truncation identity (any s) | [P] + [N] 7·10⁻⁸ |
| Thm 5.5 Key Lemma ‖AGp^{(c)}_τ‖ ≤ C⟨τ⟩⁻² in M₀, every \|c\| < α | [P] + [N] E12 (c = 0) |
| Thm 5.7 corner term C3 in M₀ on the line c, with factor (A₀(c) + A₁(c,κ)(Q_c(t₁)+Q_c(t₂))) and window W ∋ max q_c | [P] |
| C3 as a 1/T² law (needs Q_c, q_c bounded) | [P] for centre-line zeros at contact cuts (c = 0); otherwise Gap O |
| Key Lemma at Sobolev order s > 1 | reduced to hypothesis (H_s) (Prop 6.1) [P]; (H_s) itself is [S] (Gap S) |
| Gap S (λ at s > 1) | [S]; rounds 2–4, not re-verified here |
| Gap O (off-line zeros; now also the line-c drop for a ≠ ½) | open; [N] support |
| Gap B, boundary zeros, at s > 1 | target Thm B stated; Lemma 7.1, Cor 7.1′ (finite sets), model Prop 7.4 [P]; general case open |
| C2 middle term; assembly C5; port of #7871 | not touched this round |

**Probability that the α > 0 cluster row closes along this route: ≈ 0.03 (range 0.02–0.045).** Round 4 gave 0.04. The first version of this write-up gave 0.05, but that figure was a judgement, not a derivation. §10 now derives the number from an explicit correlation model.

---

## 1. Setting and conventions

### 1.1 The one-type model

Fix α > 0, a ∈ ℝ, s ≥ 0, and write ⟨x⟩ := (1 + x²)^{1/2}.

**Variable and weights.**
- x := log‖g‖ ∈ ℝ.
- Max weight (the project's): w^s_max(x) := e^{2α|x|}⟨x⟩^s.
  - This is `intervalSobolevDensity (-α) α s x = max(e^{-2αx}, e^{2αx}) (1+x²)^{s/2}`, `Ch09_HardySobolev/Sec2.lean`, line 3069.
- Cosh weight (#7871's): w^s_cosh(x) := 2cosh(2αx)⟨x⟩^s.
- Exact relation: w^s_cosh = (1 + e^{−4α|x|}) w^s_max.

**Spaces and the multiplier.**
- W^s_• := L²(ℝ, w^s_•(x)dx), for • ∈ {max, cosh}.
- M₀ := W⁰_cosh.
- On W^s, ‖f‖_max ≤ ‖f‖_cosh ≤ √2‖f‖_max.
- M_e := multiplication by e^{−4α|x|}. It is a positive contraction, self-adjoint in both inner products.

### 1.2 Zeros, jets, transforms

**Zeros.**
- The zeros of one type ω in the closed strip are ρ = b + iγ, with offset b = Re w − a ∈ [−α, α] and height γ.
- They carry multiplicities m(ρ); Λ denotes the multiset.
- Lean: `z.val.2.1` = b and `z.val.2.2` = γ.

**Transform and jets.**
- U(ζ) := ∫u(x)e^{iζx}dx.
- Jets: ev_{ρ,r}(u) := ∫u(x)x^r e^{ρx}dx.
- ev_{ρ,0}(u) = U(ζ_ρ), with **ζ_ρ := γ − ib** in the closed strip S̄, where S := {|Im ζ| < α}. Also ev_{ρ,r} = (−i)^r U^{(r)}(ζ_ρ).

**Boundedness of the jets.**
- Interior zeros (|b| < α): every jet is bounded on every W^s.
- Boundary zeros (|b| = α): ev_{ρ,r} is bounded on W^s iff r < (s−1)/2 (Lemma 7.1).
- This matches `spectralStripMultiplicity α s b N`, which is N inside and `spectralBoundaryMultiplicity s N = min N ⌈(s−1)/2⌉` at b = ±α (`Ch10_TraceSpectral/Sec2.lean`: `spectralBoundaryMultiplicity` at line 733, `spectralStripMultiplicity` at line 2090).

**The objects built from Λ.**
- Θ := common kernel of all admissible jets. It is closed, and the same set for both weights.
- V := Θ^⊥ in the weight used.
- S: the minimal-norm lift W/Θ → V.
- For a finite K ⊂ Λ: Π_K := S P_K q. This is the unique element of V with the jets of u on K and zero jets on Λ∖K.
- For a co-finite K (Λ∖K finite): Π_K := (1 − G) − Π_{Λ∖K}. Here 1 − G is the orthogonal projection onto V, and it maps u to the element of V with all the jets of u. So Π_K u is again the element of V with the jets of u on K and zero jets on Λ∖K.
- |K| denotes Σ_{ρ∈K} (number of jets at ρ), which is the rank of Π_K for finite K. In the interior this is the multiplicity.
- The cosh versions are V′, S′, Π′_K.
- G (max) and G′ (cosh) are the orthogonal projections onto Θ, and P′ := 1 − G′.

**Norms.**
- λ_K := ‖M_e Π_K‖_{W^s_max}, which is `clusterLocalNorm`.
- λ′_K := ‖M_e Π′_K‖_{M₀}.
- Λ′_K := sup_u ‖(Π′_K U)|_ℝ‖_{L²(dy)}/‖u‖_{M₀}.

**Clusters by height.** K(t₁, t₂) := {ρ ∈ Λ : t₁ < γ < t₂}, where the cuts t₁ < t₂ are not heights of zeros.

**Finiteness hypothesis (Z).** For every R, only finitely many zeros (with multiplicity) have |γ| ≤ R. This holds for the zeros in the closed strip of a non-zero entire function.

**Blaschke hypothesis (B).** Σ_{ρ ∈ Λ, |b| < α} m(ρ)e^{−π|γ|/2α} < ∞.
- This is needed for the Blaschke product of §2 to converge. Without it, Θ = {0} in M₀ and Π′_K need not exist.
- It follows from (N) (§3.4) and from any polynomial bound on the counts, so it holds for L-functions: `summable_divisor_div_one_add_abs_im_sq` gives polynomial counts.

### 1.3 The evaluation line

c := a − ½ ∈ [−α, α]. Zeros on the critical line Re w = ½ have b = ½ − a, so ζ_ρ = γ + ic: **they lie on the horizontal line Im ζ = c**.
- When a = ½ this is the centre line Im ζ = 0.
- When |a − ½| = α it is a boundary line (§7).

### 1.4 The test operator

In the one-type model A_φ (Lean: `hardySobolevTestAction`, type ω component) is convolution in x with a function φ ∈ C_c^∞(ℝ), supp φ ⊂ [−R, R]. On transforms it is multiplication by
φ̂(ζ) := ∫φ(x)e^{iζx}dx,
an entire function with |φ̂(ζ)| ≤ ‖φ^{(n)}‖₁ e^{R|Im ζ|}/|ζ|^n for every n [P, integration by parts]. A maps Θ into Θ.

The identification of the project's objects with this model, one type at a time, is taken from `scope_7406_poswidth2/scope.md` and was not re-derived from the Lean definitions (§9).

---

## 2. Hardy-space facts and their sources

All sources were fetched from arxiv.org/pdf into `dl/` and read as text. I checked the statements quoted here myself in this round.

**F0 (Plancherel on horizontal lines) [P].** For u ∈ M₀ and |v| < α:
∫|U(y+iv)|²dy = 2π∫|u|²e^{−2vx}dx.
Consequences:
- ‖u‖²_{M₀} = (1/2π) Σ_± ∫|U(y ± iα)|² dy, with U(· ± iα) the L² boundary values.
- ‖U|_ℝ‖²_{L²} = 2π∫|u|² ≤ π‖u‖²_{M₀}.
- For |c| < α, ‖U(·+ic)‖² ≤ 2πM(|c|/α)‖u‖²_{M₀}, where M(r) := ((1+r)/(1−r))^{(1+r)/2}(1−r)/2 = sup_x e^{2rα|x|}/(2cosh 2αx). Note M(0) = ½ and M(r) ≤ 1.

**F1 (strip Paley–Wiener) [C].**
- *Statement.* u ↦ U is an isometry of M₀ onto H²(S), the holomorphic F on S with sup_{|v|<α}∫|F(y+iv)|²dy < ∞, normed by (1/2π)Σ_±‖F(·±iα)‖².
- *Sources.*
  - Monguzzi, arXiv:1504.00287, §2, Theorem 2.1: the Paley–Wiener equivalence. A function f₀ ∈ L²(ℝ) extends to F holomorphic on S with sup_{|v|<α}∫|F(·+iv)|² < ∞ iff e^{α|ξ|}f̂₀ ∈ L².
  - Monguzzi's inner product, defined just *after* Theorem 2.1, is the plain L²(∂S) pairing, without the factor 1/2π.
  - Gindikin–Krötz–Ólafsson, arXiv:math/0601728, Appendix, Thm 7.8: isometric Fourier isomorphism onto L²(cosh λ dλ).
- *What is mine [P].* The isometry with M₀ is F0 (Plancherel) applied on top of Theorem 2.1. The normalisation (1/2π)Σ_± and the kernel constant π/4α in F2 are my own; I derived them from the x-picture.
- *Boundary values.* Monguzzi Thm 2.2 gives L² and a.e. boundary limits.

**F2 (kernel and Szegő projection) [C + P].**
- *Source.* Monguzzi Thm 2.2 (kernel) and formula (2.4) (the Szegő projection as a 2×2 Fourier multiplier). In our normalisation [P, from the x-picture below]:
  - K(ζ, w) = (π/4α)sech(π(ζ − w̄)/4α), so K(w,w) = (π/4α)sec(π Im w/2α), and |F(w)| ≤ ‖F‖K(w,w)^{1/2}.
- *x-picture.* Write the boundary functions as f_±(y) = ∫a_±(x)e^{iyx}dx. Then:
  - ‖f‖²_{L²(∂S)} := (1/2π)Σ_±‖f_±‖² = Σ_±‖a_±‖²_{L²(dx)};
  - H² = {a₋ = e^{2αx}a₊};
  - the orthogonal projection P₊ : L²(∂S) → H² is, pointwise in x, the projection onto the line ℂ·(e^{−αx}, e^{αx});
  - its matrix symbol is [[1/(1+e^{4αx}), 1/(2cosh2αx)], [1/(2cosh2αx), 1/(1+e^{−4αx})]], which is Monguzzi (2.4).
- *y-kernels.* With the convolution convention k(Δ) = (1/2π)∫m(x)e^{iΔx}dx [P]:
  - same line: ½δ ∓ i/(8α sinh(πΔ/4α)) (p.v.);
  - opposite lines: (1/8α)sech(πΔ/4α).
  - We use only |k_same(Δ)| ≤ (1/8α)/|sinh(πΔ/4α)| off the diagonal.
- *M_e on the Fourier side.* M_e is the x-multiplier e^{−4α|x|} on both lines, i.e. convolution in y on each line with the Poisson kernel P_{4α}(Δ) = (1/π)·4α/(16α² + Δ²). We write M̃_e for this operator on all of L²(∂S). It commutes with P₊, is self-adjoint, and 0 ≤ M̃_e ≤ 1.
- *Reproducing-kernel representation on the real line.* F(y) = (1/2π)Σ_±∫F_±(y′) K̄(y′ ± iα, y) dy′, with |K(y′ ± iα, y)| = (π/4α)(sinh²(π(y′−y)/4α) + ½)^{−1/2}.

**F3 (Blaschke products in S) [C + P].**
- *Disc theory [C]* (Garcia–Ross, "Model spaces: a survey", arXiv:1312.5018):
  - (2.7)–(2.8): the Blaschke condition and the Blaschke product;
  - Thm 2.16: canonical factorisation f = BSF of f ∈ H²(𝔻), with B the Blaschke product of the zeros of f, so a Blaschke product of a subset of the zeros divides f with an H² quotient of the same norm;
  - Prop 5.12 and the paragraph after it: K_u is the closed span of the kernels at the zeros, with derivatives at multiple zeros.
- *Transfer [C].* Adamo–Neeb–Schober, arXiv:2407.21123, §2, eqs (6)–(9): explicit unitaries H²(𝔻) ≅ H²(ℂ₊) ≅ H²(S_β) through z ↦ exp(πz/β) with the √(derivative) factor. Their H²(S_β) is realised in L²(ℝ)^{⊕2} as the graph of the boundary-value shift (their §5 and the appendix), which is Monguzzi's Paley–Wiener description.
- *What follows [P].* Put b_m(ζ) := sinh(π(ζ − ζ_m)/4α)/cosh(π(ζ − ζ̄_m)/4α).
  1. Under the composite conformal map S → 𝔻, the disc Blaschke factor at the image of ζ_m becomes c_m·b_m with |c_m| = 1. This is direct algebra: the half-plane factor (w − w_m)/(w − w̄_m) at w = i e^{πζ/2α} equals e^{π(ζ_m − ζ̄_m)/4α} b_m(ζ).
  2. *Modulus formula.* With X := π(y − γ_m)/4α and v_m := Im ζ_m:
     |b_m(y+iv)|² = (sinh²X + sin²(π(v − v_m)/4α)) / (sinh²X + cos²(π(v + v_m)/4α)).
     Hence |b_m| = 1 on ∂S (on Im ζ = ±α the two angles add up to π/2).
  3. *Convergence.* Assume (Z) and (B).
     - Let b_m(±∞) := lim_{Re ζ → ±∞} b_m(ζ). These limits are e^{−iπv_m/2α} and −e^{iπv_m/2α}.
     - Normalise each factor by its limit at the end *away from* γ_m: b̂_m := b_m/b_m(−∞) if γ_m > 0, and b̂_m := b_m/b_m(+∞) if γ_m ≤ 0.
     - From the closed forms b_m = e^{iπb/2α}(1 − e^{−2u})/(1 + e^{−2u′}) (for Re ζ > γ_m) and b_m = −e^{−iπb/2α}(1 − e^{2u})/(1 + e^{2u′}) (for Re ζ < γ_m), where u = π(ζ − ζ_m)/4α and u′ = π(ζ − ζ̄_m)/4α, we get |b̂_m(ζ) − 1| ≤ C e^{−π|γ_m − Re ζ|/2α} uniformly for ζ in compacta of S̄.
     - So B := Π_m b̂_m converges locally uniformly on S̄ away from accumulation points.
     - The normalisation only changes the global phase of B, and nothing below depends on that phase: only |B|, BP₊B̄ and ratios B(ζ)/B(w) enter.
     - B is inner, and Φ := log|B| = Σ_m log|b_m| ≤ 0.
  4. *Division.* If F ∈ H²(S) (resp. H^∞) vanishes on Λ∩S with multiplicity, then F/B ∈ H² (resp. H^∞) with the same norm. So **Θ = BH²** and **V′ = K_B := H² ⊖ BH²** in M₀.
  5. Multiplication by B is unitary on L²(∂S). Since BH² ⊂ H² ⊂ B̄H², the operator **P′ := P₊ − B P₊ B̄ is the orthogonal projection of L²(∂S) onto K_B**, and G′ = B P₊ B̄ on H².
- *Checks.* [N, round 3] ‖u_j‖² = 1/(|B_j(ζ_j)|²K(ζ_j,ζ_j)) agrees with arb Gram computations. [N, this round, `r5_keylemma.py`] On the discretised lines ‖(1−P₊)Bf‖/‖f‖ ≤ 1.4·10⁻¹¹ for f ∈ H² (lattice zeros), and P′ is idempotent to 8·10⁻¹².

**F4 (an identity for the kernel) [P].** For w ∈ S put k̃(u) := (π/4α)/sinh(πu/4α), so that b_w(ζ)k̃(w − ζ) = −K(ζ, w).
- Hence on ∂S, k̃(w − ζ) = −K(ζ, w)\overline{b_w(ζ)}, and for G ∈ H²:
  ⟨k̃(w − ·), G⟩ = −\overline{⟨b_w G, K(·, w)⟩} = −\overline{b_w(w)G(w)} = 0.
- The left side is holomorphic in w, so ⟨∂_w^r k̃(w − ·), G⟩ = 0 for every r.

---

## 3. The s = 0 theory (model M₀)

Throughout §3, Λ ⊂ S (interior zeros only; in M₀ boundary zeros carry no bounded jets) satisfies (Z) and (B), B is its Blaschke product and Φ = log|B|.

### 3.1 The contour formula

**Theorem 3.2 (contour formula) [P].**
- *Setting.* Let t₁ < t₂ not be heights of zeros, K = K(t₁,t₂), and R := (t₁,t₂) × (−α, α). Write ∂R for its positively oriented boundary.
- *Formula.* For u ∈ M₀ and ζ ∈ S ∖ ∂R,
  Π′_K U(ζ) = 1_R(ζ)U(ζ) − B(ζ)·(1/2πi)∮_{∂R} U(w)k̃(w − ζ)/B(w) dw.
- *Meaning of the integral.* On the horizontal sides it is taken over boundary values. The vertical sides are integrable, and the integral is the limit as η ↓ 0 over R_η := (t₁,t₂) × (−α+η, α−η).

*Proof.*
1. **Residues on R_η.** K is finite by (Z); take η so small that K ⊂ R_η. For ζ ∉ ∂R_η define I_η(ζ) := (1/2πi)∮_{∂R_η}U(w)k̃(w−ζ)/B(w)dw.
   - The integrand is meromorphic in R̄_η, with poles at the points of K and, if ζ ∈ R_η, at w = ζ.
   - The pole at w = ζ has residue U(ζ)/B(ζ), because k̃(u) = 1/u + O(u) and the other poles of k̃(· − ζ), at ζ + 4αik with k ≠ 0, lie outside S̄.
   - So B(ζ)I_η(ζ) = 1_{R_η}(ζ)U(ζ) − E(ζ), where E(ζ) := −B(ζ)Σ_{w₀∈K}Res_{w₀}[U k̃(· − ζ)/B].
2. **E lies in K_B.** For w₀ ∈ K of order m, the residue is Σ_{r<m} c_r(U)·∂_w^r k̃(w − ζ)|_{w=w₀}/r!.
   - Each h_{w₀,r} := ∂_w^r k̃(w − ·)|_{w₀} is meromorphic on S with its only pole at w₀ (order r+1 ≤ m), bounded near ∂S, and exponentially decaying in |Re ζ|. So Bh_{w₀,r} ∈ H².
   - By F4 and |B| = 1 on ∂S, ⟨B h_{w₀,r}, B G⟩ = ⟨h_{w₀,r}, G⟩ = 0 for G ∈ H². Hence E ∈ K_B = V′ (F3).
3. **Jets.** Near w₀ ∈ K, E − U = −B I_η with I_η holomorphic near w₀, so E − U vanishes to the order of w₀. Near a zero w₁ ∉ K, which lies outside R̄_η, E = −B I_η vanishes to the order of w₁.
4. **Uniqueness.** V′ ∩ Θ = {0}, so E = Π′_K U. In particular B I_η = 1_{R_η}U − Π′_K U is independent of η for ζ outside R̄_{η₀}.
5. **Limit η ↓ 0.**
   - Horizontal sides: U(· ± i(α−η)) → U(· ± iα) in L² (Monguzzi Thm 2.2). The box {t₁ ≤ Re ≤ t₂} ∩ S̄ contains finitely many zeros and none on ∂S, so B is continuous on the closed box with |B| = 1 on its horizontal edges, and |B| ≥ ½ near them.
   - Vertical sides: |U(t_i + iv)| ≤ ‖U‖((π/4α)sec(πv/2α))^{1/2}, which is integrable in v; and |1/B| is bounded on the closed segments, which contain no zeros. ∎

### 3.2 The cut estimate

**Lemma 3.3 (M_e is controlled by any interior line) [P].** For u ∈ M₀ and |c| < α:
‖M_e u‖_{M₀} ≤ π^{−1/2}‖U(· + ic)‖_{L²(dy)}.

*Proof.*
- e^{−8α|x|}·2cosh(2αx) ≤ 2e^{−6α|x|} ≤ 2e^{−2cx}.
- By F0, ∫|U(y+ic)|²dy = 2π∫|u|²e^{−2cx}dx. ∎

**Definitions (cuts on the line c).**
- Fix 0 < κ < π/4 and |c| < α, and write Φ_c(y) := Φ(y + ic).
- A height t is an **η-contact cut on the line c** if Φ_c(y) ≤ Φ_c(t) + (κ/α)|y − t| + η for all y ∈ ℝ, and t is not a height of a zero.
- For any t put Φ̃(t) := sup_y[Φ_c(y) − (κ/α)|y − t|].
- *Averaged drop:*
  Q_c(t) := (∫_{−1}^{1}W_c(θ)e^{Φ̃(t) − Φ(t+iαθ)}dθ) / (∫_{−1}^{1}W_c(θ)dθ),
  with W_c(θ) := sec(πθ/2)^{1/2}J_κ(θ − c/α) and J_κ(θ)² := (π/4)∫_ℝ e^{(8κ/π)|a|}/(sinh²a + sin²(πθ/4)) da.
  - J_κ is finite iff κ < π/4; J_κ(θ) ~ |θ|^{−1/2} at θ = 0.
- *Sup-drop:* q_c(t) := Φ̃(t) − inf_{|v|<α}Φ(t+iv) ≥ log Q_c(t).

**Theorem 3.4 (cut estimate) [P].** For cuts t₁ < t₂ that are not heights of zeros,
λ′_K ≤ A₀(c) + A₁(c,κ)(Q_c(t₁) + Q_c(t₂)),
and Λ′_K ≤ √π·[same right side with c = 0]. The constants are scale-free:
- A₀(c) := √(2M(|c|/α)) + max_± c₁(sin(π(α ∓ c)/4α))/π, where c₁(σ) := ∫_ℝ da/(sinh²a + σ²)^{1/2};
- A₁(c,κ) := (2π^{3/2})^{−1}(π/4)^{1/2}∫_{−1}^{1}W_c(θ)dθ.

Values (`num/r5_constants.py`, `num/r5_constants_c.py`):

| c/α | A₀(c) | A₁(c, 0.6) | A₀ + 2A₁ |
|---|---|---|---|
| 0 | 2.1803 (c₁ = 3.70815) | 1.1939 | 4.5681 |
| 0.3 | 2.3710 | 1.2055 | 4.7821 |
| 0.6 | 2.7563 | 1.2481 | 5.2525 |
| 0.9 | 3.7863 | 1.3894 | 6.5652 |
| 0.99 | 5.3603 | 1.6477 | 8.6556 |

At c = 0: A₁(0, κ) = 0.8454, 1.0187, 1.1939, 1.6215 for κ = 0.3, 0.5, 0.6, 0.7. These agree with round 1.

*Proof.* By Lemma 3.3 it suffices to bound ‖(Π′_K U)(· + ic)‖_{L²(dy)} by √π times the right side, times ‖u‖. Evaluate Theorem 3.2 at ζ = y + ic, y ∉ {t₁, t₂}.

1. **Identity term.** ‖1_{(t₁,t₂)}U(·+ic)‖ ≤ √(2πM)‖u‖ (F0). After the factor π^{−1/2} this gives √(2M).
2. **Horizontal sides.** Here |B(w)| = 1 and |B(ζ)| ≤ 1.
   - |k̃(u + i(±α − c))| = (π/4α)(sinh²(πu/4α) + sin²(π(α ∓ c)/4α))^{−1/2}, with L¹(du) norm c₁(sin(π(α∓c)/4α)).
   - By Young: ≤ (1/2π)Σ_± c₁^±‖U_±‖ ≤ (1/2π)max c₁^±·√2·√(2π)‖u‖ = π^{−1/2}max c₁^±‖u‖.
   - After π^{−1/2}: max c₁^±/π.
3. **Vertical side at t.**
   - Integrand bound: |B(y+ic)/B(t+iv)| = e^{Φ_c(y) − Φ(t+iv)} ≤ e^{(κ/α)|y−t|}e^{Φ̃(t) − Φ(t+iv)}, and |U(t+iv)| ≤ ‖u‖((π/4α)sec(πv/2α))^{1/2} (F2).
   - Minkowski in L²(dy): ≤ (1/2π)∫_{−α}^{α}|U(t+iv)|·‖e^{κ|u|/α}k̃(u + i(v−c))‖_{L²(du)}·e^{Φ̃ − Φ(t+iv)}dv.
   - Substituting u = 4αa/π gives ‖e^{κ|u|/α}k̃(u + i(v − c))‖_{L²(du)} = α^{−1/2}J_κ((v−c)/α).
   - With v = αθ the bound becomes (‖u‖/2π)(π/4)^{1/2}∫W_c(θ)e^{Φ̃ − Φ(t+iαθ)}dθ = ‖u‖·π^{1/2}A₁(c,κ)Q_c(t). ∎

**Remark 3.5.**
1. Q_c ≤ e^{q_c}, so the round-1 form λ′ ≤ A₀ + A₁(e^{q₁} + e^{q₂}) is a corollary.
2. The averaged form matters for isolated zeros next to a cut. A zero at horizontal distance d from the cut makes e^{q} as large as ≍ α/d. In Q it enters through an integrable singularity ≍ 1/|w − ζ_m| against the weight W_c, whose singularities are only |θ − c/α|^{−1/2} and (1−|θ|)^{−1/2}. So its cost is ≲ (α/d)^{1/2} [S: the elementary integral is not written out].
3. [N, E13] Take a cut 0.01 above a zero at depth 0.5α. The vertical drop D(t) := Φ(t) − inf_vΦ(t+iv) is 3.14, 2.33 and 1.27 at αL = 20, 30 and 40. Note that q ≥ D, since q also contains Φ̃(t) − Φ(t) ≥ 0. Yet λ = 0.38–0.40, within 5% of the value at the gap-centre cut.

### 3.3 Centre-line zeros

**Lemma 3.6a [P].**
- (a) If v_m = 0, then v ↦ |b_m(t+iv)| is nondecreasing in |v|: in the modulus formula sin² increases and cos² decreases.
- (b) For every zero and every v, |b_m(y+iv)| ≥ tanh(π|y − γ_m|/4α). Indeed, with s := sinh²X, A := sin²(π(v−v_m)/4α) and C := cos²(π(v+v_m)/4α) ≤ 1, we have (s+A)(s+1) − s(s+C) = s(1+A−C) + A ≥ 0.
- (c) ∫_ℝ −log tanh(π|u|/4α)du = πα, because ∫_0^∞ −log tanh a da = π²/8.

**Theorem 3.6 (centre-line zeros) [P].** If every zero lies on Im ζ = 0 and t₁, t₂ are η-contact cuts on the line c = 0, then Q₀(t_i) ≤ e^{η} and
λ′_K ≤ A₀ + 2A₁(κ)e^{η}, which is ≤ 4.5681e^{η} at κ = 0.6 (and tends to 4.5681 as η → 0). Moreover q₀(t_i) ≤ η.

*Proof.* By Lemma 3.6a(a), Φ(t+iv) ≥ Φ(t), and Φ̃(t) ≤ Φ(t) + η. ∎

### 3.4 Existence of contact cuts

**Proposition 3.7 [P].**
- *Hypothesis (N):* every interval of heights of length 1 starting at x carries at most A log(3+|x|) interior zeros, counted with multiplicity.
- *Conclusion:* for every |c| < α, 0 < κ < π/4, η > 0 and T ≥ T₀(α, κ, A), the interval [T, 2T] contains an η-contact cut t on the line c with Φ_c(t) ≥ −C₁(α)A log(3+2T). Here
  C₁(α) := 3πα + 2Σ_{n≥1}log(4+n)·min(πα, −log tanh(πn/4α)).

*Proof.*
1. Let I = [x, x+1] ⊂ [T + D, 2T − D], with D := (α/κ)(C₁A log(3+2T) + 1).
2. **A good starting height.** By Lemma 3.6a(b), −Φ_c(y) ≤ Σ_m −log tanh(π|y−γ_m|/4α). Integrate over I:
   - a zero at distance < 1 from I contributes ≤ πα by (c), and there are at most 3A log(3+|x|+1) of them;
   - zeros at distance in [n, n+1) contribute ≤ min(πα, −log tanh(πn/4α)) each, and there are ≤ 2A log(4+|x|+n) of them.
   - So ∫_I −Φ_c ≤ C₁A log(3+2T), and some t₀ ∈ I has Φ_c(t₀) ≥ −C₁A log(3+2T).
3. **The maximiser is a contact cut.** Φ_c is continuous into [−∞, 0]. The function Ψ(y) := Φ_c(y) − (κ/α)|y − t₀| tends to −∞ at ±∞ and is finite at t₀, so it attains its maximum at some t*. For every y, by the triangle inequality,
   Φ_c(y) ≤ Φ_c(t*) + (κ/α)(|y − t₀| − |t* − t₀|) ≤ Φ_c(t*) + (κ/α)|y − t*|.
4. **Location.** Φ_c ≤ 0 gives |t* − t₀| ≤ (α/κ)(−Φ_c(t₀)) ≤ D − α/κ.
5. **Avoiding zero heights.** If t* is a height of a zero, it is a zero off the line c, since Φ_c(t*) > −∞. Φ_c is continuous at t*, so every t′ close enough to t* that is not a zero height is an η-contact cut. ∎

The only arithmetic input is the upper count (N). In Lean this is the Jensen bound `sum_divisor_le_log_height_window` (scope.md §3).

### 3.5 Off-line zeros: the drop bound (c = 0)

**Proposition 3.8 [P].** For every zero put e_m(t) := log|b_m(t)| − inf_v log|b_m(t+iv)|. Then:
- 0 ≤ e_m(t) ≤ log|b_m(t)| − log tanh(π|t−γ_m|/4α);
- ∫_ℝ [log|b_m(y)| − log tanh(π|y−γ_m|/4α)] dy = π|v_m|;
- at an η-contact cut on the line 0, q₀(t) ≤ η + Σ_m e_m(t).

*Proof.*
1. The first two items follow from Lemma 3.6a(b), once we know ∫_ℝ −log|b_m(y)|dy = π(α − |v_m|).
2. **Horizontal integral of the Green function.** Put g(v) := ∫_ℝ −log|b_m(y+iv)|dy.
   - −log|b_m| is the Green function of S with pole ζ_m: harmonic off ζ_m, zero on ∂S, and −log|ζ − ζ_m| + harmonic near ζ_m.
   - Its y-derivatives decay exponentially as |y| → ∞, so g″(v) = −∫∂_y²(−log|b_m|)dy = 0 for v ≠ v_m, and g(±α) = 0 by dominated convergence.
   - Green's identity on [−Y, Y] × [v_m − ε, v_m + ε], with Y → ∞ then ε → 0, gives the jump g′(v_m+) − g′(v_m−) = −2π (the flux of −log|ζ−ζ_m|).
   - Hence g(v) = 2πG₁(v, v_m), with G₁(v,w) = (α − max(v,w))(α + min(v,w))/(2α), and g(0) = π(α − |v_m|).
3. **Drop.** At an η-contact cut, Φ̃(t) ≤ Φ(t) + η and Φ(t) − Φ(t+iv) ≤ Σ_m e_m(t). ∎

Consequences:
- Off-line zeros hurt only in their "shadow" |t − γ_m| ≲ |v_m|.
- Averaged over t the drop is π·(mean |v_m|)·(density), i.e. O(log T) for zeros at |v_m| ≍ α with full density. This is Gap O (§8).
- For near-boundary zeros the sharper bound ∫e_m ≲ δ_m log(α/δ_m) (δ_m := α − |v_m|) holds [S: half-plane comparison of Green functions, not written out].

### 3.6 Max weight versus cosh weight

**Proposition 3.9 [P, any s].** λ_K ≤ 2√2 λ′_K, and ‖X‖_{max→max} ≤ √2‖X‖_{cosh→cosh} for every operator X.

*Proof.*
1. **Relation between the lifts.** Both S and S′ lift the same class, so S′ − S has range in Θ; and S = (1 − G)S′, so S′ − S = GS′.
2. **Rewriting G S′.** For v′ ∈ V′ and θ ∈ Θ: 0 = ⟨v′, θ⟩_cosh = ⟨v′, θ⟩_max + ⟨M_e v′, θ⟩_max. Hence G v′ = −G M_e v′, and **S′ − S = −G M_e S′**.
3. **Bound.** Π_K = Π′_K + G M_e Π′_K, so ‖M_e Π_K‖_max ≤ 2‖M_e Π′_K‖_max.
4. **Norm comparison.** ‖Xf‖_max ≤ ‖Xf‖_cosh ≤ ‖X‖_cosh‖f‖_cosh ≤ √2‖X‖_cosh‖f‖_max. ∎

---

## 4. Two algebraic identities (any weight, any s)

**Lemma 4.1 (push-through formula for the max projection) [P].**
G = G′(1 + M_e P′)^{−1} = G′ − G′M_e(1 + P′M_eP′)^{−1}P′, with ‖(1 + M_eP′)^{−1}‖_cosh ≤ 2.

*Proof.*
1. **G(1 + M_eP′) = G′.** For any f, P′f ⊥_cosh Θ means ⟨P′f, θ⟩_max = −⟨M_eP′f, θ⟩_max, so G P′ f = −G M_e P′ f. Hence Gf = G G′f + GP′f = G′f − G M_e P′ f.
2. **The inverse.** M_e is cosh-self-adjoint and positive, so 1 + P′M_eP′ is self-adjoint and ≥ 1. Put R := (1 + P′M_eP′)^{−1}P′ = P′(1 + P′M_eP′)^{−1}P′. Then (1 + P′M_e)R = (1 + P′M_eP′)R = P′, and therefore (1 + M_eP′)(1 − M_eR) = 1 + M_eP′ − M_e(1 + P′M_e)R = 1.
   - For the left inverse: R(1 + M_eP′) = R + RM_eP′ = P′(1 + P′M_eP′)^{−1}(P′ + P′M_eP′) = P′. Hence (1 − M_eR)(1 + M_eP′) = 1 + M_eP′ − M_eP′ = 1, and 1 − M_eR is a two-sided inverse.
   - A right inverse alone would already suffice, since G = G(1 + M_eP′)(1 − M_eR) = G′(1 − M_eR).
3. **Norm.** 1 − M_eR has norm ≤ 1 + ‖M_e‖‖R‖ ≤ 2.

The same algebra works at every s, because w^s_cosh/w^s_max − 1 = e^{−4α|x|}.
[N] `num/check_Gformula.py`, re-run this round: relative error 1.68·10⁻¹¹ (s = 0) and 4.4·10⁻¹⁰ (s = 2), random finite zero sets with off-line zeros. ∎

**Lemma 4.2 (truncation identity) [P].** Let Λ′ = Λ_T ⊔ Λ_far with Λ_T finite and K ⊂ Λ_T. Λ_far may be infinite: Π^{Λ′}_{Λ_far} is co-finite in Λ′ and is defined as in §1.2, i.e. Π^{Λ′}_{Λ_far} = (1 − G_{Λ′}) − Π^{Λ′}_{Λ_T}. Then
Π^{Λ′}_K = Π^{Λ_T}_K − Π^{Λ′}_{Λ_far}Π^{Λ_T}_K.

*Proof.*
- Θ_{Λ′} ⊂ Θ_{Λ_T}, so V_{Λ_T} ⊂ V_{Λ′}, and the right side lies in V_{Λ′}.
- Its jets are: those of U on K; 0 on Λ_T∖K; and (Π^{Λ_T}_KU)'s jets minus themselves, i.e. 0, on Λ_far.
- Uniqueness gives equality: an element of V_{Λ′} with all jets on Λ′ equal to 0 lies in V_{Λ′} ∩ Θ_{Λ′} = {0}.

[N] `num/check_truncation.py`, re-run: relative error 6.6·10⁻⁸ (max weight, s = 2).
- The script's `inv(Gm).T` equals `inv(Gm)` only because its zeros lie on the centre line, which makes the Gram matrix real symmetric. So only centre-line zeros are tested. ∎

---

## 5. The corner term C3 in M₀ and the Key Lemma

### 5.1 The corner term

**Where it comes from.** The transfer identity (scope.md §2) contains the term A(S′ − S)P_K q. By Proposition 3.9 this equals **−A G M_e Π′_K** [P].
- The C3 target is a trace-norm bound for this operator, measured in W^s_max.
- An outer projection does not increase the trace norm, and ‖X‖_{S₁(max)} ≤ 2‖X‖_{S₁(cosh)}. [P] For a rank-one e ⊗ f* with cosh-unit vectors, the max norm of e is ≤ 1, and the functional ⟨·, f⟩_cosh = ⟨(1 + M_e)·, f⟩_max has max-dual norm ≤ 2.
- So it suffices to bound ‖A G M_e Π′_K‖_{S₁(M₀)}.

### 5.2 Factorisation through a horizontal line [P]

Fix |c| < α; c = 0 is the real line.

**The bump.** Put p^{(c)}_τ := (1/2π)e^{−4α|x|}e^{cx}e^{−iτx}, and p_τ := p^{(0)}_τ.
- p^{(c)}_τ ∈ M₀, because e^{−8α|x|}e^{2cx}cosh(2αx) is integrable for |c| < 3α.
- With z := ζ − τ, its transform is
  P^{(c)}_τ(ζ) = (1/2π)[1/(4α − c − iz) + 1/(4α + c + iz)] = (1/2π)·8α/((4α − c − iz)(4α + c + iz)).
  For c = 0 this is (1/2π)·8α/(16α² + z²).
- **Bound on ∂S.** On ∂S, z = Δ ± iα with Δ := y − τ.
  - The real parts satisfy Re(4α − c − iz) = 4α − c ± α ≥ 3α − |c| > 2α and Re(4α + c + iz) = 4α + c ∓ α > 2α.
  - Hence each factor has modulus ≥ (4α² + Δ²)^{1/2}, and
    |P^{(c)}_τ(y ± iα)| ≤ (4α/π)/((y − τ)² + 4α²)   (for c = 0 even with 15α² in place of 4α²).

**The integral representation.** For f ∈ M₀ write F(· + ic) for its transform on the line c.
- Since |c| < α, f e^{−cx} ∈ L²(dx), and Fourier inversion gives f e^{−cx} = (1/2π)∫F(τ + ic)e^{−iτx}dτ.
- Hence M_e f = ∫_ℝ F(τ + ic) p^{(c)}_τ dτ weakly. To check it, pair with v ∈ M₀: ⟨M_e f, v⟩_cosh = ∫(f e^{−cx})·(e^{cx}e^{−4α|x|}v̄ w_cosh)dx, where the second factor lies in L² because e^{2cx}e^{−8α|x|}w_cosh ≤ 2. Then apply Parseval.

**The factorisation.**
- A G M_e Π′_K = 𝒥_c∘R_c, with:
  - R_c: M₀ → L²(ℝ), R_cU := (Π′_K U)(· + ic), which has rank ≤ |K|. Its norm is bounded by √π[A₀(c) + A₁(c,κ)(Q_c(t₁)+Q_c(t₂))], by the proof of Theorem 3.4. For c = 0, ‖R₀‖ = Λ′_K.
  - 𝒥_cg := ∫g(τ)Ψ_c(τ)dτ, with Ψ_c(τ) := A G p^{(c)}_τ.
- For a measurable N ⊂ ℝ:
  ‖𝒥_cR_c‖₁ ≤ ‖𝒥_c1_N‖_HS·|K|^{1/2}·‖R_c‖ + |K|·‖𝒥_c‖_HS·‖1_{N^c}R_c‖, with ‖𝒥_c1_N‖²_HS = ∫_N‖Ψ_c(τ)‖²dτ.
- These use ‖XY‖₁ ≤ ‖X‖_HS‖Y‖_HS, ‖Y‖_HS ≤ (rank)^{1/2}‖Y‖, and ‖Z‖₁ ≤ rank·‖Z‖.

### 5.3 Height weights

**Conventions.** Work on L²(∂S) (F2). A *height weight* is multiplication by a function ρ(y) > 0, the same on both lines. It commutes with multiplication by B and B̄.
- Write ℓ(ρ) for a Lipschitz constant of log ρ.
- The **two-centred weight** at centre τ and scale 0 < ε ≤ 1 is ρ_{ε,τ}(y) := ⟨ε(y − τ)⟩/⟨εy⟩.
  - ℓ(ρ_{ε,τ}) ≤ ε, because |d/dy log⟨εy⟩| ≤ ε/2.
  - Peetre's inequality ⟨a−b⟩ ≤ √2⟨a⟩⟨b⟩ gives √2⟨ετ⟩ ≥ ρ ≥ (√2⟨ετ⟩)^{−1}: ρ is bounded with bounded inverse.

**Lemma 5.1 (conjugating P₊ and P′) [P].** If ρ is bounded with bounded inverse and c := 4αℓ(ρ)/π < 1, then
‖ρP₊ρ^{−1} − P₊‖ ≤ δ_P(c) := (1/2π)∫_ℝ(e^{c|a|} − 1)(1/sinh|a| + sech a)da, and ‖ρP′ρ^{−1} − P′‖ ≤ 2δ_P(c).

*Proof.*
- The kernel of ρP₊ρ^{−1} − P₊ is (ρ(y)/ρ(y′) − 1)k_{±±′}(y−y′); the δ-parts cancel.
- |ρ(y)/ρ(y′) − 1| ≤ e^{ℓ|y−y′|} − 1.
- Schur test with the 2×2 kernel bound (1/8α)(1/|sinh(πΔ/4α)| + sech(πΔ/4α)), then substitute Δ = 4αa/π.
- For P′: ρBP₊B̄ρ^{−1} = B(ρP₊ρ^{−1})B̄ and B is unitary. ∎

*Unbounded weights.* If ρ ≥ 1 is unbounded but log ρ is ℓ-Lipschitz, apply the lemma to the truncations ρ_R := min(ρ, R).
- These are bounded with bounded inverse.
- log ρ_R is again ℓ-Lipschitz, since min with a constant is 1-Lipschitz.
- The bound ‖ρ_RP₊ρ_R^{−1} − P₊‖ ≤ δ_P(c) holds uniformly in R. The same applies to ρ^{−1}.

Values (`out_r5_constants.txt`): δ_P = 3.0·10⁻³ at the ε₀ below; δ_P(¼) = 0.4491, which is used for the bump bound.

**Lemma 5.2 (two-centred weighted Hardy-type inequality) [P].** For σ ∈ ℝ, let 𝒦_σ be the integral operator on L²(ℝ) with kernel
𝒦_σ(Y,Y′) := (⟨Y − σ⟩/⟨Y′ − σ⟩)·(⟨Y′⟩/⟨Y⟩)·|Y − Y′|^{−2}·1_{|Y−Y′|>1}.
Then ‖𝒦_σ‖ ≤ K₂ := 8 + 25π ≈ 86.54, uniformly in σ.

*Proof.* Split ℝ² into four regions. The kernel is positive, so it suffices to bound a majorant on each region.
- **(i)** |Y′−σ| ≥ |Y−σ|/2 and |Y| ≥ |Y′|/2.
  - Both ratios are ≤ 2, since ⟨2a⟩ ≤ 2⟨a⟩.
  - Kernel ≤ 4|Δ|^{−2}1_{|Δ|>1}; Schur bound 8.
- **(ii)** |Y′−σ| < |Y−σ|/2 and |Y| ≥ |Y′|/2.
  - Then |Δ| > |Y−σ|/2 and |Δ| > 1, so |Δ|² ≥ ⟨Y−σ⟩²/5.
  - Kernel ≤ 2·5⟨Y−σ⟩^{−1}⟨Y′−σ⟩^{−1}; Hilbert–Schmidt norm 10‖⟨·⟩^{−1}‖₂² = 10π.
- **(iii)** The mirror case: kernel ≤ 10⟨Y′⟩^{−1}⟨Y⟩^{−1}, HS norm 10π.
- **(iv)** Both ratios large.
  - Then |Δ|² ≥ max(1, (Y−σ)²/4, Y′²/4) ≥ max(⟨Y−σ⟩, ⟨Y′⟩)²/5 ≥ ⟨Y−σ⟩⟨Y′⟩/5.
  - Kernel ≤ 5⟨Y′−σ⟩^{−1}⟨Y⟩^{−1}; HS norm 5π. ∎

*Why two centres.* With the single weight ⟨Y − σ⟩^γ, region (ii) leaves ⟨Y−σ⟩^{γ−2} ∈ L² only for γ < 3/2. That one-sided limit is what capped round 4's attempts at γ < 3/2 (and Schur bounds at γ < 1).

**Lemma 5.3 (conjugating M̃_e) [P].** For ρ = ρ_{ε,τ}:
‖ρM̃_eρ^{−1} − M̃_e‖ ≤ δ_M(ε) := (4α/π)ε[(e − 1)ln(1 + 1/(16α²ε²)) + 2 + K₂].

*Proof.* On each line the kernel is (ρ(y)/ρ(y′) − 1)P_{4α}(y−y′).
- **|Δ| ≤ 1/ε.** |ρ(y)/ρ(y′) − 1| ≤ e^{ε|Δ|} − 1 ≤ (e−1)ε|Δ|. Schur:
  2∫_0^{1/ε}(e−1)εΔ(4α/π)/(16α² + Δ²)dΔ = (4α/π)(e−1)ε·ln(1 + 1/(16α²ε²)).
- **|Δ| > 1/ε.** Use |ratio − 1| ≤ ratio + 1 and P_{4α} ≤ (4α/π)Δ^{−2}.
  - The "+1" part has Schur bound (4α/π)·2ε.
  - The "ratio" part is (4α/π) times the operator with kernel ρ(y)ρ(y′)^{−1}Δ^{−2}1_{|Δ|>1/ε}.
  - The dilation Y = εy, with σ = ετ, makes it unitarily equivalent to ε𝒦_σ. Lemma 5.2 bounds it. ∎

**Lemma 5.4 (weighted Neumann series) [P].** Let 𝒜̃ := 1 + P′M̃_eP′ on L²(∂S).
1. 𝒜̃ is self-adjoint with 1 ≤ 𝒜̃ ≤ 2.
2. 𝒜̃ = (1 + P′M_eP′) ⊕ 1 on H² ⊕ (H²)^⊥. On H², 1 + P′M_eP′ is the operator of Lemma 4.1 transported by F1.
3. If ρ is a height weight with bounded inverse, ‖ρP′ρ^{−1} − P′‖ ≤ 2δ_P and ‖ρM̃_eρ^{−1} − M̃_e‖ ≤ δ_M, and
   δ_X := (1 + 2δ_P)²(1 + δ_M) − 1 ≤ ¼,
   then ‖ρ𝒜̃^{−1}ρ^{−1}‖ ≤ 4/3.

*Proof.*
- **(1)** P′M̃_eP′ is positive and ≤ 1.
- **(2)** P′ maps L²(∂S) into K_B ⊂ H² and kills (H²)^⊥ (F3.5). M̃_e preserves H², since it commutes with P₊.
- **(3)** Put T := 1 − (2/3)𝒜̃. Then ‖T‖ ≤ ⅓ and 𝒜̃^{−1} = (2/3)Σ_{n≥0}Tⁿ.
  - With X := P′M̃_eP′: ρXρ^{−1} − X = (P′_ρ − P′)M_ρP′_ρ + P′(M_ρ − M)P′_ρ + P′M(P′_ρ − P′), where Z_ρ := ρZρ^{−1}.
  - Its norm is ≤ (1+2δ_P)²(1+δ_M) − 1 = δ_X (expand both sides).
  - So ‖ρTρ^{−1}‖ ≤ ⅓ + (2/3)·¼ = ½, and ρ𝒜̃^{−1}ρ^{−1} = (2/3)Σ(ρTρ^{−1})ⁿ has norm ≤ 4/3. ∎

**Choice of scale [P, numerical evaluation of explicit formulas, `out_r5_constants.txt`].** Put **ε₀ := min(1, 1.72·10⁻³/α)**.
- The cap at 1 is needed because Lemma 5.3 and Step 4 of Theorem 5.5 use ε ≤ 1. It binds only for α < 1.72·10⁻³.
- δ_P and δ_M are increasing functions of αε, and δ_P(c) also increases with c. So δ_X ≤ ¼ holds for every ε ≤ ε₀.
- At αε = 1.72·10⁻³: δ_P = 3.0·10⁻³, δ_M = 0.231 and δ_X = 0.246.
- The margin is thin: δ_X = ¼ at αε = 1.747·10⁻³.
- The product αε₀ is scale-free.

### 5.4 The Key Lemma

**Theorem 5.5 (Key Lemma, single bump) [P].**
- *Hypotheses.*
  - Λ ⊂ S is any zero set satisfying (Z) and (B), or more generally B is any inner function and Θ = BH².
  - G is the max-weight projection onto Θ at s = 0, and A = A_φ with φ ∈ C_c^∞.
- *Conclusion.* For all τ ∈ ℝ and all |c| < α:
  ‖A G p^{(c)}_τ‖_{M₀} ≤ C_KL(φ, α)⟨τ⟩^{−2}.
- The constant depends neither on Λ nor on c. For c = 0 this is ‖AGp_τ‖ ≤ C_KL⟨τ⟩^{−2}.

*Proof.*

Write P^{(c)}_τ for the transform of p^{(c)}_τ and put m_α := max(1, 1/(4α²)). By §5.2, |P^{(c)}_τ(y ± iα)| ≤ (4α/π)m_α⟨y − τ⟩^{−2}.

**Step 1: decomposition.** Lemma 4.1 gives G p^{(c)}_τ = G′p^{(c)}_τ − G′M_e y_τ, with y_τ := (1 + P′M_eP′)^{−1}P′p^{(c)}_τ ∈ K_B.
- By §5.2 with c = 0, M_e y_τ = ∫Y_τ(τ′)p_{τ′}dτ′ weakly, where Y_τ := (transform of y_τ)|_ℝ.
- Hence, with Ψ′_c(τ) := A G′ p^{(c)}_τ:
  ‖A G p^{(c)}_τ‖ ≤ ‖Ψ′_c(τ)‖ + ∫|Y_τ(τ′)|‖Ψ′_0(τ′)‖dτ′.

**Step 2: the cosh bump, ‖Ψ′_c(τ)‖ ≤ C_Ψ⟨τ⟩^{−2} for every |c| < α.** Under F1, Ψ′_c(τ) ↔ φ̂·BP₊(B̄P^{(c)}_τ), and |B| = 1 on ∂S. Put h := B̄P^{(c)}_τ.
- Let σ(y) := ⟨ε′y⟩² with ε′ := π/(16α). Then σ ≥ 1, log σ is ε′-Lipschitz, and c = ¼ in Lemma 5.1.
- σ is unbounded, so use the truncations σ_R := min(σ, R) (§5.3). Since σ_R^{−1} ≤ σ^{−1} + R^{−1}:
  ‖φ̂P₊h‖ ≤ ‖φ̂σ_R‖_∞‖σ_R^{−1}P₊σ_R‖‖σ_R^{−1}h‖ ≤ ‖φ̂σ‖_∞(1 + δ_P(¼))(‖σ^{−1}h‖ + R^{−1}‖h‖).
- Let R → ∞. This gives ‖Ψ′_c(τ)‖ ≤ ‖φ̂σ‖_∞(1 + δ_P(¼))‖σ^{−1}P^{(c)}_τ‖, where:
  - δ_P(¼) = 0.4491;
  - ‖φ̂σ‖_∞ := sup_{±,y}|φ̂(y ± iα)|⟨ε′y⟩² is finite by §1.4.
- **Estimate of ‖σ^{−1}P^{(c)}_τ‖².** It is ≤ (1/π)(4α/π)²m_α²∫⟨ε′y⟩^{−4}⟨y−τ⟩^{−4}dy. Split the integral:
  - |y| ≥ |τ|/2 contributes ≤ (π/2)(1 + ε′²τ²/4)^{−2};
  - |y| < |τ|/2 contributes ≤ (16/τ⁴)(π/2ε′).
  - So the integral is ≤ C(α)⟨τ⟩^{−4}.

**Step 3: weighted localisation of y_τ.** Take ρ := ρ_{ε₀,τ}.
- By Lemmas 5.1, 5.3 and 5.4, and since y_τ = 𝒜̃^{−1}P′P^{(c)}_τ (Lemma 5.4(2)):
  ‖ρy_τ‖_{L²(∂S)} ≤ (4/3)‖ρP′ρ^{−1}‖‖ρP^{(c)}_τ‖ ≤ (4/3)(1 + 2δ_P)‖ρP^{(c)}_τ‖.
- **Passing to the real line.** By the reproducing-kernel representation (F2), ρ(y) ≤ ρ(y′)e^{ε₀|y−y′|} and Young's inequality:
  ‖ρY_τ‖_{L²(ℝ)} ≤ 2√π c_K(ε₀)‖ρy_τ‖_{L²(∂S)},
  with c_K(ℓ) := (1/2π)∫_ℝ e^{(4αℓ/π)|a|}(sinh²a + ½)^{−1/2}da. Note c_K(0) = c₁/2π = 0.590.

**Step 4: the integral against ⟨τ′⟩^{−2}.**
- By Cauchy–Schwarz, ∫|Y_τ(τ′)|⟨τ′⟩^{−2}dτ′ ≤ ‖ρY_τ‖·‖ρ^{−1}⟨·⟩^{−2}‖.
- Since ε₀ ≤ 1, ⟨ε₀(y−τ)⟩ ≤ ⟨y−τ⟩ and ⟨ε₀y⟩ ≤ ⟨y⟩. Hence:
  - ‖ρP^{(c)}_τ‖² ≤ (1/π)(4α/π)²m_α² I₁, with I₁ := ∫⟨y−τ⟩^{−2}⟨ε₀y⟩^{−2}dy;
  - ‖ρ^{−1}⟨·⟩^{−2}‖² ≤ I₂ := ∫⟨ε₀(y−τ)⟩^{−2}⟨y⟩^{−2}dy.
- **Both integrals are ≤ 8π/(ε₀²τ²).**
  - For I₁, split at |y| = |τ|/2. The part |y| ≥ |τ|/2 gives ≤ (4/(ε₀²τ²))·π; the part |y| < |τ|/2 gives ≤ (4/τ²)·(π/ε₀).
  - For I₂, split at |y − τ| = |τ|/2. The part |y − τ| ≥ |τ|/2 gives ≤ (4/(ε₀²τ²))·π; the part |y − τ| < |τ|/2, where |y| > |τ|/2, gives ≤ (4/τ²)·(π/ε₀).
- Therefore, for |τ| ≥ 1:
  ∫|Y_τ|⟨τ′⟩^{−2}dτ′ ≤ K_Y τ^{−2}, with K_Y := 2√π c_K(ε₀)(4/3)(1 + 2δ_P)(4α/π)m_α·8√π/ε₀².

**Step 5: conclusion.** Steps 1, 2 (for c and for 0) and 4 give ‖A G p^{(c)}_τ‖ ≤ C_Ψ(⟨τ⟩^{−2} + 2K_Y⟨τ⟩^{−2}) for |τ| ≥ 1, using τ^{−2} ≤ 2⟨τ⟩^{−2}. For |τ| < 1 use ‖A G p^{(c)}_τ‖ ≤ ‖A‖·√2·sup_{|c|<α}‖p^{(c)}_τ‖ < ∞. ∎

**Remark 5.6.**
1. **Size of the constants.** The proof constant is poor: K_Y ≈ 1.7·10⁷ at α = 1. Numerically τ²∫|Y_τ|⟨τ′⟩^{−2} ≤ 1.55 and τ²‖AGp_τ‖ ≤ 1.76 in every run of E12 (§8; c = 0 only).
2. **No β₁.** Round 4's claim ‖Ψ′(τ)‖ ≲ log(2+β₁)/τ² carried an unnecessary log(2+β₁): in M₀ no derivative of B enters.
3. **Exponent.** The exponent is 2, as round 4 conjectured. Round 5 part 1 had proposed γ < 3/2; that limit came from one-centred weights.
4. **Other evaluation lines.** The line-c version, needed when C3 is factorised through Im ζ = c, is part of the theorem as now stated. The only c-dependent inputs are the bound |P^{(c)}_τ(y ± iα)| ≤ (4α/π)m_α⟨y−τ⟩^{−2} of §5.2 and ‖p^{(c)}_τ‖ ≤ const. The real-line factorisation of Step 1 uses c = 0 bumps for every c.

### 5.5 C3 in M₀, on the line c

**Theorem 5.7 (corner term on the line c) [P].**
- *Setting.* Let |c| < α and 0 < κ < π/4. Let 0 < t₁ < t₂ not be heights of zeros, put T := t₁ (the case t₂ < 0 is symmetric), and let K = K(t₁,t₂).
- *Drops.* Write q_i := q_c(t_i) ≥ 0 and Q_i := Q_c(t_i) (§3.2). Put
  W := (α/(π/4 − κ))·(4 log T + max(q₁, q₂)),   N := [t₁ − W, t₂ + W].
- *Size condition.* Assume 4α/π ≤ W ≤ T/2. This holds for T ≥ T₀(α, κ) as long as max q_i ≤ (π/4 − κ)T/(2α) − 4 log T.
- *Conclusion.*
  ‖A G M_e Π′_K‖_{S₁(M₀)} ≤ 4√π C_KL·(t₂ − t₁ + 2W)^{1/2}|K|^{1/2}(A₀(c) + A₁(c,κ)(Q₁ + Q₂))·T^{−2} + C′|K|T^{−4}.
- *Constants.* C′ := C_KL(π/2)^{1/2}(7π^{−1/2} + 2C_V(κ)), where:
  - C_V(κ) := s₀(π/4)^{1/2}(π/2)(2π)^{−1}(π/4 − κ)^{−1/2}(1 − e^{−2})^{−1};
  - s₀ := ∫_{−1}^{1}sec(πθ/2)^{1/2}dθ = 3.3385;
  - C_V(0.3) = 1.23 and C_V(0.6) = 1.99 (`out_r5_constants.txt`).
- *Consequences.*
  - In W⁰_max the trace norm is at most twice this (§5.1).
  - Under (N), |K| ≤ A(t₂ − t₁ + 1)log(3 + t₂).
  - If Q_i and q_i are bounded, for example for centre-line zeros at η-contact cuts with c = 0 (Theorem 3.6: Q₀ ≤ e^η, q₀ ≤ η), then W ≍ log T and
    ‖·‖₁ ≲ (t₂ − t₁ + log T)^{1/2}·((t₂ − t₁ + 1)log(3 + t₂))^{1/2}·T^{−2}.
  - In general the bound contains Q_i, and also max q_i through W. Controlling them is Gap O.

*Proof.* Apply §5.2 on the line c.
1. **Main term.**
   - On N, |τ| ≥ T − W ≥ T/2. So Theorem 5.5 gives ∫_N‖Ψ_c(τ)‖²dτ ≤ 16C_KL²|N|T^{−4}.
   - The proof of Theorem 3.4 gives ‖R_c‖ ≤ √π(A₀(c) + A₁(c,κ)(Q₁ + Q₂)).
2. **Tail.** Let y be at distance ≥ W from [t₁, t₂], so ζ := y + ic ∉ R̄. Theorem 3.2 gives Π′_KU(ζ) = −B(ζ)I(ζ). Use |sinh(X + iY)| ≥ |sinh X|.
   - *Horizontal sides.* Here |B(w)| = 1, |B(ζ)| ≤ 1 and |k̃(w − ζ)| ≤ (π/4α)/|sinh(π(Re w − y)/4α)| with |Re w − y| ≥ W.
     - For πW/4α ≥ 1, the L¹ norm of (π/4α)/sinh(π|u|/4α) on {|u| ≥ W} is 2 log coth(πW/8α) ≤ 7e^{−πW/4α}.
     - By Young, this part of 1_{N^c}R_cU has L²(dy) norm ≤ (1/2π)·7e^{−πW/4α}Σ_±‖U_±‖ ≤ 7π^{−1/2}e^{−πW/4α}‖u‖.
   - *Vertical side at t_i.* By the definition of q_i, |B(ζ)/B(t_i + iv)| ≤ e^{q_i}e^{(κ/α)|y − t_i|}. Minkowski in L²(dy) gives the bound
     (1/2π)e^{q_i}·∫_{−α}^{α}|U(t_i + iv)|dv·‖e^{κ|u|/α}(π/4α)sinh(π|u|/4α)^{−1}1_{|u|≥W}‖_{L²(du)}.
     - For the first factor, ∫|U(t_i+iv)|dv ≤ ‖u‖(π/4α)^{1/2}·α s₀ (F2).
     - For the second factor, (π/4α)/sinh(π|u|/4α) ≤ (π/2α)e^{−π|u|/4α}/(1 − e^{−πW/2α}) for |u| ≥ W. So it is ≤ (π/2α)(1 − e^{−2})^{−1}(α/(π/4 − κ))^{1/2}e^{−(π/4−κ)W/α}.
     - The product is C_V(κ)e^{q_i}e^{−(π/4−κ)W/α}‖u‖, with all powers of α cancelling.
   - *Choice of W.* It makes e^{q_i}e^{−(π/4−κ)W/α} ≤ T^{−4} and e^{−πW/4α} ≤ T^{−4}. Hence ‖1_{N^c}R_c‖ ≤ (7π^{−1/2} + 2C_V(κ))T^{−4}.
3. **Hilbert–Schmidt norm.** ‖𝒥_c‖_HS ≤ C_KL(∫⟨τ⟩^{−4}dτ)^{1/2} = C_KL(π/2)^{1/2}. ∎

**Dyadic summation.** Put cuts t_i ∈ [2^i, 2^{i+1}] and take clusters between consecutive cuts, so width ≍ 2^i and |K| ≲ 2^i i.
- If Q and q are bounded, the corner terms are ≲ (2^i·2^i i)^{1/2}·2^{−2i} = i^{1/2}2^{−i}, which is summable.
- With unbounded drops, the terms are ≲ (2^i + max q)^{1/2}(2^i i)^{1/2}2^{−2i}(1 + Q₁ + Q₂). These are summable whenever Q, q = 2^{o(i)}; Q, q = O(i) suffices.
- Exponent γ > 1 would already suffice; we have γ = 2.
- **Comparison with the frozen `CornerBound`.** It is stated with C(1 + width)(1 + λ_K)/(1 + min|k|)². The bound above differs in three ways:
  - the factor (|K|·(t₂ − t₁ + 2W))^{1/2}/(1 + t₂ − t₁) appears, which is ≲ (log T)^{1/2} when the width is ≳ W ≍ log T, and ≍ log T when the width is O(1);
  - (A₀(c) + A₁(c,κ)(Q₁ + Q₂)) replaces (1 + λ_K);
  - W contains max q_i.
- §9 proposes the corresponding restatement.

### 5.6 What the literature gives

These sources were read this round and are not used in the proofs.
- **Gröchenig–Klotz, arXiv:0904.0386**, §1–2, §3.3 and §5.
  - Jaffard's theorem (1.1) and the inverse-closedness of the classes 𝒥_r (Prop 2.3) are for *scalar* matrices on ℤ^d.
  - The Hölder–Zygmund classes Λ_r(𝒜), for an abstract automorphism group (operator-valued), are defined in §3.3 (Definition 3.19).
  - §5 characterises them: by approximation (Theorem 5.9) and by Littlewood–Paley (Prop 5.17).
  - Our 𝒜̃ has operator-norm orbit smoothness only of order 1: the symbol e^{−4α|x+θ|} is Lipschitz in θ, uniformly in x, but not C¹. Heuristically, through their Littlewood–Paley characterisation (Prop 5.17), Λ₁ corresponds to weighted bounds with decay ⟨Δ⟩^{−γ} only for γ < 1. I did not make this translation rigorous, since it is not used.
- **Baskakov–Krishtal, "Memory estimation of inverse operators", arXiv:1103.2748**, §1–3 and §7–9.
  - Theorems 7.2, 8.2 and 9.1 are operator-valued, continuous-index Wiener lemmas for the Wiener class 𝒲 (summable block diagonals), the Beurling class ℬ, and the Sobolev classes 𝒲^{(m)}, ℬ^{(m)}, for Banach modules over L¹(ℝ^d).
  - Weighted polynomial classes are announced for a sequel (§3.4).
  - Our 𝒜̃ lies in ℬ: the block diagonals decay like k^{−2}. It does not lie in 𝒲^{(1)}, because [y, M̃_e] has ⟨Δ⟩^{−1} blocks.
  - So BK give only o(1/τ) for the far-field of y_τ, which is not enough.
- **Conclusion.** The two-centred weighted Neumann series of §5.3 is the self-contained substitute. It is elementary and its constants are explicit.

---

## 6. Sobolev order s > 1: what carries over

**Proved at every s [P].**
- Proposition 3.9, Lemma 4.1 and Lemma 4.2. Their proofs are pure Hilbert-space algebra, plus w^s_cosh/w^s_max − 1 = e^{−4α|x|}.
- The integral representation and the factorisation of §5.2, at order s, with the pairing of Proposition 6.1, Step 1.
- Results specific to s > 1 (boundary zeros): Lemma 7.1, Corollary 7.1′ and Proposition 7.4.
- Proposition 7.2 is *not* in this list: it is an s = 0 statement. Uniformity in the depth at s > 1 is open (§7.5).

**The setting at order s.**
- *The ambient space.* Let L²_s(∂S) be the pairs f = (f₊, f₋) with ‖f‖²_s := (1/2π)Σ_±‖J^{s/2}f_±‖²_{L²(dy)} < ∞. Here J^{s/2} is the y-Fourier multiplier ⟨x⟩^{s/2}. In the x-picture, ‖f‖²_s = Σ_±∫|a_±|²⟨x⟩^s dx.
- *The space H_s.* By F0 with the extra weight, H_s := W^s_cosh is isometric to H² ∩ L²_s(∂S).
  - P₊ commutes with ⟨x⟩^{s/2}, so it is the L²_s-orthogonal projection onto H_s.
  - M̃_e commutes with ⟨x⟩^{s/2} and with P₊. It is therefore self-adjoint on L²_s with 0 ≤ M̃_e ≤ 1, it preserves H_s, and it agrees with M_e there.
- *The projections.* Let Θ_s := Θ ∩ W^s; this includes the admissible boundary jets. Let V′_s := H_s ⊖ Θ_s, with projections G′_s and P′_s in H_s. Extend P′_s to L²_s by P′_s ∘ P₊; this is the L²_s-orthogonal projection onto V′_s.
- *The operator.* 𝒜̃_s := 1 + P′_sM̃_eP′_s satisfies 1 ≤ 𝒜̃_s ≤ 2. It equals (1 + P′_sM_eP′_s) ⊕ 1 on H_s ⊕ H_s^{⊥_s}. The proof is that of Lemma 5.4(1)–(2).
- *Why P′_s is harder.* Multiplication by B is not unitary on L²_s, so P′_s ≠ P₊ − BP₊B̄. This is why its conjugation by height weights is a genuine hypothesis below.

> **Hypothesis (H_s).** There is ε_s ∈ (0, 1] with 4αε_s/π < 1 such that, for every τ and ρ := ρ_{ε_s,τ}:
> - **(a)** ρ and ρ^{−1} are bounded on L²_s(∂S). Moreover ‖ρP′_sρ^{−1} − P′_s‖_{L²_s} ≤ 2δ′ and ‖ρM̃_eρ^{−1} − M̃_e‖_{L²_s} ≤ δ″, with (1 + 2δ′)²(1 + δ″) − 1 ≤ ¼.
> - **(b)** For the c in use (and for c = 0), ‖A G′_s p^{(c)}_τ‖_{H_s} ≤ C_s⟨τ⟩^{−2} for all τ.

**Proposition 6.1 (reduction of the Key Lemma at order s) [P].** Under (H_s), ‖A G_s p^{(c)}_τ‖_{H_s} ≤ C_{KL,s}⟨τ⟩^{−2} for all τ. Here G_s is the W^s_max projection onto Θ_s.

*Proof.* Follow Theorem 5.5.
1. **Step 1, decomposition.**
   - Lemma 4.1 at order s gives G_s p = G′_s p − G′_sM_e y, with y := (1 + P′_sM_eP′_s)^{−1}P′_s p ∈ V′_s ⊂ H_s ⊂ M₀. Here ‖·‖_{M₀} ≤ ‖·‖_{H_s}.
   - M_e y = ∫Y(τ′)p_{τ′}dτ′ weakly in H_s, where Y is the transform of y on ℝ. To see this, pair with v ∈ H_s: ⟨M_e y, v⟩_{H_s} = ∫y·(e^{−4α|x|}v̄ w^s_cosh)dx. The second factor lies in L², because e^{−8α|x|}w^s_cosh ≤ C_s. Then apply Parseval.
   - A is bounded on H_s: it is convolution with φ ∈ C_c^∞, and w^s_cosh(x)/w^s_cosh(x′) ≤ C_s e^{2α|x−x′|}⟨x − x′⟩^s (Schur test).
   - Hence ‖AG_sp^{(c)}_τ‖_{H_s} ≤ ‖AG′_sp^{(c)}_τ‖_{H_s} + ∫|Y(τ′)|·‖AG′_sp_{τ′}‖_{H_s}dτ′.
2. **Step 2** is hypothesis (H_s)(b).
3. **Step 3, weighted localisation.**
   - Apply Lemma 5.4(3), which is an abstract Hilbert-space statement, in L²_s with (H_s)(a). Since y = 𝒜̃_s^{−1}P′_sP^{(c)}_τ, this gives ‖ρy‖_{L²_s} ≤ (4/3)(1 + 2δ′)‖ρP^{(c)}_τ‖_{L²_s}.
   - Since ⟨x⟩^s ≥ 1, ‖ρy‖_{L²(∂S)} ≤ ‖ρy‖_{L²_s}.
   - The real-line step of Theorem 5.5, Step 3, which is an s = 0 statement about y ∈ H², gives ‖ρY‖_{L²(ℝ)} ≤ 2√π c_K(ε_s)‖ρy‖_{L²(∂S)}.
4. **Step 4, the bound ‖ρP^{(c)}_τ‖_{L²_s} ≤ C(s,α)/(ε_s|τ|).** Take an integer m ≥ s/2.
   - ‖g‖²_{L²_s} ≤ ‖g‖²_{L²_{2m}} = (1/2π)Σ_±Σ_{j≤m}binom(m,j)‖∂^j g_±‖², since ⟨x⟩^{2m} = Σ_j binom(m,j)x^{2j}.
   - *Weight derivatives.* The derivatives of log⟨t⟩ are bounded, so |∂^i ρ| ≤ C_i ε_s^i ρ ≤ C_iρ.
   - *Bump derivatives.* P^{(c)}_τ = (1/2π)[(4α − c − iz)^{−1} + (4α + c + iz)^{−1}]. For k ≥ 1, each term has k-th derivative bounded by k!(4α² + Δ²)^{−(k+1)/2}. For k = 0 use the product form of §5.2. Hence |∂^kP^{(c)}_τ(y ± iα)| ≤ C_k(α)⟨y − τ⟩^{−2} for all k.
   - By Leibniz, |∂^j(ρP^{(c)}_τ)| ≤ C_j(α)ρ⟨y−τ⟩^{−2}. Therefore ‖ρP^{(c)}_τ‖²_{L²_s} ≤ C(s,α)∫ρ²⟨y−τ⟩^{−4}dy ≤ C(s,α)·I₁ ≤ C(s,α)·8π/(ε_s²τ²), where I₁ is the integral of Theorem 5.5, Step 4.
   - The factor ‖ρ^{−1}⟨·⟩^{−2}‖_{L²(ℝ)} is the s = 0 quantity, ≤ (8π)^{1/2}/(ε_s|τ|).
5. **Step 5.** As in Theorem 5.5. For |τ| < 1, use the boundedness of A, G_s and p^{(c)}_τ in H_s. ∎

**Status of (H_s) [S].**
- *The M̃_e part of (a), and the boundedness of ρ^{±1} on L²_s.* M̃_e commutes with J, and ρ has |∂^i log ρ| ≲ ε^i.
  - For s = 2m this is a Leibniz computation, not written out.
  - For non-integer s/2 it needs the symbol calculus [M]. [Audit note: not checked against a source. Round 9 proves the bound needed, for every s > 0, as Lemma M1 (§1.6), using Lemma S12 of round 8. review_r8 and review_r9 found both lemmas to hold.]
- *The P′_s part of (a), and (b).* These are a **Combes–Thomas localisation of the cosh-Sobolev projection G′_s with polynomial weights**, the same technology as Gap S.
  - With interior zeros only, G′_s = B𝒯^{−1}P₊B̄J^s, where 𝒯 := P₊B̄J^sBP₊ ≥ 1.
  - So it involves derivatives of B on ∂S, i.e. β₁ = sup|B′/B| near ∂S, which is ≍ log T + 1/δ₀ after the truncation of Lemma 4.2.
  - With boundary zeros, G′_s has no such formula (§7).

**Gap S: status carried over, not re-verified this round [S].**
- *s = 2.* Lemma CT, the exponential-weight Combes–Thomas bound for G′₂ with explicit Schur constants c₁ = 3.6, c₂ = 4.8, under (A1): zeros at distance ≥ δ₀ from ∂S. With the shrunken-contour estimate it gives
  λ^{(2)}_K ≤ C(1+β₁)^{3/2}(1/η + log(α/η))(1 + e^{q₁} + e^{q₂}).
  Source: round 3.
- *Global (A1).* Repaired by truncation with Lemma 4.2, at a polylog loss. Source: round 4.
- *Even s = 2m.* Claimed by Leibniz expansions. Source: round 4.
- *Not done.* Non-even s; zeros at depth < δ₀ (§7).

None of this was re-derived here, so it stays [S]. Polynomial weights ⟨ε(y−τ)⟩ have ℓ(log ρ) ≤ ε and |(log ρ)″| ≤ ε². If Lemma CT holds as stated (weights e^w with |w′| ≤ μ, |w″| ≤ μ/α), it covers them with μ = ε. It would then plausibly give (H_s)(a) at s = 2, with ε_s ≍ 1/(1 + αβ₁), i.e. a (log T)^{O(1)} loss in C_{KL,s}. That is harmless for the dyadic sum.

---

## 7. Zeros on or near the strip boundary (Task 2)

### 7.1 Where they come from

1. **The edge case |a − ½| = α (c = ±α).** The critical line is a boundary line of the strip, so every zero on the critical line is a boundary zero.
   - For ζ there are infinitely many: Hardy's theorem, `External/HardyCriticalLine` (`CriticalLineZeroInfinitude.lean`), which is a statement about ζ only.
   - A positive proportion of critical-line zeros is known for ζ (Selberg, Levinson, Conrey) and for some degree-2 L-functions (Hafner). [Audit note: reworded after the memory audit. The sentence also claimed, from memory, infinitely many critical-line zeros for general Hecke L-functions. No checked source covers degree 3 or more, so that claim was removed. The sources for the rest are Selberg 1942 (Theorem B, Collected Papers vol. I, p. 128), Conrey 1989 (J. reine angew. Math. 399, p. 1, which also states Levinson's 1/3) and Rezvyakova, arXiv:1212.2948, §1, for Hafner's results on cusp forms.]
   - The frozen theorem (c) of `Frozen.lean` includes this case.
2. **Near-boundary zeros.** Zeros with Re w within δ of a boundary line inside the strip. Unconditionally they cannot be excluded:
   - near Re = ½ in the edge case (off-line zeros just inside);
   - near Re = a ± α in general, when that line lies in (0,1).
3. **The line c for |c| < α (§1.3).** Constants degrade as |c| → α: A₀(c) ~ log(1/(α−|c|)) and A₁(c) grows (table in Theorem 3.4).

### 7.2 The target statement

> **Theorem B (target; open in general).**
> - *Hypotheses.* Let s > 1, α > 0, |a − ½| ≤ α and c = a − ½. Let Λ ⊂ S̄ satisfy (Z) and (N), with boundary zeros carrying `spectralBoundaryMultiplicity` jets.
> - *Conclusion.* For every T ≥ T₀ there are cuts t₁ ∈ [T, 2T] and t₂ ∈ [2T, 4T] (and symmetrically below 0), (log T)^{−3}-separated from all zero heights, with
>   λ^{(s)}_{K(t₁,t₂)} ≤ C(s,α,A)(log T)^{C(s)}·(1 + Q₁ + Q₂).
>   - If |c| < α, Q_i are the averaged drops (§3.2) of the potential of the zeros at depth ≥ (log T)^{−1}, on the line c, at contact cuts.
>   - If c = ±α, Q_i are the averaged drops of the interior potential on the line Im ζ = c ∓ (log T)^{−1}.
> - *Edge case under RH (all zeros on the boundary line Im ζ = c = ±α).* This is part of the target, not a proved special case: every (log T)^{−3}-separated cut works, with Q_i = 1.
>   - Proposition 7.4 does **not** cover it. That proposition needs global δ-separation of all zeros and a bounded count per unit height. Separation is unknown even under RH, and the count grows like log T.

The statement separates three regimes:
- deep zeros: Blaschke potential, contact cuts, Gap S;
- shallow and boundary zeros: Sobolev point evaluations, polynomially conditioned;
- their coupling.

### 7.3 Proved parts

**Lemma 7.1 (boundary jets) [P].** Let s > 1 and ρ = b + iγ with |b| = α.
- ev_{ρ,r} is bounded on W^s_max iff r < (s−1)/2. Then ‖ev_{ρ,r}‖² = ∫_{bx>0}x^{2r}⟨x⟩^{−s}dx + ∫_{bx<0}x^{2r}e^{−4α|x|}⟨x⟩^{−s}dx.
- **Continuity in the depth.** For admissible r, ev_{b′+iγ, r} → ev_{ρ,r} in (W^s)* as b′ → b inside the strip.
- ‖M_e r_ρ‖ ≤ ‖r_ρ‖ for the Riesz representative r_ρ, and ‖M_e r_ρ‖² ≤ ∫x^{2r}e^{−8α|x|}⟨x⟩^{−s}dx = O(1).

*Proof.*
- ‖ℓ‖²_{(W^s)*} = ∫|g|²/w for ℓ(u) = ∫ug. With g = x^r e^{ρx}, |g|²/w = x^{2r}e^{2bx − 2α|x|}⟨x⟩^{−s}.
- **Continuity.** |e^{b′x} − e^{bx}|²x^{2r}/w → 0 pointwise, and it is dominated by 4x^{2r}e^{2α|x|}/w, which is integrable for r < (s−1)/2.
- The admissibility condition agrees with `spectralBoundaryMultiplicity s N = min N ⌈(s−1)/2⌉`, i.e. orders 0, …, ⌈(s−1)/2⌉ − 1. ∎

**Corollary 7.1′ (continuity for finite zero sets) [P].**
- *Hypotheses.* Let s > 1, and fix the weight (max or cosh). Let Λ = {(ρ_j, m_j)}_{j≤n} be a finite configuration of distinct points ρ_j in the closed strip with multiplicities m_j. Let Λ^{(k)} = {(ρ_j^{(k)}, m_j)} be configurations of distinct points with the same multiplicities, and ρ_j^{(k)} → ρ_j for every j. Assume:
  - **(M)** the jet count is preserved. That is, spectralStripMultiplicity(α, s, b_j^{(k)}, m_j) = spectralStripMultiplicity(α, s, b_j, m_j) for all large k. Equivalently: if ρ_j ∈ ∂S, then either m_j ≤ ⌈(s−1)/2⌉, or ρ_j^{(k)} ∈ ∂S for all large k.
- *Conclusion.* For every K ⊂ {1,…,n}, Π^{(k)}_K → Π_K in operator norm, and λ^{(k)}_K → λ_K.

*Proof.*
1. **The jet functionals converge.** Label the admissible jets ℓ_i, i ∈ I (the same index set for all k, by (M)). Each ℓ^{(k)}_i is u ↦ ∫u x^r e^{ρ^{(k)}x}dx with r admissible at the limit point. So ℓ^{(k)}_i → ℓ_i in (W^s)*:
   - |x^r(e^{ρ^{(k)}x} − e^{ρx})|²/w → 0 pointwise.
   - For large k it is dominated by 4x^{2r}e^{2β|x|}/w ≤ 4x^{2r}e^{−2(α−β)|x|}⟨x⟩^{−s}, with:
     - β := α at a boundary limit. This is integrable because r < (s−1)/2 (Lemma 7.1), and (M) guarantees that only such r occur there;
     - β := (α + |b|)/2 < α at an interior limit b, which is integrable for every r.
2. **The limit functionals are linearly independent.** If Σ_i c_iℓ_i = 0 on W^s, then ∫u g = 0 for all u ∈ C_c^∞ ⊂ W^s, where g := Σ_i c_i x^{r_i}e^{ρ_{j(i)}x}. Hence g = 0 a.e. Exponential polynomials with distinct exponents ρ_j are linearly independent, so all c_i = 0.
3. **Explicit formula.** Let r_i be the Riesz representatives and Γ_{il} := ℓ_i(r_l) the (finite) Gram matrix, which is invertible by step 2. Then V = span{r_i}, and
   Π_K u = Σ_l (Γ^{−1}d(u))_l r_l, with d(u)_i := ℓ_i(u)1_{i∈K}.
   Indeed this element lies in V, and ℓ_i(Π_Ku) = (ΓΓ^{−1}d)_i = d_i.
4. **Continuity.** The Riesz map is isometric, so r^{(k)}_l → r_l. Hence Γ^{(k)} → Γ, (Γ^{(k)})^{−1} → Γ^{−1}, and d^{(k)} → d as maps W^s → ℂ^I. All of this is uniform on the unit ball, so Π^{(k)}_K → Π_K in norm. Finally λ = ‖M_eΠ_K‖ is continuous in Π_K. ∎

Why (M) is needed: if a zero of multiplicity m > ⌈(s−1)/2⌉ approaches ∂S from inside, its top jets have (W^s)*-norm → ∞ (Lemma 7.1), and the configuration loses jets in the limit. Continuity of Π_K is then not automatic.

Infinite zero sets need uniform bounds, which this corollary does not give.

**Proposition 7.2 (s = 0 is uniform in the depth) [P; an s = 0 statement only].**
- Theorems 3.2, 3.4, 3.6 and 5.5, Proposition 3.7 and Theorem 5.7 hold for every Λ ⊂ S satisfying (Z) and (B), with constants independent of how close the zeros are to ∂S. This is because the proofs use only |B| ≤ 1 in S, |B| = 1 on ∂S, F3 and F4.
- Near-boundary zeros enter only through Q (or q), and only through their shadow on the cut segment (Proposition 3.8; Remark 3.5).
- Boundary zeros carry no jets on M₀, so at s = 0 they do not exist.

**Lemma 7.3 (an elementary Ingham inequality) [P].** Let the frequencies γ_j be δ-separated, put X := 3π/(2δ), and f(x) := Σ_j a_je^{iγ_jx} (finitely many terms). Then for every x₀:
∫_{x₀−X}^{x₀+X}|f|²dx ≥ (4X/π)(1 − π²/24)Σ_j|a_j|² ≥ 3.53δ^{−1}Σ_j|a_j|².

*Proof.*
1. Translate so that x₀ = 0; this changes a_j only by phases.
2. Let k(x) := cos(πx/2X)1_{[−X,X]}. Then 0 ≤ k ≤ 1_{[−X,X]} and k̂(Δ) = 4πX cos(XΔ)/(π² − 4X²Δ²), with k̂(0) = 4X/π.
3. ∫_{−X}^{X}|f|² ≥ ∫k|f|² = Σ_{j,l}a_jā_lk̂(γ_j − γ_l) ≥ [k̂(0) − sup_jΣ_{l≠j}|k̂(γ_j−γ_l)|]Σ|a_j|².
4. **Off-diagonal sum.** For |Δ| ≥ δ we have 4X²Δ² ≥ 9π² > π², so |k̂(Δ)| ≤ 4πX/(4X²Δ² − π²). By separation the n-th neighbour on each side is at distance ≥ nδ. With q := 2Xδ/π = 3:
   Σ_{l≠j}|k̂| ≤ 2Σ_{n≥1}(4X/π)/(q²n² − 1) ≤ (8X/π)(π²/6)/(q² − 1) = (4X/π)(π²/24). ∎

**Proposition 7.4 (one boundary line, separated zeros) [P].**
- *Hypotheses.* Let s > 1. Let Λ consist of simple zeros on one boundary line, say Im ζ_j = α (b = −α), at δ-separated heights γ_j with δ ≤ 1, and with at most L heights in every interval of length 1.
- *Conclusion.* For every K ⊂ Λ, in W^s_max:
  λ_K ≤ ‖Π_K‖ ≤ [L(2‖m‖₁ + (π²/3)C_m)·δ⟨3π/δ⟩^s/3.53]^{1/2} ≤ C(s,α)L^{1/2}δ^{(1−s)/2},
  where m(x) := ⟨x⟩^{−s} for x ≤ 0 and e^{−4αx}⟨x⟩^{−s} for x ≥ 0, and C_m := 4α + ‖m″‖_{L¹(ℝ∖{0})} ≤ 8α + 2s + 4s/√(s+1).

*Proof.*
1. **The Gram form.** Let r_j be the Riesz representative of ev_j(u) = U(γ_j + iα) = ∫u e^{iγ_jx}e^{−αx}dx. Then
   ‖Σa_jr_j‖²_{W^s} = ∫|Σa_je^{iγ_jx}|² e^{−2αx}/w^s_max dx = ∫|Σa_je^{iγ_jx}|² m(x)dx.
2. **Upper (Bessel) bound.** Write m̂(Δ) := ∫m e^{iΔx}dx, so |m̂| ≤ ‖m‖₁.
   - m is C² on each closed half-line, continuous at 0, with m′(0−) = 0 and m′(0+) = −4α. Integrating by parts twice gives |m̂(Δ)| ≤ C_m/Δ².
   - The Schur test gives B ≤ sup_jΣ_k|m̂(γ_j − γ_k)| ≤ 2L‖m‖₁ + C_m·2LΣ_{n≥1}n^{−2}.
3. **Lower bound.** ∫|f|²m ≥ ⟨2X⟩^{−s}∫_{−2X}^{0}|f|², with X = 3π/(2δ). Lemma 7.3 then gives A ≥ 3.53δ^{−1}⟨3π/δ⟩^{−s}.
4. **Projection bound.** {r_j} is a Riesz basis of V = Θ^⊥ (the closed span of the r_j), with bounds A ≤ B. With the biorthogonal system c_j,
   Π_Ku = Σ_{j∈K}⟨u, r_j⟩c_j, and ‖Π_Ku‖² ≤ A^{−1}Σ_{j∈K}|⟨u,r_j⟩|² ≤ (B/A)‖u‖².
5. ‖M_e‖ ≤ 1. ∎

*What this does and does not give.*
- It is the boundary analogue of Theorem 3.6. No contact condition is needed, and the bound holds for every K: boundary zeros are polynomially conditioned.
- It does not cover:
  - **close pairs.** δ is the minimal gap of all zeros. A genuine statement needs grouping: Riesz bases of exponential divided differences (Avdonin–Ivanov [M, not checked against a source]), so that only the gap at the cut counts.
  - **growing density.** L ≍ log T only locally; the Bessel bound is global. A localisation through Lemma 4.2 is needed, and its error term decays only like ⟨Δ⟩^{−2} for boundary zeros (m has a kink).
  - **two boundary lines.**
  - **coupling to interior zeros.**

### 7.4 Numerical evidence

**E13** (`num/e13_nearbd.py`, `num/out_e13.txt`).
- *Configuration.* Centre-line lattice with two gaps of 8 spacings each (7 lattice sites removed per gap), plus 6 zeros at depth δ from the boundary (b = ±(α − δ)) near and inside the cluster. One extra zero sits at the centre height of the left gap. Max weight, s = 2 (`maxs2`, from `kls.py`) and s = 0.
- *Cuts.*
  - "gap-centre": the left cut 0.25h below that extra zero, the right cut at the right gap centre. These are gap-centre cuts, **not verified contact cuts**; their vertical drop is up to 1.12.
  - "shadow": the left cut moved to 0.01 above the extra zero.
- *Drop column.* D := Φ(t₁) − inf_vΦ(t₁+iv) at the left cut, for the interior zeros. This is the vertical drop, not q: q ≥ D, since q also contains Φ̃(t) − Φ(t) ≥ 0.

| αL | δ | s = 2, gap-centre (D) | s = 2, shadow (D) | s = 0, gap-centre | s = 0, shadow |
|---|---|---|---|---|---|
| 20 | 0.5 | 0.411 (1.12) | 0.391 (3.14) | 0.418 | 0.398 |
| 20 | 0.2 | 0.406 (0.33) | 0.400 (2.30) | 0.414 | 0.408 |
| 20 | 0.05 | 0.404 (0.00) | 0.401 (0.89) | 0.412 | 0.411 |
| 20 | 0.002 | 0.403 (0) | 0.401 (0) | 0.412 | 0.412 |
| 20 | 0 (on ∂S) | 0.403 | 0.401 | n/a | n/a |
| 30 | 0.5 | 0.389 (0.72) | 0.383 (2.33) | 0.396 | 0.391 |
| 30 | 0.2 | 0.385 (0.02) | 0.385 (0.52) | 0.392 | 0.392 |
| 30 | 0.05 | 0.384 (0.00) | 0.384 (0.00) | 0.391 | 0.391 |
| 30 | 0 (on ∂S) | 0.383 | 0.383 | n/a | n/a |
| 40 | 0.5 | 0.391 (0.09) | 0.390 (1.27) | 0.398 | 0.397 |
| 40 | 0 (on ∂S) | 0.387 | 0.387 | n/a | n/a |

*Reading.*
- At s = 2, for a fixed kind of cut, λ varies by at most 3% between δ = 0.5α and δ = 0 (on the boundary). Between the two kinds of cut it varies by at most 5%. All values lie in 0.38–0.42.
- At s = 0 the same holds for δ ∈ [0.002, 0.5]α. Boundary zeros are not M₀ configurations, so there is no δ = 0 data at s = 0.
- The shadow cut lies inside the extra zero's shadow, with D ≥ 0.5, only for δ ≈ 0.2–0.5α (and for αL = 20 at δ = 0.05). For δ ≤ 0.01 the cut, at distance 0.01, lies outside the shadow and D = 0. Where it is inside, λ is unchanged although the sup-drop bound would allow a factor e^{3}.
- So "insensitive to the shadow" is tested for δ ≈ 0.2–0.5α only.

**E8** (round 2, `num/out_e8.txt`, s = 2).
- All zeros on one boundary line: λ = 0.36–0.41 at every cut (contact or not), with ‖Π_K‖ ≤ 4.3 for αL ≤ 40. This is polynomial, consistent with Proposition 7.4.
- Half boundary / half centre-line: contact cuts 0.38–0.40; cuts beside the gaps 0.12, 0.51, 0.85 at αL = 20, 30, 40.

### 7.5 Open (Task 2)

1. **Grouping and growing density for boundary zeros** (Proposition 7.4 beyond the model).
2. **The mixed case at s > 1.** The natural route: Lemma 4.2 with Λ_T split into deep and shallow zeros at depth δ₀ = 1/log T; Gap S for the deep part (β₁ ≲ log² T); Proposition 7.4-type bounds for the shallow part. The coupling term Π^{Λ}_{shallow}Π^{deep}_{K} has to be bounded. Its far jets decay only polynomially, because of the m-kink. [S]
3. **(H_s) with boundary zeros**, for the Key Lemma at s > 1.

---

## 8. Numerical evidence

All scripts are in `num/`; outputs sit next to them.
- Previous-round scripts were re-run only where stated.
- arb (python-flint) is used for the Gram-matrix computations (`kl.py`, `kls.py`).
- The Fourier-side solver is double precision. It is well conditioned because it works only on ∂S, where |B| = 1.

| id | script → output | what it shows | status |
|---|---|---|---|
| N1 | `r5_constants.py` → `out_r5_constants.txt` | c₁, A₀, A₁(κ); δ_P, δ_M, K₂, ε₀ and the δ_X = ¼ threshold for the Key Lemma; δ_P(¼) = 0.4491; s₀, C_V(κ) for Thm 5.7 | this round (revised) |
| N2 | `r5_constants_c.py` → `out_r5_constants_c.txt` | A₀(c), A₁(c, 0.6) | this round |
| N3 | `check_Gformula.py` | push-through formula, 1.7·10⁻¹¹ / 4.4·10⁻¹⁰ | re-run |
| N4 | `check_truncation.py` | truncation identity, 6.6·10⁻⁸; centre-line zeros only (the script's `inv(Gm).T` is valid only for real symmetric Gram matrices) | re-run |
| N5 (E12) | `r5_keylemma.py` → `out_r5_keylemma.txt` | Key Lemma on the Fourier side (c = 0 only), up to 1.1·10⁵ zeros | this round |
| N6 (E13) | `e13_nearbd.py` → `out_e13.txt` | depth δ → 0 at gap-centre and shadow cuts, s = 0 (δ > 0) and s = 2 (δ ≥ 0); see the reading in §7.4 | this round |
| N7 (E14) | `e14_shiftline.py` → `out_e14.txt` | the line-c drop for a ≠ ½ | this round |
| N8 | `e11_bump.py` → `out_e11.txt` | Key Lemma in the x-space grid model (αL = 20, 28; s = 0, 2) | round 4 |
| N9 | `e2_twogaps.py`, `e3_random.py`, `e4_offline.py`, `e7_sobolev.py` → `out_e2*.txt`, `out_e3a.txt`, `out_e4.txt`, `out_e7_*.txt` | λ at contact cuts 0.21–0.44 (lattices with gaps, Poisson, CUE, off-line, s = 2–4); up to 2·10⁴ at bad cuts | rounds 1–2, not re-run |
| N10 | `e9_chain.py` → `out_e9_chain.txt` | T²·corner ≈ 8–10·λ_K; middle term ≤ 5·10⁻³/T² | round 2, not re-run |

**N5 (E12) in detail.**
- *Setup.*
  - Model: M₀ on ∂S, α = 1, y-grid of 2¹⁸ points with dy = 0.05 and period 13107.
  - B: the exact Blaschke product of the zeros, unimodular to 10⁻¹⁵.
  - Operators: P₊ and M̃_e by FFT; 𝒜̃^{−1} by conjugate gradients (17 iterations to 10⁻¹³).
  - Test function: φ a smooth bump on [−1,1].
  - Grid checks: ‖(1−P₊)Bf‖/‖f‖ ≤ 1.4·10⁻¹¹ (lattice), 5.8·10⁻⁵ (off-line, depth 0.1).
- *Zero sets* (heights up to ±6000):
  - lattice: centre-line, αL = 20;
  - offline: lattice with 30% of the zeros at random real parts in ±0.9α;
  - poisson: density 20/2π;
  - nearbd: 20% of the zeros at depth 0.25;
  - far: zeros only at |γ| ≥ 200;
  - dense: αL = 60, 114,498 zeros.

| config | τ²‖AGp_τ‖_cosh, τ = 10 … 1280 | τ²∫\|Y_τ\|⟨t⟩⁻² | τ‖ρ_{0.1,τ}Y_τ‖ |
|---|---|---|---|
| lattice | 0.50, 0.48, 0.47, 0.47, 0.47, 0.47, 0.46, 0.45 | 0.86 → 0.83 | 0.91 → 1.29 |
| offline | 0.50 … 0.45 | 0.86 → 0.83 | 0.91 → 1.29 |
| poisson | 0.0008 … 0.0010 | 1.55 → 1.47 | 0.92 → 1.29 |
| nearbd | 0.50 … 0.45 | 0.86 → 0.83 | 0.91 → 1.29 |
| far | 1.76 (τ < 200: G ≈ 1 there) → 0.81 (τ ≥ 320, inside the zeros) | 0 → 0.50 | 0.002 → 1.28 |
| dense | 0.43 … 0.40 | 0.96 → 0.92 | 0.91 → 1.29 |

All three columns are flat in τ: the exponent 2 of Theorem 5.5 is sharp in practice, and the two-centred weighted quantities behave exactly as Steps 3–4 predict. The 3–4% drift at τ = 1280 is the periodic image of the 1/Δ² tail (period 13107).

The max-norm values (column 4 of the output) are 0.89–0.90 times the cosh values. For the "far" set, inside the zeros, the max-norm value is 0.70–0.73. That is comparable to round 4's E11 grid value of 0.75–0.78 (an independent x-space code with zeros only near the bump heights, s = 0).

**N7 (E14).**

| c/α | αL | D₀ (from ℝ) at contact cuts of Φ₀ | prediction L c(α−c)/2α | D_c at contact cuts of Φ_c |
|---|---|---|---|---|
| 0.3 | 20 / 40 / 80 | 1.53 / 3.63 / 7.83 | 2.1 / 4.2 / 8.4 | 0.046 / 0.046 / 0.046 |
| 0.6 | 20 / 40 / 80 | 1.96 / 4.36 / 9.16 | 2.4 / 4.8 / 9.6 | 0.19 / 0.19 / 0.19 |
| 0.9 | 20 / 40 / 80 | 0.72 / 1.62 / 3.42 | 0.9 / 1.8 / 3.6 | 0.48 / 0.49 / 0.49 |

The rows are lattices; jittered lattices (±0.15h) give the same picture, with D_c ≤ 0.66.
- *Prediction.* The horizontal average of the Green function is the tent 2πnG₁(v, c), whose minimum over v sits at v = c.

---

## 9. Dictionary to the Lean objects

**Where the Lean objects live.**
- `Frozen.lean` imports `Sec4b_ClusterLine` and uses `spectralJetBlockSum`. Both are in the `rm-7616` checkout (`Ch10_TraceSpectral/Sec4b_GeometricRecursion.lean:244`), not in `rm-7406f`. As its header says, Frozen.lean elaborates against `rm-7616`.
- The definitions below that exist on main were looked up in `rm-7854` and `rm-7406f`, which agree:
  - `Ch10_TraceSpectral/Sec2.lean:733`: `spectralBoundaryMultiplicity`;
  - `Ch10_TraceSpectral/Sec2.lean:2090`: `spectralStripMultiplicity`;
  - `Ch09_HardySobolev/Sec2.lean:3069`: `intervalSobolevDensity`.
- `CoshIntervalSobolev` exists in no checkout. It is only in the #7871 source, `research_poswidth/pr_src/Sec4b_CoshDensity_Isolated.lean:190`, with weight 2cosh(2α log‖·‖)(1 + log²‖·‖)^{s/2}.

**Objects.**

| Lean | here |
|---|---|
| `W(α, s)` = `CompactIntervalSobolev μ𝔽 logNorm (−α) α s`, density `intervalSobolevDensity (−α) α s` | W^s_max, per type ω |
| `CoshIntervalSobolev F α s` (#7871 source only) | W^s_cosh; s = 0 gives M₀ |
| type ω ∈ `PontryaginDual C₁`; `Z(χ)`; `z.val.2.1`, `z.val.2.2`; `mult` | one-type model; offset b, height γ, multiplicity m |
| `spectralStripMultiplicity α s b N`, `spectralBoundaryMultiplicity s N = min N ⌈(s−1)/2⌉` | admissible jets; Lemma 7.1, Corollary 7.1′ (M) |
| `spectralZeroJet`, `spectralSobolevDualEmbedding` | ev_{ρ,r} |
| `globalThetaSobolev`; `Pgeom` = `geometricProjection`; `quotientEquivOrthogonal` | Θ; G; S |
| `spectralJetBlockSum … K` (rm-7616) | P_K q, lifted: Π_K |
| `cornerWeight`, `cornerMultiplier` (defined in Frozen.lean) | e^{−4α\|x\|}, M_e |
| `clusterLocalNorm` | λ_K (max weight, order s) |
| `stripZeroCount` | counts of distinct zeros; Prop 3.7 needs multiplicities, as in `sum_divisor_le_log_height_window` |
| `sum_divisor_le_log_height_window`, `summable_divisor_div_one_add_abs_im_sq` | hypothesis (N) (after enlarging A); polynomial counts, hence (B) and convergence of Φ |
| `A(hα, hs, φ)` = `hardySobolevTestAction` | A = convolution by φ (§1.4) |
| `IsRegularCut`, `RegularCuts`, `regularCuts` (b) | superseded on this route by contact cuts (but see item 1 below) |
| `LocalNormBound` (a1) | **analogue only**: Thm 3.4 / 3.6 are s = 0 results [P]; the frozen statement has `hs : 1 < s`, so it needs Gap S [S] |
| `CornerBound` (a2), corner part | **analogue only**: Thm 5.7 is an s = 0 result [P]; at s > 1 it needs Prop 6.1 with (H_s) [S] and Gap S for ‖R_c‖ |

No s = 0 result in this document discharges a frozen `sorry`, because every frozen statement assumes `hs : 1 < s`. The s = 0 theorems are the analogues on which the s > 1 statements are to be built.

The identification of `clusterLocalNorm` (one type) with λ_K, and the Haar normalisations, are taken from scope.md and not re-derived.

**Proposed changes to the frozen statements** (no Lean was written or edited this round):

1. **Contact cuts.** Add `stripPotential χ a α ω c` (= Φ_c, a `tsum` of log|b_m|, summable via `summable_divisor_div_one_add_abs_im_sq`), `IsContactCut … c κ η t`, `averagedDrop … t` (= Q_c) and `verticalDrop` (= q_c).
   - `exists_contactCut` (Prop 3.7) needs only `sum_divisor_le_log_height_window`, about 500–700 lines.
   - It replaces `regularCuts` (b), so the *existence of good cuts* needs no `Classical input:`.
   - Narrow sense only: the new (a1)/(a2) still need bounds on Q_c and q_c at those cuts. Those bounds are Gap O, which is open. Without them the bounds are polynomial in T only through Prop 3.8 (O(log T) drops), which is not enough in general.
2. **Restate (a1).** `LocalNormBound` at contact cuts on the line c = a − ½, with the bound C(log T)^{C}(1 + Q_c(t₁) + Q_c(t₂)), at s > 1.
   - Its s = 0 analogue `cosh0_clusterLocalNorm_le` (Thm 3.4 in `CoshIntervalSobolev F α 0`) is proved on paper, for every |c| < α.
3. **Restate (a2).** Following Theorem 5.7, the corner part of `CornerBound` becomes, for a cluster K between cuts t₁ < t₂ with T = min|t_i|,
   C·(t₂ − t₁ + 2W)^{1/2}·|K|^{1/2}·(1 + Q_c(t₁) + Q_c(t₂))·T^{−2} + C|K|T^{−4}, with W = (α/(π/4 − κ))(4 log T + max_i q_c(t_i)).
   - The (1 + λ_K) form is not what the proof gives.
   - The dyadic sum in (a3) converges when Q_c and q_c are O(log T) (§5.5, dyadic summation).
   - **Not addressed: how contact cuts meet the grid heights `T ω k` of `CornerBound`.** The current statement indexes clusters by #7871's grid heights T ω k ∈ [k, k+1], and contact cuts are not grid heights. Round 3's fringe lemma (status [S], not re-verified) is the proposed bridge: a cluster between contact cuts equals a union of grid clusters plus two fringes with super-polynomially small cosh blocks. The restated (a2) must either be indexed by contact cuts, with (a3) adapted, or go through the fringe lemma.
4. **New, cheap, purely algebraic:** `maxProjection_eq_cosh_mul_inv` (Lemma 4.1) and `clusterProj_truncation` (Lemma 4.2).
5. **New:** `bump_corner_le` (Theorem 5.5) and `corner_traceNorm_le_of_bump` (§5.2 + Theorem 5.7), at s = 0, and their s > 1 versions via Prop 6.1 under (H_s). The s = 0 proofs need:
   - strip Hardy space theory (F1–F3);
   - the Schur test and Hilbert–Schmidt bounds for explicit kernels;
   - a Neumann series in a weighted operator norm.

   No Jaffard or Baskakov theorem is needed.
6. **Theorem (c)** of `Frozen.lean` covers |a − ½| ≤ α, which includes the edge case. Its proof along this route therefore needs Theorem B (§7.2), not only Gap S.

---

## 10. What is open, and the probability

**Open, in order of importance.**

1. **Gap S (s > 1) [S].** λ^{(s)}_K at contact cuts (the bound on ‖R_c‖ at order s), and hypothesis (H_s) for the Key Lemma (Prop 6.1). The s = 2 Combes–Thomas argument of rounds 3–4 has to be written out and checked; non-even s needs symbol calculus.
2. **Gap O [open; N].** Bound the averaged drop Q_c and the sup-drop q_c at contact cuts by T^{o(1)}, or by O(log T) in the exponent of the dyadic sum, for arbitrary off-line zeros.
   - Proposition 3.8 bounds the average over cuts only by π·Σ|v_m|/length = O(log T) for zeros at |v_m| ≍ α.
   - Theorem 5.7 (C3) inherits this: it is a 1/T² law exactly when Q_c and q_c are controlled.
   - New this round: even if every zero lies on the critical line, a ≠ ½ puts them all on the line Im ζ = c. Then the right evaluation line is c (Theorems 3.4 and 5.7), and the drop D_c from that line is O(1) numerically (E14), but unproved. Lemma 3.6a(a) fails off the centre line.
3. **Gap B (§7.5).** The mixed shallow/deep case at s > 1; grouping and density growth for boundary zeros; the edge case |a − ½| = α in general.
4. **C2 (middle term)** and **C5 (assembly)**. C5 includes the bridge between contact cuts and the grid heights `T ω k` through the fringe lemma (§9 item 3). Neither was touched this round; the claims of rounds 2–3 are unchecked.
5. **Formalisation volume.**
   - Strip Hardy/Blaschke theory (F1–F3), the contour formula, Theorem 3.4, Proposition 3.7, and the Key Lemma and C3 at s = 0: estimate 3–5k lines.
   - Plus Gap S and the #7871 port (11k lines).

**Status of C3 (corrected).**
- At s = 0, C3 is proved (Theorem 5.7, on every line |c| < α) *with* the factor (A₀(c) + A₁(c,κ)(Q_c(t₁) + Q_c(t₂))) and the window W ∋ max q_c.
- As a 1/T² law it is proved only where the drops are controlled. That holds for centre-line zeros at contact cuts with c = 0; in general it is Gap O.
- At s > 1 it is reduced to (H_s) (Prop 6.1) and to Gap S for ‖R_c‖.

**Probability that the α > 0 cluster row closes along this route: ≈ 0.03 (plausible range 0.02–0.045).**

*Derivation.* The items are grouped so that strongly correlated items are not multiplied as if independent.

| factor | P | reason |
|---|---|---|
| C0 port #7871 | 0.75 | unchanged |
| C1 transfer identity | 0.85 | unchanged |
| C2 middle term | 0.7 | unchanged |
| C5 assembly, incl. the contact-cut/grid bridge (fringe lemma, [S]) | 0.8 | unchanged |
| Gap O: control of Q_c and q_c at contact cuts, every line c | 0.55 | the line-c drop for a ≠ ½ is a new unproved instance (E14) |
| Sobolev cluster: Gap S ∧ (H_s) ∧ Gap B | 0.6 × 0.9 × 0.75 = 0.405 | see below |
| formalisation, given all the mathematics | 0.4 | unchanged |

The Sobolev cluster is computed as a chain of conditional probabilities:
- P(Gap S) = 0.6;
- P((H_s) | Gap S) = 0.9, because (H_s) is the same Combes–Thomas estimate with polynomial weights, plus a routine commutator;
- P(Gap B | Gap S, (H_s)) = 0.75, for the shallow/deep coupling and grouping.

C3 contributes no separate factor. Its s = 0 part is proved, its drop dependence is Gap O, and its s > 1 part is (H_s).

The product is 0.75 · 0.85 · 0.7 · 0.8 · 0.55 · 0.405 · 0.4 = **0.032**.

Sensitivity: P(Gap O) ∈ [0.45, 0.65] together with P(Gap S) ∈ [0.5, 0.7] gives 0.022–0.044.

*Comparison with earlier figures.* Round 4 gave 0.04, and the first version of this write-up gave 0.05. Both were obtained by multiplying the items independently (0.0245 here) and then raising the result by a judgement factor for correlation. The model above makes that correlation explicit. It counts C3 inside Gap O and the Sobolev cluster instead of as a separate 0.8, and it lowers Gap O for the line-c issue. The net effect is a slight decrease.

Nothing was committed, pushed or posted; no repository file was edited. Nothing from the November 2026 RH formalisation was used.

---

## Changelog (revision of 2026-12-01, against `review.md`)

**Errors.**
- **E1** (C3 overstated).
  - §0 item 1, the status table and §10 now state C3 with the factor (A₀(c) + A₁(c,κ)(Q_c(t₁)+Q_c(t₂))) and the window W = (α/(π/4−κ))(4 log T + max q_c).
  - The "1/T² law" is claimed only where Q and q are controlled: centre-line zeros at contact cuts, c = 0. Otherwise it is Gap O.
  - The §10 C3 entry was removed as a separate factor and folded into Gap O and the Sobolev cluster.
- **E2.** Proposition 7.2 was removed from "Proved at every s" (§6). §6 now lists Lemma 7.1, Corollary 7.1′ and Proposition 7.4 as the s > 1 results, and says that Prop 7.2 is s = 0 only.

**Gaps.**
- **G1.** The line-c corner estimate is proved.
  - §5.2 is now the factorisation through any line |c| < α, with p^{(c)}_τ ∈ M₀, the bound |P^{(c)}_τ(y ± iα)| ≤ (4α/π)/((y−τ)² + 4α²), and M_e f = ∫F(τ+ic)p^{(c)}_τ dτ.
  - Theorem 5.5 is stated and proved for p^{(c)}_τ, uniformly in |c| < α.
  - Theorem 5.7 is stated and proved on the line c, including the tail on the line c with explicit constants: C_V(κ), s₀ = 3.3385, and the horizontal constant 7. Remark 5.6.4 now points to the theorem.
- **G2.** The §6 reduction is written out as Proposition 6.1 [P], with an explicit hypothesis (H_s) and its status [S]:
  - the L²_s(∂S) setting;
  - P′_s defined as the L²_s-orthogonal projection, with the remark that P′_s ≠ P₊ − BP₊B̄;
  - the analogue of Lemma 5.4(2);
  - the step ‖ρy‖_{L²} ≤ ‖ρy‖_{L²_s};
  - the bound ‖ρP^{(c)}_τ‖_{L²_s} ≲ (ε_s|τ|)^{−1}, proved by Leibniz.
- **G3.** The §7.3 Corollary became Corollary 7.1′ [P].
  - It has the explicit hypothesis (M): jet counts are preserved, i.e. m ≤ ⌈(s−1)/2⌉ for zeros that reach ∂S from inside.
  - Proof: convergence of the jet functionals with the correct domination (β < α at interior limits), linear independence of the limit functionals, and the Gram-matrix formula for Π_K.

**Imprecisions.**
1. Hypothesis (B), Σ m e^{−π|γ|/2α} < ∞, was added in §1.2 and used in §3, Theorem 5.5 and Prop 7.2. F3 item 3 now assumes (Z) and (B).
2. ε₀ := min(1, 1.72·10⁻³/α), with the monotonicity argument and the threshold αε = 1.747·10⁻³ (§5.3).
3. Step 2 of Theorem 5.5 now uses the truncations σ_R = min(σ, R), and the R → ∞ limit is justified. Lemma 5.1 gained a remark on unbounded weights. δ_P(¼) = 0.4491 is evaluated, and `r5_constants.py` now computes δ_P(¼) instead of the stale δ_P(½).
4. The "Consequence" of Theorem 5.7 now has the square root (t₂ − t₁ + log T)^{1/2}, W containing max q, and log(3 + t₂).
5. §5.5: the extra factor is ≲ (log T)^{1/2} only when the width is ≳ W ≍ log T, and ≍ log T for width O(1).
6. Theorem 3.6 now reads "≤ 4.5681e^η" and adds q₀ ≤ η. The status table was updated.
7. Status table: ∫e_m ≤ π|Im ζ_m| (was "=").
8. §9 item 3: the restated (a2) keeps W ∋ max q_c and (1 + Q_c(t₁) + Q_c(t₂)). It names the unresolved contact-cut/grid-height issue (fringe lemma, [S]). Item 1 says that removing the `Classical input:` holds only in the narrow sense, since Q and q bounds are Gap O.
9. Dictionary rows for (a1) and (a2) are now marked "analogue only (frozen statements assume 1 < s)", with an explicit sentence that no s = 0 result discharges a frozen `sorry`.
10. Lean locations:
    - Frozen.lean elaborates against `rm-7616`, where `spectralJetBlockSum` lives (`Sec4b_GeometricRecursion.lean:244`);
    - `CoshIntervalSobolev` exists only in `research_poswidth/pr_src/Sec4b_CoshDensity_Isolated.lean:190`;
    - lines 733 and 2090 are now cited with the correct names (§1.2 and §9).
11. E13 reading (§0 item 4, Remark 3.5.3, §7.4):
    - the drop column is the vertical drop D, not q;
    - the αL = 40 value 1.27 is included;
    - the cuts are called gap-centre cuts, not verified contact cuts, with drops up to 1.12;
    - the shadow test is valid only for δ ≈ 0.2–0.5α;
    - s = 0 has no δ = 0 data;
    - "7 sites removed (gaps of 8 spacings)";
    - three more rows (δ = 0.2, 0.05) were added to the table;
    - the variation is quoted as ≤ 3% for a fixed cut and ≤ 5% between the two cuts.
12. §0: the cross-reference "§5.8" was corrected to §5.6.
13. F1 citation: Monguzzi's inner product comes after Theorem 2.1 and has no 1/2π. Theorem 2.1 is the Paley–Wiener equivalence. The isometry with M₀, the (1/2π) normalisation and the constant π/4α are marked as my own [P].
14. Gröchenig–Klotz: Λ_r(𝒜) is defined in §3.3 (Definition 3.19); §5 characterises it (Theorem 5.9, Prop 5.17).
15. §7.1: `External/HardyCriticalLine` is for ζ only. [Audit note: a further sentence here, from memory, on critical-line zeros of general Hecke L-functions was removed after the memory audit, as in §7.1. No checked source covers degree 3 or more.]
16. Π_K for co-finite K is defined in §1.2. Lemma 4.2 now requires Λ_T finite and defines Π^{Λ′}_{Λ_far} = (1 − G_{Λ′}) − Π^{Λ′}_{Λ_T}.
17. F3 item 3: each factor is normalised by its limit at the end away from γ_m, with the explicit convergence estimate. The text notes that only |B|, BP₊B̄ and ratios B(ζ)/B(w) enter.
18. Theorem B box: the RH edge case is marked as part of the target, with the reason Prop 7.4 does not cover it (global separation, bounded count).

**Trivia and review caveats, also fixed.**
- Lemma 4.1 now shows the left inverse.
- In Step 4 of Theorem 5.5, the split for the second integral is at |y − τ| = |τ|/2, with the correct attribution.
- N4: the centre-line-only caveat for `check_truncation.py` is noted in §4 and §8.
- N5: marked c = 0 only.
- Probability: replaced the judgement-based 0.05 by an explicit correlation model, giving ≈ 0.03 (range 0.02–0.045); see §10.
