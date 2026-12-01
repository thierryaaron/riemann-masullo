# Brief: the row factor and the first-moment lemma in Lean (#7406, width zero, 2 < s ≤ 3)

Read `../README.md` first. Its rules apply.

**Branch.** Create `wip-triple-lean` from `origin/exhaust-7406` (commit 5c1d0e13) and push only there.

## Background

Issue #7406 is Theorem 10.4.3.5(2) of the paper. In Lean it is the open statement whose
hypothesis is written `blocks_bddAbove_line_mid` at width α = 0 and Sobolev order 2 < s ≤ 3. Over ℚ, the branch
proves that the statement is equivalent to polynomial separation `LinePolySep` if and only if it
implies triple separation `LineTripleSep`
(`blocks_bddAbove_line_mid_iff_linePolySep_rat_of_lineTripleSep`,
`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineTripleSep.lean:610`; `LineTripleSep` is at :69).

The notes in this directory study that implication on paper:
- `report.md` (round 1) proves the first-moment lemma (§2.1) and gives the reductions;
- `review_triple.md` is its referee report. §3.1 checks the first-moment lemma step by step, and the corrections F1 to F5 apply;
- `round2.md` proves link (R) and the characterisation "statement ⇔ PolyΦ" (§1), and its §3 is the Lean plan;
- `review_round2.md` is its referee report. Read F2 and U1 before writing statements.

## Deliverable

Lean files for **L1, then L3, then L4** of `round2.md` §3, in that order. Each must compile with
no `sorry`, and `#print axioms` must show only the three standard axioms.
- **L1.** `lineRowFactor` and `lineFrac_rowFactor_moment_le`. The row factor Φ_j is the norm of
  the vector whose profile is ξ ↦ (ξ − γ_j)ψ_j, where ψ_j is the profile of the lift S_a x_j.
  First prove the lemma that represents that profile (`LineSobHasProfile`/`lineFrac_*`
  machinery). Then prove ‖(ξ − γ_j)^k ψ_j‖ ≤ C(s, k)·Φ_j for k ≥ 1, and the two-sided comparison
  of Φ_j with the order s/2 − 1 norm (round2 §1.1 to §1.3).
- **L3.** `lineFrac_row_le_rowFactor`, then `blocks_bddAbove_line_mid_iff_polyRowFactor`. Every
  row is at most C_N(1 + |γ| + κ)^{−N}Φ_j, and the open statement holds if and only if the row factors
  are polynomially bounded (round2 §1.6). Per `review_round2.md` U1, the (⇐) direction needs the
  hypotheses of the existing converse `lineFrac_blocks_bddAbove_of_linePolySep` (a > 0 and the norm
  section). Copy its hypothesis list exactly, and do not weaken the frozen statement.
- **L4.** `lineFrac_cluster_firstMoment`. Take a finite set C of n ≥ 2 zeros of one type, with
  diameter d ≤ r ≤ 1, and no other zero of that type within 2r of the mean. Then some ζ ∈ C has
  Φ_ζ ≥ c_s n^{−3/2} r^{(s−1)/2} d^{2−s} for s < 3, and Φ_ζ ≥ c r d^{−1}/(1 + log(1/d)) at s = 3
  (report §2.1, review_triple §3.1). The proof is a Schur complement (Gram of the lifts = S⁻¹ with
  S ≤ G_CC), one duality on the τ side, and one explicit test profile (ξ − t̄)χ((ξ − t̄)/r).

**Stretch, only if L1, L3 and L4 are done:** L2, `forall_rowFactor_of_blocks_bddAbove_line_mid`
(round2 §1.4 to §1.5, the gliding hump). It is the hardest piece.

Put L1 and L3 in a new file `RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineRowFactor.lean` and L4
in `RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineClusterMoment.lean`. Import what you need from
`Sec4b_LineFracSufficient` and `Sec4b_LineTripleSep`. Never import `Sec4b_Isolated`, and do not
edit existing files, except to make a private lemma public in place where `AGENTS.md` allows it.
None of these is a statement of the paper. Say so in each docstring, and say what the lemma is
used for.

## Existing Lean you will reuse (paths at 5c1d0e13)

| name | location |
|---|---|
| `lineFrac_exists_profile` | `Ch10_TraceSpectral/Sec4b_LineFracSufficient.lean:491` |
| `lineFrac_coord` | same file :622 |
| `lineFrac_localized` | same file :993 |
| `lineFrac_apply_norm_sq_le_of_localized` | same file :1245 |
| `lineFrac_row_le` | same file :1363 |
| `lineFrac_blocks_bddAbove_of_localized` | same file :1526 |
| `LineTripleSep` | `Ch10_TraceSpectral/Sec4b_LineTripleSep.lean:69` |
| `lintegral_weight_eq_fracEnergy` | `ForMathlib/Analysis/Fourier/FracEnergy.lean:145` |
| `fracEnergy_scaled_bump` | same file :1608 |
| `besselKernel_zero_sub_le` (and its `_log` variant) | `ForMathlib/Analysis/Fourier/BesselKernelBounds.lean:59` |
| `sum_divisor_le_log_height_window` | `ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean:313` |

Also `angularInvFourier_deriv` and `angularInvFourier_iteratedDeriv`. Find them with `git grep`.

## Report

When L4 compiles, or when you are blocked, push and then report as your system prompt says:
- the branch and commit;
- each new theorem's full signature;
- the `#print axioms` output;
- the build command you ran and its result;
- what is left.

If a statement in `round2.md` turns out to be false or unprovable as written, report the exact
point. Do not paper over it.
