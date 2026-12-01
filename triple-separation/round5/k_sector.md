# (K) on a sector-disc, proved from the subordination integral

**Addendum to round 5.** This note was added after review_round5. The coordinating instance checked it line by line. No separate referee instance and no human has checked it.

**Scope.** This note proves the kernel expansion (K) of round 5 §1.1 on paper. The only input is the subordination formula, and every constant is explicit. An mpmath check is included. This is the step that `round5/review_round5.md` §6 asks for under "To remove the last [M] input".

**Inputs read.**
- `round5/round5.md` §0, §1.1, §5 (Lemma C) and §9, and `round5/review_round5.md`.
- `round3/round3.md` §1.1 and §1.2 (Lemma K1), and `round4/round4.md` §0, §1.1 and Lemma 3.3.
- To check the normalisation, the text of the two Lean declarations `besselKernel` and `besselKernel_eq_integral_heatKernel` in `RiemannMasullo/ForMathlib/Analysis/Fourier/BesselKernel.lean` of #7921 (`besselKernel` at line 37, `besselKernel_eq_integral_heatKernel` at line 387). No Lean was run.

**Rules kept.**
- No web access.
- No 2026 proof or formalisation of RH, GRH or ERH was read.
- No Lean was run.
- Nothing outside the working folder of this note was written.
- Python ran as `nice -n 10 timeout 600 python3 -I`.

**Markers.**
- **[P]** proved here. A [P] step may use the standard theorems of real and complex analysis that it names: dominated and monotone convergence, Fubini, holomorphy of parameter integrals, the identity theorem, Cauchy's estimate, substitution and integration by parts. None of them concerns Bessel functions or γ_E.
- **[P-Lean]** the Lean-proved theorem `besselKernel_eq_integral_heatKernel`, used the same way round 3 §1.2 uses it.
- **[M]** from memory. **No step of the proof is [M].** γ_E is defined as lim (H_n − log n). It enters through a single integral, which Lemma G proves.
- **[N]** numerical. These checks are not part of the proof.

## 0. Statement

**Notation.**
- F(w) := ∫₀^∞ e^{−r−w/r} dr for Re w ≥ 0.
- Σ := {z ≠ 0 : |arg z| < π/4} and Σ̄ := {z ≠ 0 : |arg z| ≤ π/4}. Every log is the principal branch.
- γ_E := lim_{n→∞}(H_n − log n), with H_n = 1 + 1/2 + … + 1/n. Then κ := γ_E − 1/2 − log 2.
- c₁ := 1 + 1/e + log 2 and c₂ := 5/4 + 1/(2e) + (3/2) log 2.
- C_ρ := c₂/8, r₀ := 2√2 and C_T := (81/128)(c₂ + log 2).

**Theorem K.** Let k(x) = ∫(1 + τ²)^{−3/2} cos(xτ) dτ be the Lean `besselKernel` at σ = 3/2.
1. **(Representation)** k(x) = 2∫₀^∞ e^{−r−x²/(4r)} dr = 2F(x²/4) for every real x. [P-Lean + P]
2. **(Extension)**
   - The function z ↦ k(z) := 2F(z²/4) is holomorphic on Σ, continuous on Σ̄ ∪ {0}, and equal to k on (0, ∞).
   - So ρ(z) := k(z) − 2 − z²(log z + κ) is holomorphic on Σ, continuous on Σ̄, and equal to k − k_hom on (0, ∞).
   - k(z) depends only on z², so the same holds on −Σ with log(−z) in place of log z. [P]
3. **(Bound)** For z ∈ Σ̄ with |z| ≤ r₀:

   > |ρ(z)| ≤ (|z|⁴/8)(c₂ + log(1/|z|)) ≤ C_ρ|z|⁴(1 + |log|z||). [P]

4. **(Cauchy estimates for Lemma C)** Let 0 < t ≤ 2r₀/3 = 4√2/3. Then for every j ≥ 0:

   > |ρ^{(j)}(t)|/j! ≤ (81/128)t⁴(c₂ + log(2/t))(2/t)^j.

   If 0 < t ≤ 1, this gives |ρ^{(j)}(t)|/j! ≤ C_T t⁴(1 + log(1/t))(2/t)^j. [P]

So (K) of round 5 §1.1 holds with Ω₀ = {|arg z| < π/4, 0 < |z| ≤ r₀}, r₀ = 2√2 and C_ρ = 0.30921. The bound also holds on the boundary rays arg z = ±π/4. The sector angle is θ = π/4. Lemma C needs only the discs |z − t| ≤ t/2, and these lie in |arg z| ≤ π/6.

**Constants.**

| constant | exact value | numerical value |
|---|---|---|
| c₁ | 1 + 1/e + log 2 | 2.0610266217 |
| c₂ | 5/4 + 1/(2e) + (3/2) log 2 = (c₁ + 3/2 + 2 log 2)/2 | 2.4736604914 |
| C_ρ | c₂/8 = 5/32 + 1/(16e) + (3/16) log 2 | 0.3092075614 |
| r₀ | 2√2 | 2.8284271247 |
| 2r₀/3 | 4√2/3 | 1.8856180832 |
| C_T | (81/128)(c₂ + log 2) | 2.0039954799 |
| κ | γ_E − 1/2 − log 2 | −0.6159315157 |

**Sharpness [N].**
- In item 3, the coefficient 1/8 of log(1/|z|) is the true one. Numerically ρ(z)/((z⁴/8)(log z + κ − 3/4)) → 1 (§9 (f)).
- So |ρ|/bound tends to 1 as z → 0 along every ray. The check gives 0.933 at |z| = 10⁻⁶.
- C_ρ is not sharp. On the grid of §9 (e), the largest value of |ρ(z)|/(|z|⁴(1 + |log|z||)) over Σ̄ ∩ {|z| ≤ r₀} is 0.1923.

## 1. The representation at σ = 3/2

**Step 1.1** [P-Lean]. The Lean theorem holds for σ > 1/2. At σ = 3/2 it states

> k(x) = Γ(3/2)⁻¹ ∫₀^∞ r^{1/2} e^{−r} √(π/r) e^{−x²/(4r)} dr.

Here Lean's `heatKernel r x` is √(π/r)·exp(−x²/(4r)). Round 3 §1.2 states the same formula.

**Step 1.2** [P]. For r > 0, r^{1/2}√(π/r) = √π. So k(x) = c∫₀^∞ e^{−r−x²/(4r)} dr, with the constant c = √π/Γ(3/2).

**Step 1.3** [P]. c = 2, and no fact about Γ is needed for this.
- At x = 0 the definition gives k(0) = ∫(1 + τ²)^{−3/2} dτ = [τ(1 + τ²)^{−1/2}] from −∞ to ∞ = 2. This uses d/dτ[τ(1 + τ²)^{−1/2}] = (1 + τ²)^{−3/2}.
- At x = 0 the right side is c∫₀^∞ e^{−r} dr = c.
- So c = 2, in agreement with Γ(3/2) = √π/2.

So k(x) = 2F(x²/4) for real x. This is the form stated in review_round5 §6. §9 (a) checks it numerically.

## 2. Four parameter integrals

For Re w ≥ 0 (and w ≠ 0 for G and H) define:
- F(w) = ∫₀^∞ e^{−r−w/r} dr.
- G(w) = ∫₀^∞ r^{−1} e^{−r−w/r} dr.
- H(w) = ∫₀^∞ r^{−2} e^{−r−w/r} dr.
- L(w) = ∫₀^∞ log r · e^{−r−w/r} dr.

**Lemma 2.1** [P].
- (a) For Re w ≥ 0, |e^{−w/r}| = e^{−Re w/r} ≤ 1. So F and L converge absolutely and are continuous on {Re w ≥ 0}. Also F(0) = 1 and L(0) = ∫₀^∞ e^{−r} log r dr.
- (b) F, G, H and L are holomorphic on {Re w > 0}. There F′ = −G and G′ = −H.
- (c) For Re ζ ≥ 0, |e^{−ζ} − 1| ≤ min(2, |ζ|).

*Proof.*
- (a) Dominated convergence, with the integrable dominators e^{−r} and |log r|e^{−r}.
- (b) Fix δ > 0. On {Re w ≥ δ}, every integrand and its w-derivative is bounded by r^{−m}(1 + |log r|)e^{−r−δ/r} with m ≤ 3. These bounds are integrable on (0, ∞). Each integrand is entire in w. The theorem on holomorphic parameter integrals (Morera with Fubini, then differentiation under the integral sign by dominated convergence) gives holomorphy, F′ = −G and G′ = −H.
- (c) |e^{−ζ}| ≤ 1 gives the bound 2. Also e^{−ζ} − 1 = −ζ∫₀¹ e^{−sζ} ds with |e^{−sζ}| ≤ 1, which gives the bound |ζ|. ∎

## 3. Lemma G: how γ_E enters

**Lemma G** [P]. ∫₀^∞ e^{−r} log r dr = −γ_E. So L(0) = −γ_E.

*Proof.*
1. For n ≥ 1 let f_n(r) := (1 − r/n)^n on [0, n] and f_n(r) := 0 for r > n.
   - Since log(1 − x) ≤ −x on [0, 1), 0 ≤ f_n(r) ≤ e^{−r}.
   - f_n(r) → e^{−r} for every r.
   - Dominated convergence, with dominator e^{−r}|log r|, gives ∫₀^n (1 − r/n)^n log r dr → ∫₀^∞ e^{−r} log r dr.
2. Substitute r = ns:

   > ∫₀^n (1 − r/n)^n log r dr = n∫₀¹ (1 − s)^n (log n + log s) ds = (n/(n+1)) log n + nJ_n,

   with J_n := ∫₀¹ (1 − s)^n log s ds.
3. Substitute u = 1 − s and expand log(1 − u):

   > J_n = ∫₀¹ u^n log(1 − u) du = −Σ_{m≥1} (1/m)∫₀¹ u^{n+m} du = −Σ_{m≥1} 1/(m(n + m + 1)).

   Every term has the same sign, so monotone convergence justifies the exchange.
4. 1/(m(n + m + 1)) = (1/(n+1))(1/m − 1/(m + n + 1)). The sum telescopes to H_{n+1}, so J_n = −H_{n+1}/(n+1).
5. Hence ∫₀^n (1 − r/n)^n log r dr = (n/(n+1))(log n − H_{n+1}) = −(n/(n+1))(H_n − log n + 1/(n+1)). This tends to −γ_E. ∎

Step 1 also shows that the limit defining γ_E exists. §9 (b) checks the lemma numerically.

## 4. Two identities

**Lemma 4.1** [P]. On {Re w > 0}:
- (i) H(w) = F(w)/w.
- (ii) G(w) = 2L(w) − F(w) log w.

Hence

> F″(w) = F(w)/w and F′(w) = F(w) log w − 2L(w). (★)

*Proof.*
- (i)
  - Let w > 0. The substitution r = w/v maps (0, ∞) onto itself, with dr = −(w/v²)dv and r^{−2} = v²/w².
  - So H(w) = ∫₀^∞ (v²/w²)(w/v²) e^{−w/v−v} dv = F(w)/w.
  - Both sides are holomorphic on the connected set {Re w > 0} by Lemma 2.1 (b), and they agree on (0, ∞). The identity theorem gives (i).
- (ii)
  - Let w > 0 and 0 < ε < M. Since d/dr e^{−r−w/r} = (w/r² − 1)e^{−r−w/r}, integration by parts gives

    > ∫_ε^M r^{−1}e^{−r−w/r} dr = [log r · e^{−r−w/r}]_ε^M + ∫_ε^M log r · e^{−r−w/r} dr − w∫_ε^M r^{−2} log r · e^{−r−w/r} dr.

  - Because w > 0, the boundary terms tend to 0 as ε → 0 and M → ∞. The three integrals converge absolutely.
  - So G(w) = L(w) − wJ(w), with J(w) := ∫₀^∞ r^{−2} log r · e^{−r−w/r} dr.
  - The substitution of (i) gives wJ(w) = ∫₀^∞ log(w/v) e^{−v−w/v} dv = F(w) log w − L(w).
  - So G(w) = 2L(w) − F(w) log w for w > 0. The identity theorem extends this to {Re w > 0}, with the principal log.
- (★) follows from F′ = −G and F″ = −G′ = H. ∎

**Remark.** Round 3's Lemma K1 splits k − k(0) into a Mellin integral I₁ = w^αΓ(−α) and a remainder I₂. At σ = 3/2 we have α = 1, so I₁ diverges and Γ(−α) has a pole. Here (★) and the equation wF″ = F do the work of that step instead. The logarithm comes from (★), and γ_E comes from L(0).

§9 (c) checks (i), (ii), F′ = −G and G′ = −H at four complex points.

## 5. An a priori bound

**Lemma 5.1** [P]. For Re u ≥ 0 and 0 < |u| ≤ 2:

> |F(u) − 1| ≤ |u|(c₁ + log(1/|u|)). (B1)

The right side is positive, since c₁ > log 2.

*Proof.*
- Put a = |u|. Since ∫₀^∞ e^{−r} dr = 1, F(u) − 1 = ∫₀^∞ e^{−r}(e^{−u/r} − 1) dr.
- Apply Lemma 2.1 (c) with ζ = u/r, which has Re ζ ≥ 0. This gives |F(u) − 1| ≤ ∫₀^∞ e^{−r} min(2, a/r) dr.
- Split at r = a/2 ≤ 1:
  - ∫₀^{a/2} 2e^{−r} dr ≤ a.
  - a∫_{a/2}^∞ e^{−r} r^{−1} dr ≤ a(∫_{a/2}^1 r^{−1} dr + ∫₁^∞ e^{−r} dr) = a(log(2/a) + 1/e).
- The sum is a(1 + 1/e + log 2 + log(1/a)). ∎

## 6. The expansion of F

Put S(w) for Re w > 0, and R(w) for Re w ≥ 0 with w ≠ 0:
- S(w) := F′(w) − log w − 2γ_E.
- R(w) := F(w) − 1 − w log w − (2γ_E − 1)w.

**Proposition 6.1** [P]. Let Re w ≥ 0 and 0 < |w| ≤ 2. Then:
- (B2) |S(w)| ≤ |w|(c₁ + 1 + log(1/|w|)) if Re w > 0.
- (B3) |R(w)| ≤ (|w|²/2)(c₁ + 3/2 + log(1/|w|)).

*Proof.*
1. **S tends to 0.**
   - By (★) and Lemma G, S(w) = (F(w) − 1) log w − 2(L(w) − L(0)).
   - For |w| ≤ 1, |log w| ≤ log(1/|w|) + π/2. With (B1), |(F(w) − 1) log w| ≤ |w|(c₁ + log(1/|w|))(log(1/|w|) + π/2), which tends to 0.
   - L(w) → L(0) by Lemma 2.1 (a).
   - So S(w) → 0 as w → 0 in {Re w > 0}.
2. **The derivative of S.** By (★) and Lemma 4.1 (i), S′(w) = F″(w) − 1/w = (F(w) − 1)/w.
3. **S as an integral.**
   - Fix w with Re w > 0. The segment {tw : 0 < t ≤ 1} lies in {Re w > 0}, and d/dt S(tw) = wS′(tw) = (F(tw) − 1)/t.
   - Integrate over [ε, 1] and let ε → 0, using step 1. This gives S(w) = ∫₀¹ (F(tw) − 1) t^{−1} dt.
   - By (B1) this integral converges absolutely.
4. **(B2).** By (B1) at u = tw, |S(w)| ≤ ∫₀¹ |w|(c₁ + log(1/|w|) + log(1/t)) dt = |w|(c₁ + 1 + log(1/|w|)). This uses ∫₀¹ log(1/t) dt = 1.
5. **R as an integral.**
   - R′(w) = F′(w) − (log w + 1) − (2γ_E − 1) = S(w).
   - R(tw) → 0 as t → 0, because F is continuous at 0 with F(0) = 1, and tw log(tw) → 0.
   - So R(w) = w∫₀¹ S(tw) dt.
6. **(B3).** By (B2) at tw,

   > |R(w)| ≤ |w|²∫₀¹ t(c₁ + 1 + log(1/|w|) + log(1/t)) dt = |w|²((c₁ + 1 + log(1/|w|))/2 + 1/4).

   This uses ∫₀¹ t log(1/t) dt = 1/4. It proves (B3) for Re w > 0.
7. **The line Re w = 0.** F is continuous on {Re w ≥ 0}, and log w is continuous on {Re w ≥ 0, w ≠ 0}. So R is continuous there, and (B3) extends to Re w = 0. ∎

So F(w) = 1 + w log w + (2γ_E − 1)w + R(w), with R(w) = O(|w|² log(1/|w|)).

## 7. Proof of Theorem K

1. **Item 1** is §1.
2. **Item 2** [P].
   - z ↦ z²/4 maps Σ into {Re w > 0} and maps Σ̄ ∪ {0} into {Re w ≥ 0}.
   - F is holomorphic on {Re w > 0} and continuous on {Re w ≥ 0} (Lemma 2.1). log z is holomorphic on Σ.
   - So ρ is holomorphic on Σ and continuous on Σ̄.
   - On (0, ∞), ρ(x) = k(x) − 2 − x²(log x + κ) = k(x) − k_hom(x).
3. **Item 3, the algebra** [P].
   - Let z ∈ Σ̄ and w = z²/4. Since |arg z| ≤ π/4, arg w = 2 arg z lies in [−π/2, π/2]. So the principal logs satisfy log w = 2 log z − 2 log 2.
   - Then

     > k(z) = 2F(w) = 2 + 2w log w + 2(2γ_E − 1)w + 2R(w) = 2 + z² log z − z² log 2 + (γ_E − 1/2)z² + 2R(w) = 2 + z²(log z + κ) + 2R(z²/4).

   - Hence ρ(z) = 2R(z²/4).
   - **This is where κ comes out of the integral.** γ_E comes from L(0) (Lemma G). The −1/2 comes from the antiderivative w log w − w of log w. The −log 2 comes from w = z²/4.
4. **Item 3, the bound** [P].
   - If |z| ≤ r₀ = 2√2, then |w| = |z|²/4 ≤ 2, so (B3) applies.
   - With log(1/|w|) = 2 log 2 + 2 log(1/|z|):

     > |ρ(z)| ≤ |w|²(c₁ + 3/2 + log(1/|w|)) = (|z|⁴/16)(c₁ + 3/2 + 2 log 2 + 2 log(1/|z|)) = (|z|⁴/8)(c₂ + log(1/|z|)),

     since c₂ = (c₁ + 3/2 + 2 log 2)/2.
5. **Item 3, the (K) form** [P].
   - If |z| ≤ 1, then c₂ + log(1/|z|) ≤ c₂(1 + |log|z||), because c₂ ≥ 1.
   - If 1 ≤ |z| ≤ r₀, then c₂ + log(1/|z|) ≤ c₂ ≤ c₂(1 + |log|z||).
   - So |ρ(z)| ≤ C_ρ|z|⁴(1 + |log|z||) with C_ρ = c₂/8.
6. **Item 4** is §8. ∎

**Remark (monotone majorant)** [P].
- Put m(x) := (x⁴/8)(c₂ + log(1/x)). Then m′(x) = (x³/8)(4c₂ − 1 − 4 log x), and 4c₂ − 1 − 4 log r₀ = 4.73 > 0. So m is increasing on (0, r₀].
- k and k_hom are even on ℝ. Hence |ρ(x)| ≤ m(X) for real x with 0 < |x| ≤ X ≤ r₀.
- This is the form that (T5) of round 5 needs, at x = d_a(X − Y).

**Remark (the angle).** The domination |e^{−w/r}| ≤ 1 needs Re w ≥ 0. This is why the method gives the angle π/4 and no more. Lemma C needs only π/6.

## 8. Cauchy estimates on the discs of Lemma C

**Corollary 8.1** [P]. Let 0 < t ≤ 2r₀/3 = 4√2/3 ≈ 1.8856, and let D_t be the closed disc {|z − t| ≤ t/2}.
- (a) D_t ⊂ {|arg z| ≤ π/6, t/2 ≤ |z| ≤ 3t/2}, which lies inside Σ ∩ {|z| ≤ r₀}.
- (b) For all j ≥ 0, |ρ^{(j)}(t)|/j! ≤ (81/128)t⁴(c₂ + log(2/t))(2/t)^j.
- (c) If 0 < t ≤ 1, then |ρ^{(j)}(t)|/j! ≤ C_T t⁴(1 + log(1/t))(2/t)^j, with C_T = 2.00400.

*Proof.*
- (a)
  - Points of D_t satisfy t/2 ≤ |z| ≤ 3t/2 and Re z ≥ t/2 > 0.
  - For 0 ≤ φ ≤ π/2, the distance from t to the ray {arg z = φ} is t sin φ. This exceeds t/2 when φ > π/6.
  - So D_t meets no ray with |arg z| > π/6.
  - Also 3t/2 ≤ r₀.
- (b)
  - ρ is holomorphic on Σ, which contains D_t by (a).
  - Cauchy's estimate on the circle |z − t| = t/2 gives |ρ^{(j)}(t)|/j! ≤ (2/t)^j·max_{|z−t|=t/2} |ρ(z)|.
  - On that circle item 3 of Theorem K applies, because |z| ≤ 3t/2 ≤ r₀.
  - There |z|⁴ ≤ (3t/2)⁴. Also 0 < c₂ + log(1/|z|) ≤ c₂ + log(2/t), because |z| ≥ t/2 and c₂ > log r₀.
  - So the maximum is at most ((3t/2)⁴/8)(c₂ + log(2/t)) = (81/128)t⁴(c₂ + log(2/t)).
- (c) For t ≤ 1, c₂ + log(2/t) = (c₂ + log 2) + log(1/t) ≤ (c₂ + log 2)(1 + log(1/t)). ∎

**Use in round 5 (T6)** [P].
- There t = t_p = d_aX_i, with 1 ≤ X_i ≤ ν and νd_a ≤ D ≤ 1.
- Then t_p⁴ ≤ ν⁴d_a⁴, log(1/t_p) ≤ log(1/d_a) and (2/t_p)^j ≤ (2/d_a)^j.
- So |ρ^{(j)}(t_p)|/j! ≤ C_Tν⁴d_a⁴(1 + log(1/d_a))(2/d_a)^j. This is the bound of (T6) with C = C_Tν⁴.
- For t_p < 0, use k(z) = k(−z), as round 3 K2 does.

**Use in round 4 Lemma 3.3** [P]. That lemma needs ρ(x) = O(x⁴ log(1/x)) and ρ′(x) = O(x³ log(1/x)) at small real x. Item 3, and Corollary 8.1 (b) with j = 1, give both with explicit constants. For instance |ρ′(t)| ≤ (81/64)t³(c₂ + log(2/t)) for 0 < t ≤ 4√2/3.

## 9. Numerical check [N]

**Files.**
- Script: `round5/k_sector_check.py`.
- Output: `round5/k_sector_check.out`.
- Run as `nice -n 10 timeout 600 python3 -I k_sector_check.py > k_sector_check.out`. It took 101 s with mpmath 1.4.1.
- mpmath's `besselk` serves only as an independent reference in this check. The proof does not use it.

**(a) The representation** (output §0).
- √π/Γ(3/2) = 2 and ∫(1 + τ²)^{−3/2} dτ = 2.
- The Fourier definition was computed by plain quadrature up to the first zero of cos(xτ), with quadosc beyond. It agrees with 2F(x²/4) at x = 0.01, 0.3, 1 and 2.5 to a relative difference of at most 4.7·10⁻²⁹, at 30 digits.

**(b) Lemma G** (output §1).
- ∫₀^∞ e^{−r} log r dr = −0.5772156649015328606065120900824024310422. It equals −γ_E, with difference 0 at 40 digits.
- J_n = −H_{n+1}/(n+1) holds exactly at n = 0, 1, 5 and 20.
- (n/(n+1))(log n − H_{n+1}) + γ_E = −9.2·10⁻⁴, −9.2·10⁻⁷ and −9.2·10⁻¹⁰ at n = 10³, 10⁶ and 10⁹.

**(c) The identities of §4** (output §3).
- The points are w = 0.01e^{0.3i}, 0.3e^{−i}, 1.5e^{1.2i} and 2e^{1.5i}. F, G, H and L were computed by quadrature, and F′ and G′ by `mp.diff` of those quadratures.
- |F′ + G|, |G′ + H|, |H − F/w| and |G − (2L − F log w)| are all at most 1.3·10⁻²⁹, at 30 digits.
- L(0) + γ_E = 0.
- |S(w)| = 0.056, 1.0·10⁻³ and 1.5·10⁻⁵ at |w| = 10⁻², 10⁻⁴ and 10⁻⁶ (arg w = 1.3). It tends to 0, as step 1 of Proposition 6.1 says.

**(d) The integral at complex points** (output §2).
- k(z) = 2∫₀^∞ e^{−r−z²/(4r)} dr was computed by quadrature on the real r-axis and compared with 2zK₁(z) from `besselk`.
- The grid was |z| ∈ {10⁻⁴, 10⁻², 0.1, 0.5, 1, 2, 2√2} and arg z ∈ {0, π/12, ±π/6, π/5, ±π/4}, 49 points in all.
- The maximum relative difference is 2.05·10⁻⁴¹, at 40 digits.
- On the rays arg z = ±π/4 we have Re w = 0. There the part r < |w|/4 was computed by quadosc after the substitution r = 1/v.

**(e) The bounds on the closed sector-disc** (output §4).
- The grid had 160 log-spaced radii in [10⁻⁶, 2√2] and 41 angles in [−π/4, π/4], 6560 points in all. Reference values come from `besselk` at 60 digits.

| bound | max of \|lhs\|/rhs | attained at |
|---|---|---|
| (B1) | 0.930088 | \|z\| = 10⁻⁶, arg z = −π/4 |
| (B2) | 0.932223 | same |
| (B3) | 0.933242 | same |
| item 3, first form | 0.933242 | same |
| item 3, (K) form | 0.192255, against C_ρ = 0.309208 | \|z\| = 1.012, arg z = −π/4 |

- The first four maxima sit at the smallest radius. The log coefficient of each bound is sharp, so each ratio tends to 1 from below as w → 0.
- The consistency check ρ(z) = 2R(z²/4) holds to 1.3·10⁻⁶⁰.

**(f) The leading term** (output §4b).
- Along arg z = 0, π/6 and π/4, ρ(z)/((z⁴/8)(log z + κ − 3/4)) tends to 1. For example it is 1.0000045 at |z| = 10⁻² on the real axis.
- This leading term is [N] only. It is not proved here.
- It is consistent with round 4 `check_kernel.out`, which gives ρ/(x⁴ log(1/x)) between −0.268 and −0.137 for x ≤ 0.3. The leading term gives −0.267 at x = 0.3 and −0.137 at x = 10⁻⁶.

**(g) The Cauchy estimates** (output §5).
- Taylor coefficients of ρ at t were computed by the trapezoidal rule on circles of radius t/4 and t/3, with 128 nodes. The two circles agree to a relative 1.1·10⁻³¹ or better.
- The points were t ∈ {10⁻⁴, 10⁻³, 10⁻², 0.05, 0.1, 0.3, 0.6, 1, 1.5, 1.8856}, with j ≤ 16.
- The maximum of |ρ^{(j)}(t)/j!| / ((81/128)t⁴(c₂ + log(2/t))(2/t)^j) is 0.330, at t = 10⁻⁴ and j = 1.

## 10. What changes in rounds 4 and 5

- **(K) is now [P].** It follows from the Lean subordination formula, with Ω₀ = {|arg z| < π/4, 0 < |z| ≤ 2√2} and C_ρ = 5/32 + 1/(16e) + (3/16) log 2 = 0.30921. The bound holds on the closed sector as well.
- **Lemma C.** Its parts (T5) and (T6) use (K) in two forms only. (T5) needs item 3 at real arguments, through the majorant m. (T6) needs Corollary 8.1 on the discs |z − t_p| ≤ t_p/2, with C = C_Tν⁴. Both are now explicit.
- **Round 4 Lemma 3.3** needs the same expansion on the real line, together with ρ′. Item 3 and Corollary 8.1 with j = 1 cover both.
- **The [M] list of round 5.**
  - "(K) on the complex sector-disc" and "the DLMF expansion of xK₁(x)" can be removed, as far as (K) is concerned.
  - The identity k = 2|x|K₁(|x|) is no longer used in the proof of (K).
  - Krawczyk's theorem and Sylvester's criterion are untouched.
  - Round 4's `kser.py`, through `s3lib.py`, still computes k from the DLMF series for the [N] ball enclosures. This note does not change that. The certification scripts `round4/certify_s3.py`, `round4/certify_s3_star.py` and `round5/certify_blocks.py` do not import `kser.py` (checked by grep).
- **Not covered.** No expansion of k_{5/2} or k_{7/2} is proved here.

## 11. Files

- `round5/k_sector.md`: this note.
- `round5/k_sector_check.py`: the numerical check.
- `round5/k_sector_check.out`: its output.

