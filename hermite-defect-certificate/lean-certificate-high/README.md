# Stage 0 for 5 < s ≤ 9: Lean-form certificates for B1 and the higher-jet bound

This directory holds the exact data from which Lean proofs of two hypotheses of
`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairsHigh.lean` (checkout 42b57ac8) can be built at
every Sobolev order 5 < s ≤ 9:
- `LineCapHermiteDefect` (`Sec4b_LineCapPairs.lean:111`), the bound on the Hermite defect (B1);
- `LineCapHigherJetBound` (`Sec4b_LineCapPairsHigh.lean:115`), the bound on the higher jets at the
  midpoint.

It is Stage 0 of `plan.md`, carried out for the cap sizes m = 3 and m = 4 in the style of
`../lean-certificate/` (3 < s ≤ 5). Nothing here touches a repository.

There are three certificates:
- `cert_m3.json` (m = 3, 5 < s ≤ 7) and `cert_m4.json` (m = 4, 7 < s ≤ 9). They have 15 and 12
  dyadic intervals in δ = s/2 − m, and certify both hypotheses on each interval (§4).
  - m = 4 uses only the constants of `../lean-certificate`: π, Γ(1/16), Γ(1/8), Γ(1/4), nested square roots of
    2, and 16th roots of 2 and 3. Its degree is K = 8, except K = 10 on the bottom interval.
  - m = 3 uses the same constants for s ≥ 81/16, with K = 8 for s ≥ 41/8 and K = 12 on
    [81/16, 41/8]. The bottom range (5, 81/16] = (5, 5.0625] needs more: K = 16 to 32, and also
    Γ(1/32), Γ(1/64), Γ(1/128), sin(π/64), sin(π/128), sin(π/256) and 128th roots of 2 and 3. §6
    explains why.
- `cert_hj_exact.json` certifies `LineCapHigherJetBound` alone, with one interval per cap size.
  There every form is an exact rational: there are no Γ, π, trigonometric or root constants (§5).

All three are checked in exact rational arithmetic from the stored data alone, by `verify_high.py`
and `verify_hj_exact.py`. Both print `ALL CHECKS PASSED` (`verify_high.log`, `verify_hj_exact.log`).

Summary of the constants for Lean, uniform over each range (per-interval values are in §4):

| range | `LineCapHermiteDefect`: c, η₀ | `LineCapHigherJetBound`: C, η₀ (fine grid) | `LineCapHigherJetBound`: C, η₀ (exact) |
|---|---|---|---|
| 5 < s ≤ 7 (m = 3) | c = 473/500000 = 0.000946, η₀ = 23/512 | C = 0.033457, η₀ = 23/512 | C = 1.00725, η₀ = 1 |
| 7 < s ≤ 9 (m = 4) | c = 223/200000 = 0.001115, η₀ = 23/512 | C = 0.036348, η₀ = 23/512 | C = 1.231913, η₀ = 1 |

Away from the bottom intervals the constants are larger. For example, c ≥ 0.0036 for
s ∈ [41/8, 7] and c ≥ 0.0027 for s ∈ [113/16, 9].

Markers: **[C]** checked against the Lean source at 42b57ac8, with file and line; **[M]** a fact
supplied from memory and not checked here; **[P]** taken from the published certificate
(`../README.md`), where it is proved or marked.

## 1. What is certified

### 1.1 The Lean statements [C]

`LineCapHermiteDefect a hα hs χ x` (`Sec4b_LineCapPairs.lean:111`) is the following statement.
- There exist c and η₀ with 0 < c and 0 < η₀ such that the following holds.
- Take zeros z ≠ z′ of the same angular type, at ordinates γ and γ′, both of order at least
  ⌈(s − 1)/2⌉. Assume z′ is nearest to z (|γ′ − γ| ≤ |w − γ| for every other zero w of the type)
  and |γ′ − γ| ≤ 2η₀. Let m₀, m₁ : Fin(jetCount z) have values 0 and 1, and put
  m = (γ + γ′)/2. Then
  - c·|γ′ − γ| ≤ ‖(m − γ)F₀(m) + i·F₁(m)‖, and
  - ‖F₀(m)‖ ≤ c⁻¹.

`LineCapHigherJetBound a hα hs χ x` (`Sec4b_LineCapPairsHigh.lean:115`) has the same hypotheses on
z, z′ and |γ′ − γ| ≤ 2η₀. It asks for C and η₀ with 0 < η₀ (C is not required to be positive) such
that for every k : Fin(jetCount z) with 2 ≤ k:

  ‖(−i)^k F_k(m)‖ ≤ C·|γ′ − γ|^k.

Here F_k is the transform of the lift of the basis vector of the jet (z, k).

Other facts used:
- **Width zero (U1 of `review.md`).** Both definitions take any α ≥ 0, but this certificate proves them
  at α = 0 only.
  - The reduction below, jetCount z = c_s, is the boundary case of `spectralStripMultiplicity`. At
    α > 0 a zero with b = 0 is interior and keeps all its jets.
  - Every use of the two hypotheses is at α = 0: `lineCap_multiplePair_spacing_high`
    (`Sec4b_LineCapPairsHigh.lean:2046`, with `hline : α = 0`) and section `Core` (`:949`) [review].
- **Finite orders (U2 of `review.md`).** jetCount uses `(order).untop₀.toNat`, and `untop₀ ⊤ = 0` [M].
  - If order(z′) = ⊤, the premise c_s ≤ order(z′) holds, but z′ keeps no jets, and the model's
    "zero m-jets at 2" fails.
  - So the Lean proof needs `meromorphicOrderAt (continuedCompletedHeckeL χ) s ≠ ⊤`. This is proved
    only as a `have` inside the private theorem `introTrace_divisor_pos_iff_order_pos`
    (`Ch01_Introduction/Sec4.lean:11575`, theorem at `:11572`) [C], and will have to be extracted.
  - For z itself, order ⊤ only makes the conclusion vacuous.
- **Cap size.** c_s = ⌈(s − 1)/2⌉ is 3 on (5, 7] and 4 on (7, 9]. When both zeros have order at
  least c_s, jetCount z = c_s, so the higher jets are k = 2 (m = 3) and k = 2, 3 (m = 4).
  - At width 0 a zero has b = 0 = α, so `spectralStripMultiplicity` (`Ch10_TraceSpectral/Sec2.lean:2090`)
    takes its boundary case.
  - That case is `spectralBoundaryMultiplicity s N = min N ⌈(s − 1)/2⌉` (`Sec2.lean:733`) [C].
- **Regularity.** `sobM s = ⌊s/2⌋₊` (`Sec4b_LineSobSufficient.lean:63`) [C], and
  `FracAdmissible m δ ψ` asks for `ContDiff ℝ m ψ`, derivatives of order ≤ m in L¹ ∩ L², and finite
  `fracEnergy` (`RiemannMasullo/ForMathlib/Analysis/Fourier/FracEnergy.lean:79`) [C]. So the test profiles and
  walls competitors must be:
  - C² for 5 < s < 6
  - C³ for 6 ≤ s < 8
  - C⁴ for 8 ≤ s ≤ 9.

### 1.2 The 1-D model [P]

Write m = c_s and δ = s/2 − m ∈ (−1/2, 1/2]. After the rescaling of the published README §2, with
γ = 0, γ′ = 2, half-gap η = |γ′ − γ|/2 and weight (η² + τ²)^{m+δ}:
- **The interpolants.** g has jets (1, −1, 0, …, 0) at 0, g₀ has jets e₀ and g_k has jets e_k.
  Each has zero m-jets at 2 and zero kept jets at every other zero, and all other zeros lie in
  (−∞, −2] ∪ [2, ∞).
- **The Lean quantities.** Δ = (m − γ)F₀(m) + iF₁(m) = η·g(1), ‖F₀(m)‖ = |g₀(1)| and
  ‖(−i)^k F_k(m)‖ = η^k|g_k(1)|.

### 1.3 What each row of §4 gives

For every s in the row's covered range (column "covers", with the regularity of §1.1), every
configuration of zeros, and every cap pair with half-gap 0 < η ≤ η₀:

  g(1) ≥ LBη,   |g₀(1)| ≤ F0η,   |g_k(1)| ≤ Gkη.

Hence:
- **`LineCapHermiteDefect`** holds at s with η₀ and c = min(LBη/2, 1/F0η), rounded down. This is
  because |Δ| = η g(1) ≥ (LBη/2)|γ′ − γ| and ‖F₀(m)‖ ≤ F0η ≤ 1/c.
- **`LineCapHigherJetBound`** holds at s with η₀ and C = max_k C_k, where C_k ≥ Gkη/2^k. This is
  because η^k|g_k(1)| ≤ (Gkη/2^k)|γ′ − γ|^k.

The η → 0 columns (LB0, F0_0, Gk_0) are the scale-free values, reported for comparison.

## 2. The argument, and the role of every number

Steps 2.2 to 2.4 and 2.7 to 2.8 are those of the published certificate (its §3.1 to §3.6), for
general m. Steps 2.5, 2.6, 2.8 (second half) and 2.9 are new relative to `../lean-certificate`.

**2.1 Data per interval.** Each interval stores the following.
- m, the δ-interval [δ_a, δ_b], the degree K and the basis kind:
  - FULL: χ and the competitors may jump, so the profiles are C^{m−1};
  - CONT: they are continuous, so the profiles are C^m.
- Ψ = ψ_m + p on (0, 2), zero elsewhere. Here ψ_m = k_m − Proj_{deg<m} k_m with
  k_m = (1 − t)₊^{m−1}/(m − 1)!, and p is a polynomial of degree < m (`p` in the json). Constraints:
  - `cont`: Ψ(0+) = Ψ(2−) = 0. It is needed when δ_a ≤ −1/2, since Ψ is paired at the order
    −δ_a ≥ 1/2.
  - `mean0`: ∫Ψ = 0. It is needed when δ_b ≥ 1/2.
  - free otherwise.
- χ, f (data (1, −1, 0, …)), f00 (data e₀) and f_k (data e_k, 2 ≤ k < m). Each is a piecewise
  polynomial on [−2, 0], [0, 1], [1, 2] of degree ≤ K with exact rational coefficients.
  - They are combinations of the published bases (`b1_cert_m.Cap`: Legendre pieces, the jump-free
    basis and the order-2m Hermite walls pieces).
  - The weights are multiples of 2⁻²⁰, and the free shift parameters are multiples of 2⁻¹⁶.
- A rational t > 0 (the AM-GM weight of 2.5).

**2.2 Midpoint identity.** For every G with jets d (orders < m) at 0 and zero jets of orders < m
at 2:

  G(1) = const(d) + ⟨Ψ, G^{(m)}⟩_{L²(0,2)},

where:
- const(d) = Σ_{i<m} d_i/i! − L(q, d)
- q = Ψ − k_m on (0, 2), which must be one polynomial of degree < m (checked)
- L(q, d) = −Σ_{i<m} (−1)^i q^{(i)}(0) d_{m−1−i}.

This is Taylor's formula plus m integrations by parts [P §3.1]. The verifiers recompute const(d) for
the data of g, g₀ and g_k from Ψ, and check the identity exactly on random polynomials with those
jets.

**2.3 Orthogonality.** χ is L²-orthogonal to 1, t, …, t^{m−1} on [−2, 0] and on [0, 2] separately.
So its m-fold primitive X has support in [−2, 2] and vanishes with its first m − 1 derivatives at
−2, 0 and 2 (checked). X is an admissible variation in every configuration. Hence
⟨χ, G^{(m)}⟩_W = 0 with W(τ) = (η² + τ²)^{m+δ}/τ^{2m} [P §3.2].

**2.4 Walls competitors.** The m-fold primitives of f, f00 and f_k have support in [−2, 2] and the
right jets at 0 (checked). So the minimal interpolants satisfy ‖g^{(m)}‖_W ≤ ‖f‖_W, and likewise
for g₀ and g_k [P §3.3].

**2.5 Cauchy-Schwarz with an AM-GM split (new).** Put D_η² = ‖Ψ − Wχ‖²_{W⁻¹}. Then for every t > 0:
- g(1) ≥ const(dat) − D_η N_η ≥ const(dat) − ½(t D_η² + N_η²/t),
- |g₀(1)| ≤ |const(e₀)| + D_η N0_η,
- |g_k(1)| ≤ |const(e_k)| + D_η N_k,η.

The AM-GM form is better than the product of the two endpoint maxima used in `../lean-certificate`.
t·D² + N²/t is convex in δ, so one endpoint maximum bounds it. The product of maxima loses when D²
and N² peak at different endpoints, which is the usual case.

**2.6 Comparison with the scale-free model.** Take 0 < η ≤ 1, δ ∈ [−1, 1] and σ = m + δ ≥ 2. Then:
- P_η ≤ Q(Ψ, −δ), since (η² + τ²)^σ ≥ |τ|^{2σ}.
- For u = χ, f, f00, f_k: (2π)⁻¹∫|û|²W ≤ Q(u, δ) + E(u), with E(u) ≤ Ec·η²·W_u and
  Ec ≥ σ_max·2^{σ_max − 2}, where σ_max = m + min(δ_b, 1/2).

Derivation:
- (η² + τ²)^σ − |τ|^{2σ} ≤ σ η² (η² + τ²)^{σ−1}, by the mean value theorem.
- (η² + τ²)^{σ−1} ≤ 2^{σ−2}(|τ|^{2σ−2} + η^{2σ−2}), by convexity, since σ − 1 ≥ 1.
- Divide by τ^{2m} and use η^{2σ−2} ≤ 1.
- The result is E(u) ≤ σ 2^{σ−2} η² (2π)⁻¹∫|û|²(|τ|^{2δ−2} + τ^{−2m}).

Two exact bounds of |τ|^{2δ−2} are used, and the smaller weight is stored with its mode (`gap_mode`):
- **mode Q:** |τ|^{2δ−2} ≤ τ⁻⁴ + |τ|^{2δ}, giving W_u = ‖U₂‖² + Q̄_u + ‖U_m‖². Here Q̄_u is the
  larger endpoint claim of Q(u, ·), which is valid by convexity.
- **mode H:** |τ|^{2δ−2} ≤ τ⁻⁴ + τ⁻² + max(δ_b, 0), by convexity in the exponent. This gives
  W_u = ‖U₂‖² + ‖U₁‖² + max(δ_b, 0)‖u‖² + ‖U_m‖².

U_j is the j-fold primitive of u. (2π)⁻¹∫|û|²τ^{−2j} = ‖U_j‖², and all these L² norms are exact
rationals. Every interval uses mode H, which is much smaller than Q for the oscillating χ.
`../lean-certificate` used τ⁻⁴ + 1 (weight 2‖U₂‖² + ‖u‖² at m = 2). Compared with mode Q alone, mode H raises
η₀ by factors 2.4 to 5.8 for m = 4 (from 19/1024 to 23/512 on the bottom interval).

**Why Ec is capped at δ ≤ 1/2 (U4 of `review.md`).** σ_max = m + min(δ_b, 1/2) is enough only because
the finite-gap bound is applied only at the actual orders, s ≤ 2m + 1, that is δ ≤ 1/2.
- On the two top straddles (δ_b = 17/32) the forms are evaluated at δ = 17/32, for the convexity of
  2.7 only. The finite-gap bound is never used there.
- `verify_high.py` respects this through its coverage range (2m − 1, 2m + 1]. Stage A must restrict
  in the same way: its proposition is stated for s ≤ 2m + 1.
- The same holds for `cert_hj_exact.json` (§5).

At η ≤ η₀ the bounds of 2.5 become:
- for g: const − ½(C̄ + Ec η₀² (t W_χ + W_f/t)) ≥ LBη, where C̄ = max_x (t D2(x) + N(x)/t);
- for g₀: (D̄ + Ec η₀² W_χ)(N̄0 + Ec η₀² W_f00) ≤ (F0η − |const₀|)²;
- for g_k: the same with N̄_k and W_{f_k}.

**2.7 Convexity in δ** [P §3.6]. With the data fixed, D²(δ) = Q(Ψ, −δ) − 2B + Q(χ, δ) is convex, and
the N² are log-convex, hence convex. B = ⟨Ψ, χ⟩ is an exact rational. So each quantity is at most
its larger endpoint value. The endpoint values are the forms at x = δ_a and δ_b:
- P(x) = Q(Ψ, −x), with K_Ψ = m − 1
- R(x) = Q(χ, x)
- N(x), N0(x) and Nk(x).

**2.8 Closed forms (Lemma C.1 [P §3.5]) and correlated Γ evaluation (new).**
Q(u, s) = c(b) Σ_{d∈{1,2,3,4}} R_d d^q, where:
- b = 2K + 2 − 2s and q = b − 1
- c(b) = 1/(2Γ(b) cos(πb/2))
- R_d is an exact rational (lfcore's `bracket`, with the checks (H), (L) and deg ≤ K).

The json stores, for each form:
- b, q, b₀, the Γ shift n and ∏(b₀ + i)
- the reduction cos(πb/2) = ±cos(π/2^i) or ±sin(π/2^i)
- the brackets R_d
- the enclosure, and the claimed upper bound (16 decimals).

The forms are written as A·g^e, where g = Γ(2^{−i}) is the primary Γ value and A uses only
elementary constants:
- e = −1 when b₀ = 2^{−i};
- e = +1 when b₀ = 1 − 2^{−i}, through the reflection formula;
- e = 0 when b₀ ∈ {1/2, 1}.

P(x) and R(x) carry the same g with opposite exponents, because b_P + b_R is an integer. So
P + R − 2B = A_P/g + A_R g − 2B is convex in g, and the verifier bounds it by its values at the two
ends of g's interval (stored as `D2`).

Effect: modest. D² is about 15 to 20% of P, so the dependency loss of an independent evaluation is
small. Over bounding P and R separately, the correlated bound raises LB0 by 0.00007 to 0.00051 (at
most 3.1%) on the intervals with K ≤ 12, and by 0.00001 to 0.00051 on all rows
(`stage0_high_review/check_claims.out`). The exact LB0 is within 2·10⁻⁴ of the ball-arithmetic value with
exact Γ values, on every interval and every K tried (`make_cert_m*.log`, "arb").

**2.9 Choice of the coefficients (new, not part of the check).** The choice is made in floating
point (`opt_high.py`), on top of the published `b1_cert_m.Cap`, used unchanged.
- χ and the competitors come from the minimax mix λG(δ_a) + (1 − λ)G(δ_b) of the endpoint Gram
  matrices, with λ on a grid. This is the dual of minimising the larger endpoint value.
- p (in the constraint space) and t are chosen by Nelder-Mead on the exact objective of 2.5.

This replaces the single optimisation point of `../lean-certificate`. The shift p is the full polynomial of
degree < m, subject only to the constraints; the published code moves it along one or two
directions. Together these give the m = 4 top straddle [15/32, 17/32] LB0 = 0.0179 at K = 8. The
published certificate had −0.0016 at K = 12 on [0.49, 0.52] and needed K = 16 there. With p optimised
but the single-point choice and the product of maxima, the same straddle gives 0.0097 at K = 8
(`explore/survey_m4_K8.out`).

**2.10 What `verify_high.py` checks exactly, per interval.** Floating point is used only in
"stored enclosure" (agreement of the stored decimal strings with the recomputation, to 10⁻¹²).
- **Shape and coverage.**
  - δ_a < δ_b, δ ∈ [−1, 1] and σ − 1 ≥ 1.
  - The s-range is computed from δ (the stored `s` is not trusted).
- **Ψ.** Ψ − k_m is one polynomial of degree < m on (0, 2), supported in [0, 2]. The stored p
  equals Ψ − ψ_m. The constraints Ψ satisfies are computed from Ψ (`cont`: Ψ(0+) = Ψ(2−) = 0;
  `mean0`: ∫Ψ = 0). The stored, imposed ones must be among them, `cont` must hold when δ_a ≤ −1/2
  and `mean0` when δ_b ≥ 1/2, and the printed Ψ column is the computed set (review F3).
- **χ, the competitors and the profiles.**
  - χ is orthogonal to the polynomials of degree < m on each half.
  - Degrees are ≤ K.
  - The m-fold primitives have support in [−2, 2], with the right jets at 0. The stored ‖U₁‖²,
    ‖U₂‖², ‖u‖² and ‖U_m‖² are recomputed.
  - The regularity class is computed from the jumps of the data. It must match the label and the
    `profiles` field.
- **Forms.** For every form:
  - the bracket is recomputed and equals the stored one;
  - every stored metadata field is recomputed, including b, q, b₀, n, ∏, cos, the Γ factor and the
    enclosure;
  - the enclosure is positive and below the claim;
  - at order 0 the enclosure is one rational equal to ‖u‖².
- **The bound.**
  - B, the correlated D2 claims, C̄ and the constants const(d).
  - The midpoint identity on random polynomials.
  - LB0 > 0 and the η → 0 bounds of g₀ and g_k.
  - Ec ≥ σ_max 2^{σ_max−2}, with 2^{δ_b} bounded through the square-root chain.
  - 0 < η₀ ≤ 1, the finite-gap weights and their modes, and LBη, F0η and Gkη.
  - 0 < c ≤ LBη/2 and c·F0η ≤ 1, and C_k·2^k ≥ Gkη.
- **Coverage of the range.** Every s in (2m − 1, 2m + 1] lies in an interval whose profiles have
  the class that sobM s needs. FULL intervals count only for s < 2m.
- **Constants.** Every constant is re-checked by its defining inequality (§3). The Bohr-Mollerup
  index must be n = 256, since the checks use 256^x and 257^x (review F1).
- **Printed tables.** They show the certified values at 6 decimals, rounded down for lower bounds,
  η₀ and c and up for upper bounds and C; `covers` is computed from δ and the regularity class
  (review F4).

`verify_hj_exact.py` requires exactly one interval for each of m = 3 and m = 4 (review F2), and that
Ψ is continuous with mean zero.

`mutate_test.py` applies 32 mutations. Each one must be rejected, and all 32 are (`mutate_test.out`).
- **`cert_m4.json` (19).**
  - a χ, f or Ψ coefficient
  - the kind or profile label
  - a dropped interval
  - LB0, a claim, a D2 claim, η₀, c or C
  - a Γ bound, a root bound or a bracket entry
  - a reversed interval
  - Ec and the gap mode
  - the Bohr-Mollerup index (F1).
- **`cert_m3.json` (7).** The constraint label of a free row (F3), the bottom Ψ made discontinuous,
  the K = 32 χ coefficient, Γ(1/128), the 128th root of 2, the bottom interval dropped and the K
  field.
- **`cert_hj_exact.json` (6).** The m = 4 interval dropped, m = 3 twice (F2), Ψ discontinuous, Ec,
  an η₀ = 2 row, and C.

The referee's `mutate_more.py` (31 mutations and a control) was re-run verbatim against copies of the
current files in `referee_mutate_more/`: 32 of 32 (`mutate_more.out`). All 31 mutations are
rejected, including the three that the original verifiers accepted (n = 260 with a regenerated
certificate, the m = 4 interval dropped or duplicated in the exact certificate, and a false Ψ label).
The control, the same regeneration with the true constants, still passes.

## 3. The constants

Each constant is a rational interval obtained by steps a Lean proof can take. `verify_high.py`
re-checks each one by its defining inequality.

| constant | how | source in Lean [M] |
|---|---|---|
| π | [3.141592, 3.141593] | `Real.pi_gt_d6`, `Real.pi_lt_d6` |
| d^{2^{−i}}, d = 2, 3, 257 | nested square roots, lo_i² ≤ lo_{i−1}, hi_i² ≥ hi_{i−1}; 50 digits (m = 3), 30 digits (m = 4) | squares |
| sqrtTwoAddSeries 0 n | √(2 + previous), squares | `Real.sqrtTwoAddSeries` |
| cos(π/2^{n+1}) | sqrtTwoAddSeries 0 n / 2 | `Real.cos_pi_over_two_pow` |
| sin(π/2^{n+2}) | √(2 − sqrtTwoAddSeries 0 n)/2 | `Real.sin_pi_over_two_pow_succ` |
| √π = Γ(1/2) | squares | `Real.Gamma_one_half_eq` |
| Γ(2^{−i}) | Bohr-Mollerup at n = 256: lo ≤ 256^x·n!/∏_{k≤n}(x + k), hi ≥ 257^x·n!/∏. Here 256^x = 2^{8x} (exact for i ≤ 3, else a root of 2 from the chain), and 257^x comes from the chain of 257 | `Real.BohrMollerup.ge_logGammaSeq`, `le_logGammaSeq`, `Real.convexOn_log_Gamma`; the two generic sandwich lemmas are in `ProbeGamma.lean` (it proves a looser Γ(1/4) interval than the tabulated one, see `../lean-certificate/review.md` F4) |
| Γ(1 − 2^{−i}) | π/(sin(π2^{−i})Γ(2^{−i})) | `Real.Gamma_mul_Gamma_one_sub` |
| 2^q, 3^q, q ∈ (1/2^J)ℤ | product of chain elements along the binary digits of q | |

Relative widths: Γ(1/4) 9.7e-4, Γ(1/8) 4.9e-4, Γ(1/16) 2.4e-4, Γ(1/32) 1.2e-4, Γ(1/64) 6.1e-5,
Γ(1/128) 3.0e-5. The square-root chains are exact to 10^{−30} or better. The sines derived from them
are wider, for example sin(π/32) at relative 2·10⁻²⁹ for m = 4 (30-digit chains). The sums Σ R_d d^q cancel
by factors up to 1.7·10²⁰ at K = 32 (`cancellation` in the json), which is why the chains carry 50
digits there.

Which constants each interval uses (`constants_used.out`). The trigonometric column lists both the
reductions of cos(πb/2) and the sines sin(π2^{−i}) that the reflection formula needs for every
Γ(1 − 2^{−i}) (review, minor points). Note sin(π/4) = cos(π/4) = √2/2. π enters through every
reflection and through √π = Γ(1/2).

| cap size | δ-intervals | Γ values (with reflections) | trigonometric values | roots of 2, 3 |
|---|---|---|---|---|
| m = 3, 4 | [−7/16, −3/8] and [3/8, 7/16] | Γ(1/8), Γ(1/4) | sin(π/4), sin(π/8), sin(π/16) | 8th |
| m = 3, 4 | [−3/8, −1/4] and [1/4, 3/8] | Γ(1/4), Γ(1/2) | cos(π/4), sin(π/4), sin(π/8) | 4th |
| m = 3, 4 | [−1/4, −1/8] and [1/8, 1/4] | Γ(1/4), Γ(1/2) | cos(π/4), cos(π/8), sin(π/4) | 4th |
| m = 3, 4 | [−1/8, 0] and [0, 1/8] | Γ(1/4), Γ(1) | cos(π/8), sin(π/4) | 4th |
| m = 3, 4 | [7/16, 15/32] | Γ(1/16), Γ(1/8) | sin(π/8), sin(π/16), sin(π/32) | 16th |
| m = 3, 4 | [15/32, 17/32] | Γ(1/16) | sin(π/16), sin(π/32) | 16th |
| m = 4 | [−17/32, −15/32] | Γ(1/16) | sin(π/16), sin(π/32) | 16th |
| m = 3, 4 | [−15/32, −7/16] | Γ(1/16), Γ(1/8) | sin(π/8), sin(π/16), sin(π/32) | 16th |
| m = 3 | [−31/64, −15/32] | Γ(1/32), Γ(1/16) | sin(π/16), sin(π/32), sin(π/64) | 32nd |
| m = 3 | [−63/128, −31/64] | Γ(1/64), Γ(1/32) | sin(π/32), sin(π/64), sin(π/128) | 64th |
| m = 3 | [−127/256, −63/128] | Γ(1/128), Γ(1/64) | sin(π/64), sin(π/128), sin(π/256) | 128th |
| m = 3 | [−9/16, −127/256] | Γ(1/128), Γ(1/8) | sin(π/8), sin(π/16), sin(π/128), sin(π/256) | 128th |

All endpoints are of the form n/2 ± 2^{−j} or n/4, so that only Γ at reciprocals of powers of 2 occurs.
Γ(3/8) would allow more endpoints. It is just as cheap by Bohr-Mollerup (256^{3/8} = 8), but it
needs cos(3π/16) and was not needed.

## 4. Results (the finite-gap tables)

The tables are printed by `verify_high.py` and copied from `verify_high.log`. Every value is the
certified one at 6 decimals, rounded down for lower bounds, η₀ and c, and up for upper bounds and C.
- **covers** is the part of (2m − 1, 2m + 1] that the row certifies, computed from δ and the
  regularity class. Rows with C^{m−1} profiles certify only s < 2m; s = 2m is certified by the next
  row.
- **Ψ** lists the constraints Ψ satisfies, computed from Ψ. Every m = 3 row has mean zero, and the
  bottom m = 3 row is also continuous. Only the bottom rows (`cont`) and the top rows (`mean0`) need
  them.

### 4.1 m = 3, 5 < s ≤ 7 (`cert_m3.json`)

| s-interval | covers | K | profiles | Ψ | g(1) ≥ (η → 0) | \|g₀(1)\| ≤ (η → 0) | η₀ | g(1) ≥ (η ≤ η₀) | \|g₀(1)\| ≤ (η ≤ η₀) | c | \|g₂(1)\| ≤ (η ≤ η₀) | C₂ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [39/8, 641/128] | (5, 641/128] | 32 | C² | cont, mean0 | 0.003652 | 0.654802 | 23/512 | 0.001892 | 0.656020 | 0.000946 | 0.038074 | 0.009519 |
| [641/128, 321/64] | all | 24 | C² | mean0 | 0.004963 | 0.648997 | 27/512 | 0.002535 | 0.650681 | 0.001267 | 0.039443 | 0.009861 |
| [321/64, 161/32] | all | 24 | C² | mean0 | 0.007043 | 0.648002 | 65/1024 | 0.003547 | 0.650425 | 0.001773 | 0.041054 | 0.010264 |
| [161/32, 81/16] | all | 16 | C² | mean0 | 0.006474 | 0.649819 | 63/1024 | 0.003281 | 0.652039 | 0.001640 | 0.046898 | 0.011725 |
| [81/16, 41/8] | all | 12 | C² | mean0 | 0.009806 | 0.649548 | 5/64 | 0.004913 | 0.652956 | 0.002456 | 0.055098 | 0.013775 |
| [41/8, 21/4] | all | 8 | C² | mean0 | 0.014518 | 0.649923 | 103/1024 | 0.007283 | 0.654982 | 0.003641 | 0.069517 | 0.017380 |
| [21/4, 11/2] | all | 8 | C² | mean0 | 0.024636 | 0.648417 | 151/1024 | 0.012442 | 0.656929 | 0.006221 | 0.091006 | 0.022752 |
| [11/2, 23/4] | all | 8 | C² | mean0 | 0.067459 | 0.608733 | 9/32 | 0.033898 | 0.632054 | 0.016949 | 0.099882 | 0.024971 |
| [23/4, 6] | [23/4, 6) | 8 | C² | mean0 | 0.089698 | 0.586856 | 387/1024 | 0.045053 | 0.617830 | 0.022526 | 0.106027 | 0.026507 |
| [6, 25/4] | all | 8 | C³ | mean0 | 0.038934 | 0.627029 | 189/1024 | 0.019516 | 0.640747 | 0.009758 | 0.126079 | 0.031520 |
| [25/4, 13/2] | all | 8 | C³ | mean0 | 0.042882 | 0.623304 | 181/1024 | 0.021625 | 0.638297 | 0.010812 | 0.129419 | 0.032355 |
| [13/2, 27/4] | all | 8 | C³ | mean0 | 0.036616 | 0.630023 | 43/256 | 0.018468 | 0.643038 | 0.009234 | 0.133825 | 0.033457 |
| [27/4, 55/8] | all | 8 | C³ | mean0 | 0.042906 | 0.615687 | 25/128 | 0.021580 | 0.631024 | 0.010790 | 0.129152 | 0.032288 |
| [55/8, 111/16] | all | 8 | C³ | mean0 | 0.039800 | 0.613497 | 101/512 | 0.019968 | 0.627765 | 0.009984 | 0.127860 | 0.031965 |
| [111/16, 113/16] | [111/16, 7] | 8 | C³ | mean0 | 0.027767 | 0.629579 | 175/1024 | 0.013952 | 0.639544 | 0.006976 | 0.133227 | 0.033307 |

Uniform over (5, 7]:
- `LineCapHermiteDefect`: c = 473/500000 and η₀ = 23/512.
- `LineCapHigherJetBound`: C = 0.033457 and η₀ = 23/512.

### 4.2 m = 4, 7 < s ≤ 9 (`cert_m4.json`)

| s-interval | covers | K | profiles | Ψ | g(1) ≥ (η → 0) | \|g₀(1)\| ≤ (η → 0) | η₀ | g(1) ≥ (η ≤ η₀) | \|g₀(1)\| ≤ (η ≤ η₀) | c | \|g₂(1)\| ≤ (η ≤ η₀) | C₂ | \|g₃(1)\| ≤ (η ≤ η₀) | C₃ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [111/16, 113/16] | (7, 113/16] | 10 | C³ | cont | 0.004347 | 0.642271 | 23/512 | 0.002230 | 0.643749 | 0.001115 | 0.135400 | 0.033850 | 0.008369 | 0.001047 |
| [113/16, 57/8] | all | 8 | C³ | free | 0.017975 | 0.623593 | 47/512 | 0.009063 | 0.630068 | 0.004531 | 0.131509 | 0.032878 | 0.009393 | 0.001175 |
| [57/8, 29/4] | all | 8 | C³ | free | 0.024720 | 0.622632 | 117/1024 | 0.012525 | 0.631462 | 0.006262 | 0.134620 | 0.033655 | 0.011400 | 0.001425 |
| [29/4, 15/2] | all | 8 | C³ | free | 0.022483 | 0.632008 | 67/512 | 0.011242 | 0.640109 | 0.005621 | 0.142510 | 0.035628 | 0.015612 | 0.001952 |
| [15/2, 31/4] | all | 8 | C³ | free | 0.050927 | 0.599412 | 115/512 | 0.025575 | 0.616869 | 0.012787 | 0.138068 | 0.034517 | 0.017844 | 0.002231 |
| [31/4, 8] | [31/4, 8) | 8 | C³ | free | 0.065341 | 0.582245 | 159/512 | 0.032863 | 0.604334 | 0.016431 | 0.136124 | 0.034031 | 0.019488 | 0.002436 |
| [8, 33/4] | all | 8 | C⁴ | free | 0.010805 | 0.619078 | 77/1024 | 0.005505 | 0.622630 | 0.002752 | 0.145392 | 0.036348 | 0.024503 | 0.003063 |
| [33/4, 17/2] | all | 8 | C⁴ | free | 0.017399 | 0.611591 | 45/512 | 0.008797 | 0.617362 | 0.004398 | 0.144740 | 0.036185 | 0.025230 | 0.003154 |
| [17/2, 35/4] | all | 8 | C⁴ | free | 0.015593 | 0.611294 | 89/1024 | 0.007840 | 0.616521 | 0.003920 | 0.145180 | 0.036295 | 0.026100 | 0.003263 |
| [35/4, 71/8] | all | 8 | C⁴ | free | 0.028689 | 0.589059 | 123/1024 | 0.014434 | 0.598083 | 0.007217 | 0.138415 | 0.034604 | 0.024324 | 0.003041 |
| [71/8, 143/16] | all | 8 | C⁴ | free | 0.028306 | 0.584573 | 129/1024 | 0.014250 | 0.593594 | 0.007125 | 0.136657 | 0.034165 | 0.023893 | 0.002987 |
| [143/16, 145/16] | [143/16, 9] | 8 | C⁴ | mean0 | 0.017904 | 0.595999 | 27/256 | 0.009089 | 0.601650 | 0.004544 | 0.139701 | 0.034926 | 0.025136 | 0.003142 |

Uniform over (7, 9]:
- `LineCapHermiteDefect`: c = 223/200000 and η₀ = 23/512.
- `LineCapHigherJetBound`: C = 0.036348 and η₀ = 23/512.

### 4.3 Comparison with the published certificate

| quantity | published | here |
|---|---|---|
| intervals in δ | 100 per cap size | 15 (m = 3), 12 (m = 4) |
| degree | 12; 20 with localised pieces (m = 3, bottom); 16 (m = 4, top) | 8; 10 (m = 4, bottom); 12 to 32 (m = 3, bottom) |
| constants | Γ, cos and rpow at 200+ points | §3 |
| worst g(1) at η ≤ η₀ | 0.0011 (5, 7], 0.0005 (7, 9] | 0.001892 (5, 7], 0.002230 (7, 9] |
| uniform c | 0.0005 and 0.0002 | 0.000946 and 0.001115 |
| uniform η₀ | 0.0568 and 0.0333 | 23/512 = 0.0449 for both |

The higher-jet bounds are comparable to the published ones:
- the published certificate has |g₂(1)| ≤ 0.1270 (m = 3) and 0.1348 (m = 4), and |g₃(1)| ≤ 0.0234,
  each for η ≤ its own η₀;
- here the largest certified bounds are |g₂(1)| ≤ 0.133825 (m = 3) and 0.145392 (m = 4), and
  |g₃(1)| ≤ 0.026100, for η ≤ the η₀ of each row.

## 5. Higher jets with no special constants (`cert_hj_exact.json`)

`LineCapHigherJetBound` needs only some finite C, not a sign. So one δ-interval [−1, 1] per cap size
suffices. The certificate covers s ∈ (2m − 1, 2m + 1]: its finite-gap constants (Ec and the mode-H
weight below) are derived for δ ≤ 1/2 only. The η → 0 bound holds on all of δ ∈ [−1, 1], that is
s ∈ [2m − 2, 2m + 2], by convexity (review F5). Outside (2m − 1, 2m + 1] the cap size, hence jetCount,
is different anyway.
- **Exact forms.** At the orders ±1, b is an even integer, Γ(b) is a factorial and
  cos(πb/2) = ±1. So every form is a rational. `verify_hj_exact.py` checks each one twice: by the
  bracket, and directly as ‖u′‖² (order 1, u continuous) or ‖U₁‖² (order −1).
- **Constraints.** Ψ is `cont` and `mean0`. For m = 3 this fixes p = (t − 1)/16. χ and the
  competitors are continuous, so the profiles are C^m, which every s in the range allows.
- **Finite gaps.** Ec ≥ (m + 1/2)·2^{m−3/2}, checked as Ec² ≥ 2((m + 1/2)2^{m−2})², and mode H with
  max(δ, 0) ≤ 1/2.
- **Interpolation.** As in 2.7, but on [−1, 1].

Upper bounds rounded up to 6 decimals (`verify_hj_exact.log`; the json also has η₀ = 1/16):

| m | s | \|g_k(1)\| ≤ (η → 0) | η₀ | \|g_k(1)\| ≤ (η ≤ η₀) | Lean C |
|---|---|---|---|---|---|
| 3 | (5, 7] | k = 2: 3.473556 | 1 | k = 2: 4.028999 | 1.007250 |
| 3 | (5, 7] | | 1/4 | k = 2: 3.509181 | 0.877296 |
| 4 | (7, 9] | k = 2: 3.733728, k = 3: 1.354153 | 1 | k = 2: 4.927650, k = 3: 1.651819 | 1.231913 |
| 4 | (7, 9] | | 1/4 | k = 2: 3.812310, k = 3: 1.373105 | 0.953078 |

These constants are about 30 times weaker than those of §4, but the Lean proof needs only:
- exact L² norms of piecewise polynomials, their derivatives and primitives;
- Plancherel for u′ and for the primitive;
- the identity, orthogonality, walls and convexity steps.

There is no Lemma C.1 at fractional order, and no Γ, π or roots. It is the analogue of Stage A
(`../lean-certificate/cert_exact_K8.json`) for the higher jets, but it covers the whole range.

## 6. The bottom of (5, 7]: why K = 8 is not enough there, and what it costs

- **The obstacle (heuristic explanation).** At s → 5⁺ the cap size jumps from 2 to 3, and the new
  constraints g″(0) = g″(2) = 0 lose control. In H^{5/2+ε} the functional g ↦ g″(0) has norm of
  order ε^{−1/2}, so imposing it costs little. The minimisers tend to the m = 2 minimisers at s = 5,
  which have g″(0) ≠ 0. To follow them, the test functions must dip to 0 at 0 at a fine scale.
  Polynomials on the fixed mesh {−2, 0, 1, 2} do this only slowly in K (the measurements below).
- **What it forces.**
  - An interval reaching δ ≤ −1/2 must have Ψ continuous (`cont`), which leaves one free shift
    parameter instead of three.
  - Its bound is then governed by the upper endpoint (λ = 0 in the minimax). It drops by about 0.4
    per unit of δ above −1/2.
- **Measurements.** The scale-free bound LB0 (ball arithmetic) at the bottom, for the `cont`
  straddle [δ_a, −1/2 + w], FULL basis, data chosen as in 2.9. Here δ_a = −17/32, except −9/16 for
  w = 1/256; the non-dyadic column is the straddle [−501/1000, −499/1000]:

| K | w = 1/16 | w = 1/64 | w = 1/128 | w = 1/256 | w ≈ 1/1000 (non-dyadic) |
|---|---|---|---|---|---|
| 8 | −0.0270 | −0.0210 | −0.0180 | −0.0165 | −0.0154 |
| 16 | −0.0152 | −0.0085 | −0.0052 | −0.0035 | −0.0022 |
| 24 | −0.0110 | −0.0041 | −0.0006 | +0.0011 | +0.0024 |
| 32 | −0.0087 | −0.0016 | +0.0019 | +0.0037 | +0.0050 |

  Source: `explore/bottom_scan.out` (`explore/bottom_scan.py`). Mesh refinement at ±1/4
  (published `b1_cert_m3_low.py`) gains about as much as 8 more degrees. It needs roots of 5 and 7,
  so it was not used.
- **The limit.** For comparison, take the m = 2 certificate at s = 5, the limit of the m = 3 bound
  as s → 5⁺ for K → ∞. With this optimiser on [15/32, 17/32] it gives 0.0131 (K = 8) and 0.0182
  (K = 16). (`../lean-certificate` has 0.0072 at K = 8 with its optimiser.) So the m = 3 bottom is weak only
  through the slow convergence, not through a small defect. The Galerkin walls value at
  δ = −0.49 is g(1) ≈ 0.165 (`explore/bottom_scan.out`).
- **The cover chosen.** A geometric dyadic cover toward −1/2:
  - [−9/16, −127/256] `cont` at K = 32;
  - then [−127/256, −63/128] (K = 24), [−63/128, −31/64] (K = 24), [−31/64, −15/32] (K = 16) and
    [−15/32, −7/16] (K = 12), each with Ψ free.
  - The table uses the first K in the candidate list reaching a target margin (0.002, 0.004 and
    0.005; `make_cert_m3.log`).
  - The smallest even K with a positive bound is 22 on [−9/16, −127/256] (+0.0003) and 16 on
    [−127/256, −63/128] (+0.0003) (`explore/smallest_k.out`, every even K from 16 and 12 up). On the
    next three intervals K = 16, 12 and 8 give positive bounds (`make_cert_m3.log`); smaller K was
    not tried there, except K = 8 on [−15/32, −7/16].
- **Cost.** The four lowest intervals, s ∈ (5, 81/16], carry all the extra cost:
  - K = 16 to 32, about (4·33)² = 17,424 terms per bracket at K = 32;
  - Γ(1/32), Γ(1/64), Γ(1/128);
  - sin(π/64), sin(π/128), sin(π/256);
  - roots of 2 and 3 to 1/128.

  The fifth interval, [81/16, 41/8], needs K = 12 but only the constants of `../lean-certificate`.
- **What remains possible.**
  - The four lowest intervals, s ∈ (5, 81/16], cannot be certified in the Lean form at K = 8 with
    the constants of `../lean-certificate`. Every other interval of both cap sizes is at K ≤ 12 with those
    constants.
  - The bound of the `cont` interval is set by its upper endpoint, so an endpoint exactly at
    δ = −1/2 would not lower K. Such an endpoint uses the logarithmic kernel, with log 2 and log 3.
    This was not tried.

## 7. Files and how to run

| file | role | run time (4 cores shared, load 20+) |
|---|---|---|
| `lfcore.py` | verbatim copy of `../lean-certificate/lfcore.py` (md5 a7e985c2fd1081007f7d0dbe4b5de187), pinned because `../lean-certificate` is being edited | |
| `lfcore_high.py` | orders in (1/2^J)ℤ, constants of §3, closed forms | |
| `certcore.py` | identity constants, form splitting A·g^e, correlated D2 bound, primitives, finite-gap weights | |
| `opt_high.py` | floating-point choice of the data (2.9), on top of the published `b1_cert_m.py` (unchanged) | |
| `make_cert_high.py` | builds `cert_m3.json` and `cert_m4.json`, writing `make_cert_m3.log` and `make_cert_m4.log` | about 3 min and about 1 min |
| `verify_high.py` | exact verifier of both (§2.10), writing `verify_high.log` | about 10 s |
| `make_hj_exact.py`, `verify_hj_exact.py` | the exact higher-jet certificate (§5) | about 2 s each |
| `mutate_test.py` | 32 mutations of the three json files, all must be rejected, writing `mutate_test.out` | about 3 min |
| `referee_mutate_more/` | the referee's `mutate_more.py` (verbatim, md5 d6d92b6b…) with copies of the current verifiers and json in `rerun/`, writing `mutate_more.out` | about 4 min |
| `crosscheck_fourier_high.py` | every form and every D2 value by direct Fourier quadrature with the referee's `indep_fourier.py` (90 digits), writing `crosscheck_fourier_m3.out` and `crosscheck_fourier_m4_hj.out` | about 1 h each |
| `check_finite_gap_high.py` | quadrature check of the finite-gap bound of 2.6 (sanity only), writing `check_finite_gap.out` | about 25 min |
| `constants_used.py` | the constants per interval (§3), writing `constants_used.out` | |
| `explore/` | exploration, not part of the certificate (index below) | |

`explore/` (exploration with the scratch library `explore/xlib.py`, which is superseded by
`opt_high.py`):
- `bottom_scan.py` and `bottom_scan.out`: the table of §6, the m = 2 values at s = 5 and the walls
  value. This file uses `opt_high.py`.
- `survey*_m*_K*.out`: first surveys of the grid, with the single-point choice (`survey_*`) and the
  minimax and AM-GM choice (`s2_*`).
- `t7*.out` to `t10*.out`: K scans and end intervals at the bottom of (5, 7], with and without mesh
  refinement at ±1/4.
- `smallest_k.py` and `smallest_k.out`: the smallest K on the two lowest intervals (§6). This file uses
  `opt_high.py`.

Commands, run from this directory:

    python3 make_cert_high.py 3 && python3 make_cert_high.py 4 && python3 verify_high.py cert_m3.json cert_m4.json
    python3 make_hj_exact.py && python3 verify_hj_exact.py
    python3 mutate_test.py
    (cd referee_mutate_more && python3 mutate_more.py) > mutate_more.out
    python3 crosscheck_fourier_high.py cert_m3.json
    python3 crosscheck_fourier_high.py cert_m4.json cert_hj_exact.json
    python3 check_finite_gap_high.py cert_m3.json cert_m4.json

Requirements:
- The verifiers need only Python 3 with `fractions`.
- `make_*` and the cross-checks need numpy, scipy, mpmath and python-flint, as the published
  certificate does. The versions used: Python 3.13.18, python-flint 0.9.0, numpy 2.5.3,
  scipy 1.18.1, mpmath 1.4.1.
- The choice of coefficients is deterministic for these versions; with others the certificate is
  still valid, but the numbers may differ slightly.

## 8. Checks performed

- **Exact verification.** `verify_high.log` and `verify_hj_exact.log` both report ALL CHECKS PASSED.
- **Mutations.** 32 of 32 mutations are rejected (`mutate_test.out`, §2.10). The root mutation is
  rejected because it makes the stored interval empty, so the verifier stops with an error. The
  referee's 31 further mutations are all rejected and its control passes (`mutate_more.out`).
- **Ball arithmetic.** Every form of `cert_m3.json` and `cert_m4.json` (150 and 144) has its arb
  value inside the rational enclosure (`arb_inside` in the json). This uses the published
  closed-form code at 400 bits with the true Γ values.
- **Fourier quadrature.** `crosscheck_fourier_m3.out` and `crosscheck_fourier_m4_hj.out` recompute
  all 308 forms and the 58 D2 values (366 values: 180 for m = 3, and 186 for m = 4 with the exact
  higher-jet certificate). The final lines read:

      forms and D2 values checked: 180, outside the enclosure or above the claim: 0, max relative deviation from the enclosure centre: 1.23e-04
      forms and D2 values checked: 186, outside the enclosure or above the claim: 0, max relative deviation from the enclosure centre: 1.23e-04

  - The deviation from the centre reflects only the width of the Γ intervals.
  - The 36 point enclosures (order 0, and the integer orders of `cert_hj_exact.json`) match the
    quadrature to relative 4.9·10⁻⁶⁰. They are compared with tolerance 10⁻²⁵.
  - This includes the 20 forms at K = 24 and K = 32, whose closed-form sums cancel by up to
    1.7·10²⁰.
- **Finite-gap bound.** `check_finite_gap.out` tests the bound of 2.6 by direct quadrature in 108
  cases, all OK:
  - three intervals per cap size, including the K = 32 interval;
  - every function χ, f, f00, f_k;
  - both ends of the actual δ-range;
  - η = η₀ and η = 1.

  The bound exceeds the true E by a factor of 2.7 to 35. The transforms are evaluated at 90 digits:
  a first run at 30 digits gave a meaningless value (8·10³⁷) for the K = 32 interval, from
  cancellation.

## 9. Notes for the Lean stages

- **The proposition Stage A proves per interval.** It is that of `../lean-certificate/README.md` §6, with
  these changes:
  - general m;
  - the AM-GM form: for every η ∈ (0, η₀],
    t·D_η² + N_η²/t ≤ C̄ + Ec η₀² (t W_χ + W_f/t) and const − ½(that) ≥ LBη;
  - the higher-jet bounds with N_k.
- **What Stage B discharges.** The data of `cert_m*.json`. The json fields that a Lean proof would
  read (b, q, b₀, n, ∏, cos, Γ factor, brackets, claims, D2, C̄, constants, norms of the primitives)
  are all re-checked by `verify_high.py`.
- **The correlated D2 bound.** It needs one more elementary lemma: a/g + bg is convex in g > 0, so
  it is at most the larger of its values at the ends of an interval.
- **The Ec factor.** 2^{δ_b} ≤ 2^{δ_b rounded up to the table grid} costs nothing.
- **Regularity.** The FULL rows certify s < 2m with C^{m−1} profiles. The CONT rows certify all
  their s with C^m profiles. FracAdmissible also needs finite `fracEnergy (sobM s) (sobD s)`:
  - **FULL, s < 2m.** Here sobM = m − 1 and sobD = 1 + δ ∈ (1/2, 1). The derivative X^{(m−1)} is
    continuous and piecewise polynomial, with jumps only in its first derivative. So it lies in
    H^{3/2−ε} for every ε > 0, which is enough because 1 + δ < 3/2.
  - **CONT.** X^{(m)} = χ is continuous and piecewise polynomial, so it lies in H^{3/2−ε}. That is
    enough for sobD = δ ≤ 1/2 when s ≥ 2m, and for sobD = 1 + δ < 3/2, applied to X^{(m−1)} ∈
    H^{5/2−ε}, when s < 2m.
  - These Sobolev facts about piecewise polynomials are standard [M].
- **Stage A for the higher jets.** `cert_hj_exact.json` makes `LineCapHigherJetBound` provable
  without C1 to C4 of `plan.md` §4. It needs only rational L² norms and the integer-order
  Plancherel identities.
- **Normalisation (review U6).** Everything here uses Q(u, s) = (2π)⁻¹∫|τ|^{2s}|û|² with
  û(τ) = ∫u e^{−iτt}. With Mathlib's e^{−2πixξ} transform, the Plancherel steps for u′ and for the
  primitives carry factors of 2π. They cancel if handled consistently, but they will appear in the
  Lean proof (as in `../lean-certificate/review.md` U5).
- **Finite orders (§1.1).** The Lean proof needs order ≠ ⊤ for z′, which exists only privately
  (`Ch01_Introduction/Sec4.lean:11575`).

## 10. Limits

- **From memory [M].**
  - The Mathlib names in §3.
  - The regularity of piecewise polynomials in fractional Sobolev spaces (§9).
  - The statement that `ProbeGamma.lean` proves the generic Bohr-Mollerup sandwich lemmas,
    which is taken from `../lean-certificate/README.md` and its review; the probe was not re-run here.
- **Taken from the published certificate [P].**
  - Lemma C.1 and its own [M] items.
  - The reduction of §1.2 (published README §2).
- **Shared code.** The verifier shares `lfcore.py`, `lfcore_high.py` and `certcore.py` with the
  generator, so a bug there would pass both. The independent checks are the arb values (published
  code) and the Fourier quadrature (referee's code).
- **The bottom of (5, 7].** It is Lean-ready only at the cost listed in §6.
- **Width zero.** The certificates prove both hypotheses at α = 0 only (§1.1), which is where they are
  used.

## 11. Changes after the referee report (`review.md`)

- **F1.** `verify_high.py` requires the Bohr-Mollerup index n = 256, since its checks use 256^x and
  257^x.
- **F2.** `verify_hj_exact.py` requires exactly one interval for each of m = 3 and m = 4, and checks
  that Ψ is continuous with mean zero.
- **F3.** The constraints of Ψ are computed from Ψ. The stored ones must hold, the endpoint orders'
  needs are checked explicitly, and the printed Ψ column is the computed set. The computed sets are
  more complete: every m = 3 row has mean zero.
- **F4.** Both verifiers print the certified values at 6 decimals, rounded in the safe direction, and
  the §4 tables are copied from `verify_high.log`. This replaces the stale row [71/8, 143/16] and the
  4-decimal upper bounds that were rounded to nearest. §4.3 quotes the certified maxima.
- **F5.** §5 states the coverage (2m − 1, 2m + 1], and that only the η → 0 bound holds on
  [2m − 2, 2m + 2].
- **Minor points.**
  - The per-interval constants table (§3, `constants_used.py`) lists the reflection sines.
  - §2.8 gives the recomputed gains.
  - §6 states the smallest K actually tried (new `explore/smallest_k.out`) and the straddle of the
    non-dyadic column.
  - The FracEnergy path is complete, and §3 notes the width of the derived sines.
- **U1, U2, U4, U6.** These are stated in §1.1, §2.6 and §9.
- **U3.** `mutate_test.py` now covers all three json files (32 mutations). The referee's
  `mutate_more.py` was re-run against the current files (32 of 32).
- **Unchanged.** The json certificates are unchanged; no certified number changed.
