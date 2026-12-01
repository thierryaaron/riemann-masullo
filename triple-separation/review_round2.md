# Referee report on `round2.md` (#7406, α = 0, 2 < s ≤ 3: link (R), the converse, and the assembly)

**What I read.**
- `round2.md` (384 lines) in full.
- The round-1 report and its review `review_triple.md`.
- The new scripts and outputs in `round2/`.
- The reused `research_7406_mid/mpconf.py`.

**Rules kept.** Everything was done in a separate working directory: nothing in a repository was written, no git
command was run, and nothing from the November 2026 formalisation was used. Facts from memory are
marked **[M]**.

**Lean source.** The permission system blocked shell access to the checkout `rm-7406f`, so I did not
open the repository file. I checked `lineFrac_localized` against
`build_7406frac/line/FrozenCheck.lean` (a local build file, not included). That file restates the delivered theorems of
#7921 verbatim and proves each one with `exact RiemannMasullo.<name> …`, so its statements are the
Lean statements of that build.

**My files.** My checks and re-runs are in `referee/round2/`:
- `c2_check.py`: the constants C₂ and the j = 2 integration by parts;
- `*.rerun`: re-runs of the round's scripts;
- `triple_screens_deep.py`, `triple_deep.out`: a patched copy for h below the float range (the 10⁻⁵¹² case did not finish);
- this report.

**Erratum (round 4, added after review).** This report accepted the s = 3 assembly of round 2 §2.3(d), with R₀ = T_m^{K′} and L_m ≍ log T_m levels of the family of report §3.4 (geometric levels of ratio R₀ with screens ±d_k{1, μ_k, 4}, one tuned μ_k per level), in §0, in §3.3 (d) and in the 0.85 entry for the synthetic refutation in §4. Round 4 (`round4/round4.md` §2) and its referee (`round4/review_round4.md` §3.3 and §4) found that this family does not hide uniformly in depth at s = 3. Its maximum of Φ, at the triple's ends, stays ≈ R₀/(2.6 ln R₀). Φ of the triple's middle zero grows by a factor c(R₀) per level, where c(R₀) ≈ 0.057 ln(R₀/40) is the per-level transfer factor of the even (value and quadrupole) sector [N]. Once R₀ exceeds R_crit ≈ 1.6·10⁹, where c = 1, the middle zero's Φ is unbounded in L [N]. With L_m ≈ c₀ log T_m the middle zero's Φ is superpolynomial in T_m, so PolyΦ fails for this family at s = 3. Round 4 §6.1 replaces the assembly by slowly growing L_m together with the fixed-depth hypothesis FD, which says that for each number L of levels, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and outer scale D ≤ D_L, with a independent of L. Given FD, Theorem B of round 3 holds at s = 3. FD is open. The claimed T^{−c log T} rate at s = 3 is open as well. It would follow from Conjecture A₃ of round 4, uniform hiding in depth for the perfect s = 3 screen (μ\*, ν\*) ≈ (1.4478, 6.7111), which solves both the dipole equation q = 1 and the value equation e = 0 of round 4. A₃ is [N]. The report below is otherwise left as written.

---

## 0. Verdicts at a glance

| claim | verdict |
|---|---|
| §1.1 orthogonality ⟨ℓ, p²ℓ⟩ = 0 in every configuration | **holds** (on paper; the Lean multiplier lemma it cites was not seen) |
| §1.2 moment lemma ‖(x−ζ)^jℓ‖ ≤ C_{σ,j}Φ, the j = 2 identity and the constants C₂ | **holds**. I re-derived the integration by parts by hand and checked it independently; C₂ = 2.525, 3.000, 3.446, 3.873 reproduced |
| §1.2 localisation relative to Φ | **holds** |
| §1.3, §1.4 real multiplier and single hump | **holds** |
| §1.5 gliding hump ⇒ Theorem R | **holds**. No real gap. The bookkeeping is complete in substance; only absolute constants and one notation clash need tidying (F3) |
| §1.6 converse rows ≤ C_N(1+\|γ\|)^{−N}Φ, and statement ⇔ PolyΦ | **holds on paper** in the 1-D model with A0. The Lean form needs the extra hypotheses of the existing converse (U1) |
| §2.1 "`lineFrac_localized` needs no separation" | **holds**. The review's F2 premise was wrong. "θ configuration-free" is true of the proof, not of the statement (F2) |
| §2.2 tools (a), (b) | **hold** |
| §2.3(c) rank-one update and perturbation bound | **holds**, given absolute convergence (which holds for c < 1) |
| §2.3(d) PolyΦ for the synthetic family | **[P] given two numerical inputs**: uniform depth, and the scaling in the top scale (U2) [Erratum (round 4): at s = 3 uniform depth fails for this family once R₀ > R_crit ≈ 1.6·10⁹, and with L_m ≍ log T_m PolyΦ fails. See the erratum at the top.] |
| §2.1 parenthetical "coordinator's alternative" | **constant off by a factor 2** (F1); harmless |
| Re-runs | **all identical** (§3.4). A deeper case at h = 10⁻⁵¹² was attempted and did not finish (§3.4) |

**Count.** 3 failures, all minor; 4 unclear points. I found no substantive error.

---

## 1. Failures (all minor)

### F1. §2.1, the parenthetical alternative: the threshold for c₀ is off by a factor 2 (round2.md:236–238)

- Splitting the multiplier at distance T/2 puts the far part at shell index k ≈ T/2.
- `lineFrac_localized` gives energy tails ≤ θ^k‖ℓ‖², so the far *norm* is ≤ θ^{T/4}‖ℓ‖ ≤ Cθ^{T/4}h^{−β/2}.
- With h ≥ exp(−c₀T) this is exp(−T[¼log(1/θ) − ½βc₀]). It is small iff **c₀ < log(1/θ)/(2β)**, not log(1/θ)/β as written.
- This does not matter for the round: §1.6 makes the alternative unnecessary, and the hidden clusters use h = exp(−T^c) with c < 1, which meets either threshold.

### F2. §0 item 2 and §2.1: "its rate θ is configuration-free" overstates the Lean statement (round2.md:29, :228–229)

`lineFrac_localized` (FrozenCheck.lean:99–117) is stated as
`∀ … χ hχ x f (hb : Markushevich basis …), ∃ θ, 0 < θ ∧ θ < 1 ∧ ∀ j, LineFracLocalized s (χ j.1) (Sₐ(x j)) γ_j θ`.

- **No separation hypothesis.** This part of the round's claim is right, so the review's F2 premise was wrong.
- **But θ is chosen after the basis x, f**, i.e. after the configuration. The docstring and the
  proof sketch ("independent of the configuration of the zeros") support configuration-freeness. The
  statement does not export it.

Round 2 only ever uses one configuration at a time, so nothing breaks. The sentence should say "the
proof gives a configuration-free θ; the Lean statement exports a θ per basis".

### F3. §1.5: notation clash, and constants not fully tracked (round2.md:153, :168–173)

**The clash.** e_m denotes two things:
- 1/Φ_m in "e := 1/Φ" and "e_m(1+|γ_m|)^m ≤ 4^{−m}";
- the divided difference in "ε_m = (x − γ_m)e_m".

The contradiction step uses both meanings ("c_m ≥ 2^m e_m", "2^m e_mΦ_m"). A reader can disentangle
them, but a formaliser following §1.5 literally would not.

**The constants.** In the near part, ‖e_mχ_{≤R_m}‖_{C²} ≤ C‖F‖_{C³(window)} carries the C²-norm of
the cut-off and the product rule. That is an absolute factor of a few, not 1, so the margins 64 and
16 must be enlarged by it.

**The bookkeeping itself is sound.** I checked each of the following:
- c_m ≤ 2^{−m}(1+|γ_m|)^{−m}: this follows from e_m(1+|γ_m|)^m ≤ 4^{−m} and |γ_m| ≥ 1, and makes
  the test smooth.
- (i) holds for large |γ_m|, because the earlier humps are Schwartz-small at distance ≍ |γ_m| and
  c_m ≥ (1+|γ_m|)^{−2m}.
- (ii) holds for large |γ_m|, because R_m^{−j_m} = (1+|γ_m|)^{−(2m+1)} and C_{j_m} is
  configuration-free.
- The later humps can be made small enough inductively.
- The final inequality 1/2 − 2/16 ≥ 1/4 holds.

---

## 2. Unclear points

### U1. §1.6 "statement ⇔ PolyΦ" as a Lean statement (L3) needs the converse's extra hypotheses

The existing Lean converse is `lineFrac_blocks_bddAbove_of_linePolySep` (FrozenCheck.lean:198–219).
It needs:
- `ha : 0 < a`;
- a norm section `τ` with `hτ : RightInverse τ (ideleClassNorm F)`;
- `hχτ : ∀ ω t, χ ω (τ t) = 1`.

`lineMid_between` carries the same hypotheses. The (⇐) half of L3 will presumably need them as
well, and L3's sketch (round2.md:331, :351) does not list them.

On paper, in the 1-D model, (⇐) needs only the row bound, A0 and finitely many types per test, and
that holds. The zero count `sum_divisor_le_log_height_window` and its instantiation per type (via
`Ch07_SchauderBasesZeta/Sec4.lean`) I could see only by name, in the signature dumps
`integ/sig/sig_head.txt` and `f127/after_all.txt`. I did not check its hypotheses.

### U2. §2.3(d) and decay_scale_check (b): the "top-scale" scaling is measured against the nominal top, not the actual outer scale

The script stops adding levels when ν·d_k > top. So the outermost scale is discrete and differs
from the nominal top:
- top = 0.02 and top = 0.005 give **the same 63-zero configuration** (max Φ 2.687 in both (b) and (c));
- the actual outermost scales ν·d_L are 0.025, 3.2·10⁻³ and 1.96·10⁻⁴ for 69, 63 and 57 zeros.

Against the actual scale, the growth exponents are 0.415 and then 0.473 per step. These approach
β − 1 = 0.5 (my computation from the printed data). So the claim Φ^{Z₀} ≍ (outer scale)^{1−β} is
*consistent*, and it is the right one: in the inhomogeneous norm, Φ of an unscreened outer level
is dominated by the low-frequency dipole term.

As stated, though, it rests on three points at one h, while the family needs it uniformly in both
depth and scale. The round labels it [N] together with uniform depth, which is honest. The table
of round2.md:285–287 should quote the actual outer scale.

### U3. §1.1 uses Lean lemmas about L-function lifts for synthetic configurations

`lineFrac_localized` and `lineFrac_apply_norm_sq_le_of_localized` are theorems about Lean lifts with
a Markushevich basis for zeros of Hecke L-functions. For the synthetic family, "p²ℓ ∈ H in every
configuration" is the same hole-filling proof applied to a 1-D zero set. That is fine on paper: the
competitor ηℓ interpolates for any zero set. It is "by the same proof", though, not "by the Lean
lemma". The multiplier lemma itself I did not see; it is not in the local copies.

### U4. Reproducibility

- `round2/moment_constants.out` has no producing script. I reproduced its four numbers independently
  (`c2_check.py`), so the content is right.
- `triple_screens.py` cannot run below h ≈ 10⁻³⁰⁸, because it takes `np.log10(float(h))`. I wrote
  a patched copy to attempt 10⁻⁵¹²; it reproduces 10⁻²⁵⁶, but the 10⁻⁵¹² case was too slow to finish here.

---

## 3. What holds

### 3.1 §1.2 moment lemma: every step

- **Step 1.** ∫W|∂^jf|² = (−1)^jΣ_k C(j,k)∫f̄W^{(k)}∂^{2j−k}f. This is Leibniz after moving j
  derivatives off conj(∂^jf).
- **Step 2.** The k = 0 term is ∫W∂^{2j}f·f̄ = (−1)^j⟨x^{2j}u, u⟩_σ. It vanishes because
  x^{2j}u ∈ Θ (it vanishes on Z and lies in H by §1.1) and u ∈ V.
- **Steps 3–4.**
  - The terms with k ≥ 1 carry at least one derivative on W.
  - After repeated integration by parts, and Re∫w f̄^{(q+1)}f^{(q)} = −½∫w′|f^{(q)}|², their real
    parts become Σ_{i≥1}d_i∫W^{(2i)}|∂^{j−i}f|². The case i = 0 cannot occur, so the induction is
    not circular.
  - |W^{(2i)}| ≤ c_i(1+τ²)^{σ−i}.
- **Step 5.** The induction is right. The last term uses ‖u‖_{σ−j} ≤ ‖u‖_{σ−1} ≤ Φ/√σ. All
  constants depend only on σ and j.
- **Step 6.** W″ = 2σ(1+τ²)^{σ−2}(1 + (2σ−1)τ²) ∈ [2σ, 2σ(2σ−1)](1+τ²)^{σ−1} for σ ≥ 1. This gives
  √σ‖ℓ‖_{σ−1} ≤ Φ ≤ √(σ(2σ−1))‖ℓ‖_{σ−1}.
- **Step 7, by hand.**
  - ∫W|f″|² = Re∫f̄Wf⁗ + Re∫f̄(2W′f‴ + W″f″).
  - Re∫f̄W″f″ = −∫W″|f′|² + ½∫W⁗|f|².
  - Re∫f̄W′f‴ = (3/2)∫W″|f′|² − ½∫W⁗|f|².
  - Total: 2∫W″|f′|² − ½∫W⁗|f|², as claimed.
- **Step 7, independently.** On a complex Gaussian-polynomial test function, all three sides agree
  to 12 digits (`c2_check.py`).
- **Constants.** sup|W⁗|(1+τ²)^{2−σ} = 1.6875, 3.75, 6.1875 and 9 give C₂ ≤ 2.525, 3.000, 3.446 and
  3.873, as stated.
- **Localisation relative to Φ.** χ_{>R}(x−ζ)ℓ = [χ_{>R}(x−ζ)^{−j}]·(x−ζ)^{j+1}ℓ. The first factor
  has C² norm ≲ R^{−j}, and C² multipliers are bounded on H^σ for σ ≤ 2.

### 3.2 §1.3–§1.5, Theorem R

- **§1.3.** ℓ is real (unique minimiser, even weight), and ‖conj v‖ = ‖v‖. So
  ‖(Im μ)ℓ‖ ≤ ‖μℓ‖.
- **§1.4.** Im g is odd and analytic, so Im g(u) = J₀u + u³ρ(u), with ρ bounded together with its
  derivatives (ρ ~ −J₀/u² at infinity). g_λ is the transform of λ·fp(λ·). The lower bound
  (J₀/λ − C_mult‖ρ‖_{C²}C₃λ^{−3})Φ ≥ J₀Φ/(2λ) holds for λ ≥ λ₀.
- **§1.5.** The failure sequence exists because only finitely many zeros lie below any height. The
  rest of the bookkeeping is as in F3. The near/far split of e_m·(x−γ_m)ℓ_m is correct:
  - local C³ control on the window for the near part;
  - global C³ control on the far part times the Φ-relative tail.
  The contradiction row_m ≥ c_f(J₀/(4λ))·2^m → ∞ follows.

**Is there a real gap?** No. The two points a formal proof must make explicit are both satisfied by
the lemmas cited:
- the infinite hump test is a legitimate test, as in the existing A2 proof;
- the row identity row = ‖f_j‖·‖(M − M(γ))u_j‖ holds at s ≤ 3, with ‖f_j‖ bounded below.

### 3.3 §1.6, §2.2, §2.3

- **The converse.**
  - The near part uses the divided difference of M on |x − ζ| ≤ |ζ|/2, where |·| ≥ |ζ|/2; M is
    Schwartz on the line.
  - The far part uses ‖mχ₂(x−ζ)^{−N}‖_{C²} ≲ |ζ|^{−N} and the (N+1)-th moment.
  - So b_ζ ≤ C_{φ,N}(1+|γ|)^{−N}Φ_ζ, and with A0 the sum over zeros converges whenever PolyΦ holds.
  - Both #7921 results are reproduced on paper. LinePolySep ⇒ PolyΦ follows from
    Φ ≤ √(σ(2σ−1))‖ℓ‖ ≤ Ch^{−β/2}. PolyΦ ⇒ LineRelPolySep is the first-moment lemma with n = 2.
- **(a)** follows from Step 6 and the configuration-free bump bound of `lineFrac_lift_norm_sq_le`.
  The Lean statement again chooses C after the basis, but the bump argument on paper is
  configuration-free.
- **(b).**
  - k_t − χ_Hk_t vanishes on Z₀, so ℓ(t) = ⟨ℓ, χ_Hk_t⟩.
  - Cauchy–Schwarz with split weights gives |ℓ(t)| ≤ ‖ℓ‖_{σ−1}‖χ_Hk_t‖_{σ+1}.
  - The Bessel kernel decays like |x|^{σ−1}e^{−|x|} [M, Matérn form]. [Audit note: not checked against a source. Round 3 replaces this step by Lemma K3, decay at rate ½ proved from the Lean subordination formula (round3.md §1.2, §5.2), and review_round3 found that it holds.]
  - The constant depends on the hull length through the support of χ_H. That is harmless for small
    hulls.
  - Numerically, the triple's lifts are 10⁻²⁶ to 10⁻²⁰ times Φe^{−dist}. For the outermost zero,
    the ratio 0.21 → 2.3 for t from 0.1 to 16 matches the (1+dist)^{σ−1} factor.
- **(c).**
  - The rank update holds: the right side lies in V_Z, has the right values on Z₀ ⊔ Z₁, and V ∩ Θ = 0.
  - So does the perturbation bound: ‖(x−ζ)ℓ_w‖ ≤ Φ_w + |w−ζ|‖ℓ_w‖, combined with (a), (b) and (Φ2).
  - The series converges absolutely. For the background this is because of geometric decay against
    polylog growth.
  - For other clusters, e^{−(2/3)T_{m′}}·exp(βT_{m′}^c/2) is summable for c < 1. Note that c < 1 is
    needed; the round says "negligible" without stating it.
  - The near-background count, (log T) zeros × (log T)^{1+β/2}, is right.
- **(d).** Given Φ^{Z₀} ≲ (outer scale)^{1−β} uniformly in depth (U2), the bounds compose to
  Φ ≤ (log T)^{C} for s < 3 and T^{K′}(log T)^{C} at s = 3. So PolyΦ holds. [Erratum (round 4): at s = 3 it fails for this family with L_m ≍ log T_m, because Φ of the middle zero grows by a factor c(R₀) per level and is superpolynomial in T. Round 4 §6.1 replaces the assembly by slowly growing L_m with FD, which is open.]
  - The statement holds by §1.6.
  - Zero counting holds: L_m ≍ log T levels of 6 zeros each.
  - Relative separation holds, also by PolyΦ with the first-moment lemma.
  - `LineTripleSep` fails.

### 3.4 Re-runs (all byte- or digit-identical)

| re-run | result |
|---|---|
| `round2/moments_check.py` (48 cases, 2 min 46 s) | **identical** to `moments_check.out`; Φ₂/Φ ≤ 1.14, Φ₃/Φ ≤ 1.682 |
| `round2/decay_scale_check.py` | **identical** to `decay_scale_check.out` |
| `triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-256` (deep screen, 99 zeros, 1345 digits) | max Φ 1.029, triple Φ 1.47·10⁻¹⁷: **identical** to `hp.out` |
| `s3_screens3.py 1e5 8` (s = 3, L = 8, 51 zeros) | max Φ 3386, inner levels 980, μ_k = 2.989359, residual 1.24·10⁻¹⁸³: **identical** to `round2/s3_screens3_deep.out` |
| **new:** `triple_screens_deep.py … 1e-256,1e-512` (patched copy, U4) | 10⁻²⁵⁶ reproduced (73 s). 10⁻⁵¹² (111 zeros, 2651 digits) had not finished after 30 minutes and was stopped. So nothing beyond 16 levels at s = 2.5 is added here |

`lineFrac_localized` checked against FrozenCheck.lean:99–117:
- the hypotheses are 2 < s ≤ 3, the basepoint choice and the Markushevich basis only;
- there is no separation hypothesis;
- the conclusion is ∃θ ∈ (0, 1), uniform in j.

---

## 4. My probabilities

| claim | round 2 | review 1 | **mine** | reason |
|---|---|---|---|---|
| (R) true | 0.93 | — | **0.9** | Every estimate checks; the bookkeeping is sound but not written line by line (F3) |
| statement ⇔ PolyΦ (paper, 1-D model, with A0, finitely many types) | [P] | — | **0.88** | Both directions check. The Lean form needs extra hypotheses (U1) |
| weak triple separation follows from the statement (with A0) | 0.88 | 0.7 | **0.85** | Now rests on (R) [P]; the chain with the F4 fix and the lemma are [P] |
| statement + `LineKSep(A)` ⇒ `LineTripleSep`, as written | 0.88 | 0.7 | **0.85** | Same |
| synthetic refutation (statement, zero counting, relative separation, ¬`LineTripleSep`) | 0.9 | 0.8 | **0.85** | Localisation is fixed (§1.6, §2.3). Two [N] inputs remain: uniform depth (16 levels at s = 2.5, 31 at 2.75, 10 at s = 3) and the scale exponent (3 points, one h) [Erratum (round 4): at s = 3 the uniform-depth input fails for this family once R₀ > R_crit, and the s = 3 case now rests on FD (round 4 §6.1), which is open.] |
| `LineKSep(A)` known for Dirichlet L-functions | ≈ 0.02 | ≈ 0.02 | **≈ 0.02** | [M], agree (audit note: not checked against a source) |
| unconditional proof of statement ⇒ `LineTripleSep` | ≈ 0.02 | 0.02–0.03 | **≈ 0.02** | Agree |
| Lean L1–L7 within 1.5× | 0.3 | — | **0.25** | L1 needs τ-side weighted integration by parts inside the profile framework; L3 inherits a > 0 and the norm section (U1) |
| Lean L1, L3, L4 within 1.5× | 0.45 | — | **0.4** | Same |

These are modelled judgements, not results.

---

## 5. Short summary

- **The new [P] content holds.** I checked every step:
  - the moment lemma: the integration by parts by hand and on a test function, and the constants
    C₂ reproduced;
  - the Φ-relative localisation, the real-multiplier reduction and the single-hump bound;
  - the gliding hump (Theorem R), which has no real gap;
  - the converse row bound and the characterisation statement ⇔ PolyΦ (on paper, given A0);
  - the decay lemma, the rank-one update and the perturbation bound.
- **The `lineFrac_localized` claim is right.** The Lean statement has no separation hypothesis, so
  the review's F2 premise was wrong. Its θ is exported per basis, not as a configuration-free
  constant (F2 here).
- **Minor failures:**
  - the alternative's threshold should be log(1/θ)/(2β) (F1);
  - "configuration-free θ" overstates the Lean statement (F2);
  - e_m is used for two objects in §1.5, and the hump constants need an absolute factor (F3).
- **Unclear points:**
  - the Lean form of statement ⇔ PolyΦ needs the converse's a > 0 and norm-section hypotheses (U1);
  - the top-scale scaling is measured at nominal, not actual, outer scales, though it is consistent
    with the exponent β − 1 (U2);
  - §1.1 for synthetic sets is "by the same proof" as the Lean lemma (U3);
  - one output has no script, and the screen script cannot go below 10⁻³⁰⁸ (U4).
- **Re-runs are identical**, including the deep-screen cases at 10⁻²⁵⁶ and s = 3 with L = 8.
- **My probabilities:** (R) 0.9; weak triple separation and the `LineKSep` reduction 0.85 each;
  synthetic refutation 0.85; `LineKSep` known and an unconditional proof ≈ 0.02 each.
