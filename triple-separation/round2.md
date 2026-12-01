# #7406, α = 0, 2 < s ≤ 3: round 2 — link (R) and the assembly

Inputs: `report.md` (corrected), `review_triple.md`, and Lean read-only at
`rm-7406f`. I read:
- `Sec4b_LineFracSufficient.lean` (B0–B4 of #7921), `ForMathlib/Analysis/Fourier/FracEnergy.lean`;
- `Sec4b_LineTripleSep.lean`, `Sec4b_LineRelSep.lean` (`relSep_glidingHump`);
- `ForMathlib/Analysis/Fourier/BesselKernelBounds.lean`;
- `ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean`.

No repository was edited, no git command was run, and nothing from the November 2026 formalisation
of the Riemann hypothesis was used. New scripts and outputs are in `round2/`.

**Erratum (round 4, added after review).** The s = 3 parts of this round (§0 row 2′ and "What is still not proved", §2.3(d), §2.4) use the family of report §3.4 (geometric levels of ratio R₀ with screens ±d_k{1, μ_k, 4}, one tuned μ_k per level). Round 4 (`round4/round4.md` §2) and its referee (`round4/review_round4.md` §3.3 and §4) found that this family does not hide uniformly in depth at s = 3. Its maximum of Φ, at the triple's ends, stays ≈ R₀/(2.6 ln R₀). Φ of the triple's middle zero grows by a factor c(R₀) per level, where c(R₀) ≈ 0.057 ln(R₀/40) is the per-level transfer factor of the even (value and quadrupole) sector [N]. Once R₀ exceeds R_crit ≈ 1.6·10⁹, where c = 1, the middle zero's Φ is unbounded in L [N]. With R₀ = T_m^{K′} and L_m ≈ c₀ log T_m levels it is T^{c₀·ln(0.057K′ ln T)}, which is superpolynomial in T, so PolyΦ fails for that family. The s = 3 assembly with L_m ≈ c log T_m is replaced by round 4 §6.1, where R₀ = T_m^{K′}, L_m → ∞ slowly, and the proof assumes the fixed-depth hypothesis FD, which says that for each number L of levels, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and outer scale D ≤ D_L, with a independent of L. Given FD, the synthetic refutation holds at s = 3 (round 4, Theorem B₃, which is Theorem B of round 3 at s = 3), with triple diameters ≤ T_m^{−N} for every N. FD is open. The claimed T^{−c log T} rate at s = 3 is open as well. It would follow from Conjecture A₃ of round 4, uniform hiding in depth for the perfect s = 3 screen (μ\*, ν\*) ≈ (1.4478, 6.7111), which solves both the dipole equation q = 1 and the value equation e = 0 of round 4. A₃ is [N]. The runs reported here are correct. The text below is left as it was reviewed, with notes where these corrections apply.

Markers: **[P]** proved on paper; **[N]** numerical (script → output); **[S]** sketch; **[M]** from
memory, not checked.

Notation is that of report §1:
- H = H^σ(ℝ), σ = s/2 ∈ (1, 3/2], β = s − 1;
- ℓ_ζ is the lift (minimal interpolant) of the zero ζ, and Θ = {f : f|_Z = 0}, V = Θ^⊥;
- Φ_ζ = ‖(x − ζ)ℓ_ζ‖_σ;
- in the kernel normalisation, u(x) = ∫ũ(τ)e^{ixτ}dτ and ‖u‖²_μ = ∫|ũ|²(1+τ²)^μ dτ, so that
  (xu)~ = i∂_τũ, ⟨k_v, k_w⟩ = k(v − w) and W := (1+τ²)^σ.

## 0. Results

| question | result | status |
|---|---|---|
| 1. Link (R): statement (every test, one basis) ⇒ Φ_ζ ≤ C(1+\|γ_ζ\|)^K | **True.** The new ingredient is a *moment lemma*: ‖(x−ζ)^j ℓ_ζ‖_σ ≤ C_{σ,j}Φ_ζ, in every configuration (§1.2). With it, a rescaled gliding hump gives rows ≥ c·c_m·Φ_m (§1.4–1.5) | moment lemma [P], checked [N]; hump bookkeeping [P, detailed sketch] |
| 1′. Converse | rows ≤ C_{φ,N}(1+\|γ\|)^{−N}·Φ_ζ in every configuration. So **statement ⇔ PolyΦ**: every Φ_ζ is polynomially bounded, per type, with the polynomial zero count that Lean has (§1.6) | [P] |
| 2. Localisation without separation | #7921's `lineFrac_localized` already needs **no separation**: its rate θ is configuration-free. Separation enters only in B4, through ‖ℓ‖ ≤ Ch^{(1−s)/2}. The review's F2 premise is therefore wrong, but its conclusion stands: tails relative to ‖ℓ‖² are too weak for tight clusters. The fix is 1′: rows are controlled by Φ, not by ‖ℓ‖. So summability needs only PolyΦ, which holds for the synthetic family (§2.3) via a rank-one perturbation and an exponential decay lemma | [P] given the finite-cluster numerics |
| 2′. s = 3 | The triple's Φ ≈ R₀/(2.6 ln R₀) is polynomial for R₀ = T^{K′}, so PolyΦ and the statement hold. Hiding verified to **L = 10 levels** (R₀ = 10⁵) and at R₀ = 10¹² [Erratum (round 4): the runs are correct, but at R₀ = 10¹² the middle zero already grows, 26.9 → 40.1 for L = 2 → 3 (`round2/s3_screens3_R1e12.out`), unremarked here. For this family PolyΦ holds only with L fixed or slowly growing. See the erratum at the top.] | [P] + [N] |
| 3. Lean | Seven statements, ≈ 4,700–6,900 lines (§3) | plan |

**What is still not proved:** that hiding is uniform in the depth L, i.e. that max Φ of an L-level
hidden triple stays ≤ C(s) for s < 3 (≤ C·R₀/log R₀ at s = 3) for every L. It is [N] up to:
- 16 levels at s = 2.5 (h = 10⁻²⁵⁶);
- 31 levels at s = 2.75;
- 10 levels at s = 3.

It is [S] beyond: the screens are exact in the scale-invariant limit, and the Bessel corrections at
level k have relative size ≲ d_k^{2−β}, which is summable over k. [Erratum (round 4): at s = 3, "≤ C·R₀/log R₀ for every L" is numerically false for this family once R₀ > R_crit ≈ 1.6·10⁹, because Φ of the middle zero grows by a factor c(R₀) > 1 per level. The [S] reason given here is void at β = 2, where d_k^{2−β} = 1. At s = 3 the synthetic refutation needs only the fixed-depth hypothesis FD (round 4 §6.1), which is open.] This is the only non-[P] input of
the synthetic refutation.

**Updated probabilities** (round 1 values in brackets; the review's in parentheses):

| claim | probability |
|---|---|
| (R) true | 0.93 |
| weak triple separation follows from the statement (with A0) | 0.88 [—] (0.7) |
| statement + `LineKSep(A)` ⇒ `LineTripleSep`, as written | 0.88 [0.8] (0.7) |
| synthetic refutation: a synthetic Z satisfies the full statement, zero counting and relative separation, and fails `LineTripleSep` | 0.9 [0.9] (0.8) |
| `LineKSep(A)` known for Dirichlet L-functions | ≈ 0.02 |
| unconditional proof of statement ⇒ `LineTripleSep` | ≈ 0.02 |

Wording, per the review's F5: the synthetic claim is that some synthetic zero set satisfies
1. the statement for every test, in the sense Σ_z b_z < ∞,
2. zero counting, and
3. relative separation,

and yet fails `LineTripleSep`. Given the finite-cluster numerics this is now proved, apart from
uniformity in depth (above).

---

## 1. Link (R)

### 1.1 Orthogonality and decay [P]

Let ζ ∈ Z and let p be a real polynomial with p(ζ) = 0.
- p²ℓ_ζ vanishes on Z. If it lies in H, it lies in Θ, so **⟨ℓ_ζ, p²ℓ_ζ⟩_σ = 0**.
- p²ℓ_ζ ∈ H in every configuration:
  - `lineFrac_localized` (no separation hypothesis) gives energy tails ≤ θ^k‖ℓ_ζ‖².
  - `lineFrac_apply_norm_sq_le_of_localized`, applied to the truncations μ_R = p²·χ(·/R), gives
    ‖μ_Rℓ‖² ≤ C₃·B·S·‖ℓ‖², with B bounded uniformly in R. (B′ only enters through the term
    B′θ^K, which vanishes as K → ∞.)
  - By weak compactness, p²ℓ_ζ ∈ H.

### 1.2 The moment lemma [P]

> **For every configuration, zero ζ and j ≥ 1: ‖(x−ζ)^j ℓ_ζ‖_σ ≤ C_{σ,j} Φ_ζ.**
> **Also √σ‖ℓ_ζ‖_{σ−1} ≤ Φ_ζ ≤ √(σ(2σ−1))‖ℓ_ζ‖_{σ−1}.**

*Proof.* Take ζ = 0 and f = ℓ̃_ζ, so that ‖x^ju‖² = ∫W|∂^jf|².
1. **Integration by parts.** ∫W|∂^jf|² = (−1)^j Σ_{k=0}^{j} C(j,k)∫ f̄ W^{(k)} ∂^{2j−k}f.
2. **The k = 0 term vanishes.** It is ±⟨u, x^{2j}u⟩ = 0 by §1.1.
3. **The remaining terms.** Take real parts and integrate by parts once more. Each becomes
   Σ_{i≥1} d_i ∫W^{(2i)}|∂^{j−i}f|², with integer d_i: for a real weight w,
   Re∫ f̄ w ∂^{2a}f = (−1)^a∫w|∂^af|² + Σ_{i≥1}(…)∫w^{(2i)}|∂^{a−i}f|², and odd orders reduce to
   even ones.
4. **Bound.** |W^{(2i)}| ≤ c_i(1+τ²)^{σ−i}. Hence
   ‖x^ju‖² ≤ Σ_{i=1}^{j} a_{j,i}‖x^{j−i}u‖²_{σ−i}.
5. **Induction on j.** Use ‖x^{j−i}u‖_{σ−i} ≤ ‖x^{j−i}u‖_σ, and ‖u‖_{σ−i} ≤ ‖u‖_{σ−1} ≤ Φ/√σ.
6. **j = 1.** Φ² = ½∫W″|f|², with W″ = 2σ(1+τ²)^{σ−2}(1 + (2σ−1)τ²) ∈ [2σ, 2σ(2σ−1)]·(1+τ²)^{σ−1}.
   This gives the two-sided bound.
7. **j = 2, explicitly.** ‖x²u‖² = 2∫W″|∂f|² − ½∫W⁗|f|². Hence
   C₂ ≤ (4σ(2σ−1) + sup|W⁗|(1+τ²)^{2−σ}/(2σ))^{1/2}, which is 2.53, 3.00, 3.45 and 3.87 at
   s = 2.25, 2.5, 2.75 and 3 (`round2/moment_constants.out`). ∎

**Check [N]** (`round2/moments_check.py` → `moments_check.out`; τ-quadrature in double precision;
Φ cross-checked against `mpconf.analyse`; 48 cases):
- s ∈ {2.25, 2.5, 2.75, 3};
- configurations: pairs, symmetric and asymmetric triples, a lone lattice zero, a triple at 10⁻³
  inside a perfect or an untuned screen, random 5-clusters; all inside the lattice.

Results:
- The j = 2 identity holds to 4–5 digits.
- **Φ₂/Φ ≤ 1.14 and Φ₃/Φ ≤ 1.68 in every case.**
- Φ from quadrature matches mpmath to ≤ 2·10⁻⁴ relative. The exceptions are the triple end zero
  z = 0 inside a screen (perfect or untuned): up to 1.8%, from τ-truncation at large coefficients.

**Consequence: localisation relative to Φ** [P]. Let χ_{>R} be a smooth cut-off with χ_{>R} = 1 on
|x−ζ| ≥ R and 0 on |x−ζ| ≤ R/2. Then

> ‖χ_{>R}(x−ζ)ℓ_ζ‖_σ ≤ C_j R^{−j} Φ_ζ  for every j,

because χ_{>R}(x−ζ)^{−j} has C²-norm ≲ R^{−j}, and multiplication by a C² function is bounded on
H^σ for σ ≤ 2 (`fracEnergy_mul_le`).

This is the localisation that (R) and the assembly need. It is measured against Φ, not against
‖ℓ‖, and it holds with no separation.

*Why tails of ℓ itself cannot do this* [P, remark].
- The Gagliardo density of ℓ at distance R contains the nonlocal term ∫_{cluster}|ℓ′|²J_δ(R − ·),
  which is ≍ h^{−1}e^{−R} for a cluster of size h.
- So any argument through `fracTail` of ℓ loses a factor h^{−1}.
- The function (x − ζ)ℓ has derivative O(1) on the cluster, which is why Φ is the right quantity.

### 1.3 Reduction to a real multiplier [P]

- ℓ_ζ is real up to a constant phase. It is the unique minimal interpolant of real data, and the
  weight (1+τ²)^σ is even, so conj(ℓ_ζ) is also a minimiser.
- ‖conj v‖_σ = ‖v‖_σ.
- Hence, for every complex μ, **‖(Im μ)ℓ_ζ‖_σ ≤ ‖μℓ_ζ‖_σ**, since (Im μ)ℓ = (μℓ − conj(μℓ))/(2i).

### 1.4 A single hump sees Φ [P]

**The profile.** Let fp be the hump profile of `relSep_profile`: real, smooth, compactly supported,
with J₀ := ∫t·fp(t)dt > 0. Put g(u) = ∫e^{iut}fp(t)dt.
- Im g is odd, so Im g(u) = J₀u + u³ρ(u) with ρ ∈ C_b^∞.
- For λ ≥ 1 put g_λ(u) = g(u/λ); this is the transform of the admissible profile λ·fp(λt).
- Let ν(x) = Im g_λ(x − ζ) = J₀(x−ζ)/λ + λ^{−3}(x−ζ)³ρ((x−ζ)/λ).

**The bound.**

> ‖νℓ_ζ‖_σ ≥ (J₀/λ)Φ_ζ − C_mult‖ρ‖_{C²}λ^{−3}‖(x−ζ)³ℓ_ζ‖ ≥ (J₀/λ − C′λ^{−3})Φ_ζ ≥ (J₀/(2λ))Φ_ζ

for λ ≥ λ₀(σ, fp), by §1.2. This holds in every configuration.

### 1.5 The gliding hump [P, detailed sketch]

**The failure sequence.** Suppose PolyΦ fails for a type ω.
- Φ_ζ < ∞ for each ζ (§1.1), and below any height there are finitely many zeros
  (`lineSep_zeros_finite`).
- So there are zeros at arbitrarily large height with e·(1+|γ|)^N arbitrarily small, where e := 1/Φ.

**The test.** Take M = Σ_k c_k g_λ(· − γ_k), built as in `lineZero_humpTest`
(`exists_characterNormTest`).

**Inductive choices.** For m = 1, 2, …:
- a failure γ_m with e_m(1+|γ_m|)^m ≤ 4^{−m};
- c_m := max(2^m e_m, (1+|γ_m|)^{−2m}), so that c_m ≤ 2^{−m}(1+|γ_m|)^{−m} and the test is smooth;
- a window R_m := (1+|γ_m|)^{1/2} and a moment order j_m := 4m + 2;
- |γ_m| so large that:
  - (i) the earlier humps have C³-norm ≤ c_m J₀/(64λC_mult) on |x − γ_m| ≤ 2R_m, by the Schwartz
    decay of g_λ;
  - (ii) C_{j_m}R_m^{−j_m}·C_mult·(Σ_k c_k)‖g_λ‖_{C³} ≤ c_m J₀/(16λ).
- Then choose γ_{m+1}, γ_{m+2}, … so large that Σ_{k>m} c_k‖g_λ‖_{C³} ≤ c_m J₀/(64λC_mult).

**The error term.** Write Im(M − M(γ_m)) = c_mν_m + ε_m, with ε_m = (x − γ_m)e_m and
g_m := (x − γ_m)ℓ_m.
- Near part: ‖e_mχ_{≤R_m}g_m‖ ≤ C_mult‖e_mχ_{≤R_m}‖_{C²}Φ_m ≤ (c_mJ₀/(16λ))Φ_m, by (i) and the
  later-hump bound.
- Far part: ‖e_mχ_{>R_m}g_m‖ ≤ C_mult‖e_m‖_{C²}·C_{j_m}R_m^{−j_m}Φ_m ≤ (c_mJ₀/(16λ))Φ_m, by §1.2
  and (ii).

**The contradiction.**
- With ‖f_j‖ ≥ c_f (`lineMid_jet_norm_ge`) and the row identity row = ‖f_j‖·‖(A − M(γ))u_j‖
  (`lineMid_jets_of_blocks_le`, `lineZero_row`):
  - row_m ≥ c_f‖Im(M − M(γ_m))ℓ_m‖, by §1.3;
  - ≥ c_f(c_m(J₀/(2λ)) − c_mJ₀/(8λ))Φ_m;
  - ≥ c_f(J₀/(4λ))·2^m e_mΦ_m = c_f(J₀/(4λ))·2^m → ∞.
- This contradicts the bound B on the rows.

> **Theorem R.** At α = 0 and 2 < s ≤ 3, the statement for every test, with one basis, implies: for
> each type ω there are C, K with Φ_ζ ≤ C(1 + |γ_ζ|)^K for every zero ζ of type ω.

**Status.** [P]. The only part not written out line by line is the hump bookkeeping. It is the
bookkeeping of `relSep_glidingHump`, with C³ norms on windows of size |γ_m|^{1/2} instead of first
derivatives on |s| ≤ 1/2.

### 1.6 The converse, and the characterisation [P]

Write b_ζ/√k(0) = ‖m·g‖, with g = (x − ζ)ℓ_ζ and m = (M − M(ζ))/(x − ζ). Split m = mχ₁ + mχ₂, with
χ₁ = 1 on |x − ζ| ≤ |ζ|/4 and supported in |x − ζ| ≤ |ζ|/2.
- Near: on supp χ₁ we have |x| ≥ |ζ|/2, so ‖mχ₁‖_{C²} ≤ C_N(1+|ζ|)^{−N}, by the Schwartz decay of M
  on the line.
- Far: ‖mχ₂ g‖ ≤ ‖mχ₂(x−ζ)^{−N}‖_{C²}·‖(x−ζ)^{N+1}ℓ‖ ≤ C_{M,N}|ζ|^{−N}·C_{N+1}Φ_ζ, by §1.2.

> **rows: b_ζ ≤ C_{φ,N}(1 + |γ_ζ|)^{−N}·Φ_ζ, in every configuration.**

This improves `lineFrac_row_le`, which has ‖ℓ_ζ‖ in place of Φ_ζ.

**Characterisation.** The trace norm of a block sum is ≤ Σ b_z (report §1), and Lean has the zero
count per height-2 window, ≤ K(1 + log(1+|t|)) (`sum_divisor_le_log_height_window`). Hence:

> **At α = 0, 2 < s ≤ 3 (over ℚ, where each test sees finitely many types): the statement for every
> test ⇔ PolyΦ: for each type, Φ_ζ ≤ C(1 + |γ_ζ|)^K.**

Equivalently, by §1.2, the minimal H^{s/2} interpolants of each type's zero set have polynomially
bounded H^{s/2−1} norms.

It reproduces both Lean results of #7921:
- **LinePolySep ⇒ PolyΦ.** Φ ≤ √(σ(2σ−1))‖ℓ‖ ≤ C h^{−β/2} (`lineFrac_lift_norm_sq_le`).
- **PolyΦ ⇒ LineRelPolySep.** The first-moment lemma with n = 2.

### 1.7 Effect on the report

- Report §2.2–§2.5 become [P given A0], and A0 is in Lean for each type (§3). That covers:
  - weak triple separation;
  - the extra-zero count;
  - statement + `LineKSep(A)` ⇒ `LineTripleSep`.
- The review's F3 (labels hiding the dependence on (R)) is resolved.
- F4 is adopted: the chain stops as soon as d_i ≥ 1. The bounds are unchanged.

## 2. Localisation without separation, and the assembly

### 2.1 What #7921 proves [P, Lean read]

- `lineFrac_localized` assumes only the Markushevich basis. The rate θ = 1 − (1 − q)/(1 + C) depends
  on s and the cut-offs only. The hole-filling competitor ηℓ interpolates for every zero set, since
  ℓ vanishes at the other zeros.
- `lineFrac_row_le` gives row ≤ C_N K₀(1 + |γ| + κ)^{−N}‖ℓ_ζ‖.
- Separation enters only at B4: polynomial separation makes ‖ℓ_ζ‖² ≤ C h^{1−s} polynomial.
- For hidden clusters ‖ℓ_ζ‖ ≍ h^{−β/2} = exp(βT^c/2), so that route fails, as the review says.
- §1.6 replaces ‖ℓ‖ by Φ, so no separation is needed anywhere.

(The coordinator's alternative also works [P]. Keep h_m ≥ exp(−c₀T_m) with c₀ < log(1/θ)/β, and
split the multiplier at distance T/2. The far part costs θ^{T/4}h^{−β/2}, which is exponentially
small. §1.6 makes this unnecessary.)

### 2.2 Two tools [P]

**(a) Background zeros.** Φ_w ≤ √(σ(2σ−1))‖ℓ_w‖_σ ≤ C h_w^{−β/2}, where h_w is the distance to the
nearest other zero (`lineFrac_lift_norm_sq_le`, configuration-free). This resolves the review's F1.

**(b) Decay lemma.** Let Z₀ be finite with hull H, and let dist(t, H) ≥ 2. Let χ_H be a cut-off equal
to 1 on H and supported in H + [−1, 1]. Then f_t := χ_H·k(t − ·) agrees with k(t − ·) on Z₀, so

> |ℓ_ζ^{Z₀}(t)| = |⟨ℓ_ζ, f_t⟩_σ| ≤ ‖ℓ_ζ‖_{σ−1}‖f_t‖_{σ+1} ≤ C·Φ_ζ^{Z₀}·e^{−dist(t,H)}(1 + dist)^{c},

using §1.2 and the exponential decay of k and its derivatives. For every t, (Φ2) also gives
|ℓ_ζ(t)| ≤ √k(0)Φ_ζ/|t − ζ|.

**[N]** (`round2/decay_scale_check.py` → `decay_scale_check.out`), for the hidden triple at
h = 10⁻⁶⁴ (s = 2.5, hull 0.025):
- the lifts of the triple and level-1 zeros are ≈ 10⁻³¹ and 10⁻²⁶ outside the hull, about 10⁻²⁵
  and 10⁻²⁰ times Φe^{−dist};
- the outermost zero has |ℓ(t)|e^{dist}/Φ between 0.21 and 2.3 for t from 0.1 to 16.

### 2.3 PolyΦ for the synthetic family [P given the finite-cluster numerics]

**(c) Rank update** [P]. For Z = Z₀ ⊔ Z₁ (sum convergent in H):

> ℓ_ζ^Z = ℓ_ζ^{Z₀} − Σ_{w∈Z₁} ℓ_ζ^{Z₀}(w)·ℓ_w^Z.

The right side is in V_Z, equals δ_{ζv} on Z₀, and vanishes on Z₁; uniqueness does the rest. Hence:

> Φ_ζ^Z ≤ Φ_ζ^{Z₀} + Σ_{w∈Z₁} |ℓ_ζ^{Z₀}(w)|·(Φ_w^Z + |w − ζ|·‖ℓ_w^Z‖) ≤ Φ_ζ^{Z₀}[1 + C Σ_{w∈Z₁} min(|w−ζ|⁻¹, e^{−dist(w,H)}(1+…)) (1 + |w−ζ|) h_w^{−β/2}].

**(d) The family.**
- **Background.** Zeros of spacing δ_t = 2π/log(2 + |t|), so the density matches the
  Riemann–von Mangoldt main term.
- **Clusters.** Hidden triple clusters (report §3) at heights T_m with T_{m+1} ≥ 3T_m, with:
  - hull radius ≤ δ_{T_m}/4;
  - background removed within δ_{T_m} of the cluster centre;
  - depth L_m giving h_m = exp(−T_m^c) for s < 3;
  - geometric levels with R₀ = T_m^{K′}, L_m ≈ c log T_m for s = 3. [Erratum (round 4): with L_m ≈ c₀ log T_m, PolyΦ fails for this family [N]. Round 4 §6.1 takes L_m → ∞ slowly and assumes FD. See the erratum at the top.]
- **Background zeros:** Φ ≤ C(log T)^{β/2}, by (a).
- **Cluster zeros:**
  - Z₀ is the cluster alone; Z₁ is the background and the other clusters.
  - Background terms: by (b) and (Φ2), the near background (within distance 2: about log T zeros,
    each contributing ≤ (log T)^{1+β/2}) and the far background (geometric decay) together give a
    factor 1 + C(log T)^{2+β/2}.
  - Other clusters: they sit at distance ≥ T_{m′}/2, where e^{−T_{m′}/2}·h_{m′}^{−β/2} is negligible.
  - Φ^{Z₀}:
    - s < 3: Φ^{Z₀} ≤ C(s)·δ_T^{1−β} = C(log T)^{β−1}. [N, assuming uniform depth] It is ≤ 2.45 at
      top = 0.05 (`hp.out`), and grows like top^{1−β} as the cluster shrinks: 1.15, 2.69 and 10.1 at
      top = 0.05, 0.005 and 5·10⁻⁴ (`decay_scale_check.out` (b)).
    - s = 3: Φ^{Z₀} ≈ R₀/(2.6 ln R₀) ≤ T^{K′}. [Erratum (round 4): this holds for the maximum, at the triple's ends. Φ of the middle zero grows by a factor c(R₀) per level, which is superpolynomial in T when L_m ≈ c₀ log T_m.]
  - Hence **Φ ≤ (log T)^{C} for s < 3 and Φ ≤ T^{K′}(log T)^{C} at s = 3: PolyΦ holds.**
- **Conclusion** for this Z:
  - the statement holds for every test (§1.6);
  - the zero count is (1/2π)log T + O(L_m) + O(1) per unit window, which is within A0;
  - relative separation holds, by construction and also by PolyΦ with the lemma;
  - `LineTripleSep` fails, with triple diameters exp(−T_m^c) (s < 3) and T_m^{−cK′ log T_m} (s = 3). [Erratum (round 4): at s = 3 this becomes "≤ T_m^{−N} for every N", with L_m → ∞ slowly and FD (round 4 §6.1). FD is open.]
- **[N] for the cluster-plus-background interaction**: at h = 10⁻⁶⁴, top 0.02, the cluster's max Φ
  drops from 2.69 alone (`round2/decay_scale_check.out` (c)) to 0.27 with a background of spacing
  0.05 (`attack_triple/background_check.out`).

### 2.4 s = 3 (`attack_triple/s3_screens3*.out`, `round2/s3_screens3_deep.out`, `round2/s3_screens3_R1e12.out`)

| R₀ | L | h | zeros | max Φ | Φ on inner levels | isolated triple |
|---|---|---|---|---|---|---|
| 10⁵ | 6 | 1.3·10⁻³² | 39 | 3386 | 980 | 6.8·10²⁹ |
| 10⁵ | 8 | 1.3·10⁻⁴² | 51 | 3386 | 980 (all 7) | 5.2·10³⁹ |
| 10⁵ | 10 | 1.3·10⁻⁵² | 63 | 3386 | 980 (all 9) | 4.2·10⁴⁹ |
| 10⁸ | 4 | 1.3·10⁻³⁴ | 27 | 2.13·10⁶ | 5.7·10⁵ | 6.4·10³¹ |
| 10¹² | 2 | 1.3·10⁻²⁶ | 15 | 1.43·10¹⁰ | 3.7·10⁹ | 8.4·10²³ |
| 10¹² | 3 | 1.3·10⁻³⁸ | 21 | 1.43·10¹⁰ | 3.7·10⁹ (both) | 5.8·10³⁵ |

- Newton residuals are ≤ 10⁻³⁸.
- The inner μ_k = 2.989359 at every level.
- max Φ = R₀/(2.6 ln R₀) to 3%: the predictions are 3342, 2.09·10⁶ and 1.39·10¹⁰.
- There is no drift with L up to 10. [Erratum (round 4): no drift of the maximum. At R₀ = 10¹² the middle zero grows, 26.9 → 40.1 for L = 2 → 3.]
- The triple's own Φ is the bump R₀/log R₀, so it is polynomial in T. [Erratum (round 4): this holds for L fixed or slowly growing only. With L ≈ c₀ log T the middle zero's Φ is superpolynomial in T. See the erratum at the top.] With §1.6 that gives
  summability: no separate localisation is needed at s = 3. This treats the review's U3.

### 2.5 Remaining gap

Uniformity of hiding in the depth (the review's U2/U3), as stated in §0. Nothing else in the
synthetic refutation is outside [P].

## 3. What a Lean formalisation needs

Notation: `transform(χ,x,j,t)` = F_j, the profile of the lift on the line. U_j is its
`angularInvFourier`, and W(s) is `CompactIntervalSobolev`.

| # | statement (new) | content | reuse | lines | P |
|---|---|---|---|---|---|
| L1 | `def lineRowFactor` and `lineFrac_rowFactor_moment_le` | Φ_j := ‖v‖, where v has profile ξ ↦ (ξ − γ_j)ψ_j. Then ‖(ξ−γ_j)^kψ_j‖ ≤ C(s,k)Φ_j and √σ‖·‖_{s/2−1} ≤ Φ_j ≤ √(σ(2σ−1))‖·‖_{s/2−1}. Proof: τ-side integration by parts with weight (1+τ²)^{s/2} and orthogonality of the lift to the vector with profile (ξ−γ)^{2k}ψ_j ∈ Θ | `lineFrac_localized`, `lineFrac_apply_norm_sq_le_of_localized` (truncated polynomial multipliers), `lineFrac_exists_profile`, `lineFrac_coord`, `angularInvFourier_deriv`/`angularInvFourier_iteratedDeriv`, `lintegral_weight_eq_fracEnergy` | 900–1,300 | 0.65 |
| L2 | `forall_rowFactor_of_blocks_bddAbove_line_mid` (A2′, Theorem R) | ∀ type ω ∃ C K, ∀ j of type ω, Φ_j ≤ C(1 + \|γ_j\|)^K | the template `forall_farField_line_zero`; `lineZero_humpTest`, `exists_characterNormTest`, `relSep_profile` (rescaled), a generalised `relSep_glidingHump` (C³ control on growing windows), `lineMid_jets_of_blocks_le`, `lineMid_jet_norm_ge`, `fracEnergy_mul_le`; the conjugation symmetry of the norm; L1 | 1,500–2,200 | 0.55 |
| L3 | `lineFrac_row_le_rowFactor`, `blocks_bddAbove_line_mid_iff_polyRowFactor` | row ≤ C_N(1+\|γ\|+κ)^{−N}Φ_j, and the statement ⇔ PolyΦ | `lineFrac_row_le` (replace ‖u‖ by Φ via L1), `lineFrac_blocks_bddAbove_of_localized`, `sum_divisor_le_log_height_window` | 400–600 | 0.75 |
| L4 | `lineFrac_cluster_firstMoment` | For finite C of n zeros of one type, diameter d ≤ r ≤ 1, and no other zero of the type within 2r of the mean: ∃ ζ ∈ C, Φ_ζ ≥ c_s n^{−3/2} r^{(s−1)/2} d^{2−s} (s < 3), resp. ≥ c r d^{−1}/(1 + log(1/d)) (s = 3) | Gram of lifts = S⁻¹, with S ≤ G_CC (projection in Hilbert space); duality ⟨v, w⟩ ≤ ‖v‖_{σ−1}‖w‖_{σ+1} on the τ side; the test profile (ξ−t̄)χ((ξ−t̄)/r) via `fracEnergy_scaled_bump` at m = 2; `besselKernel_zero_sub_le`, `besselKernel_zero_sub_le_log` (the constants C_σ, already in Lean); L1 | 1,100–1,600 | 0.6 |
| L5 | `lineWeakTripleSep_of_blocks_bddAbove_line_mid` | Three distinct zeros of one type seen by a test have diameter ≥ exp(−C Q^{c}) (s < 3), resp. ≥ Q^{−C log Q} (s = 3). Chain with stopping rule d ≥ 1 | L2, L4; A0 per type by `sum_divisor_le_log_height_window`, with the hypotheses as instantiated in `Ch07_SchauderBasesZeta/Sec4.lean` (`finiteHeckeL_inv_isBigO_oneLine`, `finiteHeckeL_continuation_isBigO_rpow`); `rat_finite_angularTypes` over ℚ | 600–900 | 0.65 |
| L6 | `def LineKSep`, `lineTripleSep_of_blocks_bddAbove_line_mid_of_lineKSep` | statement ∧ `LineKSep A` ⇒ `LineTripleSep`, exponent a(s)^{A−3}(B + O(K)) | L5's chain lemma, stopped at \|C\| = A | 200–300 | 0.85 |
| L7 | `blocks_bddAbove_line_mid_iff_linePolySep_rat_of_lineKSep` | Over ℚ: `LineKSep A` ⇒ (statement ⇔ `LinePolySep`) | L6, `blocks_bddAbove_line_mid_iff_linePolySep_rat_of_lineTripleSep` | 60–100 | 0.9 |

**Totals.**
- L1–L7: ≈ 4,760–7,000 lines. P ≈ 0.3 that everything lands within 1.5× without changing the
  frozen statements.
- L1, L3, L4 alone, i.e. the characterisation (⇐) and the first-moment lemma: ≈ 2,400–3,500 lines,
  P ≈ 0.45.
- Most uncertain: L2, the gliding hump with growing windows and the order-j moments as j → ∞; and
  L1, the τ-side integration by parts with weights at fractional order inside the existing profile
  framework.

Exact statement shapes (sketch; local notation as in `Sec4b_LineTripleSep`):
- L1:
  `∀ k ≥ 1, ∃ C, ∀ j, ‖vecWithProfile ((ξ − γ_j)^k ψ_j)‖ ≤ C * lineRowFactor j`.
  `lineRowFactor j` is defined through `LineSobHasProfile s (χ j.1) v (fun ξ ↦ (ξ − γ_j) * ψ_j ξ)`
  for the profile ψ_j of S_a x_j, so a lemma establishing that profile representation is needed.
- L2: `(hbdd : ∀ φ, blocksBdd(φ, χ, x, f)) → ∀ ω, ∃ C K, ∀ j, j.val.1 = ω → lineRowFactor j ≤ C * (1 + |γ_j|)^K`.
- L4: hypotheses `C : Finset jets(χ)`, one type, `2 ≤ C.card`, `d ≤ r ≤ 1`, a window
  hypothesis on the other jets of the type; conclusion
  `∃ j ∈ C, c_s * C.card^(-3/2) * r^((s-1)/2) * d^(2-s) ≤ lineRowFactor j`.
- L5 and L6: the same quantifiers as `LineTripleSep`. `LineKSep a χ A` says that for every test
  there are c, N such that any injective family of A zeros of one type the test sees has
  diameter · (1 + |γ| + size)^N ≥ c.

## 4. Files (`round2/`)

- `moments_check.py` → `moments_check.out`: the moment lemma and the j = 2 identity, 48 cases.
- `moment_constants.out`: the explicit C₂.
- `decay_scale_check.py` → `decay_scale_check.out`: decay outside the hull, and scaling of the
  hidden triple with the top scale.
- `s3_screens3_deep.out` (R₀ = 10⁵, L = 8, 10) and `s3_screens3_R1e12.out` (R₀ = 10¹²), both from
  `attack_triple/s3_screens3.py`.
- Reused, unmodified: `research_7406_mid/mpconf.py`, and round-1 `attack_triple/screens_hp.txt`,
  `attack_triple/s3_screens3.py`.

## 5. Limits

- §1.5 is complete in its estimates, but its bookkeeping is described rather than written in full:
  the choice order of γ_m, c_m, R_m, j_m, and C_j growing with j, which is absorbed by taking |γ_m|
  large. All constants depend only on s, the profile and the type.
- §1.1 extends the orthogonality to the infinite-zero setting through the Lean localisation and
  weak compactness. That is [P], but it uses the truncation argument rather than a stated Lean
  lemma.
- Uniform hiding in depth is the one numerical-extrapolation input (§0). Also, Φ^{Z₀} of a shrunken
  cluster was checked only at top ∈ {0.05, 0.02, 0.005, 5·10⁻⁴}, and only at h = 10⁻⁶⁴.
- The numerics of §1.2 are double precision, at moderate cluster scales (h ≥ 10⁻³). The lemma itself
  is scale-free.
- Synthetic is not arithmetic. Nothing here decides the implication for actual Dirichlet
  L-functions. By §1.6, it holds iff PolyΦ for their zeros implies `LineTripleSep`, and §2 shows
  that PolyΦ alone (with zero counting) does not.
