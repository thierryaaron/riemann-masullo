# Notes for #7406

This branch holds supporting material for issue #7406 of the Lean formalisation of Masullo's *The Music of the Primes*, Theorem 10.4.3.5(2) on p. 472. It is not meant to be merged. Nothing here is Lean. Each directory has its own README, with the status of every claim and instructions for re-running the scripts.

| directory | what it is | used by |
|---|---|---|
| `hermite-defect-certificate/` | A computer-assisted certificate, in exact rational and ball arithmetic, for the Hermite-defect bound and the higher-jet bounds at Sobolev orders 3 < s ≤ 9, with an independent check. It also holds two refereed certificates in the exact rational form a Lean proof can check, `lean-certificate/` for 3 < s ≤ 5 and `lean-certificate-high/` for 5 < s ≤ 9 | the hypothesis `LineCapHermiteDefect` of the results for 3 < s ≤ 5 in #7921. The Lean proof that uses `lean-certificate/` is finished: `lineCapHermiteDefect_of_three_lt` proves the hypothesis for every 3 < s ≤ 5, in #7921 (branch `exhaust-7406`) |
| `contact-cuts/` | Twelve rounds of notes on the cluster reading of the statement at positive width α > 0, by contact cuts, with referee reports, a check of the sources of two classical inputs, a refereed note that proves the zero-density estimate (D) for Hecke L-functions of quadratic fields, and every script | partial progress reported on #7406 |
| `triple-separation/` | Five rounds of notes on whether the statement implies triple separation at width zero and 2 < s ≤ 3, the fourth and fifth on the endpoint s = 3, with a referee report on each round and every script. Rounds 1 to 3 carry errata from round 4 | reported on #7406 |

**Provenance.** The notes, scripts and referee reports were written by AI agents (Claude), and each round was checked by a separate agent that re-read the proofs and re-ran the scripts. No human has checked them. Where the referee corrected a claim, the correction is applied and marked, and the referee reports are included so that every correction can be traced. Some documents were revised after their review, and the READMEs say which revisions no referee has read.

**Audit.** A later audit checked every claim that the notes make from memory against the sources at hand. `AUDIT_FIXES.md` lists every correction it led to, and the corrected documents mark each one.

**Licence.** Apache License 2.0, the licence of the repository. See `LICENSE`.
