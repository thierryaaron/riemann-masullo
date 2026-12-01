# Certificate: the Hermite-defect bound and the higher-jet bounds for 3 < s ≤ 9

License: Apache License 2.0, the licence of the `riemann-masullo` repository. The full text is in
`LICENSE`.

This package certifies, by exact rational arithmetic and ball arithmetic, the analytic input
called B1 (the Lean hypothesis `LineCapHermiteDefect`) and the bounds on the higher jets that the
next step needs. It covers every Sobolev order 3 < s ≤ 9, with explicit constants. Everything
needed to check the certificate is in this directory. It contains:
- the statement
- the reduction from Lean
- the proof, including the closed form of the Sobolev inner products with a complete proof
- the scripts
- the stored outputs
- an independent check.

It also holds two certificates in exact rational arithmetic, made for a Lean proof (§8).

Markers used below:
- **[M]**: a standard fact used from memory, with a reference.
- **[C]**: checked against the Lean source (the repository or Mathlib), with file and line.
- **[O]**: a short argument added when this package was updated after review. It has not been
  refereed.
- **[W]**: checked against a supplied copy of the Wikipedia article "Homogeneous distribution"
  (en.wikipedia.org/wiki/Homogeneous_distribution, section "One dimension"). That article cites
  Gel'fand and Shilov, *Generalized functions*, vol. 1 (1966), §3.11, for the classification
  theorem.

Everything else is proved here.

## 1. The statement

### 1.1 The 1-D model

Fix a Sobolev order s with 3 < s ≤ 9 and put σ = s/2.
- **The space.** H^σ(ℝ) is the space of functions g on the line with
  ‖g‖² = (2π)⁻¹ ∫ |ĝ(τ)|² (1 + τ²)^σ dτ < ∞, where ĝ(τ) = ∫ g(t) e^{−iτt} dt.
- **Jets.** A *jet of order j* of g at a point x is the derivative g^{(j)}(x).
- **Cap size.** Put c_s = ⌈(s − 1)/2⌉. This is 2 for 3 < s ≤ 5, 3 for 5 < s ≤ 7 and 4 for
  7 < s ≤ 9.
- **Zeros.** A *zero* is a point z of a closed discrete set Z ⊂ ℝ (in the application, the
  ordinates of the zeros of one angular type of a Hecke L-function on the line) together with a
  number n_z ≤ c_s of kept jets. In the application n_z = min(order of the zero, c_s).
- **Lifts.** Given data (a value for each kept jet), the *lift* is the minimal-norm g in H^σ
  with those jets. Write F̃_{γ,k} for the lift with jet data e_k at γ (k-th derivative 1, all other
  kept jets at γ zero) and zero data at every other zero. This is the *derivative-normalised* lift
  of the order-k jet.
- **Cap pair.** Let γ and γ′ be zeros that both keep all c_s jets, with γ′ nearest to γ
  (|w − γ| ≥ |γ′ − γ| for every other zero w). Put η = |γ′ − γ|/2 (the *half-gap*) and
  m = (γ + γ′)/2.
- **Hermite defect.** Δ = (m − γ) F̃_{γ,0}(m) − F̃_{γ,1}(m).

### 1.2 Theorems

**Theorem 1 (B1).** For each s ∈ (3, 9] there are certified constants c(s) > 0 and η₀(s) > 0 (§4)
such that, for every configuration of zeros and every cap pair with η ≤ η₀(s):
- |Δ| ≥ c(s)·|γ′ − γ|
- |F̃_{γ,0}(m)| ≤ 0.86.

**Theorem 2 (higher jets).** With the same hypotheses:
- for 5 < s ≤ 7, |F̃_{γ,2}(m)| ≤ 0.1270·η², for η ≤ 0.0568
- for 7 < s ≤ 9, |F̃_{γ,2}(m)| ≤ 0.1348·η² and |F̃_{γ,3}(m)| ≤ 0.0234·η³, for η ≤ 0.0333.

Finer, interval by interval constants are in §4.

### 1.3 Why these are the inputs needed

This section explains why B2 needs these bounds. Nothing in §2 to §4 depends on it.

Notation:
- Let M be the Mellin transform of a test function on the line.
- The operator A of the test acts on profiles (transforms) as multiplication by M.
- V is the closed span of the lifts, the orthogonal complement of the vectors whose kept jets all
  vanish, and P_V is the orthogonal projection onto V.
- Let u₀ be the lift of the order-0 jet at γ.
- The *output* of that jet is y = A u₀ − P_V(A u₀).
- P_V(A u₀) is the lift of the jets of the profile M·F̃_{γ,0}. At γ these jets are M^{(j)}(γ),
  since F̃_{γ,0}^{(i)}(γ) = δ_{i0}. At the other zeros they vanish, by Leibniz.
- So the transform of y at m is

  F_y(m) = M′(γ)·Δ + Σ_{2≤k<c_s} M^{(k)}(γ)·[(m−γ)^k/k! · F̃_{γ,0}(m) − F̃_{γ,k}(m)] + O(η^{c_s})·F̃_{γ,0}(m).

Theorem 1 makes the coefficient of M′(γ) at least c·η. Theorem 2 makes the other coefficients
O(η^k).

## 2. From the Lean hypothesis to the 1-D model [C]

The Lean statement (`LineCapHermiteDefect`, `RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean`,
line 111) asks for c > 0 and η₀ > 0 such that, at every cap pair with |γ′ − γ| ≤ 2η₀:
- ‖(m − γ)·F₀(m) + i·F₁(m)‖ ≥ c·|γ′ − γ|, and
- ‖F₀(m)‖ ≤ 1/c.

Here F_k is `transform(χ, x, jet(χ, z, k), ·)`, the transform of the lift Sₐ(x_j) of the basis
vector of the jet (γ, k).

The following facts, checked in the Lean source (branch `triple-sep-7406` at commit bcbad7f0),
identify this with the 1-D model. Paths are relative to `RiemannMasullo/`.

1. **Jets are derivatives up to a power of i.** The jet functional is
   `spectralZeroJet χ b t k g = normTwist χ (b+it) g · (logNorm g)^k`
   (`Ch10_TraceSpectral/Sec2.lean`, near line 716). The duality is bilinear:
   - the definition `spectralSobolevPairing` (Sec2.lean, lines 414 to 415) is the unweighted
     product integral ∫ f·u, with no complex conjugate
   - `spectralSobolevPairing_dual` (Sec2.lean:424) identifies the strong dual through this pairing
   - `spectralSobolevPairing_isotype` (Sec2.lean, lines 478 to 545) computes it on isotypes
   - `spectralSobolevDualEmbedding` (Sec2.lean:566) is the composite with this duality.

   So the order-k jet of v
   is i^{−k}·F_v^{(k)}(γ), and the Lean lift of the jet (γ, k) has transform F_k = i^k·F̃_{γ,k}.
   Hence (m − γ)F₀(m) + iF₁(m) = Δ, ‖F₀(m)‖ = |F̃_{γ,0}(m)| and ‖F_k(m)‖ = |F̃_{γ,k}(m)|.
2. **The weight.** At width zero the weight is exactly (1 + x²)^{s/2}:
   `intervalSobolevDensity a b s x = max(e^{2ax}, e^{2bx})·(1 + x²)^{s/2}` with a = b = 0
   (`Ch09_HardySobolev/Sec2.lean`, lines 3069 to 3070).
3. **The lift is the minimal-norm lift.** Sₐ is the orthogonal-complement representative
   `(Θ₀).quotientEquivOrthogonal` (`Ch10_TraceSpectral/Sec4b_Isolated.lean:754`).
4. **Θ₀ is the set of vectors with all kept jets zero.** `IsSpectralMarkushevichBasis`
   (Sec2.lean, lines 747 to 751) requires the span of the jet functionals to be dense in the strong
   dual, so the functionals are total on the quotient.
5. **Kept jets.** The number of jets kept at a zero of order N is min(N, ⌈(s−1)/2⌉) (Sec2.lean, near
   line 733).
6. **Types decouple.** The weight is invariant under the compact group C₁ (the `hwk` step in
   `spectralSobolevPairing_isotype`). The isotypic projection keeps every constraint and does not
   increase the norm, so the unique minimiser lies in one isotype. Only zeros of the same angular
   type enter.

**Rescaling** (proved here).
- Assume γ′ > γ. The case γ′ < γ follows by y ↦ −y, which changes no absolute value.
- Put g(y) = η^{−1}[η F̃_{γ,0} − F̃_{γ,1}](γ + η y) and g_k(y) = η^{−k} F̃_{γ,k}(γ + η y).
- Since ĝ_η(τ) = η ĝ(ητ), the norm becomes a constant times (2π)⁻¹∫|ĝ|²(η² + τ²)^σ dτ.
  Minimal lifts go to minimal lifts.
- In the rescaled picture γ = 0, γ′ = 2, and all other zeros lie outside (−2, 2).
  - g has data (1, −1, 0, …, 0) at 0, and Δ = η·g(1).
  - g₀ = g_0 has data e_0 at 0, and F̃_{γ,0}(m) = g₀(1).
  - g_k has data e_k at 0, and F̃_{γ,k}(m) = η^k·g_k(1).
  - In every case the data at 2 and at all other zeros are zero.

So the theorems are uniform bounds on g(1), g₀(1) and g_k(1) for the minimal interpolants for the
weight (η² + τ²)^σ, over all such configurations. The limit η → 0 is the *scale-free model*, with
weight |τ|^{2σ}.

## 3. The proof

Write m := c_s, so σ = m + δ with δ = s/2 − m ∈ (−1/2, 1/2]. Let G be the minimal interpolant for
data d = (d₀, …, d_{m−1}) at 0, zero m-jets at 2, and arbitrary admissible data (zero) at the other
zeros, all of which lie outside (−2, 2). Write G^{(m)} for its m-th derivative.

### 3.1 Midpoint identity

For every polynomial p of degree < m:

  G(1) = C(d) − L(p, d) + ⟨ψ_m + p·1_{(0,2)}, G^{(m)}⟩.

Definitions:
- ⟨·,·⟩ is the L² pairing, read on the Fourier side when G^{(m)} is a distribution.
- k_m(t) = (1 − t)₊^{m−1}/(m−1)! for t ∈ (0, 2).
- P is the L²(0, 2) projection of k_m onto the polynomials of degree < m, and
  ψ_m = (k_m − P)·1_{(0,2)}.
- L(p, d) = −Σ_{i<m} (−1)^i p^{(i)}(0)·d_{m−1−i}.
- C(d) = Σ_{i<m} d_i/i! + L(P, d).

*Proof.* There are three steps.
1. Taylor's formula with integral remainder gives
   G(1) = Σ_i d_i/i! + ∫₀¹ k_m(t) G^{(m)}(t) dt.
2. Integrating by parts m times on (0, 2), using G^{(i)}(2) = 0 for i < m, gives
   ⟨q, G^{(m)}⟩ = L(q, d) for every polynomial q of degree < m.
3. Apply step 2 to q = P and to q = p. ∎

Values:
- For the data of g, (1, −1, 0, …), C is 1/4, 3/16 and 5/32 for m = 2, 3, 4. This is the exact
  defect at the even order s = 2m, where the minimiser is a Hermite polynomial on (0, 2).
- For data e_0, C is 1/2.
- For data e_2, C is 1/16 (m = 3) and 3/32 (m = 4). For e_3 (m = 4), C is 1/96.
- These are the midpoint values of the order-2m Hermite interpolants, and the scripts check them
  exactly.

### 3.2 Orthogonality

Let 𝒩_c be the set of functions χ supported in [−2, 0] or in [0, 2] that are L²-orthogonal there to
all polynomials of degree < m.
- The m-fold primitive X of such a χ vanishes, with its first m − 1 derivatives, outside the
  support interval.
- So X satisfies every constraint, including at 0 and 2, and X is an admissible variation.
- Minimality gives ⟨X, G⟩_{H^σ} = 0, that is, ⟨χ, G^{(m)}⟩_W = 0. Here
  ⟨u, v⟩_W = (2π)⁻¹ ∫ W(τ) û(τ) v̂(τ)^* dτ, with W(τ) = (η² + τ²)^{m+δ}/τ^{2m}.
- In the scale-free model W(τ) = |τ|^{2δ}, and ⟨·,·⟩_W is the Ḣ^δ inner product.

### 3.3 Walls comparison

Let 𝒢_W be the set of admissible functions for the *walls* configuration, in which every point
of (−∞, −2] ∪ [2, ∞) is a zero keeping m jets.
- Every configuration allowed in §1 imposes fewer constraints, so 𝒢_W is contained in its
  admissible set.
- Hence the energy of G is at most the energy of any element of 𝒢_W. The scripts use the order-2m
  Hermite pieces, which are the exact walls minimiser at s = 2m, plus an optimised element of 𝒩_c.

### 3.4 The bound

Combine §3.1 and §3.2 with Cauchy-Schwarz:

  |⟨ψ_m + p, G^{(m)}⟩| = |⟨ψ_m + p, G^{(m)}⟩ − ⟨χ, G^{(m)}⟩_W| ≤ D·‖G^{(m)}‖_W,

where D² = ‖ψ_m + p‖²_{W⁻¹} − 2⟨ψ_m + p, χ⟩ + ‖χ‖²_W, for any χ ∈ 𝒩_c.

So:
- for the defect, g(1) ≥ C − L(p) − D·N
- for a bounded quantity, |G(1)| ≤ |C − L(p)| + D·N

where N is the W-norm of the walls competitor.

### 3.5 Lemma C.1: closed form of the Sobolev inner products

All norms above are of compactly supported piecewise polynomials, and they are evaluated in
closed form.

Notation. For such u, of degree ≤ K with breakpoints x_k, let Δ_j u(x) = u^{(j)}(x+) − u^{(j)}(x−)
be the jump of the j-th derivative. For real b put c(b) = 1/(2Γ(b) cos(πb/2)) and
G_b(x) = c(b)|x|^{b−1}.

Two conditions, at a real order s:
- **(H), high frequency.** If Δ_j u(x) ≠ 0 at some breakpoint x, then j > s − 1/2.
- **(L), low frequency.** ∫ t^k u(t) dt = 0 for every k < r(s), where r(s) is the least integer
  r ≥ 0 with 2r + 2s > −1. So r(s) = 0 for s > −1/2, r(s) = 1 for −3/2 < s ≤ −1/2, and r(s) = 2
  for −5/2 < s ≤ −3/2.

**Lemma C.1.** Let u, v satisfy (H) and (L) at s, and let 2s not be an odd integer. Put
b = 2K + 2 − 2s. Then the integral below converges absolutely, and

  (2π)⁻¹ ∫ |τ|^{2s} û(τ) v̂(τ)^* dτ = Σ_{k,l} Σ_{j,j′≤K} Δ_j u(x_k) Δ_{j′} v(x_l) (−1)^{K−j} G_b^{(2K−j−j′)}(x_k − x_l),

where the terms with x_k = x_l are zero.

*Proof.*

**Step 1: the strip of convergence.**
- Integrating by parts piece by piece gives the exact finite formula
  û(τ) = Σ_x Σ_j Δ_j u(x) e^{−iτx}/(iτ)^{j+1} for τ ≠ 0. So |û(τ)| ≤ C|τ|^{−1−j_u} for |τ| ≥ 1,
  where j_u is the least j with a nonzero jump.
- Expanding e^{−iτt} in Taylor series gives |û(τ)| ≤ C|τ|^{r_u} near 0, where r_u is the number of
  vanishing moments.
- Hence LHS(z) := (2π)⁻¹ ∫ |τ|^{2z} û v̂^* dτ converges absolutely on the strip
  S = {−(1 + r_u + r_v)/2 < Re z < (1 + j_u + j_v)/2}. By dominated convergence on compact
  subsets, it is analytic there.
- Conditions (H) and (L) for u and v imply that s ∈ S. For u ≠ v the strip can be larger than
  the set of orders where both norms are finite.
- The interval (−1/2, 0) always lies in S.

**Step 2: Riesz potentials.** Let 0 < a < 1, and let f, h be bounded with compact support. Then

  (2π)⁻¹ ∫ |τ|^{−a} f̂ ĥ^* dτ = c(a) ∫∫ f(x) h(y) |x − y|^{a−1} dx dy.

*Proof of Step 2.*
- Put q = (1 − a)/2. For x ≠ 0, |x|^{a−1} = Γ(q)⁻¹ ∫₀^∞ t^{q−1} e^{−t x²} dt. This is Mathlib's
  `integral_rpow_mul_exp_neg_mul_rpow` (`Mathlib/MeasureTheory/Integral/Gamma.lean:43`) with p = 1
  and b = x² [C].
- The Gaussian Fourier transform gives
  ∫∫ f(x) h(y) e^{−t(x−y)²} dx dy = (2π)⁻¹ ∫ (π/t)^{1/2} e^{−τ²/(4t)} f̂ ĥ^* dτ.
- Multiply by t^{q−1}/Γ(q) and integrate in t. All integrands are absolutely integrable: on the
  left because a − 1 > −1, on the right because |τ|^{−a} is integrable near 0 and f̂ĥ ∈ L¹. So
  Fubini applies.
- With ∫₀^∞ t^{q−3/2} e^{−τ²/(4t)} dt = Γ(a/2)(|τ|/2)^{−a} (the same Mathlib lemma after the
  substitution t ↦ 1/t [O]), this gives the identity with constant
  Γ((1−a)/2)/(√π·2^a·Γ(a/2)).
- That constant equals c(a), by the duplication formula Γ(a) = 2^{a−1}π^{−1/2}Γ(a/2)Γ((1+a)/2)
  and the reflection formula Γ((1+a)/2)Γ((1−a)/2) = π/cos(πa/2) [C, Mathlib
  `Real.Gamma_mul_Gamma_add_half` with s = a/2 and `Real.Gamma_mul_Gamma_one_sub` with s = (1 + a)/2,
  `Mathlib/Analysis/SpecialFunctions/Gamma/Beta.lean:618` and `:512`]. ∎

**Step 3: integration by parts, for real z ∈ (−1/2, 0).**
- Put a = −2z and b = 2K + 2 − 2z = a + 2K + 2.
- **H := G_b is smooth enough.** Since b − 1 ∈ (2K + 1, 2K + 2), H ∈ C^{2K+1}(ℝ), and
  H^{(2K+2)}(x) = c(b)·Γ(b)/Γ(a)·|x|^{a−1} = (−1)^{K+1} c(a) |x|^{a−1}. This is locally
  integrable, and since H^{(2K+1)} is absolutely continuous it is also the distributional derivative.
- **The kernel.** Put h(x, y) = H(x − y). Then ∂_x^{K+1}∂_y^{K+1} h = (−1)^{K+1} H^{(2K+2)}(x − y)
  = c(a)|x − y|^{a−1}.
- **The jump sums.** Because u has degree ≤ K, its distributional (K+1)-th derivative is
  w_u = Σ_x Σ_j Δ_j u(x) δ_x^{(K−j)}, and likewise w_v for v.
- **Transfer of derivatives.** Mollify, h_ε = h * ρ_ε. For smooth h_ε,
  ⟨u ⊗ v, ∂_x^{K+1}∂_y^{K+1} h_ε⟩ = ⟨w_u ⊗ w_v, h_ε⟩. As ε → 0:
  - the left side converges, since ∂^{K+1,K+1}h ∈ L¹_loc and u ⊗ v is bounded with compact
    support
  - the right side converges, since h_ε → h in C^{2K} on compacts and w_u ⊗ w_v has order ≤ 2K.
- **Evaluation.** ⟨δ_x^{(α)} ⊗ δ_y^{(α′)}, h⟩ = (−1)^α H^{(α+α′)}(x − y). The diagonal values
  H^{(n)}(0), n ≤ 2K, vanish because b − 1 > n.
- **Conclusion.** With Step 2, LHS(z) equals the right side of the Lemma for every z ∈ (−1/2, 0).

**Step 4: analytic continuation.**
- The right side is a finite sum of functions z ↦ c(b)·Γ(b)/Γ(b−n)·|d|^{b−1−n}·(±1) with d ≠ 0.
  Each is meromorphic in z.
  - Γ(b) has no poles on S, since Re b > 0 there.
  - The only possible poles are where cos(πb/2) = 0, that is, where 2z is an odd integer.
- The diagonal terms vanish identically on S. Take a pair of jumps of orders j and j′ at the same
  breakpoint, so n = 2K − j − j′. For z ∈ S,
  Re(b − 1 − n) = 1 − 2 Re z + j + j′ ≥ 1 − 2 Re z + j_u + j_v > 0.
  It is membership z ∈ S, not condition (H) at a single order, that gives this.
- LHS is analytic on S and agrees with the right side on (−1/2, 0).
- S minus the half-odd integers is connected. By the identity theorem the two sides agree there,
  and the poles of the right side inside S are removable. ∎

Step 4 is the same mechanism as the meromorphic continuation of the homogeneous power
distributions [W]:
- α ↦ x_+^α is a holomorphic function "from the right half-plane" (the article's wording) to the
  tempered distributions. Here x_+^α is locally integrable exactly when Re α > −1.
- It admits a unique meromorphic extension, with simple poles at the negative integers.
- x_-^α = (−x)_+^α and |x|^α = x_+^α + x_-^α are homogeneous distributions of degree α.

The article states the continuation for x_+^α only. The continuation of |x|^α follows from the sum,
but the article does not state it.

Step 4 itself uses only the identity theorem. It applies to an absolutely convergent integral and
to a finite sum of meromorphic functions, so it does not need the distribution-valued continuation.

**Remarks on the proof.**
- No pairing of a distribution with a non-Schwartz function is made on the Fourier side. The left
  side is an absolutely convergent Lebesgue integral on all of S, including τ → ∞. Distributions
  appear only in Step 3, in real space, against a C^{2K+1} kernel.
- Orders below −1/2 are reached through the vanishing moments, which enlarge S to the left.
- Orders above 1/2 are reached when u has no low-order jumps, which enlarges S to the right.
- **The Fourier transform of |x|^λ.** The formula is the Fourier transform of |x|^λ,
  F[|x|^λ](τ) = −2 sin(πλ/2) Γ(λ + 1)|τ|^{−λ−1}, read as an identity of meromorphic families of
  tempered distributions. Here F[f](τ) = ∫ f(x) e^{−ixτ} dx.
  - **Source status [M].** The formula is from memory and not checked against a source. Burnol
    (arXiv:math/0101068, p. 1) states that Tate's local Gamma function Γ(s, χ) exists, with
    F(χ(x)|x|^{s−1}) = Γ(s, χ)χ⁻¹(x)|x|^{−s} for 0 < Re s < 1, but the paper does not give its value at the
    real place. The supplied article [W] gives the continuation of x_+^λ, and hence of |x|^λ as
    the sum x_+^λ + x_-^λ, but not the Fourier transform.
  - **Numerical check.** An independent reviewer confirmed the resulting constant numerically. At
    K = 0 the formula gives ‖1_{[0,1]}‖²_{Ḣ^s} = 1/(Γ(2−2s) cos πs). The reviewer derived this from
    ∫₀^∞ x^{μ−1}(1 − cos x) dx = −Γ(μ)cos(πμ/2). Its agreement with quadrature is about 10⁻⁷⁸
    at s = 1/4 and s = 2/5, but only 1.8·10⁻³² at s = −1/3, because of the quadrature at the
    singular endpoint.
  - **Agreement on certified forms.** The reviewer's evaluator also agrees with the closed form,
    to relative ≤ 4.1·10⁻⁶⁰, on every quadratic form of the intervals listed in §6. It was not
    run on every certified interval.
  - **Not used in the proof.** Step 2 derives its constant c(a) directly, by Gaussian subordination.

**In the code.** Every evaluation is preceded by three checks:
- the degree hypothesis deg ≤ K, by an assertion in `bilinear` and in the Gram routines
- condition (H), by `check_diag`
- condition (L), by `moment_guard`.

`check_diag` and `moment_guard` are exact checks in `certify/b1_exact.py`, called through
`check_space`. A function outside the space is refused, not evaluated (`outputs/b1_guard_test.out`).

### 3.6 From grid points to whole intervals: convexity

Fix p, χ and the walls competitor f. Then, on any interval [δ_a, δ_b]:
- D²(δ) = ‖ψ_m + p‖²_{Ḣ^{−δ}} − 2⟨ψ_m + p, χ⟩ + ‖χ‖²_{Ḣ^δ} is convex in δ. The middle term does
  not depend on δ. Each norm is ∫ e^{±2δ log|τ|}(…) dτ, a positive combination of exponentials in δ.
- N²(δ) = ‖f‖²_{Ḣ^δ} is log-convex.
- So each is at most the larger of its values at δ_a and δ_b, whenever those are finite.

The certificate therefore evaluates only interval endpoints.

### 3.7 Finite gaps

For η > 0:
- The identity (§3.1) and the orthogonality (§3.2) hold verbatim.
- W(τ) ≥ |τ|^{2δ}, so ‖ψ_m + p‖_{W⁻¹} ≤ ‖ψ_m + p‖_{Ḣ^{−δ}}.
- For u = χ, and for u the walls competitor (both have vanishing moments of order < m):

  ‖u‖²_W ≤ ‖u‖²_{Ḣ^δ} + E(u), where
  E(u) = (m+δ) 2^{m−1+δ} η² ‖u‖²_{Ḣ^{δ−1}} + 2^{2m+2}(m!)^{−2} 2^{m+δ} η^{2m+1+2δ} ‖u‖²_{L²}/π.

  - On |τ| ≥ η use the mean value theorem: (1 + x)^{m+δ} − 1 ≤ (m+δ)2^{m−1+δ}x for
    x = η²/τ² ≤ 1.
  - On |τ| < η use (1 + x)^{m+δ} ≤ (2x)^{m+δ} and |û(τ)| ≤ |τ|^m·2^{m+1}‖u‖_{L²}/m!. The second
    bound follows from the vanishing moments, support in [−2, 2], and Cauchy-Schwarz.
- E increases with η. So a bound certified at η₀ holds for every η ≤ η₀.
- On each interval, the δ-dependent factors are taken at the worse endpoint.

### 3.8 Coverage and end intervals

For each cap size m the order δ ∈ [−0.52, 0.52] is cut into 98 interior intervals of width 0.01,
plus 2 end intervals of width 0.03. The end intervals reach outside (−1/2, 1/2], so the odd orders
s = 2m ± 1 lie inside a certified interval.
- **At the lower end** ψ_m + p must be continuous, so its Ḣ^{0.52} norm is finite. The shift p is
  the degree-1 polynomial that makes ψ_m + p vanish at 0 and 2.
- **At the upper end**:
  - χ and the competitors must be continuous. The basis consists of P_k − P_{k+2} (Legendre
    polynomials) on each half, a continuous "hat" with value 1 at 0, and ψ_m with its jumps
    removed. The competitors are made continuous exactly.
  - ψ_m + p must have mean zero.
  - The optional quadratic shift is switched off.
- **Weak spots.** Two places need more:
  - m = 3 near s = 5⁺ uses degree 20 polynomials plus degree 10 pieces on [−¼, ¼]
    (`b1_cert_m3_low.py`).
  - m = 4 near s = 9 uses degree 16 with the mean-zero shift (`b1_cert_last.py 4 16`).
- **Superseded rows.** Rows with a negative lower bound in `b1_cert_m3.out` (s ∈ [4.96, 5.04]) and
  in `b1_cert_m4.out` (s ∈ [8.98, 9.04]) are superseded by those runs.

### 3.9 Arithmetic

How the numbers are produced:
- **Coefficients.** The shift p, the element χ and the competitor coefficients are chosen by a
  floating-point optimisation at the interval midpoint. They are then converted exactly to rational
  numbers.
- **Exact parts.** Every quantity that enters a bound is computed with those rationals: jumps,
  moments and L² pairings exactly, and the closed forms of Lemma C.1 in `arb` ball arithmetic
  (python-flint, 400 bits).
- **Rounding.** Every printed bound is rounded toward safety: lower bounds and η₀ down, upper
  bounds up.
- **Where η₀ is certified.** The bound at finite gaps is evaluated at the double-precision number
  float(η₀). That number can differ by one unit in the last place from the rational η₀ that is
  printed in parentheses. The bound decreases in η and is certified at float(η₀), so it holds for
  every η ≤ float(η₀). The printed 4-digit value of η₀ is a floor, far below float(η₀), so it is
  safe.

## 4. Certified constants

In every table, "η → 0" is the scale-free model, and "η ≤ η₀" holds for every half-gap up to η₀.

Theorems 1 and 2 use only the "η ≤ η₀" columns. They are proved in the inhomogeneous space H^σ at
the given half-gap (§3.7), where the minimiser exists. The "η → 0" columns are reported for
comparison. They refer to the scale-free model, whose minimiser's existence is not proved here,
and nothing depends on them.

### 4.1 Theorem 1 (defect) and the bound on F₀

In the defect column, g(1) = Δ/η.

| s | m | g(1) ≥ (η → 0) | η₀ ≥ | g(1) ≥ (all η ≤ η₀) | \|F₀(m)\| ≤ at η → 0 / at η ≤ η₀ |
|---|---|---|---|---|---|
| (3, 3.5] | 2 | 0.1415 | 0.1632 | 0.0707 | 0.8071 / 0.8533 |
| [3.5, 4] | 2 | 0.1668 | 0.2363 | 0.0834 | 0.6124 / 0.6744 |
| [4, 4.5] | 2 | 0.1268 | 0.2583 | 0.0651 | 0.5715 / 0.6119 |
| [4.5, 4.9] | 2 | 0.0462 | 0.2386 | 0.0231 | 0.6177 / 0.6334 |
| [4.9, 5] | 2 | 0.0195 | 0.1563 | 0.0099 | 0.6328 / 0.6393 |
| (5, 5.04] | 3 | 0.0023 | 0.0568 | 0.0011 | 0.6500 / 0.6508 |
| [5.04, 5.2] | 3 | 0.0108 | 0.1193 | 0.0055 | 0.6416 / 0.6452 |
| [5.2, 6.98] | 3 | 0.0410 | 0.2169 | 0.0205 | 0.6163 / 0.6300 |
| [6.98, 7] | 3 | 0.0136 | 0.1320 | 0.0069 | 0.6352 / 0.6401 |
| (7, 7.1] | 4 | 0.0117 | 0.1227 | 0.0060 | 0.6241 / 0.6282 |
| [7.1, 8.98] | 4 | 0.0297 | 0.1841 | 0.0148 | 0.6078 / 0.6183 |
| [8.98, 9] | 4 | 0.0011 | 0.0333 | 0.0005 | 0.6014 / 0.6017 |

Uniform constants for Theorem 1:
- (3, 5]: g(1) ≥ 0.0099 for η ≤ 0.1563
- (5, 7]: g(1) ≥ 0.0011 for η ≤ 0.0568
- (7, 9]: g(1) ≥ 0.0005 for η ≤ 0.0333.

So |Δ| ≥ c·|γ′ − γ| with c = 0.0049, 0.0005 and 0.0002 respectively. These values are rounded
down from half the g(1) bounds, since |γ′ − γ| = 2η.

On the m = 3 row [6.98, 7], the mean-zero shift improves the bounds to 0.0366, 0.2108 and 0.0183.

### 4.2 Theorem 2 (higher jets)

| s | m | η₀ ≥ | \|g₂(1)\| ≤ at η → 0 / at η ≤ η₀ | \|g₃(1)\| ≤ at η → 0 / at η ≤ η₀ |
|---|---|---|---|---|
| (5, 5.04] | 3 | 0.0568 | 0.0415 / 0.0417 | not needed |
| (5.04, 5.5] | 3 | 0.1193 | 0.0698 / 0.0812 | not needed |
| (5.5, 6.5] | 3 | 0.2945 | 0.0934 / 0.1107 | not needed |
| (6.5, 7] | 3 | 0.1320 | 0.1247 / 0.1270 | not needed |
| (7, 7.5] | 4 | 0.1227 | 0.1276 / 0.1296 | 0.0113 / 0.0135 |
| (7.5, 8.5] | 4 | 0.2541 | 0.1149 / 0.1283 | 0.0167 / 0.0201 |
| (8.5, 8.98] | 4 | 0.1841 | 0.1297 / 0.1348 | 0.0218 / 0.0232 |
| [8.98, 9] | 4 | 0.0333 | 0.1345 / 0.1347 | 0.0234 / 0.0234 |

Since F̃_{γ,k}(m) = η^k g_k(1), this gives Theorem 2.

## 5. Running the certificate

Requirements (the versions used to produce `outputs/`):
- Python 3.13.18
- python-flint 0.9.0
- numpy 2.5.3
- scipy 1.18.1
- mpmath 1.4.1

Install with `pip install python-flint==0.9.0 numpy scipy mpmath`.

Commands, run from this directory:

    python3 run_all.py                   # every certification and test, compared with outputs/
    python3 run_all.py --jobs 1          # one process at a time
    python3 run_all.py --skip-quadrature # skip the slow double-precision quadrature test
    python3 run_all.py --independent     # also re-run the independent check of §6

`run_all.py` writes fresh outputs to `rerun/` and compares each one byte for byte with `outputs/`.
It exits with status 0 if all match.

Run time. The reference run is in `RUN_LOG.txt`. It used `python3 run_all.py --independent` from
a fresh copy of this directory, on a 4-core machine that was also running other jobs (load average
about 5.6).
- Every output was identical.
- The independent checks agreed on all 132 quadratic forms they recorded: 70 from `cmp_cert.py`
  and 62 from `cmp_gk.py`.
- The total wall time was 788 s. Single scripts took between 0.8 s and 5 minutes, run four at a
  time.
- An earlier run on an idle machine, without `cmp_gk.py`, took 408 s.
- With `--jobs 1`, expect about 15 to 25 minutes, depending on load.

Byte-identical outputs need the same numpy, because the floating-point optimisation chooses the
coefficients. With other versions the certificate is still valid, but the printed constants may
differ slightly. Each run certifies whatever coefficients it chose.

What each output contains:
- **`b1_cert.out`** (m = 2, 3 < s ≤ 5). Each row gives, for one interval:
  - the δ interval and the s interval
  - the shift p (`m=`)
  - `LB >=`, a lower bound for g(1) at η → 0
  - `|F0-1/2| <=` at η → 0
  - `eta0=`, with its exact rational
  - `LB_eta >=`, a lower bound for g(1) at every η ≤ η₀
  - `|F0-1/2|_eta <=`, the same bound at every η ≤ η₀.
- **`b1_cert_m3.out`, `b1_cert_m4.out`** (m = 3 and 4). The same, with the shift written as
  `lam=` (coefficient of the jump-free shift) and `mu=` (the optional quadratic shift), and with
  `|F0(1)| <=` in place of |F₀ − 1/2|.
- **`b1_cert_m3_low.out`.** m = 3 near s = 5⁺, at degree 20 with localised pieces.
- **`b1_cert_last.out`.** The upper odd ends with the mean-zero shift, for (m, K) = (4, 12),
  (4, 16), (3, 12) and (2, 12).
- **`b1_gk_m3low.out`, `b1_gk_m3.out`, `b1_gk_m4.out`** (Theorem 2). The same intervals, with
  `|g_k(1)| <=` at η → 0 and, in parentheses, at η ≤ η₀.
- **`b1_guard_test.out`.** Functions outside the space are refused, and the certified objects are
  accepted.
- **`b1_exact_test.out`, `b1_exact_test2.out`.** Lemma C.1 against direct Fourier quadrature in
  double precision.
  - The first line of `b1_exact_test.out` compares the Lemma at K = 0 with its own closed form,
    so it tests only the arithmetic.
  - In `b1_exact_test2.out` the quadrature stops at τ = 300 and is lower by the omitted tail.
  - The s = −2.40 row of `b1_exact_test2.out` is spoiled by cancellation in the quadrature at
    small τ. That order is never used.

## 6. Independent check

The directory `independent_check/` contains an independent evaluation of the quadratic forms,
written by a reviewer who did not write the certificate. It is reproduced with credit.
- **Method.** `indep_fourier.py` computes û from the pieces and integrates
  (2π)⁻¹∫|τ|^{2s}|û|² dτ directly at 90 digits:
  - tanh-sinh quadrature with exact moments near 0
  - Gauss-Legendre on [½, 40]
  - an exact incomplete-gamma tail.
  It uses neither Γ(b) cos(πb/2) nor |x|^{b−1}.
- **Comparison.** `cmp_cert.py` re-runs a certified interval, records every quadratic form the
  certificate evaluates, and compares each with the independent value. It also prints the moments
  and jumps of each object.
- **Result.** The reviewer's outputs are in `independent_check/referee_outputs/`. All 60 forms of
  five intervals agree with the closed-form balls to relative ≤ 4.1·10⁻⁶⁰. The five intervals are
  m = 2 at both ends and in the middle, m = 4 at s = 9 with degree 16, and m = 3 near s = 5⁺ with
  degree 20.
- **Re-runs of the defect check.** The certificate has since added the F₀ bounds at finite gaps.
  A re-run of `cmp_cert.py` therefore records 14 forms per interval against the reviewer's 12.
- **Higher jets (Theorem 2).** `cmp_cert.py` does not record the forms of the higher-jet bounds.
  The reviewer's `cmp_gk.py`, also shipped with credit, re-runs three intervals with the
  higher-jet data, so it records the competitor norms N_k and the finite-gap terms E(f_k) of g₂ and
  g₃. All 62 recorded forms agree with the closed-form balls to relative ≤ 3.9·10⁻⁶⁰. The worst
  case is m = 3, whose forms are shared with `cmp_cert.py`. The two m = 4 cases agree to
  ≤ 2·10⁻⁶⁰
  (`referee_outputs/cmp_gk_*.out`):

  | case | interval | forms |
  |---|---|---|
  | m = 4, K = 12 | [−0.52, −0.49] | 22 |
  | m = 4, K = 16, mean-zero shift | [0.49, 0.52] | 22 |
  | m = 3, K = 20, localised pieces | [−0.501, −0.495] | 18 |

- **`run_all.py --independent`** re-runs both scripts, five cases of `cmp_cert.py` and three of
  `cmp_gk.py`, and checks that every recorded form agrees.

## 7. Limits

- **Taken from memory:** the Fourier transform of |x|^λ. It is checked only numerically, by the
  reviewer (§3.5, §6), and is not used in the proof.
- **Checked against Mathlib [C]:** the Gamma-function identities and the two Gamma integrals in
  Step 2 of Lemma C.1 (§3.5).
- **Checked against a supplied source [W]:** the meromorphic continuation of x_+^α, and the
  decomposition |x|^α = x_+^α + x_-^α. Both are background to Step 4 of Lemma C.1.
- **Correctness of python-flint `arb`** is assumed.
- **The Lean facts of §2** were read in the source as listed. They are not re-proved here.
- **Not covered:** s > 9.

## 8. The Lean-form certificates

Two further certificates, each with its own README and referee report, restate the bounds in a
form that a Lean proof can check step by step. Every number in them is an exact rational, or a
rational interval around a constant such as π or Γ(1/4) whose ends a Lean proof can establish
from Mathlib. Each is checked from its stored data alone by a verifier in exact rational
arithmetic. They use the method of this certificate (§3), with a new bound at finite gaps.

**`lean-certificate/`: 3 < s ≤ 5.** This is the exact-rational certificate that the Lean proof
uses.
- `cert_K8.json` covers s ∈ [2.875, 5.0625] in 11 intervals. Its forms use π, Γ(1/16), Γ(1/8),
  Γ(1/4), nested square roots of 2, and 16th roots of 2 and 3. It certifies c ≥ 0.0018 and
  η₀ = 75/1024 on all of (3, 5].
- `cert_exact_K8.json` covers s ∈ [4, 135/32] with exact L² norms only, and no Γ, π or
  trigonometric constant. It certifies c = 0.0029 and η₀ = 67/1024 there.
- It is the data for the Lean hypothesis `LineCapHermiteDefect`
  (`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean`, line 111, at checkout 42b57ac8).
  Its README §6 gives the proposition that the Lean proof states per interval. The plan is to
  prove the hypothesis on [4, 135/32] from `cert_exact_K8.json` first (Stage A), and then on all
  of (3, 5] from `cert_K8.json` (Stage B).
- The Lean proof that uses this certificate is finished. `lineCapHermiteDefect_of_three_lt` (`Sec4b_LineCapDefectAll.lean`) proves `LineCapHermiteDefect` for every 3 < s ≤ 5, by eleven interval files checked with `decide +kernel`, in #7921 (branch `exhaust-7406`, head db62aa04).
- **Referee verdict** (`lean-certificate/review.md`): "I found no mathematical error and no wrong
  certified number." Fit to formalise: "yes. Fix F1 and F2 first", two gaps where a verifier
  trusted a field of the json file. The README's §2.9 lists the checks that F1 to F3 asked for.
  They were added after the review, which does not cover them.

**`lean-certificate-high/`: 5 < s ≤ 9.** Its README says that Lean proofs of two hypotheses can
be built from it: `LineCapHermiteDefect` and `LineCapHigherJetBound`
(`Sec4b_LineCapPairsHigh.lean`, line 115), the bound on the higher jets at the midpoint.
- `cert_m3.json` (5 < s ≤ 7, 15 intervals) and `cert_m4.json` (7 < s ≤ 9, 12 intervals) certify
  both hypotheses, with c = 473/500000 and 223/200000 and η₀ = 23/512.
- `cert_hj_exact.json` certifies `LineCapHigherJetBound` alone, with exact rationals only.
- **Referee verdict** (`lean-certificate-high/review.md`): "I found no mathematical error and no
  wrong certified number." Fit to formalise: "yes. Fix F1 to F3 first", three gaps where a
  verifier trusted a field of the json file. Its README §11 lists the changes made after the
  review, which does not cover them. The review records that the points of the first review are
  handled in this directory (its §3.10).

**What was left out, and what was changed.**
- The directory `explore/` of `lean-certificate-high/` was left out. It holds exploration
  scripts that chose the data, and the certificate does not use them. Its README still cites a
  few of its outputs.
- The documents also name files that are not included: `plan.md` (the plan for the Lean proof),
  `ProbeGamma.lean` (a Lean file that proves the generic Bohr-Mollerup bounds for Γ), the
  referees' working directories `stage0_review/` and `stage0_high_review/`, and
  `b1_certificate_review.md` (the referee report on the certificate of §1 to §7). The names
  `stage0` and `stage0_high` in them are the original names of `lean-certificate/` and
  `lean-certificate-high/`.
- Paths in the documents and in the scripts that import `certify/` or `independent_check/` were
  changed to the layout of this package. The verifiers and the shared modules of
  `lean-certificate-high/` (`verify_high.py`, `verify_hj_exact.py`, `lfcore.py`, `lfcore_high.py`,
  `certcore.py`) were left byte for byte as the referee checked them, so their comments still
  say `../stage0/` for `../lean-certificate/`.

**Running the verifiers.** From each directory:

    cd lean-certificate
    python3 verify_cert.py cert_K8.json          # compare with verify_K8.log
    python3 verify_exact.py cert_exact_K8.json   # compare with verify_exact_K8.log
    cd ../lean-certificate-high
    python3 verify_high.py cert_m3.json cert_m4.json   # compare with verify_high.log
    python3 verify_hj_exact.py                         # compare with verify_hj_exact.log

Each ends with `ALL CHECKS PASSED`. They need Python 3 only (`fractions`). The generators and the
cross-checks need numpy, scipy, mpmath and python-flint, and their commands are in each README.

For this package the four verifiers and `lean-certificate/check_finite_gap.py` were re-run from
these directories under `python3 -I`. Each output was identical to its stored log or output.
