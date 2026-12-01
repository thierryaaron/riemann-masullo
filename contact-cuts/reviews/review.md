# Referee report on `docs/writeup.md` (round 5, contact cuts at positive strip width)

Reviewer's scratch files: `referee/review_KL/run/` (copies of the author's scripts, re-run there) and
`referee/review_KL/mine/` (my own independent checks). Nothing in the document directory other than this file was
written; no repository checkout was touched.

## 1. Verdict in one paragraph

The mathematics of the s = 0 theory, the two identities and the Key Lemma is sound. I checked
every [P] proof in §§2–5 and §7 line by line and recomputed every explicit constant; I found no step
that fails. Theorem 3.2 (contour formula) and Theorem 3.4 (cut estimate) also pass independent
numerical tests that I wrote myself: agreement to 10⁻³⁰, and λ′/bound ≤ 0.11 over adversarial
configurations. All headline numerics reproduce exactly. The problems are in what the text *says*
about these results. The summary states the C3 law without its drop factor Q, which is
unbounded in general and grows like a power of T on the real line when a ≠ ½. The line-c version
of the corner estimate, needed for a ≠ ½, is asserted in a remark without proof. One s = 0-only
proposition is listed as "proved at every s". There is also a set of smaller qualifiers, citation
slips and numerical over-readings.

Count: **2 errors, 3 gaps, 18 imprecisions.**

## 2. What I re-ran or checked independently

| check | how | result |
|---|---|---|
| N3 push-through (Lemma 4.1) | re-ran `check_Gformula.py` | 1.68·10⁻¹¹ (s = 0), 4.43·10⁻¹⁰ (s = 2): as reported |
| N4 truncation (Lemma 4.2) | re-ran `check_truncation.py` | 6.61·10⁻⁸: as reported (only centre-line zeros are tested) |
| N5/E12 Key Lemma | re-ran `r5_keylemma.py lattice poisson far` | identical to `out_r5_keylemma.txt` digit for digit; the writeup's table matches |
| E13 near-boundary λ | re-ran 6 cases of `e13_nearbd.run` at default precision and at `KL_PREC_FAC=2.6, KL_PREC_ADD=150` | identical to 4 digits at both precisions; no precision artefact |
| E2 λ at contact cuts | re-ran 3 cases of `e2_twogaps.run` | 0.3907 / 0.4159 / 0.4201: as in `out_e2.txt` |
| F3 Gram check | re-ran `t_offline_sanity.py` | (G⁻¹)_jj = 1/(\|B_j\|²k) to 15 digits |
| **Theorem 3.2 (contour formula)** | **own script** `referee/review_KL/mine/contour_check.py`: 8 zeros (off-line, one double zero inside K and one outside, a zero at depth 0.03), Π′_K U by exact jet interpolation in K_B, versus 1_R U − B·(1/2πi)∮…, η = 0 and η = 0.02, 6 evaluation points inside and outside R; jets checked | agreement to ≤ 1.6·10⁻³⁰ everywhere; jets on K equal U's, jets off K equal 0 |
| **Theorem 3.4 (cut estimate)** | **own script** `referee/review_KL/mine/thm34_check.py`: exact λ′_K from my own cosh Gram code (mpmath, 60 digits) against A₀(c) + A₁(c,0.6)(Q_c(t₁) + Q_c(t₂)), with Q_c by quadrature; 13 random finite zero sets with off-line zeros; c ∈ {0, 0.5, −0.8}; random cuts and cuts 10⁻³ from a zero | bound holds in every case; max λ′/bound = 0.112 |
| constants | **own mpmath** `referee/review_KL/mine/constants_check.py` | π²/8 ✓; c₁(1/√2) = 3.708149 ✓; A₀(0) = 2.180341 ✓; A₁(0,κ) = 0.8454/1.0187/1.1939/1.6215 ✓; A₀(c), A₁(c, 0.6) table ✓ to 4 digits; M(r) equals the direct sup ✓; δ_P(ε₀) = 3.003·10⁻³, δ_M = 0.2314, δ_X = 0.2462 ✓; K₂ = 86.54 ✓; c_K(0) = 0.5902 ✓; K_Y(α = 1) = 1.72·10⁷ ✓; Ingham 6(1 − π²/24) = 3.5326 ✓; tail constant 7 ✓ (actual ≈ 4.2); C_m bound of Prop 7.4 holds (C_m = 9.3 against the bound 16.6 at s = 2, α = 1) |

There is no script in `num/` that checks the contour formula directly. The round-1 "15 digits" claim
rests on the Gram-diagonal checks (`dbg2.py`, `t_offline_sanity.py`), hence the own test above.

Script reading (bugs looked for): FFT sign and frequency conventions, P₊ symbol, the Blaschke
phase bookkeeping (`logB_line`: the far constants and the left/right branches are correct; the
divide-by-zero warnings come from the unused branch of `np.where` and are harmless), the
real-line evaluation and max-norm normalisation in `r5_keylemma.py`, the Gram kernels in
`kl.py`/`kls.py` (checked by hand against the integrals), and the cache keys in `Lam` (correct for
lattice indices; non-lattice entries are not cached). I found no bug. Two caveats:

- In `check_truncation.py`, `proj` uses `inv(Gm).T`. That equals `inv(Gm)` only because the zeros
  are on the centre line, so Gm is real symmetric. With off-line zeros it would need `.conj()`
  removed or reordered. Not triggered by the run.
- The E12 grid is periodic, and the 1/Δ² tail of M̃_e wraps around. Ψ′ shows no drift, while the
  correction term drifts by about 1%. This is consistent with the writeup's explanation of the
  3–4% drift at τ = 1280.

## 3. Findings

### Errors (claim false as stated)

**E1. §0 item 1, the status table and the §10 "C3" row: the C3 law is overstated.**
§0 says C3 is proved in M₀ "with the 1/T² law up to a factor (width + log T)^{1/2}|K|^{1/2}". The
bound of Theorem 5.7 carries more than that. It also has the factor (A₀ + A₁(Q₀(t₁) + Q₀(t₂))),
and its window W = (α/(π/4 − κ))(4 log T + max q₀(t_i)) contains the sup-drop. Both are measured
from the real line (c = 0). They are bounded only in special situations, for example centre-line
zeros at contact cuts (Theorem 3.6). For a ≠ ½ the writeup's own E14 shows that the drop from the
real line grows like L·c(α − c)/2α, i.e. like a power of T, even when every zero is on the critical
line. Theorem 5.7 itself is correct. The summary's unconditional reading is not, and "C3 (mathematics) … s = 0 proved" in §10 should say "proved
modulo control of Q (Gap O)". (See also G1.)

**E2. §6, "Proved at every s [P]": Proposition 7.2 is listed.**
Proposition 7.2 is the statement that *s = 0* results are uniform in the depth of the zeros.
Its proof uses |B| ≤ 1 and |B| = 1 on ∂S, i.e. the s = 0 structure. At s > 1, uniformity in depth is
precisely what §7.5 lists as open (Gap B). This is a false claim, or a mis-reference; probably
Lemma 7.1 or Prop 7.4 was meant.

### Gaps (proof incomplete, claim plausible)

**G1. The line-c version of the corner estimate (Remark 5.6.4) is unproved and unmarked, yet it
is needed for a ≠ ½.**
The pieces do not fit for a ≠ ½ as written:
- Prop 3.7 produces contact cuts on the line c.
- Theorem 3.4 controls λ′_K on the line c.
- Theorem 5.7 factorises through the real line. It therefore uses Λ′_K (bounded only via
  Theorem 3.4 at c = 0), Q₀ and q₀.

Remark 5.6.4 asserts that "the same proof works" with bumps p^{(c)}_τ. I checked the ingredients:
- the transform is (1/2π)·8α/((4α − c − iz)(4α + c + iz)), nonvanishing denominators on ∂S;
- the ⟨Δ⟩⁻² tail on ∂S;
- p^{(c)}_τ ∈ M₀;
- M_e f = ∫F(τ + ic)p^{(c)}_τ dτ;
- the tail estimate on the line c with q_c.

All hold, so this is routine. But it is neither proved nor marked [S], and §9 item 3 proposes the
restated (a2) as if it were available.

**G2. §6, "Reduction of the Key Lemma at order s [P]" ("Steps 1–5 go through verbatim").**
They do not go through verbatim:
- On L²_s(∂S), multiplication by B is not unitary, so P′_s ≠ P₊ − BP₊B̄. Lemma 5.4(2) has to be
  redone with the s-orthogonal decomposition.
- Step 3 needs the remark ‖ρy‖_{L²(∂S)} ≤ ‖ρy‖_{L²_s} before the s = 0 reproducing-kernel step is
  used.
- Step 4 needs ‖ρP_τ‖_{L²_s} ≲ ⟨τ⟩⁻¹.

Each is a line or two and the reduction is plausible. As written, it is a sketch labelled [P].

**G3. §7.3 Corollary [P] (continuity up to the boundary for finite zero sets).**
No proof is given. The statement also needs an explicit hypothesis: a zero that reaches the
boundary must have multiplicity at most ⌈(s−1)/2⌉. Otherwise the inadmissible jet functionals
blow up in (W^s)* and continuity of Π_K is not automatic. "Limiting functionals are linearly
independent" encodes this only implicitly.

### Imprecisions (needs a qualifier or correction; claim true once fixed)

1. **(Z) does not give B.** §3's standing hypothesis, Theorem 5.5 ("any zero set satisfying (Z)")
   and Prop 7.2 assume only (Z). The Blaschke product needs Σ e^{−π|γ_m|/2α} < ∞, as F3 item 3
   says. Without it Θ = {0} and Π′_K need not exist. This is harmless for L-functions, whose
   counts are polynomial.
2. **ε₀ ≤ 1.** Step 4 of Theorem 5.5 uses ε ≤ 1, but ε₀ = 1.72·10⁻³/α exceeds 1 when
   α < 1.72·10⁻³. Use ε₀ = min(1, 1.72·10⁻³/α). The δ's decrease with αε, so nothing else
   changes. The margin is thin: δ_X = 0.2462 at ε₀, and δ_X reaches ¼ at 1.75·10⁻³/α (my
   computation).
3. **Theorem 5.5 Step 2 is outside Lemma 5.1's hypothesis.** Lemma 5.1 is applied with
   σ = ⟨ε′y⟩², which is unbounded, while the lemma assumes "bounded with bounded inverse". The
   Schur kernel argument still works on the vectors involved (σ·(σ⁻¹B̄P_τ) ∈ L²).
   - The value δ_P(¼) is used but never evaluated. I get 0.449.
   - `r5_constants.py` still evaluates δ_P(½) for an older choice ε′ = π/(8α), while the text
     uses ε′ = π/(16α).
4. **Theorem 5.7, "Consequence".** What follows is
   (t₂ − t₁ + 2W)^{1/2}|K|^{1/2}T⁻² with W ≍ log T + max q₀. The text writes the first factor
   without the square root, which is weaker but true, and drops q₀. The |K| bound carries
   log(3 + t₂), not log T.
5. **§5.5 "extra factor … ≲ (log T)^{1/2}".** This holds only for width ≳ log T. For width O(1),
   (|K|(width + W))^{1/2}/(1 + width) ≍ log T. The dyadic application, where width ≍ 2^i, is
   unaffected.
6. **Theorem 3.6 "which is 4.5681e^η".** This should read "≤ 4.5681e^η". The status-table
   value "≤ 4.57" holds only in the limit η → 0.
7. **Status table, Prop 3.8: "∫e_m = π|Im ζ_m|".** The proposition proves
   ∫e_m ≤ π|v_m|. Equality holds for the majorant log|b_m| − log tanh, not for e_m.
8. **§9 item 3, proposed (a2).** The proposed (a2) has a (1 + width + log T)^{1/2} factor, but
   Theorem 5.7's W contains max q₀, which the proposal drops. It also mixes the grid indices k of
   `CornerBound` with contact cuts, without addressing how contact cuts meet the grid heights
   `T ω k`. Item 1 says contact cuts "remove the Classical input". That is true narrowly, but the
   new (a1)/(a2) need bounds on Q, which is Gap O (open).
9. **Dictionary rows mapping s = 0 results to frozen statements.** The rows "(a1) ↔ Thm 3.4/3.6 at
   s = 0 [P]" and "(a2) ↔ Thm 5.7 at s = 0 [P]" cannot be instances: every frozen statement
   carries `hs : 1 < s`, so no s = 0 result discharges a frozen `sorry`. The text elsewhere makes
   clear these are analogues; the table should say so.
10. **Lean locations behind the dictionary.**
    - `CoshIntervalSobolev` is not in `rm-7406f`, nor in any of the local checkouts.
      It exists only in the #7871 source,
      `research_poswidth/pr_src/Sec4b_CoshDensity_Isolated.lean:190`, with the stated
      weight 2cosh(2α log‖·‖)(1 + log²)^{s/2}.
    - `spectralJetBlockSum` and `Sec4b_ClusterLine`, which Frozen.lean imports, are not in
      `rm-7406f`; they are in `rm-7616` (`Sec4b_GeometricRecursion.lean:244`). Frozen.lean
      therefore elaborates against `rm-7616`, as its header says, not against `rm-7406f`.
    - "lines 733 and 2090" are cited in the reverse order of the names: 733 is
      `spectralBoundaryMultiplicity` and 2090 is `spectralStripMultiplicity`.
11. **E13 as quoted in Remark 3.5.3, §7.4 and §0 item 4.**
    - The "drop q" column is D = Φ(t) − inf_v Φ(t+iv), not q; q also contains Φ̃(t) − Φ(t) ≥ 0.
    - The quoted range "2.3–3.1" omits αL = 40, where the drop is 1.27.
    - The E13 "contact" cuts are gap-centre cuts 0.25h below the extra zero, not verified contact
      cuts; their drop is up to 1.12.
    - The "shadow" cut, 0.01 above a zero at depth δ, is inside the shadow only when δ ≫ 0.01. The
      measured drop is 0.000 for δ ≤ 0.01 and ≤ 0.9 at δ = 0.05. So "insensitive at cuts inside a
      near-boundary zero's shadow, δ ∈ [0, 0.5α]" is tested only for δ ≈ 0.2–0.5α.
    - s = 0 has no δ = 0 data, correctly marked n/a in the table but not in §0.
    - "Two gaps of 8 sites": 7 sites are removed (gaps of 8 spacings).
12. **Wrong section cross-reference.** §0 item 2 refers to "§5.8"; the literature section is §5.6.
13. **F1 citation detail.** Monguzzi's inner product comes *after* Theorem 2.1, not "above" it,
    and has no 1/2π. The (1/2π)Σ normalisation and the kernel constant (π/4α) are the author's
    own; I re-derived them and they are correct. Monguzzi's Theorem 2.1 is the Paley–Wiener
    equivalence; the isometry with M₀ is Plancherel on top of it.
14. **§5.6, Gröchenig–Klotz.** The Hölder–Zygmund classes Λ_r(𝒜) are defined in their §3.3;
    §5 characterises them (by approximation, and by Littlewood–Paley in Prop 5.17).
15. **§7.1 Hardy's theorem.** `External/HardyCriticalLine` (`CriticalLineZeroInfinitude.lean`)
    is for ζ. [Audit note: a further sentence here, from memory, on critical-line zeros of general Hecke L-functions was removed after the memory audit. No checked source covers degree 3 or more.]
16. **Lemma 4.2 with infinite Λ_far.** Π^{Λ′}_{Λ_far} for infinite Λ_far is not defined in §1.2,
    where Π_K is defined for finite K. It should be defined as (1 − G_{Λ′}) − Π^{Λ′}_{Λ_T} with
    Λ_T finite.
17. **F3 item 3, normalising constants.** For convergence of the product, b_m(∞_m) should be the
    limit at the end *away from* γ_m (y → −∞ for γ_m → +∞). "The side of the box being
    considered" is ambiguous. This is harmless, because only |B|, BP₊B̄ and ratios B(ζ)/B(w)
    enter.
18. **Theorem B box, "Edge case under RH".** The bullet "every (log T)⁻³-separated cut works" is not
    covered by Prop 7.4. That proposition needs global δ-separation of all zeros and a bounded
    count per unit, and separation is unknown even under RH. The writeup lists this case as not
    covered in §7.3, but the box's "open in general" could be read as including it.

Trivia, not counted:
- Lemma 4.1 exhibits only a right inverse. That suffices, since G = G(1 + M_eP′)(1 − M_eR), and
  the left inverse also holds by the symmetric computation.
- In Step 4 of Theorem 5.5, the attribution of the two split contributions is swapped for the
  second integral; the total is correct.

## 4. Section by section

**§1 (setting).** Correct. The weight relation w_cosh = (1 + e^{−4α|x|})w_max, the norm
equivalence, the jets ev_{ρ,r} = (−i)^r U^{(r)}(ζ_ρ) with ζ_ρ = γ − ib, boundary admissibility
r < (s−1)/2, the line c = a − ½, and the bound |φ̂(ζ)| ≤ ‖φ^{(n)}‖₁e^{R|Im ζ|}/|ζ|^n all check.
Π_K as "the element of V with the jets of u on K and zero elsewhere" matches
`spectralJetBlockSum q N jet f v K = Σ_{z∈K} Σ_m (f_{jet}∘q) ⊗ v_{jet}` with v = S x, given the
Markushevich biorthogonality in `Bases`.

**§2 (F0–F4).**
- F0 is correct. I verified M(r) against the direct sup.
- F2: the kernel K(ζ,w) = (π/4α)sech(π(ζ − w̄)/4α), the projection symbol, the y-kernels (½δ ∓
  i/(8α sinh), (1/8α)sech), the Poisson kernel of M̃_e and |K(y′ ± iα, y)| are all re-derived
  and correct.
- F3: the conformal identity with the half-plane factor, the modulus formula, |b_m| = 1 on ∂S,
  P′ = P₊ − BP₊B̄ and G′ = BP₊B̄ are correct.
- F4: b_w(ζ)k̃(w − ζ) = −K(ζ,w), the orthogonality, and holomorphy in w are correct.

**[C] sources** (all present in `dl/`; I read the cited places):
- Monguzzi 1504.00287 §2: Theorem 2.1 (Paley–Wiener), Theorem 2.2 (kernel, L² and a.e.
  boundary limits) and (2.4) (multiplier form of S) are as cited.
- Gindikin–Krötz–Ólafsson math/0601728, Appendix, Theorem 7.8: isometric Fourier isomorphism
  H²(T(Ω)) → L²(cosh λ dλ), Weyl-symmetrised. For the strip this is M₀ up to normalisation.
- Adamo–Neeb–Schober 2407.21123: §2 (6)–(9) give the unitaries Γ_ψ, Γ, Φ with √(derivative),
  for the strip {0 < Im z < β} (a shift of S with β = 2α). The appendix ("The strip S_β")
  realises H²(S_β) as the boundary graph.
- Garcia–Ross 1312.5018: (2.7)–(2.8), Theorem 2.16, and Prop 5.12 with the paragraph after it on
  derivatives are as cited. The division with equal norm is a one-line consequence.
- Gröchenig–Klotz 0904.0386: (1.1) and Prop 2.3 concern scalar matrices on ℤ^d, as said.
  Prop 5.17 is Littlewood–Paley (but see imprecision 14).
- Baskakov–Krishtal 1103.2748 (in `dl/r5_bk/`): Theorems 7.2, 8.2 and 9.1, and the §3.4
  announcement of a sequel, are as cited. The membership claims for 𝒜̃ (ℬ yes, 𝒲^{(1)} no) are
  heuristic and unused, as the author says.

**§3 (s = 0 theory): sound.**
- **Theorem 3.2.** Every step checks: residue at w = ζ; E ∈ K_B via F4; jets; uniqueness. The
  η ↓ 0 limit is right: (Z) and a uniform tail estimate make B continuous on the closed box, and
  the vertical sides are dominated by sec^{1/2}. My independent test agrees to 10⁻³⁰.
- **Lemma 3.3** is correct.
- **Theorem 3.4.** All three terms and both constants re-derived: Young with c₁; the Minkowski
  step; the substitution giving α^{−1/2}J_κ; the assembly into π^{1/2}A₁Q. My stress test also
  holds.
- **Lemma 3.6a** (a)–(c) and **Theorem 3.6** are correct (imprecision 6).
- **Prop 3.7** is correct. The log(4+n) bookkeeping in C₁ needs T ≳ 6, which T₀ absorbs. The
  maximiser argument, the location bound and the avoidance of zero heights are right.
- **Prop 3.8.** The Green-function computation g(v) = 2πG₁(v, v_m) and g(0) = π(α − |v_m|) are
  correct (imprecision 7).
- **Prop 3.9** is correct, with S′ − S = −GM_eS′ (any s).

**§4 (identities): sound.**
- **Lemma 4.1** is correct, including R = P′(1 + P′M_eP′)⁻¹P′ and the norm bound 2.
- **Lemma 4.2** is correct (imprecision 16).
- Numerics reproduce.

**§5 (Key Lemma and C3 in M₀): Key Lemma sound; C3 sound as a theorem, overstated in the
summary.**
- Lemma 5.1 (Schur with the 2×2 kernel) is correct.
- Lemma 5.2: the four-region partition is exhaustive; I re-derived each majorant. Region (i)
  Schur gives 8; (ii) and (iii) give HS 10π each; (iv) gives 5π. Total K₂ = 8 + 25π.
- Lemma 5.3: the dilation to ε𝒦_σ and the near and far parts are correct.
- Lemma 5.4: I verified algebraically that the three-term expansion gives exactly
  (1 + 2δ_P)²(1 + δ_M) − 1.
- Theorem 5.5: Steps 1–5 are correct and the constant is independent of Λ (imprecisions 1–3).
  Numerics (E12) reproduce; τ²‖AGp_τ‖ is flat.
- Theorem 5.7: main term (|τ| ≥ T − W ≥ T/2), tail (horizontal 7e^{−πW/4α} needs W ≥ 4α/π,
  satisfied; vertical e^{−(π/4−κ)W/α}e^{q}) and HS bound are all correct. It is stated with Q₀ and
  q₀ from the real line. E1 and G1 concern how it is summarised and used for a ≠ ½.
- §5.1: ‖X‖_{S₁(max)} ≤ 2‖X‖_{S₁(cosh)} is correct (√2 would do).

**§6 (s > 1).** Labelled honestly as reduced to (H_s) [S], apart from E2 and G2.

**§7 (boundary): Lemma 7.1, Lemma 7.3 and Prop 7.4 sound; the Corollary is a gap.**
- Lemma 7.1: the dual-norm formula, the continuity in the depth (domination by
  4x^{2r}⟨x⟩^{−s}) and the M_e bound are correct. Admissibility agrees with
  `spectralBoundaryMultiplicity s N = min N (Nat.ceil ((s-1)/2))` (Sec2.lean:733), and
  `spectralStripMultiplicity` (Sec2.lean:2090) is N inside and the cutoff at ±α.
- Lemma 7.3: k̂ is re-derived, q = 3, and the sum bound uses q²n² − 1 ≥ (q² − 1)n². The constant
  is 3.5326.
- Prop 7.4: the Gram form with m(x), the integration by parts with the kink 4α, the
  Schur/Bessel bound L(2‖m‖₁ + (π²/3)C_m), the lower bound via Lemma 7.3 on [−2X, 0], and the
  Riesz-basis projection bound B/A are correct. The C_m bound holds.
- Prop 7.2 is correct at s = 0 (imprecision 1).
- E8 and E13 reproduce (imprecision 11 on how E13 is read).

**§8 (numerics).** Every number I compared reproduces: E12 table and remarks, E13 table, E14 table
and the jitter maximum 0.66, E8 ranges, E11 range 0.75–0.78, N9 ranges. The E14 prediction
L·c(α−c)/2α is the correct horizontal average of the Green function, and the slope fits the
data (0.105 per unit L at c = 0.3).

**§9 (dictionary vs Frozen.lean and rm-7406f).** These match:
- `intervalSobolevDensity (-α) α s` = e^{2α|x|}⟨x⟩^s (Ch09 Sec2.lean:3069);
- `spectralZeroJet` = twist · (log‖g‖)^k (Ch10 Sec2.lean:716);
- `hardySobolevTestAction` = Haar convolution (Ch09 Sec3.lean:803);
- `geometricProjection` = `(Θ₀).starProjection`, i.e. G (Ch10 Sec4a.lean:79);
- `cornerWeight` and `cornerMultiplier` (defined in Frozen.lean) are e^{−4α|x|} and M_e;
- `clusterLocalNorm` is ‖M_e ∘ block‖;
- `stripZeroCount` counts distinct zeros;
- `sum_divisor_le_log_height_window` (VerticalStripZeros.lean:313) gives the multiplicity count
  ≤ K(1 + log(1 + |t|)) in height windows of radius 1 for |t| ≥ T, which yields (N) after
  enlarging A;
- `summable_divisor_div_one_add_abs_im_sq` (:351) gives polynomial counts, hence convergence of Φ;
- theorem (c) has `|a - 1/2| ≤ α` (§9 item 6 is right).

Mismatches: imprecisions 9 and 10. The per-type identification of `clusterLocalNorm` with λ_K and
the Haar normalisations are taken from scope.md by the author; I did not re-derive them either.

**§10.** The product of the table is 0.0245, as stated. The step from that product to ≈ 0.05
("one technology") is a judgement, not a derivation. The C3 entry 0.8 assumes Q control (E1, G1).

## 5. Verdicts

| part | verdict |
|---|---|
| s = 0 theory (§3) | **Sound.** All [P] proofs check, constants recomputed, Theorems 3.2 and 3.4 independently confirmed numerically. Add the Blaschke-condition hypothesis. |
| identities (§4) | **Sound.** Algebra verified; numerics reproduce. |
| Key Lemma (Thm 5.5) | **Sound** in M₀, uniformly in the zero set. Minor fixes: ε₀ ≤ 1, σ unbounded in Step 2. |
| C3 in M₀ (Thm 5.7) | **Correct as stated** (with Q₀, q₀). **Overstated in §0/§10** (E1). For a ≠ ½ it needs the unwritten line-c version (G1) or control of Q₀. |
| boundary results (§7) | Lemma 7.1, Lemma 7.3 and Prop 7.4 **sound**. Prop 7.2 sound at s = 0 only (E2). The Corollary is unproved and needs a multiplicity qualifier (G3). Theorem B is a target. Numerics are read slightly beyond what they test (imprecision 11). |
| dictionary (§9) | **Accurate on the objects that exist.** Frozen.lean targets `rm-7616`, not `rm-7406f`; `CoshIntervalSobolev` exists only in the #7871 source. No s = 0 result instantiates a frozen statement, since all assume s > 1. The proposed (a2) restatement drops the q₀-dependence. |

---

# Second round (revision of 2026-12-01, 1052 lines)

I re-read the whole revised write-up. I checked every changelog item against my first-round
findings, and checked the three new proofs (Theorems 5.5/5.7 on the line c, Proposition 6.1,
Corollary 7.1′) step by step. New scratch files: `referee/review_KL/run/r5_constants_v2.py` (copy of the
revised script), `referee/review_KL/out_r5_constants_v2_rerun.txt`, `referee/review_KL/run/rv_keylemma_c.py`.

## A. Status of the first-round findings

| finding | status | what I checked |
|---|---|---|
| E1 (C3 overstated) | **resolved** | §0 item 1, the status table, Theorem 5.7 and §10 now carry (A₀(c) + A₁(c,κ)(Q_c(t₁)+Q_c(t₂))) and W ∋ max q_c. The 1/T² law is claimed only where the drops are controlled (Theorem 3.6 now also gives q₀ ≤ η, which is correct, since inf_v Φ(t+iv) = Φ(t) there). |
| E2 (Prop 7.2 "at every s") | **resolved** | §6 now lists Lemma 7.1, Corollary 7.1′ and Prop 7.4 as the s > 1 results, and says that Prop 7.2 is s = 0 only. |
| G1 (line-c corner estimate) | **resolved** | see B.1; proof checked and constants recomputed; new numerical check |
| G2 (reduction to (H_s)) | **resolved** | see B.2; now a correct conditional reduction |
| G3 (Corollary) | **resolved** | see B.3 |
| Imprecisions 1–18 | **all resolved** | (B) added and used wherever B is needed; ε₀ = min(1, ·) with a monotonicity argument (I checked dδ_M/dt > 0 for all t = αε); truncation argument in Step 2; δ_P(¼) = 0.4491; Consequence of 5.7 and the §5.5 factor fixed; "≤ 4.5681e^η"; "∫e_m ≤"; §9 (a2) keeps max q_c and names the grid-height issue; dictionary rows say "analogue only"; Lean locations right (the lines 733/2090/3069 agree in `rm-7854` and `rm-7406f`, checked); E13 reading corrected (new δ = 0.2 and 0.05 rows checked against `out_e13.txt`); §5.6 cross-reference; F1 citation; GK Definition 3.19 (§3.3) and Theorem 5.9 (§5) checked in the PDF text; §7.1 Hardy theorem ζ only; co-finite Π_K; normalisation of the b_m (closed forms re-derived); Theorem B box. Trivia also fixed (left inverse in Lemma 4.1 verified). |

## B. The three new proofs

**B.1 Line c: §5.2, Theorem 5.5 for p^{(c)}_τ, Theorem 5.7 on the line c. Correct.**
- **§5.2.** p^{(c)}_τ ∈ M₀ for |c| < 3α ✓.
  - Transform (1/2π)·8α/((4α−c−iz)(4α+c+iz)) ✓.
  - On ∂S the real parts of the two factors are 4α − c ± α and 4α + c ∓ α, all > 2α ✓, so
    |P^{(c)}_τ| ≤ (4α/π)/((y−τ)² + 4α²) ✓.
  - m_α = max(1, 1/(4α²)) gives the ⟨y−τ⟩⁻² form ✓.
  - M_e f = ∫F(τ+ic)p^{(c)}_τ dτ: Fourier inversion of f e^{−cx}, and the pairing factor is in L²
    because e^{2cx}e^{−8α|x|}w_cosh ≤ 2 ✓.
  - ‖R_c‖ ≤ √π(A₀(c) + A₁(Q+Q)) is exactly what the proof of Theorem 3.4 bounds ✓.
- **Theorem 5.5, uniform in c.**
  - Step 1 uses the c = 0 representation for M_e y_τ ✓.
  - Step 2 with the truncations σ_R = min(σ, R) is now rigorous: log σ_R is ε′-Lipschitz,
    σ_R⁻¹ ≤ σ⁻¹ + R⁻¹, and the identity σ_R⁻¹P₊σ_R(σ_R⁻¹h) = σ_R⁻¹P₊h holds ✓. The split
    integrals (π/2)(1 + ε′²τ²/4)⁻² and (16/τ⁴)(π/2ε′) are correct ✓.
  - Steps 3–4: the I₂ split is now attributed correctly ✓.
  - The only c-dependence is through the uniform ∂S bound, so C_KL is independent of c ✓.
- **Theorem 5.7 on the line c.**
  - Main term ✓.
  - Horizontal tail: |sinh(X+iY)| ≥ |sinh X|; the L¹ norm 2 log coth(πW/8α) ≤ 7e^{−πW/4α} ✓.
  - Vertical tail:
    - ∫|U(t_i+iv)|dv ≤ ‖u‖(π/4α)^{1/2}αs₀ ✓;
    - the L² factor is (π/2α)(1−e^{−2})⁻¹(α/(π/4−κ))^{1/2}e^{−(π/4−κ)W/α}, which uses
      πW/2α ≥ 2 ✓;
    - the powers of α cancel ✓;
    - C_V(κ) is exactly the product of the constants ✓.
  - Choice of W gives T⁻⁴ ✓.
  - ‖𝒥_c‖_HS = C_KL(π/2)^{1/2} ✓, and C′ = C_KL(π/2)^{1/2}(7π^{−1/2} + 2C_V) ✓.
  - Size condition W ≤ T/2 ⟺ max q ≤ (π/4−κ)T/2α − 4 log T ✓.
- **Constants recomputed by hand.** s₀ = (4/π)·½B(¼,½) = 3.3385; C_V(0.6) = 1.9867;
  C_V(0.3) = 1.2278. All match `out_r5_constants.txt`.
- **New numerical check** (`rv_keylemma_c.py`, E12 Fourier model with p^{(c)}_τ):
  - centre-line lattice, τ²‖AGp^{(c)}_τ‖ at τ = 10/40/160/640:
    - 0.501/0.469/0.467/0.463 at c = 0 (reproduces E12);
    - 0.499/0.469/0.467/0.463 at c = 0.6;
    - 0.498/0.469/0.467/0.463 at c = −0.9;
    - 0.495/0.469/0.467/0.463 at c = 0.99;
  - zeros placed on the line c:
    - 0.536/0.496/0.494/0.490 at c = 0.6;
    - 0.652/0.576/0.571/0.567 at c = −0.9.

  The profile is flat in τ and essentially independent of c, as the theorem says.

**B.2 Proposition 6.1 (reduction to (H_s)). Correct as a conditional statement.**
- P₊ and M̃_e commute with ⟨x⟩^{s/2}, so P₊ is the L²_s-orthogonal projection onto H_s and
  0 ≤ M̃_e ≤ 1 on L²_s ✓.
- P′_s∘P₊ is the L²_s-orthogonal projection onto V′_s ✓, and 1 ≤ 𝒜̃_s ≤ 2 with the block form ✓.
- Step 1:
  - Lemma 4.1 at order s ✓;
  - the weak representation in H_s: e^{−8α|x|}w^s_cosh ≤ C_s, so the pairing factor is in L² ✓;
  - A is bounded on H_s (Schur with w(x)/w(x′) ≤ C e^{2α|x−x′|}⟨x−x′⟩^s) ✓.
- Step 3:
  - Lemma 5.4(3) is abstract and applies in L²_s given (H_s)(a) ✓;
  - ‖ρy‖_{L²} ≤ ‖J^{s/2}(ρy)‖ = ‖ρy‖_{L²_s} ✓;
  - the real-line step is an s = 0 statement about y ∈ H² ✓;
  - c_K(ε_s) < ∞ is why (H_s) asks 4αε_s/π < 1 ✓.
- Step 4:
  - ⟨x⟩^{2m} = Σ binom(m,j)x^{2j} ✓;
  - |∂^iρ| ≤ C_iε^iρ by Faà di Bruno from bounded derivatives of log⟨t⟩ ✓;
  - |∂^kP^{(c)}_τ| ≤ C_k⟨y−τ⟩⁻² (the k-th derivative of (a−iz)⁻¹ is k!|a−iz|^{−k−1}) ✓;
  - Leibniz, then ∫ρ²⟨y−τ⟩⁻⁴ ≤ I₁ ≤ 8π/(ε_s²τ²) ✓.
- Step 5 ✓.
- (H_s) is correctly marked [S].

**B.3 Corollary 7.1′. Correct.**
- (M) is equivalent to "if ρ_j ∈ ∂S then m_j ≤ ⌈(s−1)/2⌉ or ρ_j^{(k)} ∈ ∂S eventually" ✓. I
  checked the case of interior/boundary alternation, and that eventually the approach is to the
  same boundary line.
- Step 1: domination by 4x^{2r}e^{−2(α−β)|x|}⟨x⟩^{−s}, with β = α at boundary limits (integrable
  for r < (s−1)/2) and β = (α+|b|)/2 at interior limits ✓. Valid for either weight, since
  w ≥ e^{2α|x|}⟨x⟩^s.
- Step 2: linear independence of exponential polynomials, testing against C_c^∞ ✓.
- Step 3: the Gram formula Π_K u = Σ(Γ⁻¹d(u))_l r_l, with V = span{r_i} and the jets reproduced ✓.
- Step 4: convergence of Riesz vectors, Gram matrix, inverse and coefficient maps, uniform on the
  unit ball ✓.
- Distinct limit points (no merging) are part of the hypothesis, as needed.

## C. Re-runs this round

- Revised `r5_constants.py`, copied and re-run: output identical to `out_r5_constants.txt`.
  δ_P(¼) = 0.4491, δ_X = ¼ at αε = 1.7470·10⁻³, s₀ = 3.3385, C_V(0.3) = 1.2278,
  C_V(0.6) = 1.9867. Every value agrees with my independent mpmath values from round 1 or with
  the hand computation above.
- The probability product 0.75·0.85·0.7·0.8·0.55·0.405·0.4 = 0.0318 is right, and the stated
  sensitivity range 0.022–0.044 is right.

## D. New findings (all minor; no new errors or gaps)

1. **Imprecision, §10 item 2.** "Bound … by T^{o(1)}, or by O(log T) in the exponent of the
   dyadic sum" is ambiguous. What §5.5 shows suffices is Q_c, q_c = 2^{o(i)} = T^{o(1)}, e.g.
   Q, q = O(log T). Read as e^{O(log T)} = T^{O(1)}, it does not suffice.
2. **Imprecision, §9 table row (a2) and §10 "Status of C3".** At s > 1 the text says C3 needs
   "(H_s) and Gap S for ‖R_c‖". The tail ‖1_{N^c}R_c‖ in Theorem 5.7 also comes from the s = 0
   contour formula (Theorem 3.2), which does not describe Π′_K at order s. So the tail needs its
   own order-s estimate as well, e.g. round 3's shrunken contour, which is [S].
3. **Imprecision, §6 notation.** "Θ_s := Θ ∩ W^s; this includes the admissible boundary jets" is
   inconsistent: Θ of §1.2 at s = 0 has no boundary-jet conditions. Θ_s should be defined directly
   as the common kernel in W^s of all jets admissible at order s.
4. **Imprecision, §0 item 4 and §7.4 reading.** "For a fixed cut, λ_K varies by at most 3% … the
   same holds at s = 0". At s = 0 the αL = 20 shadow cut moves from 0.3984 (δ = 0.5) to 0.4115
   (δ = 0.002), i.e. 3.3%. The s = 2 claim (≤ 2.6%) and the 5% between-cut claim are right.
5. Trivia, not counted:
   - Lemma 5.3 does not actually need ε ≤ 1 (the dilation works for every ε > 0); only Step 4
     does.
   - In §10, "Round 4 gave 0.04 … multiplying the items independently (0.0245 here)": 0.0245 is
     this round's independent product; round 4's own column multiplies to ≈ 0.020.

## E. Verdict, second round

All 2 errors, 3 gaps and 18 imprecisions of round 1 are resolved. The three new proofs are
correct. I found no new error or gap, only the four small imprecisions in D.

The document is **sound enough to summarise publicly as partial progress**, provided the summary
keeps its labels:

- **What is proved, and in which setting.** The proved results ([P]) are in the one-type Hardy
  model at Sobolev order s = 0 (M₀), plus the boundary-jet results at s > 1 (Lemma 7.1,
  Corollary 7.1′, the model Prop 7.4).
- **No frozen statement is discharged.** Every frozen statement in `Frozen.lean` assumes
  `1 < s`, so no frozen `sorry` is discharged. The identification of the Lean objects with the
  one-type model, and the Haar normalisations, are taken from scope.md and not re-derived.
- **C3 is not unconditional.** C3 is a 1/T² law only where the drops Q_c, q_c are controlled.
  That is proved only for centre-line zeros at contact cuts (a = ½); in general it is Gap O,
  which is open, and for a ≠ ½ it rests on numerical evidence (E14).
- **What remains open:**
  - s > 1 (Gap S), sketch only;
  - (H_s), sketch only;
  - boundary/mixed zeros at s > 1 (Gap B), open;
  - C2/C5 and the contact-cut/grid-height bridge (fringe lemma [S]), not checked.
- **Numerics are evidence only ([N]).** E12–E14 are model numerics.
- **The probability (≈ 0.03) is a modelled judgement, not a result.**
