# Contact cuts at positive strip width (issue #7406)

This package collects the research notes, referee reports, scripts and numerical outputs of the "contact cuts" programme. The programme concerns one row of issue #7406 of the Lean formalisation `mccorvie/riemann-masullo`. The row is "clusters of zeros at strip width α > 0", part of Theorem 10.4.3.5(2) on p. 472 of the paper being formalised.

The notes were written with AI assistance. One language-model agent wrote each round, and a separate agent refereed it adversarially. No human mathematician has checked them. Every claim in the notes carries a marker that says how far it is established (see "Markers" below).

Licensed under the Apache License, Version 2.0, as the repository is. See `LICENSE`.

## What the programme is

The formalisation needs bounds on how zeros of Hecke L-functions influence certain projections in Hardy–Sobolev spaces of a horizontal strip. The terms used throughout are these.

- **Strip and model.** S = {ζ : |Im ζ| < α} is a strip of half-width α. A zero ρ = β + iγ of the L-function sits at the point ζ_ρ = γ − i(β − a) of the strip, where a is a fixed real parameter of the statement. The "model" M₀ is the Hardy space of S (Sobolev order s = 0). The project's spaces have Sobolev order s > 1.
- **Cluster and cut.** A cluster K is the set of zeros whose heights lie between two cut heights t₁ < t₂. The cluster projection Π_K picks out the part of a function that is determined by the zeros in K. Its weighted norm is called λ_K.
- **Blaschke product and potential.** B is the Blaschke product of the zeros in the strip, and Φ = log|B| ≤ 0 is its potential.
- **Contact cut.** A height t where the potential along an evaluation line touches its own Lipschitz upper envelope. Contact cuts exist in every dyadic range of heights, using only an upper count of zeros.
- **Drop.** The quantities q (sup-drop) and Q (averaged drop) measure how far the potential falls along the vertical segment through a cut. The cut estimates bound λ_K by a constant plus a multiple of Q.
- **Key Lemma and corner term C3.** The Key Lemma is a decay estimate for a single modulated bump, ‖A G p_τ‖ ≤ C⟨τ⟩⁻². It controls the "corner term" C3, one of the terms of the transfer identity that the row needs.
- **C2 and C5.** C2 is the middle term of the same identity. C5 is the final assembly, which includes the "fringe lemma" connecting contact cuts with the grid heights used elsewhere in the project.
- **The three gaps.**
  - Gap S is the passage from s = 0 to the project's Sobolev orders s > 1.
  - Gap O is the control of the drops for zeros off the evaluation line.
  - Gap B concerns zeros on or near the boundary of the strip.
- **Zero facts.** (Z1) is the statement that every zero has 0 ≤ β ≤ 1 (the critical strip). (Z2) is the symmetry of the zeros under ρ ↦ 1 − ρ̄. RvM is the Riemann–von Mangoldt count of zeros, with an error term S(T) whose coefficient of log T is called C_S. (N) is the upper count alone. For every x, at most A log(3 + |x|) zeros, counted with multiplicity, have heights in [x, x + 1].
- **Types.** The zeros of the statement come in types. A type is an angular character ω, and its zeros are those of the completed Hecke L-function of χω. Gap O is shown one type at a time.
- **Classical inputs (S) and (D).** Rounds 8 and 9 use two hypotheses about a fixed L-function. (S) says that for every ε > 0, outside a set of heights of measure o(T) in [T, 2T], the error term S(t) of the zero count stays below ε log T. (D) is a zero-density estimate. It says that only O(T^{1−c(δ)} log T) zeros with heights in [T, 2T] lie farther than δ from the line Re s = ½. Round 8 §4 states both precisely.
- **Wide strip and Q̂.** Round 9 works in the strip S″ = {|Im ζ| < α + η₀}, slightly wider than S. Every zero of the closed strip, including the zeros on its boundary, lies at distance at least η₀ from the boundary of S″. Q̂ is the drop at a cut measured with the potential of S″ in place of that of S.
- **Crossings and curved cuts.** Round 10 replaces the vertical cut at a height by a crossing. A crossing is a simple arc that joins the two boundary lines of S″ and passes through no zero, and a cluster is then the set of zeros between two crossings. At a = ½, Theorem SP of round 10 (the "symmetric pass") gives, for every point p of the evaluation line that is not a zero and every ε ∈ (0, 1], a crossing near p along which U″ = −log|B″| exceeds U″(p) by at most 3ε. Here B″ is the Blaschke product of S″ over all the zeros. Theorem B3′ is Theorem B3 for clusters between two crossings.
- **Corner bound and β₀.** Theorem 5.7 of the write-up bounds the trace norm of the corner term C3 of a cluster K, that is, the sum of the singular values of the corner operator. In that bound the drops at the two cuts are multiplied by a factor of size (|N||K|)^{1/2}T⁻². Here T is the height of the cluster, |K| its number of zeros counted with multiplicity, and |N| the length of its range of heights widened by a window of size about log T on each side. Round 9 sums the order-s form of this bound over clusters at dyadic heights T ≈ 2^j, and the sum converges when e^{Q̂} ≤ T^{β₀} at the chosen cuts with β₀ < 1. Round 11 removes the factor |K|^{1/2}, called the rank factor because the corner operator of K has rank at most |K|. Then β₀ < 2 suffices.

## Reading order

1. `docs/writeup.md`. The round-5 write-up, revised after the first review. It is the reference for the s = 0 theory, the Key Lemma and C3 in M₀. It replaces `docs/report.md` and the earlier hand-backs.
2. `reviews/review.md`. The referee's two rounds on the write-up. The second round lists four small remaining imprecisions.
3. `docs/round6.md`. Gap S through a holomorphic Combes–Thomas estimate, and a first attack on Gap O.
4. `reviews/review_r6.md`. The referee report on round 6.
5. `docs/round7.md`. Lemma C₂ written out at s = 2, and Gap O using the geometry of the zeros.
6. `reviews/review_r7.md`. The referee report on round 7.
7. `docs/round8.md`. C2 and C5 written out, the commutator bound for every s (Lemma S12), Gap O from the inputs (S) and (D), and the reason the round-7 method cannot reach zeros close to the boundary (Prop B1).
8. `reviews/review_r8.md`. The referee report on round 8, with a check of (S) and (D) for ζ against two papers.
9. `docs/sources_SD.md`. Which source supports (S), (D) and the main term of the zero count, for each family of L-functions.
10. `docs/round9.md`. The repairs asked for by review_r8, an order-s cluster projection for every zero set (Theorem B3, which reduces Gap B to Gap O), the link between two Lean names of the completed L-function, and the interfaces with #7871.
11. `reviews/review_r9.md`. The referee report on round 9.
12. `docs/zero_density_quadratic.md`. A note on the zero-density estimate (D) for quadratic fields (BS12 in the list of ideas this came from). It proves (D) at every δ > 0, with c(δ) = 2δ², for the Hecke L-function of every unitary character of a quadratic field. The proof is Carlson's method, which counts zeros through mean squares of the L-function on vertical lines. In degree n ≥ 3 the same method gives (D) for δ > ½ − 1/n.
13. `reviews/review_zero_density_quadratic.md`. The referee report on that note.
14. `docs/round10_symmetric_pass.md`. Round 10 (BS22 in the list of ideas this came from). Gap O at a = ½ through curved cuts (Theorem SP and Theorem B3′), and a family of zero sets in which no vertical cut has a small drop (§7).
15. `reviews/review_r10.md`. The referee report on round 10.
16. `docs/round11_corner_bound.md`. Round 11 (E11 in the lab notebook this came from). The corner bound of Theorem 5.7 without the rank factor, in M₀ (Theorem 1) and at every order s > 1 (Theorem 2), with round 9's (a2′) and (a3′) restated as (a2″) and (a3″).
17. `reviews/review_r11.md`. The referee report on round 11, by the referee that round 11 calls the order-s referee.
18. `reviews/review_r11_M0.md`. The earlier referee report on the notebook entry E11. It checked the argument in M₀, gave two repairs of its tail terms, and sketched the order-s argument that round 11 writes out.

`docs/report.md` contains short summaries of rounds 1 to 4. It is kept for the record only.

BS12 and BS22 are the names of the last two notes in an internal list of research ideas, which is not included. The notes keep these names. E11 is the name of round 11 in an internal lab notebook, which is not included either. It is unrelated to the numerical experiment E11 of the earlier rounds (`num/e11_bump.py`).

### Which document supersedes which

The reviewed documents carry notes in square brackets that begin "Audit note" or "Erratum". They were added after review, when a separate audit checked every claim the notes make from memory. Where a note records a removal, it says what was removed. Otherwise the text is as the referee saw it. `../AUDIT_FIXES.md` lists each note. The erratum paragraphs at the top of `docs/round7.md`, `docs/round8.md` and `reviews/review_r8.md` add two lines each, so line numbers that other documents cite in these three files are now 2 too low.

The review files list errors. Most of them are corrected in a later document, so a reader should not take a review's list of failures as the current state.

- **`docs/writeup.md` supersedes `docs/report.md`.** Its changelog at the end records the corrections made after the first round of `reviews/review.md`.
- **`docs/round6.md` supersedes** the status of hypothesis (H_s), the Sobolev part of §6 and the probability of §10 of the write-up. It does not edit the write-up.
- **`docs/round7.md` supersedes** in round 6:
  - the exponential weights and the rate claimed for them
  - the reading of Prop O3 and of the experiments E15 and E17
  - the probability.

  Its §1 answers each failure of `reviews/review_r6.md`.
- **`reviews/review_r7.md` is answered in part.** Round 9 settles its F6 by Lemma M3, and review_r9 found M3 to hold. Rounds 8 and 9 do not mention its F3 and F5. Its corrections are taken into the status table below, in particular α\* = 14.35, the s-dependent constants and the revised probabilities.
- **`docs/round8.md` supersedes** the C2 and C5 sketches of rounds 2 and 3, and the commutator lemma that rounds 6 and 7 took from memory (Lemma S12). Its citations of Selberg for (S) and (D) of Dirichlet L-functions are wrong, as the erratum at its top says.
- **`docs/sources_SD.md` replaces** those citations. It is the reference for which source supports (S), (D) and the main term of the zero count.
- **`docs/round9.md` answers** the failures F1 to F4 and the unclear points U1 to U5 of `reviews/review_r8.md`. U6, Gap O near the edge for a ≠ ½, stays open. Round 9 was revised in place after `reviews/review_r9.md`. The revised passages are marked "[revised after review r9]", and no referee has read them.
- **`reviews/review_r9.md` has not been answered by a later round**, apart from those revisions of round 9.
- **`docs/zero_density_quadratic.md` changes** the (D) entries of `docs/sources_SD.md` and of round 9 §5 for Hecke L-functions of degree n ≥ 2. It proves (D) on paper for every unitary character, at every δ > 0 when n = 2 and for δ > ½ − 1/n when n ≥ 3. Hinz stays the only published source. The note was revised in place after `reviews/review_zero_density_quadratic.md`. The revised passages are marked "[revised after review]", and no referee has read them.
- **`docs/round10_symmetric_pass.md` supersedes** Props O10, O12 and O13 at a = ½. They stay true, but round 10 no longer needs them there. It also restates round 9's (a1′) and (a2′) once more, as (a1″) and (a2″) for clusters between curved cuts. Round 10 was revised in place after `reviews/review_r10.md`. The revised passages are marked "[revised after review]", and no referee has read them.
- **`docs/round11_corner_bound.md` replaces** the corner bound of Theorem 5.7 of `docs/writeup.md`, in M₀ (its Theorem 1) and at order s (its Theorem 2), where round 9 used Theorem 5.7 at order s. It restates round 9's (a2′) and (a3′) as (a2″) and (a3″), with the new bound. Round 10 also uses the name (a2″), for its restatement of (a2′) with curved cuts, so the name stands for two different restatements. Round 11's Lemma B closes a small gap in step 3 of the proof of Theorem B3(b) of round 9, and review_r11 finds that the gap is real and that the lemma holds. Round 11 was revised in place after `reviews/review_r11.md`. The revised passages are marked "[revised after review]", and no referee has read them.
- **`reviews/review_r11_M0.md` is answered by round 11**, which writes out its two repairs and its order-s sketch.
- **`reviews/review_r10.md`, `reviews/review_zero_density_quadratic.md` and `reviews/review_r11.md` have not been answered by a later round**, apart from those revisions.

## Status

Markers used in the notes: [P] proved on paper in the notes, [C] cited from a source that was read, [M] from memory, [S] sketch with the gap named, [N] numerical evidence only. Round 10 and the zero-density note also use [O] for an observation or short argument written in less detail than [P]. `reviews/review_r11_M0.md` uses [O-ref] for an argument of the referee's own that nobody has refereed.

| piece | status | where |
|---|---|---|
| s = 0 theory: contour formula, cut estimate on any line, existence of contact cuts, Key Lemma, C3 in M₀ | proved on paper, refereed sound | writeup §3 to §5, review.md |
| Order-s Key Lemma (holomorphic Combes–Thomas estimate, uniform in the zero set) | proved on paper for every s > 0. Round 8 proves the relative commutator bound for J^σ at every σ > 0 (Lemma S12), which rounds 6 and 7 took from memory. Round 9 adds Lemmas M1 and M2 for the multiplier and Poisson parts at non-even s. review_r8 found S12 to hold, with a slip in one kernel bound (F4) that round 9 §1.4 repairs. review_r9 found M1, M2 and the repair to hold. The constants are not evaluated for s > 2 (review_r9 U5) | round6 Thm S5 to S7, round8 §3, round9 §1.4, §1.6, review_r8, review_r9 |
| Exponential weights (Lemma S9) | modulus bound proved exactly. The defect constant x₂ ≤ 0.27 holds by grid suprema (maximum 0.2697), and x₂ ≤ 0.30 follows from the analytic bounds | round7 §2.1, review_r7 F2 |
| λ_K and the order-s tail of C3 (Theorem S11) | proved on paper for α > \|a − ½\| + ½ and s ∈ (1, 2], given (Z1). For 1 < s < 2 the weight rate and the constants depend on s: μ₀(α, s) and C(α, s), because the constant of Lemma S4″ grows like 2/(2 − s) as s → 2. Of the three small repairs asked for by review_r7, F6 is settled by Lemma M3 of round 9 (review_r9: holds). Rounds 8 and 9 do not mention F3 and F5. Lemma C_{2m} of round 9 extends the theorem to s > 2 (review_r9: holds) | round7 §2.4 to §2.5, round9 §1.5, §1.6, review_r7, review_r9 |
| Theorem B3: the order-s cluster projection for every zero set | proved on paper for every s > 1, with no assumption on how close the zeros are to the boundary. The norm is at most a polylogarithmic factor times 1 + e^{μ(t₁)} + e^{μ(t₂)}, where μ(t) is the depth of the S″ potential along the cut at t. It gives a second proof of Theorem S11 that does not use Lemma C₂. review_r9: holds, with a constant-factor repair of the line bound (F2) that round 9 has made. Round 10 extends it to clusters between two crossings (Theorem B3′). Each factor e^{μ} then carries a factor built from the length of the crossing, its length weighted by \|Im w − c′\|^{−1/2} (where Im w = c′ is the evaluation line) and its horizontal extent. That factor is polylogarithmic for the crossings of Theorem SP. review_r10: holds, after a per-cut form of step 5 (F2) that round 10 has made | round9 §2.2 to §2.3, review_r9 §3.1, round10 §6.1, review_r10 §3 |
| Corner bound without the rank factor (round 11, Theorems 1 and 2) | Theorem 5.7 multiplies the drops by (\|N\|\|K\|)^{1/2}T⁻² (see "Corner bound and β₀" above). Round 11 multiplies them only by W^{1/2}T⁻² and a factor at most polylogarithmic in T, where W, of size about log T, is the window around each cut. No factor \|K\| remains. In M₀ (Theorem 1) the referee of the notebook entry found that the sharper bound "is correct after two small repairs to its tail terms", which round 11 makes, and review_r11 finds that Theorem 1 holds. At every order s > 1 (Theorem 2) review_r11 finds that "β₀ < 2 holds at order s", with status "[P given the refereed round-8/9 inputs]". These inputs are Theorem B3(a), Lemmas B3.1 to B3.3 and M3 (checked by review_r9), Theorem S7 through Lemma S12 (checked by review_r8), Lemma S9(a), and F3 of the write-up (division by the Blaschke product B preserves the H² norm). The two failures that review_r11 found are "both cosmetic" and are corrected in round 11, and its four unclear points do not touch the exponent (next row). The result is asymptotic only, like the starting height of Prop O10. The constants C_{KL,s}, C_s(α), C′_s and μ_s(α) of the order-s Key Lemma, Lemma M3, Lemma B3.3 and the weights are not evaluated for s > 2, and at s = 2 the size condition W ≤ T/2 holds only for T beyond about 3·10⁴ (review_r11 U1). (a3″), round 11's restated dyadic sum, converges for β₀ < 2 | round11 §2, §3, §4.1, §4.2, review_r11_M0 §2, review_r11 §0 to §3 |
| Open points of round 11 (review_r11) | U1. The constants C_{KL,s}, C_s(α), C′_s and μ_s(α) are not evaluated for s > 2 (round 9's U5). At s = 2 and α = 1 the size condition W_s ≤ T/2 on the window W_s needs T ≳ 3·10⁴, so the statement is asymptotic. U2. In (a2″) a cut shared by two neighbouring clusters enters with two values of the wide-strip margin η₀. The referee calls this harmless, because the depth μ increases with η₀, and asks that (a2″) say which choice it makes. Round 11 now says so, in a passage no referee has read. U3. Round 9 states Lemma M3 for the two-centred weight h_cl^∞ under μ ≤ μ_s(α), where μ_s(α) is the rate of the exponential weights at which their Combes–Thomas defect stays at most 0.27 at order s. For h_cl^∞ the hypothesis should read 2μ ≤ μ_s(α). Round 11 assumes μ_w ≤ μ_s(α)/2 and is safe, and round 9's statement should be amended. U4. A fringe is the short cluster between a cut t and a nearby grid height g of #7871. Applying Theorem 2 to a fringe needs \|t − g\| ≥ η₀, the hypothesis of Lemma B. Otherwise the cut is moved or the fringe is merged into the neighbouring cluster. Fringes do not enter C5.3, so nothing depends on this | round11 §3.3, §3.7, §4.1, §4.2, review_r11 §2 |
| Gap B (zeros near the boundary, s > 1) | reduced to the choice of cuts with small Q̂, that is, to Gap O, by Theorem B3 and Lemma B4 of round 9 (review_r9: hold). Round 8's Prop B1 shows that the round-7 construction cannot reach zeros close to the boundary (review_r8: holds). Void for α > \|a − ½\| + ½, given (Z1). At a = ½ round 10 makes that choice with curved cuts, and B3′ replaces B3 (review_r10: agree) | round8 §2, round9 §2, review_r8, review_r9, round10 §8, review_r10 §7 |
| Gap O for α < 4/d (d = degree of the field) | proved on paper for every a and every evaluation line, from the upper count of zeros alone. Prop O2 gives a cut in each dyadic range [T, 2T] whose drop is at most (αd/2 + o(1))log T. With Theorem 5.7 the drop had to stay below log T, which gave α < 2/d. Round 11's corner bound needs it only below 2 log T, and round 11 runs Prop O2 in the wide strip S″ so that it bounds Q̂ directly. review_r11 finds this to hold [C], and its bottom line is that "Gap O holds for α < 4/d from the upper count alone". For ζ this is α < 4, and in degree 2 it is α < 2 | round6 Prop O2, round7 §3.5, round11 §4.3, review_r11 §3.4 |
| Gap O at a = ½ for larger α (Prop O10) | proved on paper given (Z1) and RvM. The main term is exactly d/4 for every α ≥ ½. For ζ the exponent stays below 1 for α < **α\* = 14.35**, with Trudgian's coefficient C_S = 0.111. See the sensitivity table below. This stays true. At a = ½ round 10 reaches every α, so the row is no longer needed there | round7 §3.3, review_r7 F1, round10 §8 |
| Gap O at a = ½ for every α, given (S) (Prop O12) | proved on paper for degree d ≤ 3, where the exponent d/4 + o(1) is below 1. For ζ, (S) follows from Selberg's moment theorem, so Gap O holds for ζ at a = ½ for every α (review_r8: holds, on checked sources). This stays true. At a = ½ round 10 reaches every degree without (S), so the row is no longer needed there. With round 11's corner bound the exponent only has to stay below 2, so (S) would give d ≤ 7 at a = ½. review_r11 finds the arithmetic to hold and notes that this gain "has no sourced instance beyond degree 1". (S) has a source only for ζ and, through a secondary source, for Dirichlet L-functions, where d/4 < 1 already sufficed. Round 10 already closes a = ½ for every degree without (S) | round8 §4, round9 §1.3, review_r8 §3.4, round10 §8, round11 §4.3, review_r11 §3.4 |
| Gap O at a = ½, given (S) and (D) (Prop O13) | proved on paper. The exponent tends to 0, for every degree d and every α (review_r8: holds). This stays true. At a = ½ round 10 reaches the same without (S) and (D), so the row is no longer needed there | round8 §4, review_r8 §3.4, round10 §8 |
| Gap O at a = ½ with curved cuts (round 10, Theorem SP and Corollary 5.1) | closes for every α > 0, every s > 1 and every degree d, from the symmetry (Z2) and the upper count (N) alone, with exponent 0 and curved cuts. Exponent 0 means that e^{Q̂} at the chosen cuts is at most a power of log T. This holds for the cluster form of #7406, the statement through clusters between cuts that the frozen file uses (`LocalNormBound`, `CornerBound`). It holds given B3′ (refereed: holds) and the remaining factors of round 9 (the #7871 port, C5). Theorem SP holds after a one-line repair (review_r10 F1) that round 10 has made. The proof uses neither (Z1) nor the lower count of RvM | round10 §4, §5, §8, review_r10 §4, §5, §7 |
| Open points of round 10 (review_r10) | U1. Restating the frozen (a1) and (a2) as (a1″) and (a2″) is the coordinator's call (the coordinator sets the targets of the programme). (a1″) and (a2″) are shapes only, and (a2″) is not written. U2. The Lean target of #7406, `spectralStripGeometricKernel_blocks_bddAbove`, is the statement for arbitrary finite sets K of zeros, and the cluster form exists only in the frozen file. At α > 0 the Lean target implies a bound on zero spacing that its own docstring calls unknown. U5. The constants of round 10 depend on the type, and the sum over infinitely many types needs them to grow at most polynomially in the analytic conductor of χω. The referee calls this likely routine. It is written nowhere. U4. The Lean cost of Theorem SP is underestimated. Its proof uses the coarea formula, Sard's theorem, the connectedness of the boundaries of complementary components and the cross-cut form of the Jordan curve theorem, and to the referee's knowledge [M] Mathlib has none of them in the form used. U3. (N) for Hecke L-functions needs a short new Lean lemma, which the referee rates low risk | round10 §6.4, §8, §11, review_r10 §2 |
| Vertical cuts at a = ½ (round 10 §7) | in the "well + guard" family of zero sets every vertical cut has drop at least c·L, with c = 0.99·10⁻³, 1.48·10⁻³ and 2.02·10⁻³ at L = 120, 240 and 480, where L/2π is the density of zeros. A curved cut has drop 0 there. The family has zeros on the line with periodic gaps and a multiple pair of zeros over the middle of each gap, and it satisfies (Z1), (Z2) and the upper count. So no proof that bounds the clusters through Theorem B3 at vertical cuts can work for every degree. review_r10: holds [N], robust in the referee's own code. The threshold d ≳ 600 extrapolates beyond L = 480 and stays [S] | round10 §7, review_r10 §6 |
| Gap O in the edge case \|a − ½\| = α (Prop B5) | proved on paper given (D) and an upper count of zeros. The exponent tends to 0 (review_r9: holds). For quadratic fields the zero-density note proves (D) at every δ, with c(δ) = 2δ² (review: holds). So the edge case closes for quadratic fields, every type, through B5, with the same remaining factors as for ζ and Dirichlet L-functions (the #7871 port, the formalisation and C5). In degree d ≥ 3 it stays open, since (D) is proved there only for δ > ½ − 1/d | round9 §2.5, review_r9 §3.3, zero_density_quadratic §6, §8, review_zero_density_quadratic §5 |
| Gap O with Q̂ in place of q (Lemma B4, Cor. B4.1) | every bound above holds for Q̂ with an o(1) change of exponent (review_r9: holds) | round9 §2.5 |
| Sources of (S) and (D) | ζ: both checked on the page in Selberg's paper on the zeta function. Dirichlet L-functions: (D) from Montgomery 1969, Theorem 1, checked on the page. (S) has only a secondary source, Fujii (V) quoting Fujii (I), with a Minkowski step (review_r9 U4). Hecke L-functions of degree n ≥ 2: no source for (S), and (D) only for σ > 1 − 1/(2n). The zero-density note proves (D) on paper for every unitary character, for every σ > ½ when n = 2 and for σ > 1 − 1/n when n ≥ 3 (review: holds). Round 8's attributions to Selberg for Dirichlet L-functions are wrong | sources_SD.md, round9 §5, review_r8 U2, review_r9 §3.8, zero_density_quadratic §7, §8 |
| Gap O for Dirichlet L-functions | real characters: Prop O10 at a = ½ for α < 5.97, from Trudgian's count (next section). Every character at a = ½ and every α through Prop O12, given (S), whose source is secondary. The edge case through Prop B5. At a = ½ round 10 closes Gap O for every character and every α, so the secondary source of (S) is no longer needed there (review_r10: agree, as Hecke characters over ℚ) | round9 §5, this README, round10 §8 |
| Gap O for Hecke L-functions of degree d ≥ 2 | Prop O2 for α < 4/d (α < 2/d before round 11). For Dedekind zeta functions also Prop O10 at a = ½, for α < 1.21 (d = 2) and α < 0.69 (d = 3). For Dedekind zeta functions of abelian fields round 9 carries over the Dirichlet results through a factorisation taken from memory [M]. At a = ½ closed by round 10 for every α and every d, subject to U5 (row "Open points of round 10"), with no factorisation. For d = 2 the edge case \|a − ½\| = α holds through the zero-density note. For a ≠ ½ see the next row | round9 §5, review_r8 U2, round10 §8, review_r10 §7, round11 §4.3 |
| Gap O in general | closed at a = ½ for every degree by round 10, subject to U5 (rows above). For a ≠ ½ still open beyond \|a − ½\| ≤ c₁(α)/d, apart from Prop O2 (α < 4/d since round 11) and the edge case. Round 10 adds that strip for every α (Prop 9.2, review_r10: holds as a sketch, with its constant c₁(α) not evaluated). The rest is review_r8 U6 | round9 §5, review_r8 U6, round10 §9, review_r10 §8, round11 §4.3 |
| Prop O3 (an obstruction for horizontal evaluation lines) | holds for abstract configurations only. It contains no zero set of a Hecke L-function, and it is vacuous for d ≤ 16 | round7 Prop O11 |
| Evaluation curves instead of lines (Lemma O4, Theorems O5, O6) | proved on paper | round6 §2.4 |
| Numerics E12 to E18, rounds 8 to 11, the zero-density note, constants | numerical. Every re-run by the referees that finished reproduces the stored output (review_r8 §3.5, review_r9 §3.9, review_r10 §6, review_zero_density_quadratic §4.1, review_r11 §3.5). Round 10's numerics take the Lipschitz constant of the envelope as κ/α with κ = 0.15, outside the range that B3 admits (review_r10 F3). The referee finds this harmless for every conclusion | num/, referee/ |
| C2 (middle term) | proved on paper. It is super-polynomially small at cuts with μ ≤ C log T, for every zero set (round 8 Lemmas C2.1 to C2.3, round 9 Lemma C2.2′). review_r8 found Lemma C2.2 to hold after a repair of its localisation weight (F1), which round 9 §1.1 makes. review_r9 found the repair and C2.2′ to hold | round8 §1, round9 §1.1, §2.4, review_r8, review_r9 |
| C5 (assembly, including the fringe lemma) | proved on paper modulo the port of #7871's bounds for its cosh clusters and the Gap O cuts (round 8 Theorem C5.3, review_r8: holds modulo these and the matching of the Lean interfaces, which round 9 §4 checks and review_r9 found to hold). The fringe lemma holds for the cosh block only. The frozen intermediate statements (a1) to (a3) must be restated with clusters between selected cuts. Round 9 gives their shapes, which are not elaborated in Lean (review_r9 U3). Round 10 runs C5.3 with curved cuts (Theorem C5.3′, review_r10: holds modulo the #7871 port, as in round 9). It restates (a1′) and (a2′) once more, as (a1″) and (a2″) for clusters between curved cuts (review_r10 U1) | round8 §1, round9 §1.2, §4, review_r8 F2, review_r9 U3, round10 §6.3, §6.4 |
| (Z1) for the frozen zero sets in Lean | the two Lean names of the completed L-function are the same definition, so the link is `rfl` (review_r9: holds). The form of (Z1) that the frozen file needs is a sketch, not compiled (review_r9 U1) | round9 §3, review_r9 §3.7 |

**The threshold α\* and its sensitivity.** α\* is the supremum of the strip half-widths for which Prop O10 gives an exponent below 1 for ζ at a = ½. Every α\* in this README is rounded down, because a supremum rounded up would overstate the range. It depends exponentially on the coefficient C_S, roughly as α\* ≈ (π/8)exp(3/(8C_S)). Values from `referee/review_r6/mine/out_r7_threshold.txt`:

| C_S | 0.111 (Trudgian) | 0.112 | 0.12 | 0.15 | 0.193 | 0.26 |
|---|---|---|---|---|---|---|
| α\* | **14.35** | 13.96 | 11.43 | 6.66 | 4.29 | 3.04 |

The value 13.97 in `docs/round7.md` used 0.112, which is not Trudgian's constant. It was also rounded up: the true value at 0.112 is 13.9692. With 0.111 the true value is 14.3555. The lower-order terms of the zero count do not change α\*, but they set the starting height T₀. At α = 13 the bound holds only for log T > 1177. The frozen statements only ask for "some T₀" per type, so this is allowed, but it means the result concerns astronomically large heights.

"Closed for ζ" means the trivial character of F = ℚ. The other types need their own explicit counts (next section).

**Probabilities** (modelled judgements, not results):

| | row as stated (every number field, type, α ≥ 0 and s > 1) | instances α < 2/d only |
|---|---|---|
| author, round 7 | ≈ 0.035 (range 0.024 to 0.045, after review_r7 F7) | ≈ 0.065 |
| referee, review_r7 | ≈ 0.028 (range 0.018 to 0.04) | ≈ 0.06 |
| author, round 8 | ≈ 0.045 (range 0.03 to 0.06) | ≈ 0.085 (range 0.06 to 0.11) |
| referee, review_r8 | ≈ 0.045 (range 0.03 to 0.06) | ≈ 0.075 (range 0.055 to 0.10) |
| author, round 9 | ≈ 0.055 (range 0.035 to 0.07) | ≈ 0.09 (range 0.06 to 0.12) |
| referee, review_r9 | ≈ 0.06 (range 0.045 to 0.075) | ≈ 0.10 (range 0.075 to 0.13) |

In round 7 the referee is lower on the row because it covers every number field and every type, and Gap O is open for degree d ≥ 4. The row stays low in rounds 8 and 9 for the same reason, since neither (S) nor (D) near σ = ½ has a source for degree d ≥ 2. The author's round-9 figures discount Theorem B3 for being unrefereed, and the referee's check of B3 removes that discount.

## Facts about the zeros, as now verified

The notes mark (Z1), (Z2) and the zero counts as from memory. These facts have since been checked, as follows.

- **(Z1) is proved in Lean on main.** The theorem is `explicitFormulaCompletedHeckeL_zero_re_mem` in `RiemannMasullo/AppB_AnalyticNT/Sec4b.lean` (Lemma B.4.4.9, pp. 624 to 625 of the paper). Moreover `explicitFormulaCompletedHeckeL χ = continuedCompletedHeckeL χ` holds by `rfl`, so the theorem covers the function used in the frozen statement.
  - Round 9 §3 states the order form of (Z1) that the frozen file needs, `continuedCompletedHeckeL_order_pos_re_mem`, with a proof route through public lemmas. It is not compiled (review_r9 U1).
- **Symmetry for the trivial character.** The symmetry ρ ↦ 1 − ρ follows from `completedHeckeL_continuation_functionalEquation` in `RiemannMasullo/Ch03_IdelicZeta/Sec2.lean`. Round 7 uses (Z2) in the form ρ ↦ 1 − ρ̄. For the trivial character, whose inverse is itself, the extra symmetry ρ ↦ ρ̄ follows from the conjugation identities described under "Hecke characters in general" below.
- **Symmetry for every type.** Round 10 uses (Z2) one type at a time, as the statement that the completed L-function has the same order at s and at 1 − s̄. In Lean this is the private theorem `introTrace_single_character_reflected_order` (`RiemannMasullo/Ch01_Introduction/Sec4.lean`), whose statement review_r10 checked. A public restatement and the transfer to the frozen zero set Z(χ) are still to be written.
- **Zero counts with explicit constants.**
  - For ζ: Trudgian, arXiv:1208.5846, Corollary 1: |N(T) − (T/2π)log(T/2πe) − 7/8| ≤ 0.111 log T + 0.275 log log T + 2.450 + 0.2/T₀. Here N(T) counts zeros with 0 < γ ≤ T, so this gives C_S = 0.111 in the notation of Prop O10 directly.
  - For primitive Dirichlet characters χ mod k: Trudgian, arXiv:1206.1844, Theorem 1: |N(T, χ) − (T/π)log(kT/2πe)| ≤ 0.317 log kT + 6.401, where N(T, χ) counts zeros with |γ| ≤ T.
  - For Dedekind zeta functions of a field K of degree n_K and discriminant d_K: the same paper, Theorem 2: |N_K(T) − (T/π)log(d_K(T/2πe)^{n_K})| ≤ 0.317(log d_K + n_K log T) + 6.333 n_K + 3.482.
- **Hecke characters in general.** The count for each sign of γ, with main term (d/2π)T log(T/e), follows from Palojärvi's explicit zero count for the Selberg class (arXiv:1709.07170, Theorem 5.2). The Hecke L-functions of the statement belong to this class with degree d = [F:ℚ]. Büthe (arXiv:1308.6704, §4.2) writes out their Gamma factors and functional equation, and their Dirichlet coefficients are bounded by those of the Dedekind zeta function. The remaining membership conditions are checked as follows.
  - *Entire.* For the nontrivial angular types of the statement the continuation is entire, by `completedHeckeL_continuation_entire` (`RiemannMasullo/Ch03_IdelicZeta/Sec2.lean`).
  - *Order at most 1.* This is the argument checked by the referee in `referee/checks/contact_cuts_checks.md` §2. Its inputs are:
    - the strip bound `finiteHeckeL_continuation_isBigO_exp`
    - the explicit functional equation `completedHeckeL_functionalEquation_conductorScale`
    - Mathlib's `Complex.Gamma_eq_integral` and `Complex.Gamma_mul_Gamma_one_sub`
    - two elementary bounds: the Dirichlet series is dominated by ζ_F(Re s), and Γ(x) ≤ x^x on [2, ∞).

    The referee notes points to settle in Lean. The two elementary bounds are not yet stated in terms of the Lean definition of `finiteHeckeL`. The trivial type ω = 1 needs a pole factor (s − s₀). The referee could not see the strip range of `finiteHeckeL_continuation_isBigO_exp`. Its statement (`AppB_AnalyticNT/Sec1.lean`) takes any a < b and bounds the continuation by O(e^{B|Im s|}) at large height on a ≤ Re s ≤ b, which is what the argument uses.
  - *Conjugate form of the functional equation.* The Selberg class uses the functional equation in conjugated form. It follows from Mathlib's `Complex.Gamma_conj` (through `Complex.Gammaℝ_conj` and `Complex.Gammaℂ_conj`) and from the fact that the archimedean parameters of χ⁻¹ are the conjugates of those of χ.
    - The second fact is proved in the repository as `realHeckeCharacter_parameters_inv` and `complexHeckeCharacter_parameters_inv` (`RiemannMasullo/AppB_AnalyticNT/Sec1.lean`), from the uniqueness clauses of `realHeckeCharacter_parameters` and `complexHeckeCharacter_parameters`. The radial exponent is purely imaginary, so negating it is conjugating it. The angular weight enters the Gamma factor only through its absolute value, which inversion does not change.
    - The Dirichlet-series counterpart, finiteHeckeL χ⁻¹ s = conj(finiteHeckeL χ (conj s)) for Re s > 1, is `introTrace_finite_euler_conj` (`RiemannMasullo/Ch01_Introduction/Sec4.lean`).
    - **What is missing in Lean.** The repository proves only the norm form ‖heckeGammaFactor χ⁻¹ (conj s)‖ = ‖heckeGammaFactor χ s‖ (`norm_heckeGammaFactor_inv_conj`, `AppB_AnalyticNT/Sec1.lean`). The identity heckeGammaFactor χ⁻¹ (conj s) = conj(heckeGammaFactor χ s) itself is not stated, although the same proof gives it with the norms removed. Also, the two parameter lemmas, the norm lemma and `introTrace_finite_euler_conj` are all `private`, so a proof in another file needs them made public or repeated. Nothing else is needed.

**What the Dirichlet and Dedekind counts give in Prop O10.** These thresholds were computed with `num/r7_band_threshold.py` and checked by the referee (`referee/checks/contact_cuts_checks.md` §1).
- The counts in arXiv:1206.1844 include both signs of γ. When the zeros are symmetric under γ ↦ −γ, as for real characters and for Dedekind zeta functions, the error for one sign is half the total. That gives C_S = 0.1585·d. The referee confirmed that this halving step is valid: the main term halves with it, and the zeros with γ = 0 add only a constant.
- The values recompute with two scripts, the referee's `thresh` function and an independent quadrature (`referee/checks/thresh_check.py`, output `out_thresh_check.txt`). Rounded down, at a = ½:

  | case | C_S | α\* | adds to Prop O2 (α < 2/d) |
  |---|---|---|---|
  | real Dirichlet character (d = 1) | 0.1585 | 5.97 | [2, 5.97) |
  | Dedekind zeta, d = 2 | 0.317 | 1.21 | [1, 1.21) |
  | Dedekind zeta, d = 3 | 0.4755 | 0.69 | [2/3, 0.69) |

- **Round 11.** Round 11 extends Prop O2 to α < 4/d (status table). That range contains the ranges of the two Dedekind rows above and the part [2, 4) of the first row. Round 11 does not recompute the thresholds α\* of Prop O10 for its weaker condition, an exponent below 2.
- **Imprimitive characters.** Theorem 1 is for primitive characters. An imprimitive character adds Euler factors whose zeros lie on Re s = 0. They number only O(H) in a window of length H, so they are absorbed by the C₂H term of Prop O10 and C_S is unchanged.
- **Starting heights.** As for ζ, the lower-order terms set the height from which the bound holds (`referee/checks/t0_check.py`). For example, log T > 483 is needed for a real character mod 5 at α = 5.5, and log T > 170 for d = 2 (d_K = 5) at α = 1.15. The frozen statements allow any starting height per type.
- **Complex characters.** Theorem 1 of arXiv:1206.1844 does not bound the count for one sign of γ. Palojärvi's count does, but its error coefficient was not evaluated here, so Prop O10 gives no threshold for these types. Rounds 8 and 9 reach them another way, through (S) and (D) (status table).

## Contents

- `docs/`: `writeup.md`, `report.md`, `round6.md`, `round7.md`, `round8.md`, `round9.md`, `round10_symmetric_pass.md`, `zero_density_quadratic.md`, `round11_corner_bound.md`, and `sources_SD.md`, the check of the sources of (S) and (D).
- `reviews/`: `review.md`, `review_r6.md`, `review_r7.md`, `review_r8.md`, `review_r9.md`, `review_r10.md`, `review_zero_density_quadratic.md`, `review_r11.md`, `review_r11_M0.md`.
- `num/`: the author's scripts and their stored outputs (`out_*.txt`), for all rounds. `model.py` is the grid model used by `e9_chain.py` and `e11_bump.py`. Round 10's files carry the prefix `r10_`, and its outputs end in `.out`. `r10_pot.py` holds the routines that the other round-10 scripts share. `r10_rerun/` holds unchanged copies of the scout's scripts with round 10's re-runs of them. The scout is the agent that proposed BS22 in the list of ideas and wrote the first scripts for it. The zero-density note's script and output carry the prefix `zdq_`. Round 11's scripts and outputs carry the prefix `r11_`.
- `referee/review_KL/`, `referee/review_r6/`, `referee/review_r7/`, `referee/review_r8/`, `referee/review_r9/`, `referee/review_r10/`: the referee's own checks (`mine/`) and the referee's re-runs of the author's scripts (`run/`), with their outputs.
- `referee/review_r11/`: the checks of round 11's two referees. The referee of the notebook entry wrote `e11_rc_hs.py` and `e11_corner_tr.py`, whose outputs are next to them. The order-s referee's files are in `order_s/`. They include `e11s_corner_copy.py`, an unmodified copy of `num/r11_e11s_corner.py`.
- `referee/checks/`: the referee's check of the thresholds and of the finite-order argument (`contact_cuts_checks.md`), with its two scripts and their outputs.
- `rerun_cheap.py`: re-runs the cheap numerics and compares them with the stored outputs.
- `LICENSE`: the Apache License 2.0, copied from the repository.

**Paths.** Paths inside the documents are relative to the package root (`num/…`, `referee/…`, `docs/…`, `reviews/…`). Some documents also name material that is not included:
- `dl/`: the arXiv papers that were read (1504.00287, math/0601728, 2407.21123, 1312.5018, 0904.0386, 1103.2748 and others). Third-party papers are not redistributed here.
- `scope_7406_poswidth2/` and `research_poswidth/`: earlier internal notes, including the frozen Lean statements that were checked against.
- `rm-7406f`, `rm-7616`, `rm-7854`, `rm-walls`, `riemann-masullo`: local checkouts of the repository at different branches.
- Local copies of the papers and scans read for `docs/sources_SD.md`, `reviews/review_r8.md` and `reviews/review_zero_density_quadratic.md`. Third-party texts are not redistributed here.
- `memory_audit.md`: the audit of the claims made from memory. `../AUDIT_FIXES.md` lists what was done about each row that concerns this branch.
- `comment_7406_contactcuts_v2.md`: a draft of a comment on issue #7406, which round 9 §1.6 mentions.
- `ideas.md` and `ideas2.md`: the internal lists of ideas that the zero-density note (BS12) and round 10 (BS22) come from. Round 11 also cites `ideas2.md`.
- `notebook.md`: the internal lab notebook that round 11 comes from (its entry E11), and `bs24_kink_kink.out`, an output of the notebook that `reviews/review_r11_M0.md` reads.
- The scout's original outputs, which round 10 compares its re-runs with. Copies of the scout's scripts are in `num/r10_rerun/`.

**Edits made for this package** in rounds 8 and 9. No number and no mathematical statement was changed. The edits were these.
- Paths were made relative to the package (`num/`, `referee/review_r8/`, `referee/review_r9/`). The scripts `num/r9_xi*.py` and `referee/review_r9/mine/b3_indep_tail.py` now find their neighbours relative to their own location.
- Two stored warnings, in `num/out_r9_xi.txt` and `referee/review_r9/run/out_r9_xi.rerun`, contained an absolute file location. It was shortened to the file name.
- Where `docs/sources_SD.md`, `reviews/review_r8.md` and `reviews/review_r9.md` named the local copies of the sources or said where they came from, the names were replaced by a neutral description. §5 of `docs/sources_SD.md` now lists the pages read without file names.
- The errata and audit notes described above.

**Edits made for this package** in round 10 and the zero-density note. No number and no mathematical statement was changed.
- Each note starts with one added line that gives its name in the list of ideas.
- Paths were made relative to the package. The round-10 scripts and outputs were renamed with the prefix `r10_`, and the zero-density note's with `zdq_`. The round-10 scripts that import a neighbour now import it under its new name, and nothing else in them changed. The referee's copies in `referee/review_r10/run/` keep the original names.
- The list of ideas and the frozen files are marked "(not included)". In `reviews/review_zero_density_quadratic.md` the names of the local copies of the sources were replaced by a neutral description.

**Edits made for this package** in round 11. No number and no mathematical statement was changed.
- The note starts with one added line that names it as round 11, gives its name in the lab notebook and says which bound it sharpens.
- Paths were made relative to the package. The author's scripts and outputs were renamed with the prefix `r11_`. No round-11 script imports another, so no import had to change. The referees' files keep their names in `referee/review_r11/`.
- The note called the report of the referee of the notebook entry `review.md`. That name belongs to the review of the write-up in this package, so the note's citations of the report now name `review_r11_M0.md`, and its citations of the order-s referee's report name `review_r11.md`.
- The notebook, `ideas2.md` and the notebook output `bs24_kink_kink.out` are marked "(not included)".
- Two stored warnings, in `num/r11_out_constants.txt` and `referee/review_r11/order_s/out_lemmaB.txt`, contained an absolute file location. It was shortened to the file name. The docstring of `referee/review_r11/e11_corner_tr.py` gave the location of `r5_keylemma.py` outside the package, and now names `num/r5_keylemma.py`.
- `reviews/review_r11.md` cites line numbers of the version of round 11 that it read, which had 612 lines. The revision after review and the two lines added at the top moved those places 10 to 11 lines down in `docs/round11_corner_bound.md`.

## Re-running the numerics

The scripts need Python 3 with numpy, scipy and mpmath. The scripts that compute Gram matrices in ball arithmetic (`kl.py`, `kls.py` and their users, among them `r9_xi.py`, `r9_xi2.py`, `r9_xi2c.py` and `r9_xi3.py`) also need python-flint (`pip install python-flint`).

From the package root:

```
python3 rerun_cheap.py          # twenty-five cheap checks, 8 to 15 minutes depending on the load
python3 rerun_cheap.py --more   # seven slower checks in addition, about 45 minutes on a loaded machine
```

Each check runs one script in its own directory, extracts every number from its output and compares it with the stored output, with relative tolerance 10⁻⁶. The cheap checks cover:
- the write-up constants (`r5_constants.py`, `r5_constants_c.py`)
- the round-6 constants and Lemma O4 test (`r6_S2constants.py`, `r6_lemmaO4.py`)
- the round-7 value δ_X = 0.153 (`r7_deltaX.py`)
- the referee's dense-centre constants and the threshold table above (`s2const_tau.py`, `r7_threshold.py`)
- the referee's check of the Dirichlet and Dedekind thresholds and starting heights (`thresh_check.py`, `t0_check.py`)
- round 8's per-zero excess X(α, c) and round 9's α\* = 14.3555 (`r8_band_c.py`, `r9_alphastar.py`)
- round 10's checks of Lemma P, Theorem SP and B3′, the run of Theorem SP at a tight level, and the first well + guard runs (`r10_pointwise_B4.py`, `r10_lemma_check.py`, `r10_curved_xi.py`, `r10_sp_geometry.py tight`, `r10_dip_adversary.py 120`)
- the zero-density note's checks of Lemma 2.7, Prop. A and the exponents (`zdq_bs12_checks.py`)
- round 11's constants of Theorems 1 and 2, and its order-s corner model at s = 2 and s = 3.5, which gives Tables N1 and N2 (`r11_e11s_constants.py`, `r11_e11s_corner.py 2 8 16 32 64`, `r11_e11s_corner.py 3.5 8 16 32`)
- the order-s referee's check of round 11's Lemma B in its configuration D, at strip half-width α = 0.4 (`referee/review_r11/order_s/lemmaB_check.py D`)
- the four parts of test A by the referee of the notebook entry, a test that computes the cluster projection on the evaluation line exactly for finite zero sets (`referee/review_r11/e11_rc_hs.py 1` to `4`).

Some round-10 scripts are left out of `rerun_cheap.py`. `r10_sp_geometry.py` without arguments prints more fields than `r10_sp_geometry.out`, which an earlier version of the script wrote, and the values printed in both agree. `r10_rerun/gapO_adversary.py` is cheap, but it rewrites the `adv_*.npy` files next to it. The others take longer than 2 minutes, or their stored outputs collect several runs with different arguments (`r10_dip_refine.py`, `r10_dip_scan.py` and the rest of `r10_rerun/`). `r10_test_pot.py`, `r10_explore_rows.py`, `r10_dip_theory.py` and `r10_dip_theory2.py` have no stored output.

Three round-11 scripts are left out of `rerun_cheap.py`. `lemmaB_check.py` without arguments takes about 7 minutes. It reproduces configurations A to C of `out_lemmaB.txt`, and it prints the corrected configuration D. The first run of D, stored in `out_lemmaB.txt`, placed one circle of its mean-value test outside S″ (review_r11 §3.2). `e11s_corner_copy.py 2 16` repeats runs that the check of `r11_e11s_corner.py` at s = 2 already covers. `e11_corner_tr.py` took 96 to 213 s per configuration in the referee's runs, with two or three configurations in each stored output.

The slower checks are round 7's `r7_weights.py`, `r7_band_threshold.py` and `r7_S4test.py`, and round 9's `r9_D.py`, `r9_xi3.py`, `r9_xi.py` and `r9_xi2c.py`.

Two scripts of rounds 8 and 9 are left out of `rerun_cheap.py` because they are slow. They are `num/r8_commutator.py`, which works with dense 2048 × 2048 matrices, and `num/r9_xi2.py`, whose own run stopped at a 20-minute limit. `num/r9_xi2c.py` computes the two rows that `r9_xi2.py` missed. Run them by hand from `num/` and compare with `out_r8_commutator.txt` and `out_r9_xi2.txt`. The referee's re-run of `r8_commutator.py` was still running when review_r8 was written. It later finished, and its output `referee/review_r8/run/out_commutator_rerun.txt` is identical to `num/out_r8_commutator.txt`.

**Re-runs made for this package.** The six round-8 and round-9 scripts in `rerun_cheap.py` were re-run from `num/` under `python3 -I`, on a machine with a load average of about 30 on 4 cores. Every output matched the stored one, apart from a closing line `exit 0` and a warning that some stored files contain. The times were 4 s (`r9_alphastar.py`), 11 s (`r8_band_c.py`), 277 s (`r9_xi3.py`), 323 s (`r9_D.py`), 644 s (`r9_xi2c.py`) and 654 s (`r9_xi.py`).

**Re-runs for round 10 and the zero-density note.** Nine of the new scripts were re-run with `nice -n 10 python3 -I -B`, at most two at a time, at a load average of 12 to 16 on 4 cores. All ran from `num/`, apart from `gapO_adversary.py`, which ran from a copy so that its `adv_*.npy` files stayed untouched.
- `zdq_bs12_checks.py` (94 s), `r10_pointwise_B4.py` (16 s), `r10_lemma_check.py` (55 s), `r10_curved_xi.py` (86 s) and `r10_sp_geometry.py tight` (78 s) reproduce their stored outputs byte for byte.
- `r10_dip_adversary.py 120` (88 s), `r10_dip_refine.py 120 0.4 0.5 3.2` (41 s, the row f = 3.2 of `r10_dip_refine.out`) and `r10_rerun/gapO_adversary.py 40` (37 s) match apart from run times. The `adv_*.npy` files of the last one are identical to the stored ones.
- `r10_sp_geometry.py` (72 s) agrees with `r10_sp_geometry.out` in every value the two print.
- `r10_test_pot.py` (88 s) prints the values that round 10 §10.6 quotes.

The six new checks of `rerun_cheap.py` also pass when run through it.

**Re-runs for round 11.** The new scripts were re-run with `nice -n 10 python3 -I -B` from `num/`, at most two at a time, at a load average of 8 to 12 on 4 cores. The referees' scripts ran from `num/` through their paths, since none of them imports a neighbour.
- `r11_e11s_constants.py` (4 s) reproduces `r11_out_constants.txt`, apart from the file location in its two warnings.
- `r11_e11s_corner.py 2 8 16 32 64` (110 s) and `r11_e11s_corner.py 3.5 8 16 32` (63 s) reproduce `r11_out_s2.txt` and `r11_out_s3.5.txt`, apart from the run time that ends the first line of each run.
- `lemmaB_check.py D` (71 s) reproduces `out_lemmaB_D.txt`, which ends with an extra line `exit 0`. `lemmaB_check.py` (440 s) reproduces configurations A to C of `out_lemmaB.txt`, and its configuration D agrees with `out_lemmaB_D.txt`.
- `e11s_corner_copy.py 2 16` (21 s) reproduces `out_rerun_s2_L16.txt`, apart from run times.
- `e11_rc_hs.py 1` to `4` (28, 17, 29 and 11 s) reproduce `out_part1.txt` to `out_part4.txt`, apart from run times.
- `e11_corner_tr.py` was not re-run.

The eight new checks of `rerun_cheap.py` also pass when run through it, and so do the seventeen older ones. The twenty-five checks took about 8 minutes, while the load average fell from about 9 to about 1. The round-11 model `r11_e11s_corner.py` is the check most sensitive to the load. It took 18 s at s = 2 in that run, against 110 s at a load average of 12.
