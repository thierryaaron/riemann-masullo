# Referee report: "Gap O at a ≠ ½" (`docs/round12_gapO_offhalf.md`)

## Summary

The note's proved core holds. That core is Lemma 2.1, Cor 2.2, Prop 3.1, Cor 3.2, Lemma 5.1 and Theorem TSP. Prop 3.1/Cor 3.2 and TSP need small repairs, listed in §3.

The bridge obstruction is sound as [N]. Its mechanism follows rigorously from Cor 2.2 together with the min-max duality for crossings; only the size of the constant ε is numerical. But the L ≤ 240 entries of the §4.3 table use a coarse line scan and overstate the minimum over lines by up to 0.02n, about 11%.

Three things are stated too strongly:
- Prop 7.1, "(S) + (D) closes Gap O": it has more gaps than the one named.
- The "necessity of (D)" claim (row 12).
- Three sentences of the bottom line.

## 1. Verdict per row of the results table

| # | verdict |
|---|---|
| 1 Lemma 2.1, Cor 2.2 | **holds** |
| 2 Prop 3.1, Cor 3.2 | **holds with correction** (E\* ≤, not <; the lattice check is compared against the nominal density, not the density actually built; wording "proves E10's worst tilt"; ε_n when a row sits on ∂S) |
| 3 bridge, free lines | **holds as [N], with correction** (coarse line scan at L ≤ 240; slopes; the κ comparison; "every line" means the scanned lines; continuum "d > 33" is not a threshold) |
| 4 equal-density bridge, (S) | **holds [N]** (referee: 0.0664n against 0.0683n at L = 240). "Other height-only inputs" is overstated: pair-correlation compatibility was not tested |
| 5 no conformal symmetrisation | **holds**, but the justification must be changed (§3.5) |
| 6 Theorem TSP | **holds with correction** (§3.6): proved modulo the [M] facts of Theorem SP once four repairs are made |
| 7 price of TSP | (a) **holds at sketch level** (the [P] tag is generous). (b) **holds**. "For ζ, \|a − ½\| ≲ 0.5 at every α" is **[N] only**, though the referee's extension supports it |
| 8 TSP numerics | **holds [N]**, reproduced |
| 9 lone zeros | **[S] as tagged**, gap correctly named |
| 10 RH-type holes | **holds [N]**, reproduced |
| 11 (S)+(D) give Gap O | **gap**. [S] is right, but the gap is larger than "write it out" (§3.7) |
| 12 weakest input | sufficiency **[S], fine**. Necessity **wrong as stated** (§4) |
| 13 sources | **holds**, consistent with sources_SD §0, the README and the zero-density note |

## 2. The framework (item 1)

**Definitions.** The report's definitions match the notes:
- S, S″, U, U″, Φ̃ (the κ/α-envelope of −U on the line c′) and Q̂ (round 10 §1);
- (Z1) ⇔ \|Im ζ − c\| ≤ ½;
- (Z2) as σ-invariance with σζ = ζ̄ + 2ic, as in round 10 Prop 9.2;
- (N), RvM, B3′ on any line \|c′\| < α, and the row profile 2πnG₁.

Minor notational clash: the letter A denotes both the (N) constant and U″ − U″∘σ.

**The reading of round 11's target is right.** Round 11 §4.3 asks for e^{Q̂} ≤ T^{β₀} with β₀ < 2. If Q̂ ≥ εn̄ = ε(d/2π)log T at every crossing, then β₀ ≥ εd/2π, so Gap O fails for d > 4π/ε. When ε is per maximal density it must be multiplied by mean/max, and the report does this.

**The freedoms of rounds 9–11 are all covered.**
- **η₀.** Φ̃ is the S-envelope, and B3(b) step 3 needs it because G′_s(…) = Bφ_i carries the S-Blaschke product (round 9 §2.3). So Φ̃ does not depend on η₀, while μ and U″ increase with η₀. Drops computed at η₀ = 0 are therefore lower bounds, and crossings of S″ contain crossings of S. The report should name this reason; "U″ ≥ U" alone does not explain why the S″-envelope cannot be used.
- **κ.** Φ̃ decreases as κ grows, and the runs use κ/α = 0.15, above the admissible range. So they are conservative.
- **Ranges and sparse cuts (BS25).** The configurations are periodic, so every range is bad.
- **Lines.** Every scanned line at every cut is bad.
- **Curves.** Correctly flagged as open.

## 3. Detailed findings

### 3.1 Lemma 2.1 and Cor 2.2: hold
- Lemma 2.1 follows from the definitions.
- The barrier Π meets every crossing: by the intermediate value theorem for horizontal lines, and by left/right separation for paths running from −∞ to +∞.
- "None exists at a = ½" holds up to O(η₀ log T) slack, by Theorem SP.

### 3.2 Prop 3.1 and Cor 3.2

**Rechecked and correct.**
- The Poisson-summation coefficients 2π sinh(ξ(α−max))sinh(ξ(α+min))/(ξ sinh 2αξ).
- On the row's own line, (1/2j)(1 − ρ_j). The minimum is exactly mean − log 2; the referee got −0.693147 numerically.
- The bound at distance r, which is attained.
- The tilt identity and Lemma 5.1(c): checked by hand and in exact rational arithmetic, with 0 failures in 3000 trials each.
- The configurations satisfy (Z1), (Z2), (N) (A log T = n, resp. 2n_L, up to O(1)) and RvM (O(1) error). The partners of lone zeros lie at 2c − v_L ∈ (α, c + ½]: they satisfy (Z1), they lie outside Λ, and they count in (N) and RvM.
- The E\* table is reproduced, and so is the conversion to E10's units (×2π).

**Corrections.**
- (a) Write "E\* ≤ πc/(2α)". Equality holds whenever α ≥ c + ½, for example at (1, 0.1), (1, 0.3) and (2, 1). The threshold is still > 8, since c < α.
- (b) The bound |ρ_j| ≤ 2e^{−4πj(α−|v′|)/h} needs a factor (1 − e^{−8παj/h})⁻¹. This is negligible.
- (c) If w = α − c, a row lies on ∂S. It contributes 0, and r must exclude it.
- (d) Lattice check: 9.410 is *below* the stated [P] lower bound 9.432. The cause is that the script builds 38 zeros per period of 4, i.e. density 9.5, not n/2 = 9.549. With the density actually built, the bounds are 9.379 (lone) and 8.260 (pairs), and the measured 9.410 and 8.338 respect them. Say this rather than presenting the numbers as agreement.
- (e) "This proves E10's worst tilt for curved cuts" should read "E10's two worst uniform configurations also obstruct curved cuts". Nothing shows that E\* is the worst case over all configurations.

**Consistency with Prop O2.** There is no contradiction.
- The pair term is ≤ πc(α−c)/α ≤ πα/4.
- The lone term is ≤ (π/2)(α+c)²/(4α) < πα/2.
- So E\* < πα/2 and 4π/E\* > 8/α > 4/α. The line-c obstruction never enters O2's range α < 4/d. The report should state this check.

### 3.3 The bridge (§4)

**Construction checks.**
- P_w, the flatness of B (λ₀ = c/α), the density of C, D_AC = w s_A s_C/(s_A + s_C) and the small-w scaling are all correct.
- The 2-D runs satisfy (Z1) and (Z2) (the script asserts both).
- (N): the largest count in a unit window is 1.09–1.29 n̄.
- RvM: the count deviation is (0.38–0.54)n̄, which needs a per-sign C_S ≥ 0.060–0.086d. This is within 0.16d.

**Code checks.**
- gpot's Green function is identical to `num/r10_pot.logb`, and it equals the conformal-map formula log\|(e^{πz/2α} + conj e^{πw/2α})/(e^{πz/2α} − e^{πw/2α})\| to 2.4·10⁻¹⁵.
- Its height average is 2πG₁.
- The bottleneck is the minimum over grid crossings confined to 3 periods. It agrees with an independent Dijkstra minimax and with an 8-connected bisection to all digits.
- Grid refinement changes the L = 60 value from 0.0654 to 0.0653. The refinement was nx ×2, nv 539, 5 copies of the period on each side of the evaluation window, and 5 tiles in the bottleneck search.
- `--fine` refines lines only, not the grid.

**Line resolution is the real error.** The 0.05-step line scan overstates the minimum over lines:

| config | L | report | referee (dense lines, step 0.002α) |
|---|---|---|---|
| (1, 0.3) | 60 | 0.0784 | 0.0654 |
| (1, 0.3) | 120 | 0.1264 | 0.1265 |
| (1, 0.3) | 240 | 0.1568 | 0.1454 |
| (1, 0.45) | 120 | 0.1910 | 0.1713 |
| lone (0.6, 0.3) | 120 | 0.1526 | 0.1471 |
| equal-density | 240 | 0.0683 | 0.0664 |
| (2, 1) | 120 | 0.1770 | 0.1783 |

Consequences:
- The L = 480 entries and (2, 1) used `--fine`, so the thresholds 54–72 follow from the numbers: 4π·0.904/0.158 = 71.9, 54.2, 62.0 and 59.9.
- The "slope" column is biased. For (1, 0.3) it is 0.171, not 0.160.
- Cor 2.2 gives a cleaner asymptotic reduction. The quantity (π\* − max_{c′} min_x U)/n is 0.109, 0.148, 0.155 and 0.165 at L = 60, 120, 240, 480, and κP/n → 0. So ε_∞ equals a 2-D continuum minimax gap of about 0.16 at (1, 0.3). Recommend stating the bridge this way.
- "d > 54 to 72" is an extrapolation in L; at those d and realistic T, n̄ is far beyond L = 480. It is [N], as tagged.

### 3.4 Equal-density bridge
- It reproduces.
- Its count deviation is O(1): 1.7 zeros at L = 240, from rounding. So it satisfies (S).

### 3.5 §5.1 (no conformal symmetrisation)
- The conclusion holds.
- But "makes the configuration symmetric" does not imply that the involution fixes the line c.
- Correct argument: an anticonformal involution of S″ is a reflection in a geodesic [M]. To be usable in Step 4 of SP it must swap the two boundary lines. It must then fix ±∞, so its geodesic is Im = 0 and the involution is conjugation, which preserves Λ only if Λ is symmetric about 0.

### 3.6 Lemma 5.1 and Theorem TSP

**Lemma 5.1.**
- (a) and (b) hold.
- (c) holds; it is proved by the piecewise-linear computation above. With η₀ > 0 it reads 2πn c(c−v)/α″ on [2c − α″, c].

**TSP proof, checked line by line.**
- u(ζ) = u(σζ) + A(ζ) on B̄.
- ∂D ⊂ {u = λ} ∪ {good points}, by continuity.
- Case "top line has no good point": bottom points ξ of ∂R satisfy u(ξ) = u(σξ) + β ≥ λ.
- Case "bottom line has no good point": top points of ∂R satisfy u = λ − β(σξ). This is why (B̄) must include the bottom line, and the report does include it.
- Points of σ(∂D) above c satisfy u = λ − A(σξ).
- ω is σ-symmetric, so the part of ∂R above c has ω ≤ ½.
- The rectangle bound ω ≤ (8/π)e^{−πX₁/(2(α″−c))} holds by Carleman monotonicity and the alternating series [M].
- The contradiction inequality λ − (t − ε) − ε ≥ U″(p+ic) + 2ε is correct.
- Step 5 of SP carries over to the slanted segment and to the interior line of B.
- The descent through L is valid: L is zero-free, and U″ ≤ sup_{L∩window}U″ is the stated bound.

**Repairs.**
- (i) X, M_A and X₁ are defined from λ, which the coarea step chooses on a rectangle defined by X. That is circular. Define X with the top of the range, U″(p+ic) + 3ε + t.
- (ii) (B̄) must hold for every λ in the range, or on H̄⁻ ∩ {u ≥ U″(p+ic) + 2ε + t}. Prop 5.3 verifies it in that form.
- (iii) The PWB inequality is unnecessary, since u is harmonic on R and continuous on R̄. Also use max(0, 2t − 2ε), and treat M_A ≤ πε/8 separately.
- (iv) The length bound has a redundant 2c. It is harmless.

**Pricing.**
- Prop 5.3: the crude price is sup β, coming from the L part. The B part costs only sup β/2.
- Prop 5.5 is correct.
- K is reproduced exactly.
- Note: the "laminar crude TSP price πc(α″−c)/α″" is sup A/2. The laminar mean of β is 2πc(α″−c)/α″.

**ζ claim.**
- Prop O2 covers α < 4.
- For α ≥ 4 and c ≤ ½ there are no lone zeros, and TSP alone suffices.
- The referee computed η₀ = 0.01 and enough windows (K = 14α). At c = 0.5, K_β = 3.54, 3.22, 3.17, 3.15 and K_92 = 2.16, 1.71, 1.64, 1.61 for α = 4, 20, 50, 200. Even c = 0.75 gives A·min K ≤ 1.29 < 2.
- So the claim is well supported, but it is [N] in α.

### 3.7 Prop 7.1

**Window existence.**
- The README's pointwise form of (S), "bad set of measure o(T)", does **not** by itself give a window of length (log T)² that is free of bad points. The report's sentence is a non-sequitur as written.
- It does follow from round 8 §4's own (S), with (log T)^A-neighbourhoods built in.
- For ζ that form follows from Selberg Thm 6 for every A, through round 9 §1.3's grid step (sources_SD §0: "every A by 2k > A+1").
- For Dirichlet L-functions it follows from Fujii plus Minkowski [D] with k = 2, A < 3. That suffices for (log T)².
- (D) windows follow by pigeonhole.

**The integration by parts holds.** Total variation 2g_v(0), plus exponential tails outside W.

**New gap.** Step 3 bounds the zeros near the cut by "(r+δ)A log T". (N) does not give that; (S) gives (2r+δ)n̄ + 2ε log T. Multiplied by 2 log log T, the term ε log T·log log T is **not** o(log T) at fixed ε.
- Either ε = ε(T) ≪ 1/log log T, which Selberg's moments allow for ζ and Dirichlet;
- or one needs an averaging/moving argument for the cut.

The TSP alternative needs a localised TSP, because lone zeros outside W break its global hypothesis. A localised version looks feasible (A is harmonic on R), but it is not written.

The table of sources (§7.3) is correct.

## 4. Errors and corrections

1. Cor 3.2: "E\* < πc/(2α)" → "E\* ≤ πc/(2α), with equality when α ≥ c + ½; since c < α, 4π/E\* > 8."
2. Row 2 lattice check: compare with the density actually built. The lone bound is 9.379 against 9.410 measured; the pairs bound is 8.260 against 8.338.
3. §4.3: values at L ≤ 240 use a 0.05-step line scan and overstate min over lines by up to 0.02n. Replace them with dense-scan values, for example 0.145 at (1, 0.3, 240), and recompute the slopes (0.171 at (1, 0.3)).
4. §4.3 "Admissible κ": the κ = 0.018 runs used `--fine`. At matched line resolution the drop is non-increasing in κ. Corrected sentence: "At κ = 0.018 the drops are at least those at κ = 0.15 on the same line set (0.155 against 0.145 at (1, 0.3, L = 240))."
5. §5.1: replace "fixing the line c pointwise" by the boundary-swapping argument of §3.5.
6. TSP: repairs (i)–(iii) of §3.6.
7. Lemma 5.1(c): use α″ and [2c − α″, c] when η₀ > 0.
8. Prop 7.1 step 3: the count is (2r+δ)n̄ + 2ε log T, and ε must tend to 0 faster than 1/log log T. Window (S) is round 8 §4's form, not the measure-o(T) form.
9. Provenance: the stored g2 outputs come from an earlier line list. Reruns reproduce π\*, Q(c) and Q(best) exactly, but the printed line-scan subsamples differ.

## 5. Overstatements, with corrected sentences

- **Row 2.** "This proves E10's worst tilt for curved cuts" → "E10's two worst uniform configurations also obstruct curved cuts."
- **Row 3.** "Against every line" → "against every scanned line (step 0.05α, refined near the best line at the largest L) [N]."
- **Row 3, bottom line.** "d ≳ 33 in the continuum model at larger α [S]" → delete, or write: "The 1-D model gives 33. The 2-D runs give ε ≈ 0.56–0.78 of it, about d ≳ 55–60 at (2, 1)."
- **Row 4 and §7.1.** "(S), pair-correlation statistics, gap bounds … the bridge is compatible with them" → "The bridge is compatible with (S) and with regular or jittered heights [N]. Compatibility with other height statistics is expected but untested."
- **Row 12.** "Necessary: control of the real parts, i.e. (D) at a depth of order 1/d" → "Inputs on heights alone do not suffice for framework (L) at large d [N]. Some input on the real parts is needed. (D) at depth ≍ 1/d is one sufficient form; for example, statistical homogeneity of the real parts across windows would also defeat the bridge."
- **Bottom line.** "(D) cannot be dropped" → "Some real-part input cannot be dropped [N]."
- **Bottom line.** "For small degree nothing is obstructed" → "None of the obstructions constructed here applies for d ≤ 8 (line c) or d ≲ 50 (free lines)."
- **Bottom line.** "For ζ these close \|a − ½\| ≲ 0.5 at every α" → "For ζ, Prop O2 (α < 4) and TSP with Prop 5.5 close \|a − ½\| ≤ 0.5 at every α tested (4 ≤ α ≤ 200) [constants N]."
- **Bottom line.** "The input that closes Gap O is (D) together with (S) … exponent o(1)" → "(S) + (D) in window form would close Gap O at every d, α and \|c\| < α [S; gaps §7.2 and the step-3 count]."
- **Bottom line.** "Evaluation curves are the one open route without (D)" → "Evaluation curves are not obstructed by these configurations."
- **§8.** "Closable for every d given (S) + (D) [S]": keep, adding "subject to the step-3 gap".

## 6. What I reran and what I got

All reruns used `nice -n 10 python3 -I`, at most two processes at a time.

**The author's scripts (copies in `referee/review_r12/run/`).**
- `g2_obstruct.py` pairs and lone at L = 60 and 120: identical to `g2_lattice.out`.
- `three_0.3` at L = 60, `holes_0.5` at L = 60 and 120, `holes_0.3` at L = 120, `three_holes_0.5` at L = 60: π\*, Q(c) and Q(best) are identical. The printed line-scan subsamples differ (error 9).
- `g3_tsp_check.py 60`: identical apart from run time.
- `g3_constants.py`, `g4_asym_formula.py`, `g1_profiles.py`: identical.

**The referee's own scripts (`referee/review_r12/mine/`).**
- `green_check.py`: Green function, height average and Fourier formula; the row-line minimum equals mean − log 2; tilt identity and Lemma 5.1(c) in exact rationals. In its output the two r = 0.3 lines flagged "ok=False" are a floating-point tie (the bound is attained to about 10⁻⁸); they are not failures.
- `bridge_check.py`: the dense-line table above, a Dijkstra cross-check, grid refinement and the RvM/(N) bookkeeping.
- `constants_extend.py` → `constants_extend2.out`. The first output, `constants_extend_run1_truncated_sums.out`, summed too few windows at α ≥ 50 and is superseded.

## 7. Recommendation for the notes
- **[P], refereed:** Lemma 2.1, Cor 2.2, Prop 3.1, Cor 3.2 (with corrections 1–2 and the O2 consistency remark), Lemma 5.1, and Theorem TSP after repairs (i)–(iii) as "[P] modulo SP's [M] facts". Props 5.3 and 5.5 also go in as [P].
- **[P] at sketch level:** Prop 5.4.
- **[N]:** the bridge and equal-density obstructions, stated through Cor 2.2 with dense-line values and "thresholds ≈ 55–72 (finite-L, extrapolated)". Also the ζ band \|c\| ≤ 0.5 at the tested α, and §6.
- **[S]:** Prop 7.1, with the extra gaps named, and §5.6.
- **Do not enter:** the necessity of (D), "every α" as proved, and the continuum "d > 33".

All outputs are under `referee/review_r12/`; the report and the notes were not modified.
