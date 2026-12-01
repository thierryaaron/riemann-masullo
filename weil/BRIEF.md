# Brief: Weil's positivity criterion in the project's language (route C1)

Read `../README.md` first. Its rules apply, with one change: your base is **upstream main**, not
`exhaust-7406`.

**Branch.** Create `wip-weil-criterion` from upstream main at `ac4d0aeb`:

    git remote add upstream https://github.com/mccorvie/riemann-masullo
    git fetch upstream main
    git checkout -b wip-weil-criterion ac4d0aeb

Push only to `origin wip-weil-criterion`.

## Background

The only `sorry` on the main line of the project is `traceFormula_exteriorZeros` (issue #5571).
On main it is already shown equivalent to GRH for the field
(`introTrace_cofinal_exterior_cancellation_iff_critical_line`, `hasSum_exteriorZeros_iff_isEmpty`).
`positivity_scope.md` in this directory, written by an agent and not yet refereed, scopes a third
equivalent form. It is Weil's positivity criterion, stated with the project's own explicit
formula: for every number field F, "Re localTerms(g⋆g*) ≥ 0 for every compactly supported Bruhat
test g on C_F" holds if and only if the critical-line statement of `heckeL_zero_re_eq_half`
holds. This rewrites the cancellation that the main line needs as a sign condition.

## Deliverable

Read `positivity_scope.md` §2 in full. Then:

1. **First**, elaborate `WeilScope.lean` (from this directory) against main. It contains the
   statement shapes, which have never been through Lean. Fix the shapes if they do not elaborate,
   and record what you changed.
2. **Easy direction** (GRH ⇒ positivity, §2.1–2.2): about 250–400 lines.
3. **Lemma B**, the bounded exponential-sum lemma (§2.2, §2.4): a bounded-sum version of the
   project's `eq_zero_of_hasSum_exp_eq_zero`. It carries most of the risk, so start the
   converse with it.
4. **The converse** (positivity ⇒ GRH), by the route of §2.2.
5. **The equivalence**, and its link to the conclusion of `traceFormula_exteriorZeros` through
   the existing iff.

Put the theorems in new files only. Per `positivity_scope.md` §2.4, the positivity statement is a
new sufficient condition for the main-line targets, so AGENTS.md's "new route" rule may put it in
an isolation file. Use `namespace RiemannMasullo.Isolated` in a new file
`RiemannMasullo/Ch13_ZerosHecke/Sec_WeilCriterion_Isolated.lean` that nothing imports. Put a
general lemma such as Lemma B in `ForMathlib/` at the path Mathlib would use. Docstrings must say
that these are not statements of the paper, and why they are there.

**Provenance.** You may use any declaration already on main, including those built on the
vendored `External/Grh` (the integrator vendored it). Do not vendor anything new. Do not consult
the upstream `grh` repository or any other external RH, GRH or ERH formalisation or proof.

**Do not do route C2** (positivity on a small window). It is out of scope.

## Report

Report as your system prompt says:
- after step 1 (whether the shapes elaborated, and what changed);
- after step 2;
- when the equivalence compiles or you are blocked.

Each report gives:
- the branch and commit;
- the full signatures of the new theorems;
- the `#print axioms` output;
- what is left.
