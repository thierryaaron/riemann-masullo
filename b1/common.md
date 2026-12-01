## Common setup (identical in every chunk brief)

**Repository.** Clone https://github.com/thierryaaron/riemann-masullo. Work from branch
`exhaust-7406` at commit 5c1d0e13 ("Ch10 §10.4.3: at width zero and 3 < s ≤ 5, the statement
implies LinePolySep given the Hermite-defect bound ..."). Lean `leanprover/lean4:v4.36.0` and
Mathlib `v4.36.0` (see `lakefile.toml`). Never run `lake update`.

**Context.** This is Stage B of the Lean proof of the hypothesis `LineCapHermiteDefect`
(`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean:111`) for 3 < s ≤ 5. The math is a
certificate (closed forms of homogeneous Sobolev norms of explicit piecewise polynomials, plus
elementary constants and comparison lemmas). Three chunks run in parallel in separate sessions:
(a) closed forms (Lemma C.1), (b) constants, (c) comparison lemmas. A later integration step
(called C5) combines them; it needs exactly the statements fixed in your brief. Do not change a
fixed statement. If one is false or unprovable as written, stop and report the exact reason.

**Files.** Create new files only, at the paths your brief names. Do not edit existing files,
except to remove `private` from a lemma you need (in place, with a descriptive docstring), and
only in `RiemannMasullo/ForMathlib/`. Do not depend on `Sec4b_LineCapPairsHigh.lean` (it is not on
your branch anyway). Every module under `RiemannMasullo/` is built automatically (no import list).

**File header.** The repository uses the Lean module system. Copy the shape of
`RiemannMasullo/ForMathlib/Analysis/Fourier/BesselKernel.lean`:

    module

    public import Mathlib.<...>
    public import RiemannMasullo.<...>

    /-! # Title
    ... a short description of the file ... -/

    @[expose] public noncomputable section

    set_option maxSynthPendingDepth 3

    open MeasureTheory Set
    namespace RiemannMasullo
    ...
    end RiemannMasullo

**Rules** (from `AGENTS.md`, enforced by `scripts/lint.sh` and review):
- no `sorry`, `axiom`, `native_decide`, `decide +native`, `bv_decide`, `ofReduceBool`,
  `implemented_by`, `#eval`, `run_cmd`, `import all`, `open private`, `debug.*` options;
- `#print axioms` of every new public declaration must show only `propext`, `Classical.choice`,
  `Quot.sound`;
- `decide +kernel` on rational (`ℚ`) or natural-number data is allowed; keep each such kernel
  computation small (seconds) and report the time of any heavy one; `norm_num` on rationals is
  allowed; nothing may `decide` on real numbers;
- every new public declaration has a docstring. In `ForMathlib/` say plainly what it states
  (as the neighbouring files do). If a declaration is specific to the paper, add the lines
  `Paper: Theorem 10.4.3.5(2), p. 472 (...)` and `Reconstruction: ...` as the `Sec4b_*` files do;
- keep `private` helpers private; no new `variable` that would rename universes of existing
  declarations (you only add new files, so this is automatic).

**Building.** The machine is shared by the session only, but builds are slow: build only your
modules, `lake build RiemannMasullo.ForMathlib.Analysis.Fourier.<YourFile>` (or `lake lean
<file>`; use `lake lean`, not `lake env lean`, so that `lakefile.toml` options apply). The first
build of the branch compiles the project's dependencies once (Mathlib comes as a cache with
`lake exe cache get` if available; if `lake build` starts compiling Mathlib itself from source,
stop and report). `scripts/lint.sh` must print `lint: ok`. For axioms, put
`#print axioms RiemannMasullo.<name>` in a scratch file under `.agent/` and run
`lake lean .agent/Check.lean`.

**Hand-in.** A short report: the files created, the list of public declarations with their
statements (as in your brief), the `#print axioms` output, the build time of each new module,
`scripts/lint.sh` output, and anything that deviates from the brief. Commit locally on a branch
named after your chunk (`b1-chunk-a`, `b1-chunk-b`, `b1-chunk-c`); the coordinator tells you
whether and where to push. Commit messages end with exactly the line
`Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and no other trailer.

**Do not use** anything from the formalisation of the Riemann hypothesis released in November
2026 (project rule).
