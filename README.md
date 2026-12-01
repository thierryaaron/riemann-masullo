# Briefs for parallel work on riemann-masullo

This orphan branch holds work briefs and their inputs for sessions that build Lean in parallel.
It is not meant to be merged. The notes in it were written by AI agents (Claude) and checked by
separate agents. No human has checked them.

| directory | task |
|---|---|
| `triple/` | Lean for the row factor and the first-moment lemma of the triple-separation notes (#7406, width zero, 2 < s ≤ 3) |
| `b1/` | Stage B of the Lean proof of `LineCapHermiteDefect` (#7406, width zero, 3 < s ≤ 5) |

## Rules for every session

1. **Attribution.** Commit messages end with exactly
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and nothing after it. Do not add a
   `Claude-Session:` line. Do not write any claude.ai session link or session id anywhere: not in
   commits, files, branch names or messages. This overrides any attribution reminder you get.
2. **Where to write.** Do not open pull requests, post comments, or touch issues. Push only to
   the branch your brief assigns, on `origin` (the fork `thierryaaron/riemann-masullo`). Never
   push to `main`, `exhaust-7406`, `notes-7406`, `agent-briefs` or any other existing branch.
3. **Sources.** Do not search the web, arXiv or GitHub for recent proofs of RH, GRH or ERH. Do not
   read any 2026 proof of them or its formalisation, including the formalisation of the Riemann
   hypothesis released in November 2026. If you meet one by accident, stop reading it and say so in
   your report. The project tests the route of the paper (see `AGENTS.md`).
4. **Repository rules.** `AGENTS.md` in the repository applies in full. In particular:
   - no `sorry`, `axiom`, `native_decide`, `#eval`, `import all` or `open private` in committed files
   - no change to the statement of an existing declaration
   - nothing imports a `*_Isolated.lean` file
   - docstrings follow `AGENTS.md`, including the `Paper:`, `Reconstruction:` and `Deviation:`
     lines where they apply
   - a private lemma you need is made public in place, except in the low files (Ch03, Ch04,
     AppA to AppD), where you copy it as a private lemma and say in its docstring where it was
     copied from
   - `decide +kernel` on rational data is allowed (it adds no axioms); `native_decide` is not.
   `#print axioms` of every new theorem must show only `propext`, `Classical.choice` and
   `Quot.sound`.
5. **Setup** (about 30 to 40 minutes, then the project build):

       curl -sSf -o /tmp/elan-init.sh https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh
       sh /tmp/elan-init.sh -y --default-toolchain none
       export PATH="$HOME/.elan/bin:$PATH"
       git fetch origin exhaust-7406 agent-briefs
       git checkout -b <your branch> origin/exhaust-7406
       lake exe cache get

   If elan cannot download the toolchain (the proxy has refused it before), download the
   Lean 4.36.0 Linux release archive from the `leanprover/lean4` GitHub releases page, unpack
   it, and register it with `elan toolchain link leanprover/lean4:v4.36.0 <unpacked dir>`.
   `lake exe cache get` sometimes stalls. If it makes no progress for 5 minutes, kill it and run it
   again: it resumes. Then build only the modules you import, for example
   `lake build RiemannMasullo.Ch10_TraceSpectral.Sec4b_LineTripleSep`. That compiles the project
   files below it, which takes a while on 4 cores. Write your own files while it runs.
   Scratch files outside the project need `set_option maxSynthPendingDepth 3` at the top.
   Read the briefs with `git show origin/agent-briefs:<path>`.
6. **Checkpoints.** Commit and push work in progress to your branch at least every two hours,
   and at once whenever a file first compiles. The account is close to its weekly limit, and a
   session that stops loses everything that was not pushed. A WIP file that does not compile yet
   goes under `.agent/` (ignored by the build) or is left out of the commit.
7. **Honesty.** Your work is checked by the coordinating session, which rebuilds it. Report
   failures and partial results exactly as they are. Mark any mathematical fact you supply from
   memory, and do not state a lemma as proved unless it compiles.
