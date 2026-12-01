# Does the width-zero statement imply triple separation? (issue #7406, 2 < s ≤ 3)

This package holds one study for issue #7406 of a Lean formalisation project, in five rounds. Each round has a referee report. The package also holds the scripts, their outputs and the referees' re-runs.

**Provenance.** The study, the scripts and the referee reports were written by AI agents (Claude models). Each referee was a separate agent instance asked to look for errors. No human has checked any of it. Read every claim with that in mind. Claims carry markers: [P] means proved on paper in these notes, [P+C] proved on paper with a finite list of inequalities checked by computer in ball arithmetic (interval arithmetic with rigorous error bounds), [N] numerical evidence, [S] a sketch with a named gap, and [M] stated from memory and not checked against a source.

## The question

The issue concerns Theorem 10.4.3.5(2) of the source text (p. 472), in the case of **width zero**. In that case all the zeros considered lie on one vertical line Re w = a, and each zero is described by its height γ.

The setting uses the following objects.

- **Zeros of one angular type.** The zeros of one Hecke L-function. Over ℚ these are the zeros of one Dirichlet L-function.
- **Sobolev order s.** Functions of the height variable are measured in the Sobolev space H^{s/2}, whose norm weights the Fourier transform by (1 + τ²)^{s/2}. This study treats 2 < s ≤ 3.
- **Lift of a zero ζ.** The function ℓ_ζ of smallest H^{s/2} norm that equals 1 at ζ and 0 at every other zero.
- **Test.** A compactly supported smooth function on the idele class group. On the line it acts by multiplying functions of the height by a smooth bounded function M, its Mellin transform.
- **Row of a zero.** The trace norm b_ζ of the rank-one operator ("geometric block") attached to the zero. It equals a constant times the norm of (M − M(ζ))ℓ_ζ.
- **Row factor.** Φ_ζ, the H^{s/2} norm of (t − γ)ℓ_ζ. It is the part of the row that does not depend on the test.
- **The statement.** The open Lean statement: for every test, the trace norms of the sums of blocks over finite sets of zeros are bounded.
- **`LineTripleSep` (triple separation).** For every test there are c > 0 and N such that any three distinct zeros of one type, near height γ, are not all within c(1 + |γ| + size)^(−N) of each other. Here size is the archimedean size of the character. In words, no three zeros cluster super-polynomially tightly.
- **PolyΦ.** For each type, every row factor is bounded by a polynomial in the height: Φ_ζ ≤ C(1 + |γ_ζ|)^K.

The formalisation already proves, over ℚ, that the statement is equivalent to polynomial separation of zeros (`LinePolySep`) exactly when it implies `LineTripleSep`. **So the question is whether the statement implies `LineTripleSep`.**

## The answer in short

- **What is proved about the statement.**
  - A "first-moment lemma" (round 1). If a cluster of n zeros with diameter d has no other zero within distance 2r of its centre, then some zero of the cluster has row factor at least c·n^(−3/2)·r^(β/2)·d^(1−β), with β = s − 1. This holds whatever the zeros outside the window do.
  - **Link (R)** (round 2, Theorem R). The statement bounds every row factor polynomially in the height, that is, it implies PolyΦ.
  - **The characterisation** (round 2). In the one-dimensional model with a zero count, the statement holds for every test exactly when PolyΦ holds.
- **What it gives.** Run along a chain of growing clusters, the lemma gives a **weak** triple separation: diameter at least exp(−Q^c) for s < 3, and at least Q^(−C log Q) at s = 3, where Q is the height plus the size. It also gives a **reduction**: the statement together with `LineKSep(A)` implies `LineTripleSep`. Here `LineKSep(A)` says that no A distinct zeros of one type lie within a polynomially small interval. Both results used link (R), which round 2 proves.
- **Why the method cannot do better.** "Hidden triples" are synthetic zero sets, not zeros of any L-function. Each contains a tight triple surrounded by nested **screens**: rings of extra zeros at tuned positions that cancel the triple's influence as seen from outside. Round 3 proves, at the 19 values s = 2.05, 2.10, …, 2.95, that the row factors of a hidden triple stay below C·D^{1−β}, however many screens it has, once the scale D of its outermost screen is small enough (Theorem A). It then builds a synthetic zero set that satisfies the statement for every test, zero counting and relative separation, and fails `LineTripleSep` (Theorem B). So at those values of s these three properties alone cannot prove `LineTripleSep`. For the values of s between the 19 this is still numerical evidence only. For s = 3 see the next bullet.
- **The endpoint s = 3** (rounds 4 and 5).
  - The s = 3 family of rounds 1 and 2 (screens with ν = 4 and one tuned μ per level) does not hide uniformly in depth. Write R₀ for the ratio between the scales of successive levels. The row factor of the triple's middle zero grows by a factor c(R₀) per level, and c(R₀) > 1 once R₀ exceeds about 1.6·10⁹. This is numerical, and the referee confirmed it to depth 20 with independent code. The s = 3 claims of rounds 1 to 3 that rest on uniform hiding for this family fail, and those rounds now carry errata.
  - A different screen, the perfect s = 3 screen (μ\*, ν\*), solves both a dipole equation and a value equation. Its existence is certified in ball arithmetic. For it, hiding is uniform in depth numerically, up to R₀ ≈ 10³² (Conjecture A₃).
  - Round 4 proves Theorem B at s = 3 given the fixed-depth hypothesis FD, which says that for each fixed number L of levels, max Φ ≤ C_L(R₀/D)^a for large R₀ and small outer scale D, with a independent of L.
  - Round 5 proves FD for both screens, the perfect screen (μ\*, ν\*) and the untuned ν = 4 screen (μ_∞, 4). The second uses at every level the one value μ_∞ that solves the dipole equation at ν = 4. For each L, every zero has Φ ≤ C_L(1 + log R₀)^(L+2)(1 + log 1/D)^(1/2)·R₀/D, which gives FD with a = 2. With the reduction of round 4, Theorem B at s = 3 holds at [P+C], given Krawczyk and Sylvester [M] and the round-2/3 items as passed. One referee instance checked this, and no human has. The referee's status also listed (K) [M]. The addendum `round5/k_sector.md` has since proved (K), as explained below.
    - (K) is the expansion of the s = 3 kernel k(x) = 2|x|K₁(|x|) near 0 as 2 + x²(log|x| + κ), with a remainder of order x⁴ log(1/|x|), on a complex sector around the positive axis. Here K₁ is a modified Bessel function, and κ = γ − ½ − log 2 with γ Euler's constant. Round 5 first took the expansion from memory, from the series of K₁ in the NIST Digital Library of Mathematical Functions (DLMF 10.31.1). The addendum `round5/k_sector.md` proves it on paper from the Lean formula that writes k as an integral of heat kernels, with explicit constants and with no fact about Bessel functions. Its numerical check is `k_sector_check.py` → `k_sector_check.out`. The coordinating instance checked the addendum line by line, and no separate referee instance or human has.
    - Krawczyk's theorem is the test in interval arithmetic that certifies a unique root of a system of equations in a box. Sylvester's criterion says that a symmetric matrix is positive definite when its leading principal minors are positive. Both are used from memory, as in rounds 3 and 4.
    - The round-2/3 items are the results of rounds 2 and 3 that the reduction of round 4 §6.1 cites. Their referees passed them.
  - A₃, uniform hiding in L for the perfect screen, stays open. So does FD for the tuned family of rounds 1 and 2 (ν = 4, with μ tuned separately at each level), for which round 5 gives a sketch [S]. The sharpness of the rate Q^(−C log Q) at s = 3 would follow from A₃ and is open too.
- **What is not decided.** Whether the zeros of actual Dirichlet L-functions satisfy `LineTripleSep`. Nothing here bears on that.

## Status, following the referee reports

| claim | status, as the referee reports put it | where |
|---|---|---|
| First-moment lemma | proved. review_triple checked each step | report §2.1, review_triple |
| Numerics of round 1 | reproduce digit for digit in the referee's re-runs (review_triple) | `attack_triple/`, `referee/` |
| Moment lemma ‖(x − ζ)^j ℓ_ζ‖ ≤ C_{σ,j}Φ_ζ, and localisation relative to Φ | review_round2: holds | round2 §1.2 |
| Link (R), Theorem R | review_round2: "holds. No real gap". Absolute constants and one clash of notation still need tidying (F3) | round2 §1.3 to §1.5 |
| Converse row bound, and the characterisation (statement ⇔ PolyΦ) | review_round2: holds on paper in the one-dimensional model with zero counting. The Lean form needs the extra hypotheses of the existing Lean converse (U1) | round2 §1.6 |
| Weak triple separation, and the reduction to `LineKSep(A)` | now rest on (R), which is proved. review_round2 gives each probability 0.85 | report §2.3, §2.5, round2 §1.7 |
| Lean plan, statements L1 to L7 | a plan of about 4,700 to 7,000 lines (round 2 §3). review_round2 gives 0.25 to it landing within 1.5 times that | round2 §3 |
| Theorem A: uniform hiding in depth, and the law max Φ ≤ C·D^{1−β} for outer scale D, at s = 2.05, 2.10, …, 2.95 | [P+C]. review_round3: holds, with no error in any [P] or [P+C] step. The three finite checks (C1) to (C3) in ball arithmetic, on which the proof rests, were independently re-implemented and pass at all 19 values. D₀ and C are not explicit, and D₀ can be astronomically small near the ends of the grid (U3) | round3 §1 to §4, review_round3 §3.1 to §3.4 |
| Theorem B: the synthetic refutation at the same 19 values | [P+C], given round-2 items that their reviews passed. review_round3 found the assembly to hold, and its second round found that it "goes through" with Lemma 5.2 | round3 §5, review_round3 §3.5, §6.2 |
| Lemma 5.2: the moment lemma and the row bound for infinite synthetic zero sets | review_round3, second round: holds. For Theorem B it resolves the open point U3 of review_round2 | round3 §5.2, review_round3 §6.1 |
| s = 3, and the values of s between the 19 | Not proved between the 19 values, where there is a numerical scan only. For s = 3 round 3 §6 says where its proof breaks. Rounds 4 and 5 prove Theorem B at s = 3 by another route, and the round-4 and round-5 rows below give the current status | round3 §6, §7 |
| Illustrations of round 3 at s = 2.5 | numerical. The levels interleave there, so they lie outside the geometry of the proof (review_round3 F2, fixed in the revision) | round3 §0, §4.7 |
| Round 4, R: the observations E4 of an exploratory notebook reproduced with independent code | review_round4: "**holds** [N]." "My re-run of every round-4 output is identical" | round4 §1 |
| Round 4, claim F1: the locality rate of E4 is c(R₀)², with c(R₀) the per-level transfer factor of the even (value and quadrupole) sector, and not R₀^(−1/2) | review_round4: "**holds** [N]." Its deep profiles give "c(R₀) = 0.0571(ln R₀ − 3.69) to 3 digits between 10⁸ and 10¹², and to 0.1% up to 10⁵⁰" | round4 §1.2, §2.1 |
| Round 4, claim F2: uniform hiding fails for the s = 3 family of rounds 1 and 2 once R₀ > R_crit | review_round4: "**holds** [N], and is stronger than stated." The middle zero's Φ "keeps growing by 1.3672 per level up to L = 20", and "10⁹ < R_crit < 10¹⁰, and R_crit ≈ 1.6·10⁹" | round4 §2 |
| Round 4, W: the exact energy identity (4.1) | review_round4: "**holds** [C], re-derived by summation by parts. The causal reading (even chain ⇒ c ∝ ℓ) is [S], as labelled" | round4 §4.1 |
| Round 4, S1: the port form of the level identity, Sherman–Morrison, and q = 1 as the s = 3 dipole screen | review_round4: "**holds** in substance", with three minor failures, F1 to F3, in the hypothesis of Lemma 3.1, the transmission formula of consequence 3 and the scope of the correction to round 3. All three are corrected in the revision | round4 §3.1 to §3.3 |
| Round 4, C1: the root μ_∞ of q(μ, 4) = 1 certified | review_round4: "**holds** [P+C]. Re-run identical, and independently re-certified" | round4 §3.4 |
| Round 4, S2: the perfect screen (μ\*, ν\*) certified | review_round4: "**holds** [P+C]. Re-run identical, independently re-certified." The second root "is the image of the first under μ ↦ ν/μ", "so it is the same screen read from the other end" | round4 §4.3 |
| Round 4: e = 0 is the right value condition | review_round4: "**holds** as the formal β → 2 limit [C]." "A derivation from the s = 3 kernel itself is still missing (U3)" | round4 §4.2, §4.4 |
| Round 4, A: uniform hiding for the perfect screen | review_round4: "**holds** as [N]." The values at R₀ = 10³⁰ "are good to 2·10⁻¹⁰ relative, but the same strings fail at R₀ = 10⁴⁰ (U4)" | round4 §5 |
| Round 4, K: the Kantorovich argument is not needed | review_round4: "**holds** as [S]" | round4 §7 |
| Round 4, B: Theorem B at s = 3 given FD | review_round4: "**holds** [P given FD] [C]. Every round-2/3 item it cites holds at σ = 3/2" | round4 §6.1 |
| Round 4: FD and the proof plan of §6.3 | review_round4: "**unclear** (U1, U2). FD is plausible [N]. Step 3 is harder than 'constant chasing', and step 5 loses √L, which is harmless for FD but fatal for A₃." The revision records separate plans for FD and A₃. Round 5 now proves FD (rows below) | round4 §6.2, §6.3 |
| Round 4, T: 2 < s < 3, and the extrapolation to s = 3 | review_round4: "**holds** as [S]/[N]." The referee continued round 3's screen branch to s = 2.99999, and "the direct continuation settles the point (s → 3⁻ end is regular)" | round4 §8 |
| Round 4: consequences for rounds 1 to 3 | review_round4: "Round 4 amends round 3 §6 in several places, and rounds 1 and 2 in their s = 3 assembly and sharpness claims." Its full list (§4) is now carried as errata in rounds 1 to 3 | review_round4 §4 |
| Round 5, H: hierarchical coordinates. A lift is a combination of kernel functions centred at the zeros, with coefficients c, and its squared norm is cᵀGc, where G is their Gram matrix, the matrix of kernel values at the differences of the zeros. For each level, the new coordinates are the cumulative value, dipole and quadrupole of the levels inside it (the sums of c_i, c_it_i and c_it_i² over them) and the part of the level that carries none of these moments. In them cᵀGc is block diagonal at leading order, with one even and one odd block per level (even and odd under t ↦ −t) | review_round5: "**holds**. I re-derived it by hand and checked it to 10⁻⁹⁶–10⁻¹²¹ with my own code" | round5 §2, §3 |
| Round 5, B: the leading blocks in closed form. The odd blocks grow linearly in ℓ = log R₀, and the even blocks do not depend on ℓ. The indefinite even chain of round 4 (the term of weight ℓ in its identity (4.1) that couples cumulative value and quadrupole, which has no sign) becomes a coupling of size ℓ/R₀ between adjacent blocks | review_round5: "**holds**", with a wording fix for the even blocks. The revision applies it | round5 §3.1 to §3.3 |
| Round 5, C: the blocks are positive for both screens once R₀ is large and D small, with explicit thresholds | review_round5: "**holds with correction**. For ν = 4 the D threshold is D ≤ 0.0976, not 0.053." "The stated value is conservative, so no logical damage." The revision corrects it | round5 §3.3, `certify_blocks.out` |
| Round 5, U1(a): part (a) of the plan for FD in review_round4 U1. The scaled Gram matrix is G written in the hierarchical coordinates, each scaled to its level. Its leading-order pencil (the leading part, an affine function of ℓ) has an explicit determinant, a nonzero polynomial of degree L in ℓ | review_round5: "**holds** for the report's own pencil A_lead." "What FD needs (invertibility with poly(ℓ) bounds) is obtained by another route" | round5 §3.4 |
| Round 5, T (Proposition 5): the even transfer in closed form. In a leading-order one-way model (the kernel truncated to 2 + x²(log\|x\| + κ), with the feedback of outer levels on inner ones and the other terms of relative order R₀⁻² dropped), the per-level factor c(R₀) is the spectral radius (the largest absolute value of an eigenvalue) of an explicit 2 × 2 matrix T(ℓ). Its spectrum does not depend on ℓ exactly when the value condition e = 0 of round 4 holds | review_round5: "**holds** as algebra in the leading-order one-way model [P]." "Its identification with the true transfer is [S]+[N], as labelled." The open point U3 of review_round4, a derivation of e = 0 from the s = 3 kernel, is "answered in the leading-order model" | round5 §4.1 |
| Round 5, T′: T(ℓ) against the measured transfers of round 4 and its referee, and the value of R₀ where the model's factor reaches 1 | review_round5: "**holds as [N]**. Every quoted measured value matches the files in `round4/` and `round4/review/`." The model is 5% low at R₀ = 10², and R_crit = 1.6179454·10⁹ ± 40 "is a [P+C] enclosure of a model quantity only" | round5 §4.1, §4.2 |
| Round 5, Lemma C: coupling bounds. Outside the leading blocks, the entries of the scaled Gram matrix between blocks k and k′ are at most C_L(1 + ℓ)R₀^(−\|k−k′\|). The exception is the odd pair of the top two levels, where the remainder of the kernel expansion gives C_L D²(1 + log 1/D). The proof sorts the terms of cᵀGc into six classes, (T1) to (T6) | review_round5: "**holds with corrections**. The enumeration (T1)–(T6) is complete, and every order checks by hand and in my own numerics." The revision applies its corrections to the bound (i) inside a block and to the items (T5) and (T7) of the proof. "[P] given (K) [M], with constants not explicit" | round5 §5 |
| Round 5, Lemma D: the inverse of the scaled Gram matrix decays like ((1 + ℓ)/R₀)^d between blocks at distance d, with the odd blocks of the top two levels merged into one. The proof expands the inverse in a geometric (Neumann) series and bounds each term by counting the paths between blocks that it sums over | review_round5: "**holds** given L-C." "The Neumann series, path count, merged-top distance and exponent pattern all check" | round5 §6 |
| Round 5, Theorem 1 (FD): for each L, every zero has Φ ≤ C_L(1 + ℓ)^(L+2)(1 + log 1/D)^(1/2)·R₀/D once R₀ is large and D small. This holds for the perfect screen, for its image under μ ↦ ν/μ (the second root of round 4 S2) and for the untuned ν = 4 screen, so FD holds with a = 2 | review_round5: "**holds with correction**." The bound first stated, with R₀ + 1/D in place of R₀/D, "is **not proved**". "FD with a = 2 (any a > 1) still follows." The shape R₀ + 1/D is [N], and a repair route is [S] | round5 §7.2 |
| Round 5, B₃: Theorem B at s = 3, by round 4 §6.1 with FD from Theorem 1 | review_round5: "**holds**, at [P+C] given (K) [M], Krawczyk and Sylvester [M], and the inherited round-2/3 items." It was checked by one referee instance, with no human check | round5 §7.3 |
| Round 5, FD-N: numerical checks of FD, of the shape of the bound and of the conditioning of the scaled Gram matrix, for depths up to L = 8 | review_round5: "**holds [N]**. Two small descriptive slips." The revision corrects both | round5 §8 |
| Round 5: FD for the tuned family of rounds 1 and 2 | review_round5: "**[S], fair**" | round5 §9 |
| Round 5: A₃, uniform hiding in L for the perfect screen | review_round5: "correctly **not proved**" | round5 §9 |

Rounds 1, 3, 4 and 5 were revised after review. The report (`report.md`) has the referee's five corrections applied, marked [corrected]. `round3/round3.md` was revised in place, with the passages marked "[revised after review]", and the second round of `round3/review_round3.md` checks every one of them. Round 2 was not revised. Its failures F1 to F3 are minor, and round 3 cites round 2 only for items that review_round2 passed. `round4/round4.md` was revised in place in the same way, for the failures F1 to F4 of `round4/review_round4.md`, with its unclear points U1 to U4 added as open points. No referee has checked that revision. The line numbers that review_round4 cites in `round4.md` are those of the reviewed version. `round5/round5.md` was revised in place for the errors E1 to E8 of `round5/review_round5.md` and the corrected sentences of its §3, with each changed passage marked "[corrected after review]" and a list of E1 to E8 at the top. No referee has checked that revision either.

**Rounds 1 to 3 now carry round-4 errata.** `report.md`, `round2.md`, `round3/round3.md`, `review_triple.md` and `review_round2.md` each have an erratum paragraph at the top and a note "[Erratum (round 4): …]" at each place that review_round4 §4 lists. The text the referees saw is otherwise unchanged. The paragraph at the top adds two lines to each of these files, so line numbers that other documents cite in them, in `../AUDIT_FIXES.md` and in review_round4 §4, are now 2 too low. These errata say that FD is open. Round 5 now proves FD, at the status given above, and the errata were left as they are.

The report, `review_triple.md` and `review_round2.md` also carry notes in square brackets that begin "Audit note". They were added after review, when a separate audit checked every claim the notes make from memory, and `../AUDIT_FIXES.md` lists each one.

## Probabilities

These are modelled judgements, not results. review_round4 gives no probabilities. The s = 3 entry of review_round3 (0.75) predates rounds 4 and 5. review_round5 gives two probabilities, which are also modelled judgements. FD as corrected is correct with probability about 0.9, and Theorem B at s = 3 holds given the inherited items with probability about 0.85.

| outcome | report | review_triple | round 2 | review_round2 | review_round3 |
|---|---|---|---|---|---|
| Synthetic refutation: a synthetic zero set satisfies the full statement, zero counting and relative separation, and fails `LineTripleSep` | 0.9 | 0.8 | 0.9 | 0.85 | 0.94 at the 19 certified values (second round), 0.88 for every s in (2, 3), 0.75 at s = 3 |
| Theorem A at the 19 certified values | not given | not given | not given | not given | 0.95 |
| (R) true | not given | not given | 0.93 | 0.9 | 0.9 |
| Statement ⇔ PolyΦ, on paper | not given | not given | [P] | 0.88 | not given |
| The reduction (statement and `LineKSep(A)` imply `LineTripleSep`) is correct as written | 0.8 | 0.7 | 0.88 | 0.85 | 0.85 |
| Weak triple separation follows from the statement | not given | 0.7 | 0.88 | 0.85 | 0.85 |
| `LineKSep(A)` is known for Dirichlet L-functions | about 0.02 | about 0.02 | about 0.02 | about 0.02 | about 0.02 |
| An unconditional proof that the statement implies `LineTripleSep` is found | about 0.02 | about 0.02 to 0.03 | about 0.02 | about 0.02 | about 0.02 |
| Lean statements L1 to L7 within 1.5 times the estimate | not given | not given | 0.3 | 0.25 | 0.25 |

## Reading order

1. This README.
2. `report.md`, in this order:
   - §0, the verdict.
   - §1, the setting and the identities for the row factor.
   - §2.1, the lemma.
   - §2.3 and §2.5, the chain and the reduction.
   - §3, the hidden triples, with §3.5 for the assembly.
   - §7, the limits.
3. `review_triple.md`: failures F1 to F5, unclear points U1 to U4, the checks that hold, and the referee's probabilities.
4. `round2.md`: link (R) through the moment lemma (§1), the characterisation (§1.6), localisation without separation (§2) and the Lean plan (§3).
5. `review_round2.md`: the referee report on round 2.
6. `round3/round3.md`: Theorem A (§2 to §4), Theorem B and Lemma 5.2 (§5), and why the proof does not reach s = 3 (§6).
7. `round3/review_round3.md`: the referee report on round 3, with its second round (§6) on the revised text.
8. `round4/round4.md`: the endpoint s = 3. The even-sector obstruction for the family of rounds 1 and 2 (§2), the s = 3 dipole screen q = 1 (§3), the energy identity and the perfect screen (§4), uniform hiding for it (§5), and Theorem B at s = 3 given FD (§6).
9. `round4/review_round4.md`: the referee report on round 4, with the list of errata for rounds 1 to 3 (§4).
10. `round5/round5.md`: FD at s = 3 for every depth. The revision paragraph at the top, the hierarchical coordinates and the leading blocks (§2, §3), the even transfer in closed form (§4), the coupling and inverse bounds (§5, §6), Theorem 1 and Theorem B at s = 3 (§7), and the numerics (§8).
11. `round5/review_round5.md`: the referee report on round 5.
12. The numerics in `attack_triple/`, `research_7406_mid/`, `round2/`, `round3/`, `round4/`, `round5/` and `referee/`.

The documents also cite material that is not included: the scope notes `scope_7406_forward/scope.md` and `attack.md`, the report of the earlier study `research_7406_mid`, the frozen Lean statements `Frozen.lean`, a local Lean file `build_7406frac/line/FrozenCheck.lean` that restates delivered theorems of #7921, two local listings of Lean signatures (`integ/sig/sig_head.txt`, `f127/after_all.txt`), and Lean files of the formalisation in the checkout `rm-7406f`. Where the report names `scope_7406_forward/attack_triple/`, the files are in `attack_triple/` here.

Round 4 and its referee also cite an exploratory notebook that is not included, `bluesky/shed/notebook.md` (the "shed"), with its entries E4 and E7, its scripts `bs16_jac.py` and `bs16_phi.py`, and the output `bs16_phi_1e3.out`. Round 4 calls the author of the E4 observations "the tinker". Rounds 2 to 4 and review_round2 call the agent that set each round's tasks "the coordinator".

## Layout

- `report.md`: round 1, with the referee's corrections.
- `review_triple.md`: the referee report on round 1.
- `round2.md`, `review_round2.md`: round 2 and its referee report.
- `round3/`: round 3 (`round3.md`), its referee report (`review_round3.md`), its scripts and their outputs.
  - Part of the proof, in ball arithmetic: `certify_screen.py` → `certify_screen.out` (with an identical re-run, `certify_screen.out2`) and `certify_grid.py` → `certify_grid.out`, the checks (C1) to (C3) at s = 9/4, 5/2, 11/4 and at the 19 values.
  - Numerical only: `check_identities.py`, `check_screen_hat.py`, `family_check.py` with its driver `run_family.sh`, `scan_screens.py` and `explore_leak.py`, each with its outputs.
  - `certify_screen_s.py` → `certify_screen_s.out`: a failed attempt at a continuum in s, kept for the record. It certifies nothing.
  - `review/`: the referee's re-runs (`rerun_*.out`, driver `run_reruns.sh`) and own checks: an independent version of (C1) to (C3) (`indep_krawczyk.py`), the kernel lemmas (`kernel_check*.py`), the screen centres (`centre_compare.py`), the dipole after one screen (`onescreen_check.py`) and an independent computation of the family of Theorem A in ball arithmetic (`indep_family.py`, drivers `run_indep*.sh`).
- `round4/`: round 4 (`round4.md`), its referee report (`review_round4.md`), its scripts and their outputs.
  - Part of the proof, in ball arithmetic: `certify_s3.py` → `certify_s3.out`, the checks (D1) to (D4) for the s = 3 dipole screen at ν = 4 and ν = 6.67, and `certify_s3_star.py` → `certify_s3_star.out`, the checks (S1) to (S4) for the perfect screen (μ\*, ν\*). The box centres are in `centres_s3.txt` and `centres_s3_star.txt`.
  - Numerical only, regenerated by the driver `run_all.sh`: the libraries `kser.py` (the kernel series) and `s3lib.py` (configurations, Gram matrices, Φ), and `check_kernel.py`, `explore_hom.py`, `solve_r2.py`, `jac_check.py`, `profile.py`, `even_mode.py`, `even_scan.py`, `even_scan2.py`, `branch2.py`, `branch2_profile.py`, `even_eq.py` and `fix_family.py`, each with its outputs. The odd columns of `branch2_profile*.out` and `even_scan2.out` carry a float/decimal mismatch in ν, explained in round4 §4.4.
  - `review/`: the referee's files.
    - Re-runs: copies of the round's scripts, run through `runner.py` by `run_all_review.sh` and compared in `rerun_compare.out`, and `rerun_certify_s3*.out`.
    - An independent re-certification of (D1) to (D4) and (S1) to (S4) in mpmath interval arithmetic: `indep_certify.py` → `indep_certify.out`.
    - An independent Φ code in ball arithmetic: `indep_phi.py` and `indep_mid.py`, with the outputs `indep_*.out` and the deep runs `deep_*.out` (driver `run_deep.sh`).
    - The continuation of round 3's screen branch to s = 2.99999: `s_to_3.py` → `s_to_3.out`.
    - The even transfer at and near ν\*: `even_transfer_scan.sh` → `even_transfer_scan.out`.
    - The checks behind its F1 to F4 and U1 to U4: `inversion_check.py`, `onelevel_transmission.py`, `round_screen_defect.py`, `odd_profile.py`, `profile_radii.py` and `branch2_profile_radii.py`, each with its output, and `screen_truncation.out`, `screen_sensitivity.out` and `float_decimal_mismatch.out`, which have no stored driver.
  - The run logs `run_all.log`, `review/run_all_review.log` and `review/run_deep.log` are left out. Each holds the word "done" or nothing.
- `round5/`: round 5 (`round5.md`), its referee report (`review_round5.md`), the addendum `k_sector.md` proving (K) with its check `k_sector_check.py` → `k_sector_check.out`, the scripts and their outputs.
  - Part of the proof, in ball arithmetic: `certify_blocks.py` → `certify_blocks.out`, the checks (B1) to (B5) that the leading blocks are positive and the enclosures (B6) of the data of the even transfer, on round 4's boxes. It reads the box centres from `../round4/centres_s3.txt` and `../round4/centres_s3_star.txt`. `certify_blocks.rerun.out` is the author's re-run, identical to `certify_blocks.out`.
  - Numerical only, regenerated by the driver `run_all.sh`: the libraries `fdlib.py` (kernel, configurations, Gram matrices, Φ), `hier.py` (the hierarchical coordinates) and `leading_model.py` (the level data and the matrix T(ℓ)), and `hp_screens.py` (both screens to 150 digits, written to `centres_hp.txt`), `even_block_check.py`, `check_even_response.py`, `explore_scaling.py`, `explore_jacobi.py`, `explore_A.py`, `check_decay.py` and `fd_numerics.py`, each with its outputs.
  - `review/`: the referee's files.
    - Re-runs: `certify_blocks_copy.py` → `rerun_certify_blocks.out`, and copies of five scripts with `centres_hp.txt` in `review/copies/`, run at small size in `rerun_small.out`.
    - Its own checks: `ref_lemmas123.py` → `ref_lemmas123.out` (Lemmas 1 to 3 in 120-digit arithmetic), `ref_blocks.py` → `ref_blocks_star.out`, `ref_blocks_nu4.out` and `ref_inverse_decay.out` (the scaled Gram matrix in the note's coordinates, with the exact kernel), and `lohoelder_check.out` (a numerical check of the bound k(0) − k(δ) ≤ δ²(log(1/δ) + 7/3) used in Lemma E), which has no stored script.
- `round2/`: the scripts and outputs of round 2.
  - `moments_check.py` → `moments_check.out`: the moment lemma on 48 configurations.
  - `moment_constants.out`: the explicit constants C₂. It has no producing script (review_round2 U4).
  - `decay_scale_check.py` → `decay_scale_check.out`: decay of the lifts outside the cluster, and scaling with the top scale.
  - `s3_screens3_deep.out`, `s3_screens3_R1e12.out`: runs of `attack_triple/s3_screens3.py` at s = 3.
- `rerun_cheap.py`: a quick reproducibility check of round 1.
- `attack_triple/`: the scripts of round 1, the drivers `run_*.sh` and their stored outputs. The main files:
  - `lemma_check.py` → `lemma_check.out`: every inequality of the lemma on 144 configurations.
  - `screen_hp.py` → `screens_hp.txt`, `screen_hp.out`: the screen positions to 60 digits.
  - `triple_screens.py` → `hp.out`: the hidden triples and the threshold scan. Its older outputs are `triple_screens.out` and `threshold.out`.
  - `background_check.py` → `background_check.out`: a hidden triple inside a background lattice.
  - `s3_screens3.py` → `s3_screens3.out`, `s3_screens3_R1e8.out`: the main s = 3 construction. The variants are `s3_screens.py` and `s3_screens2.py`, and `s3_scan.py` scans the one-level condition.
- `research_7406_mid/`: files from an earlier study that the scripts import or the report cites.
  - `lib.py`: the Bessel kernel `kern_mp`.
  - `mpconf.py`: the row factor in high precision, through the function `analyse`.
  - `run_kappa2.py`: the original screens.
  - `run_perfect.py` → `out_perfect_*.txt`: the original hidden pairs.
  - `check_lib.py` → `out_check_lib.txt` and `run_rows_screened.py` → `out_rows_screened.txt`: the numerical evidence for link (R) that round 1 used.
- `referee/`: the referee's re-runs and checks for round 1.
  - `hp_a.out`, `hp_b.out`, `bg.out`, `s3.out`: re-runs of `triple_screens.py`, `background_check.py` and `s3_screens3.py` with the arguments listed below.
  - `mycheck.py` → `prec.out`, `pert.out`: the precision and tuning checks. The kernel check (`mycheck.py kernel`) prints to the terminal.
  - `round2/`: the referee's files for round 2. `c2_check.py` checks the constants C₂, the files `*.rerun` are re-runs, and `triple_screens_deep.py` is a patched copy of `triple_screens.py` for h below the range of double precision. Its run at h = 10^(−512) did not finish (`triple_1e512.out`, `triple_deep.out`).
- `LICENSE`: Apache License 2.0, copied from the formalisation repository.

**Edits made for this package.** No number in any output was changed. The edits were:
- Each script's import path now points to `research_7406_mid/` inside the package.
- `screens_hp.txt` and `s3_screens.py` are found relative to the script that opens them. The scripts of rounds 2 and 3 open `attack_triple/screens_hp.txt` in the same way.
- Stored warnings and tracebacks that contained an absolute file location were shortened to the file name. This affects `research_7406_mid/out_rows_screened.txt`, `round3/certify_screen_s.out`, `round3/review/rerun2_certify_screen_s.out` and `referee/round2/triple_1e512.out`.
- The referee reports' references to their working directories were changed to `referee/`, `referee/round2/` and `round3/review/`, and the drivers `round3/review/run_*.sh` now change to their own directory.
- In rounds 2 and 3, paths of the form `attack_triple/round2/`, `attack_triple/round3/` and `../screens_hp.txt` were changed to the locations in this package.
- In round 4, `attack_triple/round4/` was changed to `round4/`, twice in `round4/round4.md` and once in `round4/review_round4.md`, and a traceback in `round4/review/deep_nu4_largeR0.out` was shortened to the file name.
- In round 5, references to the author's working directory became `round5/`, and references to the referee's became `round5/review/`.
  - The referee report named its directory by an absolute path, now `round5/review/`, and its title now names `round5/round5.md`.
  - The inputs line of `round5.md` named a working copy of the notes, and now names `triple-separation/`.
  - `certify_blocks.py` and `review/certify_blocks_copy.py` read round 4's centres from `../round4/`.
  - The docstrings of `fdlib.py`, `review/copies/fdlib.py`, `review/ref_lemmas123.py` and the comment in `run_all.sh` name `round5`.
  - The compiled files in `review/copies/__pycache__/` are left out.

## Running

Requirements: Python 3 with numpy, scipy and mpmath. The checks of rounds 3 to 5 in ball arithmetic, and most scripts of rounds 4 and 5, also need python-flint (`pip install python-flint`). The tested versions are Python 3.13, numpy 2.5.3, scipy 1.18.1, mpmath 1.4.1 and python-flint 0.9.0.

**Quick check.** From the package root:

```
python3 rerun_cheap.py
```

It runs `lemma_check.py` in full and four cases of `hp.out` (s = 2.5, h = 10^(−32) and 10^(−64), screen spacing ρ = 0.75 above the threshold and ρ = 0.62 below it). It then compares every printed number with the stored output, to within one unit in its last printed digit. It takes about 30 seconds and ends with `ALL AGREE`.

**Single cases.** Each script states its usage in its docstring. For example:

```
python3 attack_triple/triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64
python3 attack_triple/background_check.py 0.02 0.05 2.5 1e-32
python3 attack_triple/s3_screens3.py 1e5 1,2,3
python3 referee/mycheck.py kernel
python3 referee/mycheck.py precision 1e-64
python3 referee/mycheck.py perturb 1e-128 1e-6,1e-9,1e-12
```

The deepest case, h = 10^(−256), uses 1345 digits and takes between one and three minutes.

**Round 3.** The checks that are part of the proof run from `round3/`:

```
cd round3
python3 certify_screen.py        # (C1) to (C3) at s = 9/4, 5/2, 11/4, compare with certify_screen.out
python3 certify_grid.py          # the same at the 19 values, compare with certify_grid.out
python3 check_identities.py 2.5  # the exact identities of §2, numerically (first half of check_identities.out)
```

`run_family.sh` regenerates the outputs `family_*.out`, and `review/run_reruns.sh` and `review/run_indep*.sh` repeat the referee's runs. These drivers overwrite the stored outputs, so run them on a copy of the package. The referee's independent run at depth L = 24 took about 10 minutes.

**Round 4.** The checks that are part of the proof run from `round4/`:

```
cd round4
python3 certify_s3.py 30 400        # (D1) to (D4), compare with certify_s3.out
python3 certify_s3_star.py 30 500   # (S1) to (S4), compare with certify_s3_star.out
```

Each takes under a second. For this package both were re-run from `round4/` with `python3 -I -B`, and both outputs were identical to the stored ones apart from the run times in square brackets. `run_all.sh` regenerates every output of the round in about 15 minutes, and `review/run_all_review.sh`, `review/run_deep.sh` and `review/even_transfer_scan.sh` repeat the referee's runs. These drivers overwrite the stored outputs, so run them on a copy of the package.

**Round 5.** The check that is part of the proof runs from `round5/`.

```
cd round5
python3 certify_blocks.py           # (B1) to (B6), compare with certify_blocks.out
```

It takes under a second and reads round 4's box centres from `../round4/`. For this package it was re-run from `round5/` with `nice -n 10 timeout 600 python3 -I -B`, and its output was identical to the stored one, run times included. The referee's copy `review/certify_blocks_copy.py`, re-run from `round5/review/` in the same way, gave the same output, identical to `review/rerun_certify_blocks.out` apart from the timing lines at its end. `run_all.sh` regenerates every output of the round in about 12 minutes, with at most two processes at a time. It overwrites the stored outputs, so run it on a copy of the package.

**Full runs.** The drivers in `attack_triple/` (`run_hp.sh`, `run_screens.sh`, `run_threshold.sh`, `run_s3.sh` and `run_extra.sh`) regenerate the stored outputs of round 1. They overwrite them, so run them on a copy of the package.

**The referee's re-runs** of round 1 used these arguments:

| output | command |
|---|---|
| `referee/hp_a.out` | `triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64,1e-256`, then `triple_screens.py 2.25 0.3 0.05 perfectHP asym 1e-64` |
| `referee/hp_b.out` | `triple_screens.py 2.5 0.62 0.05 perfectHP asym 1e-32,1e-64,1e-128`, then `triple_screens.py 2.75 0.9 0.05 perfectHP asym 1e-32` |
| `referee/bg.out` | `background_check.py 0.02 0.05 2.5 1e-32` |
| `referee/s3.out` | `s3_screens3.py 1e5 1,2,3,6`, then `s3_screens3.py 1e8 2` |
| `referee/prec.out` | `mycheck.py precision 1e-64` |
| `referee/pert.out` | `mycheck.py perturb 1e-128 1e-6,1e-9,1e-12,1e-20` |

The run times in square brackets in these outputs depend on the machine. Everything else should reproduce exactly.
