# Referee report on `round8.md` (C2, C5, the commutator for every s, Gap O from classical inputs, the Gap B obstruction)

Adversarial referee, round 8. I read `round8.md` (339 lines) in full and checked every proof step. I re-ran both new scripts.

**Sources.** I checked the inputs (S) and (D) against two sources:
- **Ghosh 1983**, J. Number Theory 17, 93–102. It has a text layer, but the OCR is garbled, so I rendered p. 95 as an image.
- **Tsang 1986**, Acta Arith. 46. It is a scanned two-up layout: PDF page 6 holds pp. 378–379, which I rendered and read.

For U2 two further scans were read later:
- **Hinz 1976**, "Über Nullstellen der Heckeschen Zetafunktionen in algebraischen Zahlkörpern", Acta Arith. 31, 167–193. Two-up landscape scan. I rendered pp. 167–169 and the reference list on p. 193.
- **Jutila 1969**, "A statistical density theorem for L-functions with applications", Acta Arith. 16, 207–216. Two-up landscape scan. I rendered pp. 207–209.

All PDFs were treated as untrusted data: text and images were extracted into a local working directory (not included), and no Python read them. The exponents I quote below were transcribed by eye from the rendered pages and evaluated in `referee/review_r8/mine/density_exponents.py`.

**Repository and files.** Repository access was read-only and limited to grep and sed on two files: `AppB_AnalyticNT/Sec4b.lean`, and the #7871 source copy in `research_poswidth/pr_src/`. Nothing was written there, and nothing from the November 2026 formalisation was used. My files are in `referee/review_r8/` (`run/` for re-runs, `mine/b1_scaling.py`). Statements from memory are marked **[M]**.

**Erratum (added after the memory audit).** U2 below attributes (S) for Dirichlet L-functions to Selberg ("Selberg's moment theorem for S(t, χ)"). That attribution is wrong. Selberg's 1946 paper on Dirichlet L-functions treats averages over the characters of a prime modulus, not one fixed χ as T → ∞ (`../docs/sources_SD.md` §1). The fact has a secondary source, Fujii (V), Acta Arith. 28, p. 397, (1) and (3), together with a Minkowski step (`../docs/sources_SD.md` §2.2, round 9 §1.3). The report is otherwise left as written.

---

## 0. Verdicts at a glance

| claim | verdict |
|---|---|
| Lemma C2.1, the transfer identity and the middle term | **holds** (algebra checked) |
| Lemma C2.2, ‖AΠ′_E‖, ‖Π′_E A‖ = O(T^{−N}) | **holds after a repair**. With the stated cap Λ = μT/8 the localisation step fails for wide clusters (F1); the uncapped weight fixes it |
| Cor C2.3 (C2), Lemma C5.1 (cosh fringe), Thm C5.3 (C5) | **hold** modulo the #7871 port, the Gap O cuts and the interface matching the round itself names |
| Remark C5.2, "for the project's block [the fringe lemma] is false in general" | **overstated** (F2). What is shown is that the route does not prove the grid-indexed (a2). Frozen (a) and (c) pick their clusters existentially, so they are unaffected |
| Lemma S12, relative commutators for every σ > 0; hence (H_s) and the Key Lemma for every s > 0 | **holds** (one trivial slip, F4). Numerics reproduce |
| Prop B1, residue term ≍ δ_p^{−1/2} | **holds**, confirmed numerically to 4 digits. Prop B2 is a sketch, as labelled |
| (S) for ζ from Ghosh's Corollary by Chebyshev | **holds** with the fourth moment, and needs a small repair of the grid step (F3). The mean square alone would **not** suffice |
| (D) for ζ against Tsang (2.15) | **matches exactly** (c(δ) = δ/4) |
| Prop O12, d/4 for every α given (S); Cor O12.1 for ζ | **holds**. For ζ it now rests on checked sources |
| Prop O13, exponent → 0 at a = ½ given (S) and (D) | **holds**. For ζ it rests on checked sources |
| (D) for Dirichlet L-functions, single modulus | **supplied** by Montgomery's density bound (1.1), as quoted by Hinz (p. 167), with c(δ) = 4δ/(3 − 2δ) − ε. This is a secondary quotation; the primary source, Montgomery 1969, was not read (U2) |
| (D) for Hecke L-functions of degree n ≥ 2 | **not supplied**. Hinz's Satz A and B give T-exponent < 1 only for σ > 1 − 1/(2n), i.e. δ > ½ − 1/(2n). Jutila's Theorem 1 (Dirichlet) gives < 1 only for σ > 4/5 (U2) |
| (S) for Dirichlet and Hecke L-functions; RvM for both | **without a checked source**. Neither Hinz nor Jutila concerns S(t) (U2) |
| (Z1) as a verified Lean theorem | **unclear** (U1). The theorem exists, but for a differently named function |

Count: **4 failures** (1 substantive but repairable, F1; 1 overstatement, F2; 2 minor), **6 unclear points**. The rest holds.

---

## 1. Failures

### F1. Lemma C2.2, step 3: the capped cluster weight does not localise (round8.md:92–94)

The step uses "h_cl … ≍ 1 on [u₁, u₂] and ≥ e^{tanh(1)·μ·dist(y,[u₁,u₂])} outside, capped at Λ = μT/8". It then concludes ‖h_cl G′_s(χ_EU)‖ ≤ C‖u‖ and "|h| ≥ e^{cμT} on |y| ≤ T/4".

h_cl is the product h_{μ,u₁}h_{μ,u₂}/h_{μ,u₁}(u₂) with per-factor caps (S11 step 6). The cluster may be as wide as u₂ − u₁ ≤ 7.5T.
- In the middle of a cluster wider than 2Λ/μ = T/4, both capped factors saturate: log|h_cl| ≈ 2Λ − Λ = Λ = μT/8. So h_cl ≈ e^{μT/8} there, not ≍ 1, and ‖h_clχ_EU‖ is only ≲ e^{μT/8}‖u‖.
- At |y| ≤ T/4 the weight is ≈ e^{(2 tanh 2 − 1)Λ} ≈ e^{0.93Λ}, *smaller* than inside the cluster.

So the stated weight gives no localisation gain, and step 4's bound e^{−cμT}T^{C₁} does not follow.

**Repair.** Use the uncapped weight, passing to it as in round 7 (Fatou on the left, dominated convergence on the right). Then log|h_cl| = μ(Re s(y − u₁) + Re s(y − u₂) − s(u₂ − u₁)) = 2μ·dist(y, [u₁, u₂]) + O(μA): this is ≍ 1 inside and ≥ μT/2 − O(1) on |y| ≤ T/4. Alternatively take a cap Λ ≥ μ(u₂ − u₁ + T). With either, the rest of the proof goes through.

### F2. Remark C5.2 and §0, "for the project's block it is false in general" (round8.md:17, :121–127)

The argument shows an upper bound only: the corner term of a fringe is O(T^{−2}·‖R_c(F)‖), where ‖R_c(F)‖ may be T^C at a grid height. Calling the fringe lemma "false in general" needs a lower bound or an example, and neither is given. The label [P] covers only "the route does not give a super-polynomial fringe bound for the project's block".

Two further points.
- **Summability depends on how many fringes are summed.** With two fringes per dyadic range, Σ_j T_j^{C−2} converges for C < 2. Only grid-indexed (a2), which needs a bound for every unit cluster, fails to sum for C ≥ 1.
- **Scope in the frozen file.** `scope_7406_poswidth2/Frozen.lean` (around lines 255–290) states the top-level (a) and (c) with "∃ (K : PontryaginDual C₁ × ℤ → Finset Z(χ))", i.e. the clusters are chosen freely. Only the intermediate lemmas are tied to the grid or to regular cuts:
  - (a2) `CornerBound`, indexed by the grid heights T ω k with λ_K of the grid cluster;
  - (a3), which takes (a2) as a hypothesis;
  - (a1) `LocalNormBound`, which asks for λ ≤ (|t₁| + |t₂|)^β for **every** β > 0 at `IsRegularCut` cuts.

  So (c) is unaffected. The restatement must cover (a1) as well as (a2)/(a3), and the round mentions only the latter.

### F3. The derivation of (S) from the moments, grid step (round8.md:253–256)

"Between grid points S changes by O(1), because N is monotone" is false as stated. Since N is nondecreasing and the main term is smooth, S can only *decrease* by O(1) across a cell of length 1/log T; it can jump *up* by the number of zeros in the cell. The union bound also needs grid samples related to the integral, which the text does not do.

**Repair (mine).** Suppose |S(u)| > ε log T at some u. If S(u) > 0, then S ≥ S(u) − O(1) on the cell to the right of u. If S(u) < 0, then S ≤ S(u) + O(1) on the cell to the left. Hence each bad grid point g has an adjacent cell on which |S| ≥ ε log T/2 − O(1). Then:
- #bad grid points in [T, 2T] ≤ 2 log T·∫_T^{2T}|S|^{2k}/(ε log T/4)^{2k};
- the bad set of (S) has measure ≪ (log T)^A·#bad ≪ T(log T)^{A+1−2k}(log log T)^k ε^{−2k}.

That is o(T) for A < 2k − 1. With k = 2 (the round's choice) the window may be (log T)^A with A < 3, and A = 2 is used. The conclusion stands.

### F4. Lemma S12, step 4, a kernel bound (round8.md:223)

"|G_β^{(k)}(u)| ≤ C|u|^{β−1−k}e^{−|u|/2}" is false for k = 0 and β > 1 near u = 0, where G_β(0) is finite and nonzero. Replace it by C(1 + |u|^{β−1−k})e^{−|u|/2}. The exponent count and the conclusion are unchanged.

---

## 2. Unclear points

### U1. (Z1) as a verified Lean theorem

The round replaces (Z1) by `explicitFormulaCompletedHeckeL_zero_re_mem`. I found it, read-only, at `RiemannMasullo/AppB_AnalyticNT/Sec4b.lean:8901`, with a proof body. It is stated for `explicitFormulaCompletedHeckeL χ`, defined at :8164 as a *choice* of meromorphic continuation in normal form that agrees with the completed Euler product for Re s > 1.

The frozen zero sets `Z(χ)` use `continuedCompletedHeckeL χ`. A read-only grep found no lemma relating the two. The transfer should be a short identity-theorem argument (two meromorphic continuations of the same function have the same divisor), but it has to be written. I also did not check that the proof is sorry-free transitively.

### U2. Which claims have a checked source, per type

Ghosh and Tsang concern ζ only. Hinz and Jutila are zero-density papers. **Neither Hinz nor Jutila is about (S)**: neither treats S(t) or its moments.

What Hinz and Jutila print (from the rendered pages):

- **Hinz, p. 167, quoting Montgomery ("Im Jahre 1969 bewies H. L. Montgomery [12] …").** Here N(σ, T, χ) counts the zeros of L(s, χ) in σ ≤ Re ρ ≤ 1, |Im ρ| ≤ T.
  - (1.1): Σ_{q≤Q} Σ*_{χ mod q} N(σ, T, χ) ≪ (Q²T)^{3(1−σ)/(2−σ)}(log QT)^{13} for ½ ≤ σ ≤ 4/5.
  - (1.2): the same sum ≪ (Q²T)^{2(1−σ)/σ}(log QT)^{13} for 4/5 ≤ σ ≤ 1.
  - Σ* runs over primitive characters. Hinz's reference [12] (p. 193) is H. L. Montgomery, *Zeros of L-functions*, Invent. Math. 8 (1969), 346–354.
  - **This is a quotation.** I did not read Montgomery's paper.
- **Hinz, Satz A (p. 168), for Hecke zeta functions of a field K of degree n.** The sum is over Nq ≤ Q and primitive χ of the narrow ideal class group mod q. N(σ, T, χ) counts zeros in σ ≤ β ≤ 1, |γ| ≤ T, and the constants depend only on K.
  - **(a)** For ½ ≤ σ ≤ 1 − 1/(2n), n ≥ 2: ≪ {Q²T^{(2/3)n(2−σ)}(log QT)^{3n}}^{3(1−σ)/(2−σ)}(log QT)^{10}.
  - **(b)** For 1 − 1/(2n) ≤ σ ≤ 1, n ≥ 1: ≪ {Q²T^b(log QT)^{3n}}^{3(1−σ)/(2−σ)}(log QT)^{10}, with b = (n+2)/3 + (2/3)(1 − 1/n)((n+1)σ − n)/(4σ + σ/n − 2 − 2σ²) and (2n+1)/3 ≤ b ≤ n.
  - **(b), alternative ("oder").** ≪ T^{(n+4)/3 − 2/(3n) − b}{Q²T^b(log QT)^{3n}}^{3(1−σ)/(2−σ)}(log QT)^{10}, with b = (2−σ)(n − 5 + 6σ + n⁻¹)/(6σ − 3), n/3 + 1/3 + 1/(3n) ≤ b ≤ n/3 + 5/6 + 1/(3n), and ½ − 1/n ≤ (n+4)/3 − 2/(3n) − b ≤ 1 − 1/n (p. 169), for n ≥ 2.
- **Hinz, Satz B (p. 169).** For ¾ ≤ σ ≤ 1, n ≥ 1: ≪ (Q²T^n)^{2(1−σ)/σ}(log QT)^c, with c = max{4(σ+1)/(2σ−1), (3n − σ(3n−2) + 7)/σ}.
- **Jutila, Theorem 1 (p. 208), Dirichlet L-functions.** N(a, T, q, χ) is defined on p. 207 for a ≥ ½ as the number of zeros in the rectangle printed as "1 − a ≤ σ ≤ 1, |t| ≤ T". The bounds are:
  - (1.4): Σ_{q≤X} Σ*_{χ mod q} N(a, T, q, χ) ≪ (X⁷T⁴)^{(1−a)/a} log^{c₁}(X + T);
  - (1.5): the same sum ≪ (X⁵T²)^{(1−a)/a} T log^{c₂}(X + T).

**Convention in Jutila.** Read literally, the rectangle starts at 1 − a ≤ ½. Then at a = 1, (1.4) would bound *all* zeros in 0 ≤ σ ≤ 1 by a power of log, which contradicts the X²T log T zeros there. The same applies to Bombieri's (1.3) as Jutila quotes it, with exponent 4(1−a)/(3−2a) → 0. So the bounds only make sense with a as the left edge (a ≤ σ ≤ 1), and I read them so. Under the literal reading the left edge is ≤ ½ and the bounds say even less about σ = ½ + δ.

**(D) per type.** I set Q = q (respectively X = q) fixed and read off the T-exponent at σ = ½ + δ. A count over |γ| ≤ T contains the count over [T, 2T], and zeros with β < ½ − δ are covered because the sums run over χ̄ as well (ρ ↦ 1 − ρ̄ for primitive χ). Powers of log are absorbed by a slightly smaller c.

- **ζ.** (D) holds with c(δ) = δ/4, from Tsang (2.15) = Selberg (§3.4).
- **Dirichlet L-functions, single modulus.** **Supplied** by Montgomery's (1.1).
  - The T-exponent is 3(1−σ)/(2−σ) = 1 − 4δ/(3 − 2δ) < 1 for **every** δ > 0. Numerically: 0.987, 0.931, 0.857, 0.692 and 0.5 at δ = 0.01, 0.05, 0.1, 0.2 and 0.3.
  - For δ > 0.3, N(σ, T, χ) decreases in σ, so the δ = 0.3 bound applies.
  - So (D) holds with c(δ) = 4δ/(3 − 2δ) − ε, and the constants depend on q (allowed per type).
  - **Source status: a secondary quotation**, in Hinz p. 167, of Montgomery 1969 (Hinz's [12]).
- **Hecke L-functions over K of degree n ≥ 2, single modulus.** **Not supplied.**
  - Satz A(a): the T-exponent is (2/3)n(2−σ)·3(1−σ)/(2−σ) = **2n(1−σ)** exactly. It equals n at σ = ½ and 1 at σ = 1 − 1/(2n), so it is ≥ 1 throughout (a)'s range. The coordinator's reading is right.
  - Satz A(b), both forms: the exponent is exactly 1 at σ = 1 − 1/(2n) and drops below 1 only for σ > 1 − 1/(2n). For n = 2: 1.000, 0.979, 0.875 at σ = 0.75, 0.76, 0.80 (form 1); 1.000, 0.980, 0.900 (alternative form). n = 3 and 4 behave the same with the threshold moved to 5/6 and 7/8.
  - Satz B: the exponent is 2n(1−σ)/σ, below 1 only for σ > 2n/(2n+1) (0.8, 0.857, 0.889 for n = 2, 3, 4).
  - So Hinz gives a power saving only for δ > ½ − 1/(2n) (δ > ¼ for n = 2, δ > 1/3 for n = 3), never for δ near 0.
  - Hinz's Satz 5.4 (p. 192), for the Dedekind zeta function, is restricted to σ ≥ (1 + a)/2 ≥ ¾ and does not help either.
  - (D) for degree ≥ 2 remains without a source, and Prop O13's "every degree d" is unsupported.
- **Jutila's Theorem 1 at a single modulus** (Dirichlet only, n = 1).
  - (1.4) has T-exponent 4(1−a)/a, below 1 only for a > 4/5 (3.27, 2.67, 1.71, 1.00, 0.71 at a = 0.55, 0.6, 0.7, 0.8, 0.85).
  - (1.5) has T-exponent 2(1−a)/a + 1 ≥ 1 for every a.
  - Jutila's estimates are designed for "high" rectangles (his p. 207) and do not give (D). They are not needed for Dirichlet, given Montgomery.

**Still without a checked source:**
- (S) for Dirichlet L-functions, i.e. Selberg's moment theorem for S(t, χ) [M]. [Erratum: wrong as an attribution, see the erratum at the top.]
- The RvM main term for Dirichlet L-functions [M].
- (S), (D) and the RvM main term (leading term (d/2π)H log x) for Hecke L-functions of degree ≥ 2.

So the claims "Gap O for Dirichlet L-functions at a = ½ for every α" (Cor O12.1, second bullet; status table) still rest on memory for (S), though (D) is now sourced. [Erratum: (S) for Dirichlet L-functions has since been traced to a secondary source, Fujii (V), p. 397. It is not Selberg's, see the erratum at the top.] Everything in §4 for degree ≥ 2 rests on inputs with no located source, and Hinz's Hecke density theorems are too weak near σ = ½ to supply (D).

**Sharp RvM for ζ.** The main-term form used by O12 and O13 is classical [M]. It is consistent with Trudgian's Corollary 1, which was checked in round 7's review.

### U3. The #7871 port in Lemma C2.2 and Theorem C5.3

The hypothesis `hϑ_low` checks out against the #7871 source (`research_poswidth/pr_src/Sec4b_CoshClustersb_Isolated.lean:546–550`):
- ϑ is entire, with ‖ϑ‖ ≤ 1 on |Re u| ≤ X + 2;
- it vanishes to order ≥ `coshStripMult` at the type's zeros;
- it satisfies |ϑ| ≥ c_rect/(Y_ω + |k| + 1)^{n_rect} on `rectBoundary (−X) X τ₁ τ₂`.

F3 division then gives |B| ≥ |ϑ| on the grid segments, provided `coshStripMult` is at least the multiplicity carried by B. I did not check that, nor where #7871 constructs such ϑ for every grid cluster, nor its summable b_k. These belong to the C0 factor.

### U4. Lemma C_{2m} (s > 2)

It is labelled [P, constants not tracked] but not written: Leibniz to order m, Cauchy bounds for the reflected B, and kernel norms η^{−j−1/2}. It is plausible, and strictly a sketch.

### U5. Interface matching in Theorem C5.3, step 6

Step 6 identifies the projective tensor norm of the frozen kernel with the trace norm of Π_K A through the duality D. That is plausible, but the frozen definitions (`SpectralKernelSumsTendstoAlong`, `W′`, D) were, as the round says, read only as far as quoted.

### U6. Gap O near the edge for a ≠ ½

X(α, c) ≈ 0.25α at c = 0.9α gives an exponent ≈ 0.04dα, which reaches 1 at dα ≈ 25 even with (S) and (D). Theorem (c) requires |a − ½| ≤ α, and these cases have α > |c| + ½ (not Gap B) once α is large. So they are part of the row and remain open for large dα, as the round's "What remains open" says.

---

## 3. What holds

### 3.1 C2 and C5 (§1)

- **Lemma C2.1.**
  - (b): S′ − S ∈ Θ_s and G S = 0, so G S′ = S′ − S, which is −G M_e S′ by Prop 3.9.
  - (c): S′A_q v = S′qAS′v = (1 − G′)AS′v.
  - (a): G A(S′ − S) = A(S′ − S) because A preserves Θ_s, and G G′ = G′.
  - The block decomposition and the middle term −G M_e P′AΠ′_K follow.
- **Lemma C2.2.**
  - The representation Π′_E u = P′_s(χ_EU + C_E) is right, as are the piece-by-piece localisation (χ_EU by |χ_E| ≤ e^{−σ dist}, G′_s(χ_EU) by Theorem S5, ψ_iC_E and G′_s(ψ_iC_E) by h_i) and the near/far split of φ̂ in L²_s(∂S) (the pieces need not be holomorphic). All correct once F1 is repaired.
  - Π′_E A: the jets of Au are those of φ̂U, every integrand of Lemma C.1 carries φ̂ or the decaying e_j, and χ_Eφ̂ is small everywhere.
  - The hypothesis e^{−m_η} ≤ T^{C₀} holds at good cuts, because −m_η ≤ q_c − Φ̃ and |Φ̃| ≤ |Φ_c(t)| = O(log T). For averaged cuts one chooses t below average for both q_c and −inf Φ at once (a measure argument). At grid heights it holds through `hϑ_low` (U3).
- **Cor C2.3, Lemma C5.1 and Theorem C5.3.** The rank bound, additivity of Π′ in the cluster, the fringes at both ends, the corner term via Theorem 5.7 at order s with S7 and S11, and ‖Π_K A‖₁ ≤ 2·rank·‖Π′_K A‖ (Prop 3.9) for the kernel sums all check.

### 3.2 Lemma S12 and its consequences (§3)

- **Reduction.** J^σ = (1 − ∂²)^{m+1}J^{−β} with β = 2m + 2 − σ ∈ [0, 2), and the Leibniz piece has orders 2k − l − (2m + 2) ≤ −1.
- **Taylor terms.** h^{(j)}K_j, with K_j the multiplier (i∂_ξ)^j⟨ξ⟩^{−β}/j! of order −β − j. After (1 − ∂²)^{m+1} and J^{−σ}, the order is −l − j ≤ −1.
- **Remainder.** ∂_yR_N = −h^{(N+1)}(y)(y′ − y)^N/N!. The exponent count β + N − (k + l) ≥ β ≥ 0 is right (with F4). e^{ε₁|u|} is absorbed for ε₁ ≤ ¼.
- **Other versions.** The right-relative and negative-order versions are analogous.
- **Consequences.** Lemma S4″ and Theorem S5 at every s, hence Cor S6 and Theorem S7 at every s > 0. Multipliers on L²_s for non-integer s follow from the same commutator bound.
- **Numerics.** See §3.5.

### 3.3 Gap B (§2)

- **Prop B1.**
  - The extra residue at a zero inside the η-band enters I_η (via 1_{(t₁,t₂)}) and Ψ (via χ), so the coefficient is (χ − 1)(ζ_p).
  - |b_p′(ζ_p)| = (π/4α)/sin(πδ_p/2α) ≍ 1/(2δ_p) is exact.
  - ‖K(·, ζ_p)‖_{H₂} ≍ δ_p^{−3/2}.
  - **Numerically** (`referee/review_r8/mine/b1_scaling.py`): ‖K(·, ζ_p)‖_{H₂}·δ^{3/2} = 0.5050, 0.5005, 0.5001, 0.5000, 0.5000, and the residue term times δ^{1/2} = 1.0059 → 1.0000, for δ = 0.1 to 0.001. The δ_p^{−1/2} law holds.
  - The round's reading is right: this shows that the s = 0 interpolant cannot reach shallow zeros, not that Π′^{(s)} is unbounded.
- **Prop B2** is a sketch, correctly labelled. The 1/|B_{≠p}(ζ_p)| gap is real.

### 3.4 Gap O from classical inputs (§4), and the two sources

**Ghosh 1983, Corollary, p. 95** (read from the rendered page). For any λ ≥ 0 and T ≥ T₀(λ, a):

  ∫_T^{T+H}|S(t)|^λ dt = (Γ((λ+1)/2)/π^{λ+1/2})·H(log log T)^{λ/2}(1 + o(1)),

with T^a < H ≤ T and ½ < a ≤ 1 (p. 93). Ghosh notes that Selberg proved this for λ ∈ 2ℕ with better error terms.

- This is more than the mean square. With λ = 4 and H = T it is exactly the bound ∫_T^{2T}|S|⁴ ≪ T(log log T)² that round 8 uses.
- **(S) follows from it by Chebyshev's (Markov's) inequality, as round 8 needs**, with window A = 2 < 3, once the grid step is repaired (F3). With larger even λ every A > 0 is reached.
- **The mean square alone (λ = 2) would not suffice.** Chebyshev then gives a bad set of measure ≍ T(log log T)(log T)^{A−1}/ε², which is not o(T) for windows of length ≥ log T. Round 8's windows have length ≍ (log T)².

**Tsang 1986, (2.15), p. 379** (rendered from the scan). Citing Selberg ([6], Theorem 1):

  N(σ, T + H) − N(σ, T) ≪ H(H/√T)^{(1/2−σ)/2} log T,  for T^{1/2+ε} < H ≤ T, ε > 0, σ ∈ [½, 1].

- With H = T this is T^{1−(σ−½)/4} log T, exactly round 8's [M] form.
- With σ = ½ + δ, and the functional-equation symmetry β ↦ 1 − β for β < ½ − δ, it gives (D) for ζ with c(δ) = δ/4. This **matches** the use in Prop O13 step 1 (a Markov bound on the measure of t with more than ε log T off-band zeros within ρ).

**Prop O12.**
- The good set has radius ρ + (log T)².
- The lower count holds at y within ρ with log y = log T + O(1); the tail r > ρ is negligible since g_c(ρ) = T^{−C}.
- X_ε = 2πε/d.
- Far y is killed by the κ penalty.
- Averaging over I_g costs |I|/|I_g| = 1 + o(1) on a window chosen by Markov.
- ε → 0 by a diagonal argument.

All correct. **For ζ at a = ½, Cor O12.1 (exponent ¼ + o(1) for every α) now rests on Ghosh's Corollary [C], (Z1) and RvM**, not on memory.

**Prop O13.**
- The lower count of near-band zeros is the total minus the off-band zeros (≤ ε log T near good t, by (D) and Markov). The vertical part is near-band ≤ sup_{|w−c|≤δ}M_V(w) plus off-band o(log T) on average.
- At c = 0: sup M_V = πα (w = 0), g^δ_0 = G(x, iδ) by Lemma O8's symmetry, and ∫G(x, iδ) = 2πG₁(0, δ) = π(α − δ). Hence X_δ = πδ and the exponent is dδ/2 → 0.
- **For ζ this rests on Ghosh [C] and Tsang/Selberg [C].**
- It also works for |c| < α < |c| + ½, since only near-band zeros (inside the strip) are counted. Gap O is therefore not the obstacle in the Gap B range at a = ½.
- **On my V concern for c ≠ 0.** `r8_band_c.py` uses V = |c| + 0.02, while Lemma O8's V is set by all zeros, up to |c| + ½. The sup of G(x + iv, ic) over v is attained between 0 and c, because G decreases in v beyond max(0, c) and below min(0, c). So M_V(c) is the same for every V ≥ |c|, and the numbers stand.

### 3.5 Numerics re-run

| script | result |
|---|---|
| `r8_band_c.py` | **identical** to `out_r8_band_c.txt`, line for line |
| `r8_commutator.py` | the first **four rows (σ = 0.5, 1.25, 1.5, 1.75, i.e. s = 1, 2.5, 3, 3.5) are identical** to `out_r8_commutator.txt`. The fifth row (σ = 2.5, s = 5) was still computing at hand-back: dense 2048×2048 products on a machine at load average 17 from other sessions' Lean builds. The re-run keeps writing to `referee/review_r8/run/out_commutator_rerun.txt` |

Reading:
- ‖E(h)‖/ε at ε = 0.05 is 0.20, 0.51, 0.61, 0.71 and 1.01 for s = 1, 2.5, 3, 3.5 and 5. That is close to σ/2.5, consistent with the leading symbol σξ⟨ξ⟩⁻²h′/h. Right-relative norms agree to 4 digits.
- The script tests only inputs at |ξ| ≤ 8. That is adequate, since the symbol peaks at |ξ| ≍ 1.
- The near-edge growth X ≈ 0.25α at c = 0.9α is reproduced.

---

## 4. Probabilities

The round's arithmetic is right: 0.0485 and 0.0913 before its own discount, reported as 0.045 and 0.085.

Factor by factor:
- **C2** to 0.9: justified for α > |c| + ½ (checked, F1 repairable). I use **0.85**, because Lemma C₂'s constants are unevaluated and the interfaces are unmatched.
- **C5** to 0.85: I use **0.8**, because of the port interfaces, and because (a1)–(a3) need restating (F2).
- **(H_s)** 0.97: agreed (S12 checked).
- **Gap S** 0.82: I use **0.8** (Lemma C_{2m} is a sketch).
- **Gap B** 0.75: I use **0.72**, because Prop B1 shows the round-7 route cannot be extended.
- **Gap O for the row**: up from 0.45 to **0.5**. For ζ at a = ½ it is now proved from checked classical sources, and (S) and (D) are known for Dirichlet L-functions [M] [audit note: checked only in part. (D) holds by Montgomery 1969, Theorem 1, and (S) has only a secondary source, Fujii (V), p. 397]. Degree ≥ 2 has no located source, and near-edge a ≠ ½ with large dα is open (U6).
- **Formalisation** 0.37 (row) and 0.33 (instances): unchanged. (S) and (D) would enter as classical-input hypotheses, like the frozen (b).

| scope | product | mine | round 8 |
|---|---|---|---|
| **Row as stated** | 0.75·0.85·0.85·0.8·0.5·(0.8·0.97·0.72)·0.37 | **≈ 0.045** (range 0.03 to 0.06) | ≈ 0.045 |
| **Instances α < 2/d** | 0.75·0.85·0.85·0.8·0.95·0.559·0.33 | **≈ 0.075** (range 0.055 to 0.10) | ≈ 0.085 |

These are modelled judgements, not results.

---

## 5. Short summary

- **Proofs that hold.**
  - C2: the transfer identity and the super-polynomial middle term.
  - C5: the cosh-only fringe lemma and the assembly, modulo the #7871 port, the Gap O cuts and the interfaces.
  - Lemma S12, giving (H_s) and the Key Lemma for every s > 0.
  - Prop B1, with its δ_p^{−1/2} law confirmed numerically to 4 digits.
  - Props O12 and O13, given (S) and (D).
- **Failures.**
  - F1: Lemma C2.2's capped localisation weight fails for wide clusters; the uncapped weight repairs it.
  - F2: "the fringe lemma is false for the project's block" is an upper-bound argument, not a proof. Frozen (a) and (c) choose clusters existentially and are unaffected, but (a1) also needs restating, which the round omits.
  - F3: the grid step deriving (S) is misstated; it is repaired with one-sided control on adjacent cells.
  - F4: a trivial kernel bound in S12.
- **Sources.**
  - Ghosh's Corollary (p. 95) gives every moment λ ≥ 0, so (S) for ζ follows by Chebyshev with the fourth moment, as round 8 needs. The mean square alone would not suffice.
  - Tsang's (2.15) (p. 379) is exactly Selberg's density theorem in round 8's form and gives (D) for ζ with c(δ) = δ/4.
  - So **Gap O for ζ at a = ½ now rests on checked sources, for every α**: exponent ¼ with (S), → 0 with (S) and (D).
  - **(D) for Dirichlet L-functions** (single modulus, every δ > 0, c(δ) = 4δ/(3 − 2δ) − ε) is supplied by Montgomery's (1.1), as quoted by Hinz on p. 167. That is a secondary quotation of Montgomery 1969.
  - **(D) for Hecke L-functions of degree n ≥ 2 is not supplied.** Hinz's Satz A(a) has T-exponent 2n(1−σ) ≥ 1 on its range, and Satz A(b) and B fall below 1 only for σ > 1 − 1/(2n). Jutila's Theorem 1 falls below 1 only for σ > 4/5.
  - Neither Hinz nor Jutila concerns (S).
  - **Still without a checked source**: (S) and RvM for Dirichlet L-functions, and (S), (D) and RvM for degree ≥ 2.
- **Lean.** The (Z1) theorem exists for `explicitFormulaCompletedHeckeL`, but the frozen zero sets use `continuedCompletedHeckeL`, and the linking lemma is not written (U1).
- **Numerics.** `r8_band_c.py` reproduces exactly. `r8_commutator.py` reproduces in its first four rows; the fifth (s = 5) was still running at hand-back.
- **My probabilities.** Row ≈ 0.045, instances α < 2/d ≈ 0.075.
