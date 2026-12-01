# Referee report on `lean-certificate/` (Lean-form certificate for B1 on 3 < s ≤ 5)

**Scope.** I reviewed `README.md`, `lfcore.py`, `verify_cert.py`, `verify_exact.py`, `make_cert.py`,
`make_exact.py`, `check_finite_gap.py`, `crosscheck_fourier.py`, `summarise_crosscheck.py`, both json files
and the logs. I compared them with the published certificate (`../README.md`) and the
earlier review (`b1_certificate_review.md`).

**Ground rules.** I worked only in a separate working directory. I made no repository edits, ran no git, and opened
nothing from the Riemann-hypothesis formalisation. The Lean statement of `LineCapHermiteDefect` is taken
from `plan.md` §1 and the published README §2, not from the source. No Lean toolchain is installed
here, so no `.lean` file was compiled.

**My scripts and outputs** are in `stage0_review/`:

| file | what it checks |
|---|---|
| `check_constants.*` | every constant against mpmath at 60 digits |
| `pointwise_fg.*`, `pointwise_steps.*` | the finite-gap bound pointwise, step by step |
| `integral_fg.*` | the finite-gap bound on the certificate's own functions, with my own Fourier transform |
| `synthetic_fg_fast.*` | the finite-gap bound on hard synthetic cases |
| `check_metadata.*` | the json fields the verifier does not read |
| `check_exact.*` | the exact certificate, in floating point |
| `forms_indep2.*` | a third evaluator of all 88 forms, and the table rebuilt from it |
| `mutate.py`, `mutate.out`, `mut/` | mutation tests of both verifiers |
| `crosscheck_rerun.out` | a fresh run of `crosscheck_fourier.py` |

**Verdict.** I found no mathematical error and no wrong certified number. The new finite-gap bound is
correct, and I derived it independently. It is applied with the right δ_b on every interval and holds
with a margin of at least about 1.8 in every test. Both verifiers pass when re-run.

The failures are of two kinds:
- two verifier gaps, where a field is trusted rather than checked (F1, F2). The current data are correct
  in both places, as I checked separately.
- three passages of text that claim more than was checked or proved (F3 to F5).

**Fit to formalise:** yes. Fix F1 and F2 first; each is a few lines of code.

---

## 1. Failures

None of these changes a certified number.

**F1. `verify_cert.py` takes the regularity class from a label, not from the data.**
- Continuity of χ, f and f00 is checked only when `basis == 'C2'` (`verify_cert.py:109`).
- The printed table shows `C1` if the label is `'FULL'` and `C2` for any other label (`:175`).
- Nothing checks the rule that matters for Lean: profiles must be C² from s = 4 on (sobM s = ⌊s/2⌋ = 2,
  per `plan.md` §1).
- *Mutation:* relabel the discontinuous interval [7/2, 15/4] as `'XYZ'`. The result is
  `ALL CHECKS PASSED`, with that row printed as `C2` (`mutate.out`).
- *Current data:* correct. Every interval with δ_b ≥ 0 has continuous χ, f and f00, and every
  `continuous_C2` flag agrees with the jumps (`check_metadata.out`).
- *Fix:* require continuity whenever δ_b ≥ 0 (s ≥ 4 at the upper end), reject unknown labels, and print
  the class that was actually checked.

**F2. `verify_exact.py` prints the coverage from the json `s` field without checking it.**
- The printed s-interval is `r['s']` (`verify_exact.py:90–92`). It is never compared with 4 + 2δ.
- *Mutation:* set `s` to `["4", "5"]`. The result is `ALL CHECKS PASSED` with `| [4, 5] | ...`.
- *Current data:* correct. 4 + 2·(7/64) = 135/32. `verify_cert.py` does compute s from δ, so it does not
  have this gap.
- *Fix:* print 4 + 2δ, or check `r['s']` against it.

**F3. README §2.8 describes a check that no script performs.**
- *Claim:* "At δ = 0 the enclosure is a single rational, and it equals the exact L² norm (a check of the
  bracket code)."
- *Actual:* neither `make_cert.py` nor `verify_cert.py` compares the two.
- I ran the comparison. All 8 point enclosures equal `l2(u, u)` exactly.
- This is the only check of `lfcore.bracket` that is independent of the Γ and trig constants and of the
  external evaluators, so it belongs in the verifier.
- *Fix:* add one line to `verify_cert.py`: if x = 0, then val.lo == val.hi == l2(u, u).

**F4. README §3 says Γ(1/4) is "proved in `ProbeGamma.lean`". The probe proves a looser interval.**

| | lower | upper |
|---|---|---|
| `ProbeGamma.lean` (`gamma_quarter_gt`, `gamma_quarter_lt`, using 257^{1/4} < 4.004) | 3.6225 | 3.6293 |
| json | 3.6233998446 | 3.6269331496 |

- The json interval is narrower on both sides.
- What the probe does give is the two generic sandwich lemmas, `Gamma_ge` and `Gamma_le`. The json
  bounds need the same proof with the 12-decimal r_up that `lfcore` uses in place of 4.004.
- I did not compile the probe.
- *Fix:* say that the generic lemmas and a looser numerical bound are proved, not the tabulated interval.

**F5. README §9 and the docstring of `summarise_crosscheck.py` misstate the summariser's criterion.**
- *Claim:* point enclosures are matched "up to relative 1e-25", "the same criterion" as
  `crosscheck_fourier.py`.
- *Actual:* the summariser accepts them at relative 1e-15 on the printed 16-digit values
  (`summarise_crosscheck.py:13`).
- The real agreement is 2e-40 to 8e-41. My re-run of `crosscheck_fourier.py`, which uses the 1e-25
  tolerance, reports 0 of 88 outside.
- *Fix:* the text only.

**Minor text points.**
- README §3 gives "≤ 3e-15" for the relative widths of the sines. sin(π/32) is 3.06e-15.
- README §5 says the interval [135/32, 17/4] is "not included, to keep one interval". In
  `make_exact.py` it is rejected by the acceptance threshold `LB_MIN = 0.01`, since its LB0 is 0.0052.

## 2. Unclear points

**U1. The verifier is independent of the generator in data, not in code.**
- `verify_cert.py` and `make_cert.py` share `lfcore.py`: `bracket`, `cos_split`, `gamma_split`,
  `pow_interval`, `form_interval`, `primitive` and `l2`. A bug there would pass both.
- Evidence that no bug shows in the 88 forms:
  - I read `bracket`, `cos_split`, `gamma_split` and `pow_interval` line by line against Lemma C.1:
    - the sign is sgn(d)^{2K−j−j′}·(−1)^{K−j};
    - the falling factorial (q)_n;
    - the reduction of jπ/32 to the table {0, 4, 8, 12, 14, 15};
    - b₀ ∈ (0, 1].
  - Three independent evaluators agree with every form:
    - the arb flag (published code);
    - the referee's Fourier evaluator, re-run (0 of 88 outside);
    - my own evaluator, with its own jumps, moments and Fourier transform and no use of `lfcore`. It
      puts all 88 values inside their enclosures to 5e-10 and none above its claim
      (`forms_indep2.out`).
- For Lean this is moot, since Lean re-derives everything. The README should still not suggest that
  the verifier is code-independent.

**U2. Fields stored for Lean that the verifier never reads.**
- The per-form fields: `b`, `q`, `b0`, `gamma_shift`, `gamma_poly`, `cos_sign`, `cos_j`, `gamma_const`,
  `trig_const`, `enclosure`.
- The stored primitives `x_chi`, `V_f`, `V_f00`.
- I checked all of them against recomputation, and all agree (`check_metadata.out`).
- If Stage B reads them from the json, the verifier should check them too. Otherwise the README should
  say that Lean must recompute them.

**U3. `verify_cert.py` does not check δ_a < δ_b for each interval.** A reversed interval is caught only
incidentally, by the coverage check (2 failures in `mutate.out`).

**U4. The exact certificate has the smaller η₀.**
- Its η₀ is 67/1024, against 75/1024 for the main certificate.
- The uniform pair c = 0.0018, η₀ = 75/1024 comes from `cert_K8.json` alone.
- If Stage A's certificate is used on [4, 135/32], the uniform pair over (3, 5] is c = 0.0018 with
  η₀ = 67/1024. `LineCapHermiteDefect` quantifies per s, so this costs nothing, but the README should
  say it.

**U5. Lean-side facts not checked here.**
- The Mathlib names in README §3 are checked from memory only: `Real.pi_gt_d6`, `Real.pi_lt_d6`,
  `Real.cos_pi_over_two_pow`, `Real.sin_pi_over_two_pow_succ`, `sqrtTwoAddSeries`,
  `Real.cos_pi_div_four`, `Real.Gamma_one_half_eq`, `Real.Gamma_mul_Gamma_one_sub`,
  `Real.BohrMollerup.ge_logGammaSeq`, `Real.BohrMollerup.le_logGammaSeq`, `Real.convexOn_log_Gamma`.
  - The forms quoted match my memory of Mathlib:
    - cos(π/2^{n+1}) = sqrtTwoAddSeries 0 n / 2;
    - sin(π/2^{n+2}) = √(2 − sqrtTwoAddSeries 0 n)/2;
    - Γ(s)Γ(1 − s) = π/sin(πs).
  - The two Bohr–Mollerup calls in `ProbeGamma.lean` use the argument order I remember.
- The definitions `sobM s = ⌊s/2⌋` and `FracAdmissible` are taken from `plan.md`.
- "No π" for Stage A holds in the 1-D model with the (2π)⁻¹ convention. With Mathlib's e^{−2πixξ}
  transform, Plancherel for u′ and for the primitive carries factors of 2π. They cancel if handled
  consistently, but they will appear in the Lean proof.

## 3. What holds

### 3.1 The new finite-gap bound (stage0 README §2.6)

**My derivation.** Fix σ = 2 + δ with δ ∈ [−1, 1] and 0 < η ≤ 1. Write a = τ², b = η² and p = σ − 1 = 1 + δ ∈ [0, 2].
1. **Mean value step.** (a + b)^σ − a^σ = σ b ξ^{σ−1} for some ξ ∈ (a, a + b). Since σ − 1 ≥ 0, this is
   at most σ b (a + b)^{σ−1}. This needs δ ≥ −1. At δ = −1 it is an identity.
2. **Subadditivity or convexity step.**
   - For p ∈ [0, 1], (a + b)^p ≤ a^p + b^p by concavity, with 0^p = 0.
   - For p ∈ [1, 2], (a + b)^p ≤ 2^{p−1}(a^p + b^p) by convexity.
   - Since p − 1 = δ, the factor is 2^{max(δ, 0)}, as stated. The step is an identity at a = b.
3. **Multiply by τ⁻⁴.** a^p τ⁻⁴ = |τ|^{2δ−2}, and |τ|^{2δ−2} ≤ τ⁻⁴ + 1:
   - for |τ| ≤ 1, |τ|^{2δ−2} ≤ τ⁻⁴, because 2δ − 2 ≥ −4;
   - for |τ| ≥ 1, |τ|^{2δ−2} ≤ 1, because 2δ − 2 ≤ 0.
4. **The η term.** b^p τ⁻⁴ ≤ τ⁻⁴, because η ≤ 1 and 2p ≥ 0.
5. **Pointwise bound.** [(η² + τ²)^σ − |τ|^{2σ}]τ⁻⁴ ≤ σ 2^{max(δ,0)} η² (2τ⁻⁴ + 1).
6. **Integrate against (2π)⁻¹|û|².** With û = (iτ)²Û₂ = −τ²Û₂, the τ⁻⁴ term is ‖U₂‖², provided U₂ has
   compact support. That holds here, because the moments of u of orders 0 and 1 vanish (checked as
   e1 = e2 = 0).
7. **Uniform constant.** σ 2^{max(δ,0)} increases with δ, so Ec ≥ (2 + δ_b) 2^{max(δ_b, 0)} covers the
   whole interval.

Near τ = 0 the integrand is bounded, because |û|² = O(τ⁴). The README's chain is correct. Its only
omission is that steps 3 and 4 together are what produce the factor 2 on ‖U₂‖².

**Numerical tests.** All passed.

- **Pointwise, on a grid.** The grid is δ ∈ {−1, …, 1} (16 values), η ∈ [10⁻⁶, 1] (10 values) and
  τ ∈ [10⁻⁸, 10⁸] (129 values) (`pointwise_fg.out`).
  - The largest ratio LHS/RHS is 0.5623, at δ = 1, η = 1.
  - Its exact supremum there is 0.5649, at τ² ≈ 3.85.
  - On the certificate's range δ ∈ [−9/16, 17/32], the ratio is ≤ 0.50.
- **Each step separately.** The only violations are rounding at the identity cases of steps 1 and 2,
  with relative excess at most 6e-34 at 60 digits (`pointwise_steps.out`).
- **The hypotheses are needed.**

  | case | largest ratio |
  |---|---|
  | η = 2 | 1.35 |
  | δ = 1.5 | 3.5·10⁷ |
  | δ = −1.5 | 2.0 |
  | δ = 2 | 2.5·10¹⁵ |
  | Ec taken at δ_a, over δ ∈ [−1, 1] | 3.37 |

  So the stated ranges matter, and so does taking Ec at δ_b. Every certificate interval satisfies them:
  δ ⊂ [−9/16, 17/32] and η₀ ≤ 162/1024. On the actual narrow intervals, even Ec taken at δ_a would pass
  (≤ 0.56).
- **On the certificate's own functions.** I used my own Fourier transform: exact moments below τ = 2 and
  the jump formula above, integrated to τ = 3000 plus a rigorous tail bound (`integral_fg_*.out`).
  - Main certificate: χ, f and f00 of all 11 intervals, at δ_a and δ_b, with η ∈ {10⁻³, η₀, 1}. That is
    198 cases. The worst ratio (E + tail)/bound is 0.336.
  - Exact certificate: 18 cases, worst 0.319.
  - The Fourier-side ‖U₂‖² agrees with the json `A_*` to 10 digits. This confirms the (2π)⁻¹
    normalisation of the τ⁻⁴ term.
- **Hard synthetic cases.** I used wave packets U₂ = (4 − t²)^k cos(ωt), with closed-form transforms
  through spherical Bessel functions, aimed at the peak of the pointwise ratio. The grid is k ∈ {2, 3, 4, 6},
  ω ∈ [0, 20], δ ∈ [−1, 1] and η ∈ [10⁻³, 1], for 1,280 cases. The worst ratio is 0.538, at k = 2,
  ω = 2.5, δ = 1, η = 1 (`synthetic_fg_fast.out`).

**Applied with the right δ_b on every interval** (`check_metadata.out`):

| δ-interval | Ec | (2 + δ_b)2^{max(δ_b,0)} |
|---|---|---|
| [−9/16, −7/16] | 25/16 | 1.5625 (equal) |
| [−7/16, −3/8] | 13/8 | 1.625 (equal) |
| [−3/8, −1/4] | 7/4 | 1.75 (equal) |
| [−1/4, −1/8] | 15/8 | 1.875 (equal) |
| [−1/8, 0] | 2 | 2 (equal) |
| [0, 1/8] | 2.317329 | 2.317329 |
| [1/8, 1/4] | 2.675717 | 2.675716 |
| [1/4, 3/8] | 3.079994 | 3.079994 |
| [3/8, 7/16] | 3.300998 | 3.300998 |
| [7/16, 15/32] | 3.491340 | 3.416528 (2^{1/2} is used for 2^{15/32}) |
| [15/32, 17/32] | 3.738217 | 3.658114 (2^{9/16} is used for 2^{17/32}) |
| exact [0, 7/64] | 2.300290 | 2.275511 (2^{1/8} is used for 2^{7/64}) |

On the first five rows Ec equals the requirement exactly; the check is ≥, so this is fine. The verifier
checks Ec ≥ (2 + δ_b) times the upper end of the 2^{⌈16δ_b⌉/16} enclosure, which is sound.

The bound is increasing in η, so certifying at η₀ covers every η ≤ η₀. P_η ≤ Q(Ψ, −δ) holds because
(η² + τ²)^σ ≥ |τ|^{2σ}.

### 3.2 The rest of the argument, re-derived

- **Midpoint identity.**
  - With m = 2: k₂ = (1 − t)₊, and its L²(0, 2) projection is P = 3/4 − t/2. So ψ₂ = (|t − 1| − 1/2)/2.
  - L(μ/2, (1, −1)) = μ/2, and C(1, −1) = 1/4. This gives g(1) = 1/4 − μ/2 + ½⟨Ψ, g″⟩.
  - For data e₀, L = 0 and C = 1/2. This gives g₀(1) = 1/2 + ½⟨Ψ, g₀″⟩, for any μ.
  - The test bases (1 − t/2)² and 1 − 3t²/4 + t³/4 have the right data at 0 and at 2.
- **Orthogonality and walls.**
  - X(0) = X′(0) = 0 follows from orthogonality to 1 and t on [−2, 0].
  - Compact support follows from the same orthogonality on [0, 2].
  - V, V₀ ∈ C¹ are supported in [−2, 2] and vanish with their derivatives at ±2. So they meet every
    constraint at zeros outside (−2, 2), including zeros in (2, 4) next to γ′.
- **Cauchy–Schwarz.** |⟨Ψ, g″⟩ − ⟨χ, g″⟩_W| ≤ ‖Ψ̂/W − χ̂‖_W ‖g″‖_W, with
  ‖Ψ̂/W − χ̂‖²_W = P_η − 2B + R_η and ‖g″‖²_W = ‖g‖². Then
  g(1) ≥ L ⟺ D²N ≤ (1/2 − μ − 2L)², given 1/2 − μ − 2L ≥ 0.
- **Convexity in δ.** Sums of exponentials in δ are convex, and Q(f, ·) is log-convex by Hölder. Every
  Q is finite on each whole closed interval:
  - μ = −1/2 makes Ψ continuous at the lower end;
  - μ = 0 makes Ψ mean-zero at the upper end;
  - χ, f and f00 are continuous on the C2 intervals, and have two vanishing moments everywhere.
- **Lemma C.1 conditions.** (H) and (L) are checked exactly at every endpoint order, by `check_space`
  through `bracket`, together with the degree assertion. No endpoint is a half-odd order: the
  endpoints avoid δ = ±1/2.

### 3.3 Item 1: the verifiers

- **Re-runs.** `verify_cert.py cert_K8.json` gives ALL CHECKS PASSED in 0.8 s. `verify_exact.py
  cert_exact_K8.json` gives ALL CHECKS PASSED. Both outputs match the stored logs.
- **What `verify_cert.py` recomputes from the json alone:**
  - the constants, each by its defining inequality;
  - every bracket R_d, compared with the stored value;
  - every enclosure, compared with its claim, and its positivity;
  - B, D2u, N2u and N02u, by exact equality;
  - A and L² for χ, f and f00;
  - the data and support of both primitives;
  - Ec;
  - LB0, F0dev0, LBη, F0η and c, by inequalities;
  - coverage, computed from δ.

  No generated number is trusted in any inequality. The exceptions are the label in F1 and the shared
  code in U1.
- **What `verify_exact.py` recomputes:**
  - the L² pairs;
  - the Hölder endpoint bounds, by r⁶⁴ ≥ a^{64−j}b^j;
  - D2u, N2u and N02u, checked as stored ≥ computed, which is the safe direction;
  - the finite-gap constants and the identity.

  The exception is the `s` field in F2.
- **Mutation tests** (`mutate.out`). Each of these corruptions was caught, with exit status 1:
  - a claim lowered just below its enclosure;
  - Ec lowered by 0.09;
  - Ec without its 2^{δ_b} factor;
  - η₀ raised by 1/1024;
  - c raised by 10⁻⁴;
  - LBη raised by 10⁻⁴;
  - the lower bound of Γ(1/4) raised above the Bohr–Mollerup value, including to 3.6234, which is still
    below the true Γ(1/4);
  - π widened;
  - one χ coefficient changed by 2⁻²⁰;
  - the last interval dropped;
  - a middle interval dropped;
  - μ changed without changing Ψ;
  - a FULL interval relabelled C2;
  - δ reversed;
  - in the exact certificate: a Hölder bound lowered by 10⁻¹¹, Ec lowered by 0.03, and η₀ raised.

  Two corruptions passed: F1 and F2.

### 3.4 Item 2: the constants (`check_constants.out`)

Every enclosure contains the mpmath value at 60 digits:

| constant | true value | json interval | relative width |
|---|---|---|---|
| π | 3.14159265… | [3.141592, 3.141593] | 3.2e-7 |
| √2 | 1.41421356… | | 7.1e-17 |
| a1 = √(2 + √2) | 1.84775906… | | 1.1e-16 |
| a2 = √(2 + a1) | 1.96157056… | | 1.0e-16 |
| cos(π/8) | 0.92387953… | | 1.1e-16 |
| cos(π/4) | 0.70710678… | | 7.1e-17 |
| sin(π/8) | 0.38268343… | | 1.3e-16 |
| sin(π/16) | 0.19509032… | | 7.7e-16 |
| sin(π/32) | 0.09801714… | | 3.1e-15 |
| √π = Γ(1/2) | 1.77245385… | | 1.6e-7 |
| Γ(1/16) | 15.48128108 | [15.4792747642, 15.4830469818] | 2.4e-4 |
| Γ(1/8) | 7.53394160 | [7.5318743068, 7.5355457101] | 4.9e-4 |
| Γ(1/4) | 3.62560991 | [3.6233998446, 3.6269331496] | 9.7e-4 |
| Γ(3/4) | 1.22541670 | | 9.7e-4 |
| Γ(7/8) | 1.08965236 | | 4.9e-4 |
| Γ(15/16) | 1.04017701 | | 2.4e-4 |
| 2^{k/16}, 3^{k/16}, k = 0..15 | | all 32 enclosures | ≤ 9.6e-17 |

- **The Bohr–Mollerup sandwich at n = 256**, recomputed in mpmath without `lfcore`, contains Γ for
  x = 1/16, 1/8 and 1/4. The json intervals contain the sandwich.
- **The sandwich itself is valid for 0 < x ≤ 1 and n ≥ 1.** Log-convexity of Γ gives
  log n ≤ [log Γ(n + 1 + x) − log n!]/x ≤ log(n + 1), and Γ(n + 1 + x) = Γ(x)∏_{m≤n}(x + m).
- **256^{1/16}, 256^{1/8} and 256^{1/4}** equal √2, 2 and 4 exactly.
- **The trig reductions.** cos(jπ/32) for j = 12, 14, 15 equals sin(π/8), sin(π/16) and sin(π/32).
- **The reflections.** Γ(3/4) = π√2/Γ(1/4), Γ(7/8) = π/(sin(π/8)Γ(1/8)) and
  Γ(15/16) = π/(sin(π/16)Γ(1/16)).
- **The README table of which constants each interval uses** matches the json.

### 3.5 Item 3: coverage and the end intervals

- **No gaps.** The s-intervals are [23/8, 25/8], …, [79/16, 81/16]. They are closed and consecutive,
  and their union is [2.875, 5.0625] ⊇ (3, 5]. The verifier computes s from δ, not from the json.
- **Jet count.** c_s = ⌈(s − 1)/2⌉ is 2 exactly on (3, 5]: it is 1 at s = 3 and 3 for s > 5. The
  certificate is applied only to s ∈ (3, 5]. The parts of the end intervals with s ≤ 3 or s > 5 serve
  only as convexity endpoints.
- **Lower end, [−9/16, −7/16].**
  - μ = −1/2 makes Ψ continuous, so Q(Ψ, 9/16) is finite.
  - χ, f and f00 have the vanishing mean that order −9/16 requires.
- **Upper end, [15/32, 17/32].**
  - μ = 0 gives Ψ mean zero, as order −17/32 requires.
  - χ, f and f00 are continuous, so they lie in Ḣ^{17/32}.
- **No logarithmic case.** No endpoint has cos(πb/2) = 0, because δ = ±1/2 is never an endpoint.
- **Regularity for Lean.** sobM = 2 needs C² profiles for s ≥ 4. The C1 (FULL) intervals end at
  s = 15/4 < 4.

### 3.6 Item 4: the final constants and the factors of 2

The rescaling chain:
- g(y) = η⁻¹[ηF̃₀ − F̃₁](γ + ηy) has data (1, −1) at 0, so Δ = (m − γ)F̃₀(m) − F̃₁(m) = η·g(1).
- F₁ = iF̃₁, so (m − γ)F₀ + iF₁ = Δ.
- The weight becomes η^{1−2σ}(η² + τ²)^σ, and the constant factor does not move minimisers.
- |γ′ − γ| ≤ 2η₀ ⟺ η ≤ η₀.
- |Δ| = η g(1) ≥ η·LBη ≥ 2cη = c|γ′ − γ| whenever c ≤ LBη/2.
- ‖F₀(m)‖ = |g₀(1)| ≤ 1/2 + F0η ≤ 1/c whenever c(1/2 + F0η) ≤ 1.
- The case γ′ < γ reflects to the case γ′ > γ, with Δ ↦ −Δ.

On every row of `cert_K8.json`, c(k) ≥ 0.0018 and η₀(k) ≥ 75/1024. The η₀ values are 89, 100, 79, 115,
110, 142, 154, 136, 162, 155 and 75, in units of 1/1024. So c = 0.0018 with η₀ = 75/1024 gives both
inequalities for every s ∈ (3, 5] and every η ≤ η₀. For the bound on F₀ this is very loose:
1/c ≈ 556, while the largest certified bound is 1/2 + 0.3672 = 0.8672, on the first interval.

I rebuilt the whole table from my third evaluator's values in floating point (`forms_indep2.out`).
Every json lower bound (LB0, LBη) is at or below my value, and every json upper bound (F0η) is at or
above it. c ≤ LBη/2 and c(1/2 + F0η) ≤ 1 hold on all 11 rows.

### 3.7 Item 5: the exact interval [4, 135/32]

- **No Γ, π or trig constants.**
  - `verify_exact.py` never calls `bracket` or `form_interval`.
  - Of the constants it uses only `pow2`, for Ec, and each entry is checked by r¹⁶ ≤ 2^k ≤ r′¹⁶.
  - The certificate stores no constants.
- **The Hölder step is valid.**
  - Q(u, δ) = ∫(|û|²)^{1−δ}(τ²|û|²)^δ ≤ ‖u‖^{2(1−δ)}‖u′‖^{2δ} for δ ∈ [0, 1]. This needs u ∈ H¹, which
    holds because u is continuous at every breakpoint, including ±2 (checked).
  - For Ψ, Q(Ψ, −δ) ≤ ‖Ψ‖^{2(1−δ)}‖Ψ₁‖^{2δ}. This needs ∫Ψ = 0, which is checked. Then Ψ̂ = iτΨ̂₁ with
    Ψ₁ compactly supported.
  - With fixed data, the right sides are exponentials in δ. So D² is bounded by a convex function, and
    N² by a log-linear one, and each is at most its larger endpoint value.
- **Independent numbers** (`check_exact.out`):
  - ‖Ψ‖² = 1/6 and ‖Ψ₁‖² = 1/60, exactly.
  - All four Hölder values at 7/64 are just below their stored 12-decimal bounds.
  - The true Q values from my own quadrature are 5 to 9% below the Hölder bounds, as they must be.
  - LB0 = 0.011793 (json 0.0117), LBη = 0.005848 (0.0058), F0η = 0.155495 (0.1555), c = 0.0029.

### 3.8 Item 6: the 8 "outside" flags in the cross-check

- The 8 flags are exactly the forms at δ = 0 on [−1/8, 0] and [0, 1/8]. Each has b ∈ ℤ, Γ(b₀) = Γ(1) = 1
  and cos = ±1, so its enclosure is a single rational.
- The quadrature differs from that rational by 2e-40 to 8e-41 relative. They were flagged only because
  the original run compared with zero tolerance.
- My full re-run of the current `crosscheck_fourier.py` (`crosscheck_rerun.out`, about 10 minutes)
  reports 88 forms, 0 outside or above the claim, and a largest relative deviation of 1.23e-4. Its 88
  result lines are identical to the stored output apart from those 8 flags.
- `summarise_crosscheck.py` on either file gives 0 of 88 (but see F5 for its stated criterion).

The flags are a tolerance artefact. Three further checks agree:
- the δ = 0 enclosures equal the exact L² norms (F3);
- `arb_inside` is true for all 88 forms;
- my own evaluator agrees.

## 4. Fit to formalise?

**Yes.** Every certified number holds:
- the 11 intervals of `cert_K8.json`;
- the uniform pair c = 0.0018, η₀ = 75/1024;
- the exact interval [4, 135/32], with c = 0.0029 and η₀ = 67/1024.

The new finite-gap bound is correct and correctly applied. Before the json files are frozen as Lean
input:
1. Fix F1 and F2 in the verifiers, a few lines each.
2. Add the δ = 0 point-enclosure check (F3).
3. Correct the text of F4 and F5, and the two minor points.
4. Decide U2: either check the stored metadata, or say that Lean recomputes it.
5. State the η₀ = 67/1024 caveat of U4.

## 5. Summary

- **The new bound.** I derived the finite-gap bound E(u) ≤ Ec·η²(2‖U₂‖² + ‖u‖²) independently. Each
  step holds on the stated ranges, and fails outside them. Its pointwise form holds with a largest ratio
  of 0.565.
- **The bound in use.** On the certificate's own functions the bound holds with margin at least 3 (198
  cases on the main certificate, 18 on the exact one). On 1,280 synthetic cases built to be hard, the
  worst ratio is 0.54. Ec uses δ_b on every interval.
- **Verifiers and cross-checks.** Both verifiers pass. All constants check out at 60 digits, and
  coverage is complete. Three independent evaluations of the 88 forms agree with their enclosures. The 8
  cross-check flags are a tolerance artefact. The factor-2 conventions and the exact interval's Hölder
  step are right.
- **Defects.** None is mathematical. Two are verifier gaps that trust a field: the `basis` label (F1)
  and the exact certificate's `s` field (F2). Three are passages of text that claim more than was done
  (F3 to F5). Fix F1 and F2 before formalising.
