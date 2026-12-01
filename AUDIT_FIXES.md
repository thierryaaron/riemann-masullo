# Fixes from the memory audit

The notes on this branch mark with [M] the claims they make from memory. A later audit checked each such claim against the sources that were at hand: arXiv papers, scanned journal pages, Mathlib (the Lean mathematics library) and the Lean code of the formalisation. The audit itself is not on this branch. It gave each claim one of four statuses.

- **CHECKED.** A source states the claim.
- **CHECKED-WEAKER.** A source states a narrower or weaker claim.
- **NOT CHECKABLE HERE.** No source at hand covers the claim.
- **WRONG.** A source contradicts the claim.

This file lists every row of the audit about a file on this branch that led to a change, and says what was done. Row numbers (P1-…, P2-…) are the audit's. The audit's summary, "What matters most", repeats rows that appear below: P1-02, P1-19b, P1-20, P1-27, P1-53, P1-56, P2-02, P2-04, P2-08, P2-18 and the rows on the commutator and crossing lemmas. Its items about files that are not on this branch were not acted on.

## How the fixes are made

- **Reviewed documents** keep the text that the referee saw. These are the rounds, the referee reports, `triple-separation/report.md` and `contact-cuts/docs/sources_SD.md`. A fix is a note in square brackets right after the claim. It begins "Audit note", or "Erratum" for a wrong claim. Where the audit asked for a removal, the words were removed and the note says what they were.
- **READMEs** are corrected in place.
- **An [M] claim that the audit could not check** keeps its [M] mark and gains the words "not checked against a source", unless the audit asked for its removal.
- **CHECKED rows** needed no change. The few where a citation was added are in the tables. The others are listed at the end.
- **Line numbers** are those of the files on this branch. In `contact-cuts/docs/round7.md` they are 2 higher than the audit's, because of the erratum added at its top in commit 1bffc972.

## contact-cuts

| row | file, line | status | what was done |
|---|---|---|---|
| P1-01 | `README.md`, status table, row "Order-s Key Lemma" | NOT CHECKABLE HERE | The words "one commutator lemma from memory" are gone, because rounds 8 and 9 no longer need the lemma. The row now cites the proofs that replace it, Lemma S12 of round 8 and Lemmas M1 and M2 of round 9, which review_r8 and review_r9 found to hold. The lemma as stated from memory was never checked against a source. |
| P1-02 | `README.md`, table under "The threshold α\* and its sensitivity" | NOT CHECKABLE HERE | Removed the column C_S = 0.1038 [M], as the audit recommends. |
| P1-16 | `docs/report.md` 27, 58 | CHECKED-WEAKER | Audit note at 27. Garcia–Ross (arXiv:1312.5018, §2.4, p. 7) prove the Blaschke facts for the disc only and cite Duren's Theorem 2.4, where the report has 2.5. The strip version is the notes' own step. Line 58 points to that note. |
| P1-17 | `docs/report.md` 88 | CHECKED-WEAKER | Audit note giving what Gröchenig–Klotz (arXiv:0904.0386, p. 1, (1.1), and Corollary 3.10) state. Both results are qualitative. |
| P1-18 | `docs/writeup.md` 661 | NOT CHECKABLE HERE | Kept with its [M]. Audit note says it is not checked against a source and that round 9 proves what is needed (Lemma M1, from Lemma S12 of round 8). |
| P1-19b | `docs/writeup.md` 685, 1042 and `reviews/review.md` 173 | NOT CHECKABLE HERE | Removed the claim of critical-line zeros for general Hecke L-functions, as the audit recommends. At writeup 685 the sentence now covers ζ and some degree-2 L-functions only, with the sources of row P1-19a. At writeup 1042 and review 173 an audit note says what was removed. |
| P1-20 | `docs/writeup.md` 776 | NOT CHECKABLE HERE | The audit allows removal or keeping the [M]. Kept, marked "[M, not checked against a source]". |
| P1-21 | `docs/round6.md` 40, 505, 567 | NOT CHECKABLE HERE | Kept. Marked "not checked against a source" at 40 and 567. The audit note at 505 adds that review_r6 F5 found the lemma misstated and that round 9 keeps Prop O7 out of its summary. Line 503 already carries an M. |
| P1-22 | `docs/round6.md` 196, 568 | NOT CHECKABLE HERE | Kept. Audit notes say it is not checked against a source and that round 8 proves it as Lemma S12. |
| P1-23 | `docs/round6.md` 569 | NOT CHECKABLE HERE | Kept. Audit note says it is not checked against a source and that round 9 proves it as Lemma M1. |
| P1-25 | `docs/round7.md` 17 | NOT CHECKABLE HERE | Removed the clause "in fact 0 < β < 1", as the audit recommends. Audit note says what was removed. Only the closed strip is used. |
| P1-26 | `docs/round7.md` 38, 289, 535, 583 | NOT CHECKABLE HERE | Kept. Audit notes say it is not checked against a source and that round 8 proves it as Lemma S12. |
| P1-27 | `docs/round7.md` 5, 48, 362, 399 | WRONG | Already corrected by the erratum of commit 1bffc972, at the top and at three of the lines concerned. Left as it is. |
| P1-29 | `docs/round7.md` 400 | CHECKED-WEAKER | Audit note. The illustrative thresholds have no source. Trudgian (arXiv:1206.1844, Theorems 1 and 2) with the halving step gives C_S = 0.1585·d where the zeros are symmetric, hence α\* = 1.21 and 0.69 for Dedekind zeta functions of degree 2 and 3. |
| P1-30 | `docs/round7.md` 440 | NOT CHECKABLE HERE | Kept. Audit note says it is not checked against a source. |
| P1-32 | `reviews/review_r6.md` 26, 91 | NOT CHECKABLE HERE | Kept. Marked "not checked against a source" at both places. Line 85, a heading, is unchanged. |
| P1-37 | `reviews/review_r6.md` 261, 365 | NOT CHECKABLE HERE | Kept. Audit notes as for P1-26. |
| P1-41 | `reviews/review_r7.md` 47 | NOT CHECKABLE HERE | Kept in the referee's table, marked "not checked against a source". The README no longer shows the value (P1-02). |
| P1-42 | `reviews/review_r7.md` 120 | CHECKED-WEAKER | Audit note. The source has 0.317 log kT + 6.401 (Trudgian, arXiv:1206.1844, Theorem 1). No source at hand has 0.25. |
| P1-45 | `reviews/review_r7.md` 227 | NOT CHECKABLE HERE | Kept. Audit note says it is not checked against a source. |
| P1-46 | `reviews/review_r7.md` 255 | NOT CHECKABLE HERE | Kept. Marked as for P1-26. |

### Files added with rounds 8 and 9

These files were added to the branch after the audit, which read their originals. The erratum paragraph at the top of `docs/round8.md` and of `reviews/review_r8.md` adds two lines to each, so line numbers in these two files are 2 higher than the audit's.

| row | file, line | status | what was done |
|---|---|---|---|
| P2-02 | `docs/round8.md` 5, 41, 259, 264, 278, 303, 321 | WRONG | Erratum paragraph at the top, and an erratum note at each place that cites Selberg for (S) or (D) of Dirichlet L-functions. Selberg's 1946 paper on Dirichlet L-functions treats averages over the characters of a prime modulus. The replacement sources are those of round 9 §1.3 and `docs/sources_SD.md`. |
| P2-04 | `docs/round8.md` 264 | WRONG | Erratum note. (D) for one Dirichlet L-function follows from Montgomery 1969, Theorem 1. |
| P2-05 | `docs/round8.md` 43, 260, 264, 307 | CHECKED-WEAKER | Audit note at 43, with pointers at the other lines. For degree n ≥ 2, (D) is known only for σ near 1 (Hinz 1976, Satz A, for σ > 1 − 1/(2n), and the Kaczorowski–Perelli bound as quoted by Pintz, arXiv:2408.00617). No source for (S) was found. |
| P2-07 | `docs/round8.md` 307 | CHECKED-WEAKER | Audit note. Both inputs are checked for ζ. For Dirichlet L-functions (D) is Montgomery's and (S) has only a secondary source, Fujii (V). |
| P2-08 | `reviews/review_r8.md` 17, 138, 142 | WRONG | Erratum paragraph at the top and erratum notes at both places. The attribution to Selberg is wrong. The fact has a secondary source, Fujii (V), p. 397. |
| P2-11 | `reviews/review_r8.md` 263 | CHECKED-WEAKER | Audit note, as for P2-07. |
| P2-15 | `docs/sources_SD.md` 189, 220 | NOT CHECKABLE HERE | Kept, marked "not checked against a source". |
| P2-16 | `docs/sources_SD.md` 221 | CHECKED-WEAKER | Audit note. The one page of Fujii (I) that was read states its Main Theorem for differences S(t + h, χ) − S(t, χ) only. Fujii (V) says that (1) and (3) were seen in Fujii (I). |
| P2-17 | `docs/sources_SD.md` 222 | CHECKED-WEAKER | Audit note, as for P2-05. |

`docs/sources_SD.md` quotes its sources. Every quotation from a book or paper was checked to be a theorem statement or a short phrase, so nothing was removed for length.

## hermite-defect-certificate

| row | file, place | status | what was done |
|---|---|---|---|
| P1-09 | `README.md` §3.5 Step 2, §7 | CHECKED | Replaced "[M, standard Gamma-function identities]" by the Mathlib lemmas the audit names, `Real.Gamma_mul_Gamma_add_half` and `Real.Gamma_mul_Gamma_one_sub`, marked [C]. §7 now lists them as checked. |
| P1-10 | `README.md` §3.5 Step 2 | CHECKED | Added the Mathlib lemma `integral_rpow_mul_exp_neg_mul_rpow` for the two Gamma integrals. The second needs the substitution t ↦ 1/t, marked [O]. It was checked by hand that this gives Γ(a/2)(\|τ\|/2)^{−a}. The marker [O] is added to the README's list. |
| P1-11 | `README.md` §3.5, "The Fourier transform of \|x\|^λ" | CHECKED-WEAKER | The formula stays [M], now with the words "not checked against a source". Added what Burnol (arXiv:math/0101068, p. 1) does state, and that the paper does not give the value at the real place. |

## triple-separation

The round-4 errata were added after this table. Each adds a paragraph of two lines at the top of `report.md`, `round2.md`, `round3/round3.md`, `review_triple.md` and `review_round2.md`, so the line numbers below are 2 too low for those files.

The audit's line numbers for §4 of `report.md` are a few lines off. The claims were located by their text. `review_round2.md` was added after the audit, with the audit's line numbers unchanged.

| row | file, line | status | what was done |
|---|---|---|---|
| P1-48 | `report.md` 28, 54, 317 | NOT CHECKABLE HERE | The audit asks for the wording "we know of no result". Kept, with audit notes that say it is not checked against a source and quote the wording of round 3 §5.3. |
| P1-53 | `report.md` 310 to 313 | CHECKED-WEAKER | Audit note at 313 giving what arXiv:2010.10675 (pp. 1 to 3) supports, and naming the results that were not checked. |
| P1-55b | `report.md` 314 | NOT CHECKABLE HERE | Kept. Audit note says it is not checked against a source and quotes the wording of round 3 §5.3. The second sentence (row P1-55a) is supported by arXiv:2010.10675, p. 3. |
| P1-56 | `report.md` 315 | NOT CHECKABLE HERE | The audit asks to label it as a heuristic or remove the exponent. The line was already labelled "Heuristic". Removed the density exponent and the threshold N > 1/8. Audit note says what was removed. |
| P1-57 | `review_triple.md` 181 | NOT CHECKABLE HERE | Kept, marked "not checked against a source". |
| P1-59 | `review_triple.md` 183 | CHECKED-WEAKER | Audit note pointing to the note on P1-53. |
| P1-60 | `review_triple.md` 184 | CHECKED-WEAKER | Audit note giving the error terms that the sources support, and saying that "nothing better is known" was not checked. |
| P1-61 | `review_triple.md` 197 | NOT CHECKABLE HERE | Kept, marked "not checked against a source". |
| P2-18 | `review_round2.md` 209 | NOT CHECKABLE HERE | Kept. Audit note says it is not checked against a source, and that round 3 replaces the step by Lemma K3, proved from the Lean formula for the kernel, which review_round3 found to hold. |
| P2-19 | `review_round2.md` 255 | NOT CHECKABLE HERE | Kept, marked "not checked against a source". |

## CHECKED rows left unchanged

P1-03 to P1-08 (`contact-cuts/README.md`), P1-14 and P1-15 (`docs/report.md`), P1-19a (`docs/writeup.md`, kept in the reworded sentence), P1-24 and P1-28 (`docs/round7.md`), P1-31, P1-33 to P1-36, P1-38 and P1-39 (`reviews/review_r6.md`), P1-40, P1-43, P1-44 and P1-47 (`reviews/review_r7.md`), P1-49 to P1-52, P1-55a and P1-58 (`triple-separation`), P2-01, P2-03 and P2-06 (`contact-cuts/docs/round8.md`), P2-09 and P2-10 (`contact-cuts/reviews/review_r8.md`), P2-12 to P2-14 (`contact-cuts/docs/sources_SD.md`). For P2-01 and P2-03 the erratum at the top of round 8 names the sources that were checked.
