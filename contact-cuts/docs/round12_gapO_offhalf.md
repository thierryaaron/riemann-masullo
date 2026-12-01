# Gap O at a ≠ ½: two obstructions, a tilted symmetric pass, and an input that would close it

Round 12. It takes up U6 of `reviews/review_r8.md`, Gap O away from a = ½, from round 10 §9, BS23 in the list of ideas and E10 in the lab notebook (neither is included). The title ended "and the input that closes it" before the review [corrected after review].

Issue #7406, Gap O for the positive-width row (review_r8 U6). Research note, 1 December 2026. It continues round 10 §9 (BS23) and notebook entry E10.

**What I read.** The README, round10 with review_r10, round11 with review_r11, round9 §2 and §5, round8 §4, round7 §3, round6 §2, writeup §1 to §3, sources_SD §0, notebook E10, and ideas2 BS23 to BS26 (the last two not included).

**Markers.** [P] proved here, with the facts from memory it uses marked [M]. [S] sketch, with the gap named. [N] numerical, with the script and output named. [M] from memory. [C] is used only to cite the notes at a named place.

**Rules kept.** No web search. No 2026 proof of RH, GRH or ERH, and no formalisation of RH, was read. Nothing assumes RH or GRH. No Lean. Only my working folder was written. Its scripts and outputs are now in `num/` with the prefix `r12_`. Python ran under `nice -n 10 python3 -I`, at most two processes at a time, each under 20 minutes.

**Revision after review [corrected after review].** One referee instance checked this note (`reviews/review_r12.md`). No human has checked it, and no referee has read this revision. The referee finds that the proved core holds after small repairs, that the bridge obstruction holds as [N], and that three things were stated too strongly, namely Prop 7.1, the necessity of (D) and three sentences of the bottom line. Every changed passage below is marked "[corrected after review]".

*Corrections, one line each.*
1. Title, row 11, bottom line, §7.2 and §8: (S) + (D) in window form would close Gap O, as a sketch with named gaps (review §5).
2. Cor 3.2: E\* ≤ πc/(2α), with equality when α ≥ c + ½ (review §4, item 1).
3. Row 2 and §3: the lattice check against the density actually built, 9.379 against 9.410 measured (lone row) and 8.260 against 8.338 (pairs) (item 2).
4. Cor 3.2: the consistency remark with Prop O2, E\* < πα/2, so 4π/E\* > 8/α > 4/α (review §3.2).
5. Prop 3.1: the factor (1 − e^{−8πα\|j\|/h})⁻¹ in the bound on ρ_j, and the case of a row on ∂S (review §3.2 (b), (c)).
6. Row 2 and §3: "E10's two worst uniform configurations also obstruct curved cuts" in place of "this proves E10's worst tilt for curved cuts" (review §5).
7. Row 3 and §4.3: the referee's dense-line values, with the author's values in brackets, the slope 0.171 at (1, 0.3), and a warning on the other entries at L ≤ 240 (item 3).
8. §4.3: the κ sentence (item 4).
9. §4.3: why drops computed at η₀ = 0 are lower bounds (review §2).
10. Row 3, §4.2 and §4.3: the bridge stated through Cor 2.2, with ε_∞ ≈ 0.16 at (1, 0.3), against every scanned line (review §3.3, §5).
11. Row 4 and §7.1: compatibility with height statistics other than (S) and jitter is untested (review §5).
12. Row 5 and §5.1: the boundary-swapping argument (item 5).
13. Lemma 5.1(c): α″ and [2c − α″, c] when η₀ > 0 (item 7).
14. Theorem TSP: repairs (i) to (iii) of review §3.6 (item 6).
15. Prop 5.3 and §5.4: the B part costs sup β/2, and the laminar crude price πc(α″ − c)/α″ is sup A/2 (review §3.6).
16. Row 7, §5.4, bottom line and §8: the ζ claim is [N] for 4 ≤ α ≤ 200, with Prop O2 below α = 4 (review §3.6, §5).
17. Prop 7.1: the window form of (S) is round 8 §4's, with its sources, and step 3 counts (2r + δ)n̄ + 2ε log T, so ε must tend to 0 faster than 1/log log T (item 8).
18. §4.3 and §9: the stored g2 outputs come from an earlier line list (item 9).
19. Deleted, and replaced by the referee's sentences: the necessity of (D) (row 12, bottom line, §4.5, §7.1), "every α" as proved (row 7, bottom line, §5.4, §8) and the continuum "d > 33" (row 3, bottom line, §4.3).

*Status after review* (review §7).
- [P], refereed: Lemma 2.1, Cor 2.2, Prop 3.1, Cor 3.2 (with corrections 2 to 4), Lemma 5.1, and Theorem TSP after repairs (i) to (iii), as "[P] modulo SP's [M] facts". Props 5.3 and 5.5 also go in as [P].
- [P] at sketch level: Prop 5.4.
- [N]: the bridge and equal-density obstructions, stated through Cor 2.2 with dense-line values, and thresholds ≈ 55 to 72 (finite L, extrapolated). Also the ζ band \|c\| ≤ 0.5 at the tested α, and §6.
- [S]: Prop 7.1, with the extra gaps named, and §5.6.
- Not entered: the necessity of (D), "every α" as proved, and the continuum "d > 33".

## 0. Results

Notation: c := a − ½, taken > 0 (§1), and σ is the reflection in the line Im ζ = c. n̄ := (d/2π)log T is the mean zero density of one type. Round 11's target is a crossing in each dyadic range with drop at most β₀ log T, β₀ < 2. That means drop ≤ (4π/d)(1 − δ)n̄. So a configuration in which every crossing has drop ≥ ε n̄ rules out Gap O for every d > 4π/ε.

| # | question | result | tag |
|---|---|---|---|
| 1 | A lower-bound principle for drops | For every crossing Γ, every line c′, every w ∈ Γ ∩ S and every y: Q̂_{c′}(Γ) ≥ U(w) − U(y + ic′) − (κ/α)\|y − Re w\|. Every crossing meets every horizontal line, so its level is at least that of any horizontal barrier (Lemma 2.1, Cor 2.2) | [P] |
| 2 | Is the critical line usable from (Z2) and (N)? | **No, once d > 4π/E\*(α, c).** In a lattice of pairs c ± w, or a row of lone zeros, every crossing (curved or straight) has drop ≥ E\* n̄ − log 2 − o(1) on the line c (Prop 3.1). So E10's two worst uniform configurations also obstruct curved cuts [corrected after review]. The threshold lies between 8.7 and 80 in the cases computed and is always above 8 | [P]. 2-D check [N] `num/r12_g2_lattice.out` [corrected after review]: at L = 120, with the density the script builds, the bounds are 8.260 (pairs) and 9.379 (lone row), and the measured 8.338 and 9.410 respect them (§3) |
| 3 | Do free lines (one per cluster, as B3′ allows) avoid the tilt? | **No, for large d.** The "bridge" (regions A B C B: pairs, a flat-topped mixture, on-line zeros) satisfies (Z1), (Z2), (N) and RvM with O(log T) error. Against every scanned line (step 0.05α, refined near the best line at the largest L) [N], every crossing has drop ≥ εn [corrected after review]. At the largest L run, ε = 0.158 (α = 1, c = 0.3), 0.212 (1, 0.45), 0.174 (lone zeros, 0.6, 0.3) and 0.201 (2, 1). So Gap O through evaluation lines fails above thresholds ≈ 55 to 72 at these (α, c) (finite L, extrapolated) [corrected after review]. Through Cor 2.2, ε_∞ is a 2-D continuum minimax gap, about 0.16 at (1, 0.3) (§4.3) [corrected after review]. The 1-D model gives 33. The 2-D runs give ε ≈ 0.56 to 0.78 of it, about d ≳ 55 to 60 at (2, 1) [corrected after review] | [N] `num/r12_g2_summary.out`, with the referee's dense-line values from `referee/review_r12/mine/` [corrected after review]. The referee finds the mechanism rigorous through Cor 2.2 and the min-max duality for crossings. Only the size of ε is numerical [corrected after review] |
| 4 | Do (S) or other height-only inputs remove it? | **(S) does not [corrected after review].** A bridge with equal density in every region (regular or jittered heights) still has drop 0.082n at L = 480 (slope 0.096n). It rules out Gap O through lines for d > 153. It violates (D) below its pair width. The bridge is compatible with (S) and with regular or jittered heights [N]. Compatibility with other height statistics is expected but untested [corrected after review] | [N] `num/r12_g2_runE.out`, `num/r12_g2_runF.out`. Referee at L = 240: 0.0664n against 0.0683n [corrected after review] |
| 5 | A conformal map that moves the symmetry line to the centre | None that the symmetric pass can use. An anticonformal involution of S″ is a reflection in a geodesic. To serve in Step 4 of Theorem SP it must swap the two boundary lines, so it is conjugation, which preserves Λ only if Λ is symmetric about 0. Green functions are conformally invariant [corrected after review] | [P] ([M]: an anticonformal involution of S″ is a reflection in a geodesic) [corrected after review] |
| 6 | **A tilted symmetric pass (Theorem TSP)** | For zero sets with no lone zeros. Use a barrier centred on the line c with rate π/4α_c, the σ-symmetric set D ∩ σ(D), and harmonic measure. From each point p of the line c this gives a crossing of S″ at level ≤ max(U″(p + ic) + 3ε + t, sup_L U″). Here max(0, 2t − 2ε) bounds the asymmetry A = U″ − U″∘σ at the points below c where u ≥ U″(p + ic) + 2ε + t [corrected after review] | [P] modulo the [M] facts of Theorem SP and Carleman's principle, after repairs (i) to (iii) of review §3.6 [corrected after review] |
| 7 | Price of TSP | (a) On the lattices of row 2 the price is the tilt + O((log T)^{1/2}), so TSP is sharp. (b) In general the price is ≤ sup β, where β := U″ on the line Im = 2c − α″. Under (N) this is ≤ A·K_β·log T, with K_β evaluated. The B part costs only sup β/2, and sup β comes from the outer band L [corrected after review]. TSP beats the pointwise form of Prop 9.2 for c ≳ α/2 (by up to a factor 6 near the edge of the deep range) and loses for small c. For ζ, Prop O2 (α < 4) and TSP with Prop 5.5 close \|a − ½\| ≤ 0.5 at every α tested (4 ≤ α ≤ 200) [constants N] [corrected after review] | (a) [P] at sketch level [corrected after review], (b) [P]. Constants [N] `num/r12_g3_constants.out` and `referee/review_r12/mine/constants_extend2.out` |
| 8 | Numerical check of TSP | The true minimax level from p never exceeds the TSP price, at 107 test points in three configurations. On the lattice: true excess 3.86, TSP price 4.66, tilt 4.50 | [N] `num/r12_g3_tsp_L60.out` |
| 9 | Lone zeros | TSP reduces them to one condition on the outer band L. The lone lattice (row 2) shows their Θ(n̄) cost is real. (N) on the lone band bounds the average vertical lone potential by πα″ times the lone count. Joining the TSP endpoint to a cheap passage through L is not proved | [S] |
| 10 | RH-type configurations (all zeros on the critical line) | Holes of length ½ cost 0.09n on the line c (c = 0.5), independent of L. A free line removes this (≤ 0.0014n). An RH-type bridge built from holes gives drop 0 | [N] `num/r12_g2_summary.out`, `num/r12_g2_three_holes.out` |
| 11 | **(S) + (D) in window form would close Gap O at every d, α and \|c\| < α** [corrected after review] | In a good window the potential equals the laminar profile of on-line zeros up to o(log T). Straight cuts at contact points on the line c then have drop o(log T). The exponent would be o(1) for every d, every α and every \|c\| < α. This would improve Prop O13, whose exponent (d/2π)X(α, c) > 0 comes from bounding the sup of a sum by the sum of the sups [corrected after review] | [S; gaps §7.2 and the step-3 count] [corrected after review] |
| 12 | The weakest input | Inputs on heights alone do not suffice for framework (L) at large d [N]. Some input on the real parts is needed. (D) at depth ≍ 1/d is one sufficient form. For example, statistical homogeneity of the real parts across windows would also defeat the bridge [corrected after review]. **Sufficient:** (S) + (D), or (S) + (D) at one small fixed depth. **(D) alone is open.** Through the critical line alone it fails for d ≳ 105 (row 10) | height inputs [N], sufficiency [S] [corrected after review] |
| 13 | Where the inputs are known | ζ: (S) and (D) both on the page. Dirichlet: (D) primary, (S) from a secondary source. Hecke, degree 2: (D) at every δ (zero-density note), no source for (S). Degree ≥ 3: (D) only for δ > ½ − 1/n, no (S). Pair correlation: known only under RH, and it constrains heights only (row 4) | [C] sources_SD §0, zero_density_quadratic. Pair correlation [M] |

**Bottom line.**
- **From (Z2) and (N) alone, Gap O at a ≠ ½ is obstructed for large degree** in the drop framework of rounds 9 to 11. This holds for vertical or curved cuts and any evaluation line per cluster.
  - On the critical line the threshold is d > 4π/E\*(α, c), between 8.7 and 80 in the cases computed [P].
  - With free lines the thresholds are ≈ 55 to 72 at the tested (α, c) [N, finite L, extrapolated]. The 1-D model gives 33. The 2-D runs give ε ≈ 0.56 to 0.78 of it, about d ≳ 55 to 60 at (2, 1) [corrected after review].
  - The obstructions satisfy (Z1), (Z2), (N) and RvM. The equal-density bridge also satisfies (S).
- **None of the obstructions constructed here applies for d ≤ 8 (line c) or d ≲ 50 (free lines)** [corrected after review]. There the closable range from (Z2) and (N) is Prop O2 (α < 4/d), Prop 9.2 and the new TSP. For ζ, Prop O2 (α < 4) and TSP with Prop 5.5 close \|a − ½\| ≤ 0.5 at every α tested (4 ≤ α ≤ 200) [constants N] [corrected after review].
- **(S) + (D) in window form would close Gap O at every d, α and \|c\| < α** [S; gaps §7.2 and the step-3 count] [corrected after review].
  - Both hold for ζ on the page. U6 would close for ζ once §7.2 is written out, with ε = ε(T) tending to 0 faster than 1/log log T in step 3 [corrected after review].
  - For Dirichlet L-functions, (S) rests on a secondary source.
  - For Hecke L-functions of degree ≥ 2 there is no (S), and (D) alone is not known to suffice.
- **Some real-part input cannot be dropped [N]** [corrected after review]. Inputs on the heights alone leave the bridge in place.
- **Evaluation curves are not obstructed by these configurations** [corrected after review]. Round 6's Theorems O5 and O6 are proved only at s = 0. A curve can follow the ridges, and that defeats the bridge.

## 1. Setting

- S, S″ = {\|Im ζ\| < α″} with α″ = α + η₀, U and U″ are as in round 9 §2.2 and round 10 §1.
- **Sign of c.** Conjugation maps the problem at c to the problem at −c, preserving the strips, the Green functions and the drops [P]. So c > 0 throughout.
- **Symmetry and (Z1).** σ(ζ) := ζ̄ + 2ic. (Z2) says the zero set Z is σ-invariant with multiplicities (round 10 Lemma 2.1, review_r10 §8 [C]). (Z1) says \|Im ζ − c\| ≤ ½ on Z. Λ := Z ∩ S̄.
- **Classes of zeros.**
  - On-line: Im ζ = c.
  - Paired: σζ ∈ S̄.
  - Lone: σζ ∉ S̄, i.e. Im ζ < 2c − α. They exist only if α < c + ½, and lie in [max(−α, c − ½), 2c − α). Their partners count in (N) and in RvM.
- **Bands.**
  - B := S″ ∩ σ(S″) = {2c − α″ < Im < α″}, the widest σ-symmetric band.
  - H⁻ := {2c − α″ < Im < c}, its lower half.
  - L := {−α″ < Im ≤ 2c − α″}, of width 2c, whose mirror image lies outside S″.
- **Drop:** Q̂_{c′}(Γ) := sup_{Γ∩S″}[Φ̃_{c′}(Re w) + U″(w)] (round 10 §1).
- **Target:** β₀ < 2 and μ ≤ C log T (round 11 §4.3 [C]).
- **Framework (L), evaluation lines.** B3′ holds on any line \|c′\| < α [C]. All obstructions below hold for every line at every cut, so they hold for any assignment of lines and for sparse cuts (BS25), since the configurations are periodic. For the bridge of §4, "every line" means every scanned line (§4.3) [corrected after review].
- **Framework (C), evaluation curves.** Round 6 Theorems O5 and O6 cover Lipschitz curves at s = 0 only [C].
- **Row profile.** A row of density n at level v′ has height-averaged potential 2πn·G₁(v, v′), with G₁(v, v′) = (α − max(v, v′))(α + min(v, v′))/(2α) [C writeup Prop 3.8].

## 2. A lower-bound principle

**Lemma 2.1 [P].** For every crossing Γ, every \|c′\| < α, every w ∈ Γ ∩ S and every y:

Q̂_{c′}(Γ) ≥ U(w) − U(y + ic′) − (κ/α)\|y − Re w\|.

*Proof.* Use the definition of Φ̃ and U″ ≥ U on S (round 9 §2.2 [C]). ∎

**Corollary 2.2 [P].** Let Π ⊂ S be closed and meet every crossing, for example a horizontal line or a path from Re ζ = −∞ to +∞. Then for every Γ, every c′ and every R:

Q̂_{c′}(Γ) ≥ inf_Π U − sup_x min_{\|y−x\|≤R} U(y + ic′) − (κ/α)R.

So an obstruction is a barrier whose potential exceeds, by a multiple of n̄, the value every evaluation line takes within O(1) of every point. At a = ½ none exists, by Theorem SP.

## 3. The critical line: the tilt obstruction

**Proposition 3.1 [P].** Let c > 0.
- (a) Zeros at kh + i(c ± w), with 0 < w ≤ min(½, α − c) and h = 2/n.
- (b) Zeros at kh + iv_L, with v_L ∈ [max(−α, c − ½), 2c − α) and h = 1/n_L. Their partners lie above α.

Both satisfy (Z1), (Z2), (N) (with A log T = n, resp. 2n_L) and RvM with O(1) error. For every crossing Γ:
- (a) Q̂_c(Γ) ≥ πncw/α − log 2 − ε_n
- (b) Q̂_c(Γ) ≥ πn_L(α + v_L)(c − v_L)/α − log 2 − ε_n

Here ε_n ≤ 3Σ_j j⁻¹e^{−2πjr/h} → 0 exponentially, with r the least distance between rows, the line c and ∂S. If a row lies on ∂S (in (a) when w = α − c), it contributes 0, and r must exclude it [corrected after review].

*Proof.*
1. **Fourier series of one row.** Σ_k G(x − kh + iv, iv′) = (2π/h)G₁(v, v′) + h⁻¹Σ_{j≠0} ĝ(2πj/h; v, v′)e^{2πijx/h}. Here ĝ(ξ; v, v′) = 2π sinh(\|ξ\|(α − max))·sinh(\|ξ\|(α + min))/(\|ξ\| sinh 2α\|ξ\|), the Dirichlet Green function of −∂_v² + ξ² [M: Poisson summation].
2. **On the row's own line.** The j-th coefficient is (1/2\|j\|)(1 − ρ_j) with \|ρ_j\| ≤ 2e^{−4π\|j\|(α−\|v′\|)/h}(1 − e^{−8πα\|j\|/h})⁻¹. The factor (1 − e^{−8πα\|j\|/h})⁻¹ was missing in the first version, and it is negligible [corrected after review]. Since Σ_j cos(jθ)/j = −log\|2 sin(θ/2)\| ≥ −log 2, the potential on the line is at least the mean minus log 2 minus Σ\|ρ_j\|/j.
3. **At distance r from the row.** The deviation from the mean is at most −log(1 − e^{−2πr/h})/(1 − e^{−8πα/h}).
4. **Case (a).** Take Π = {Im = c − w}. Using G₁(v, c+w) + G₁(v, c−w) = α − w − cv/α on [c − w, c + w] (BS23's tilt formula, proved by this computation), the two means differ by πncw/α. Lemma 2.1 with y = Re w finishes. No contact condition and no κ are needed.
5. **Case (b).** The same with Π = {Im = v_L}. ∎

**2-D check [N] [corrected after review].** `num/r12_g2_lattice.out` at L = 120. The script builds 38 zeros per row and period 4, that is density 9.5 per row, where n/2 = 9.549. With the density actually built, the [P] lower bounds are 8.260 (pairs) and 9.379 (lone row). The measured 8.338 and 9.410 respect them. Against the nominal density the bounds would be 8.307 and 9.432, and 9.410 would lie below the second.

**Corollary 3.2 [P].** Define, per unit of total density (a lone row has at most n̄/2, since its partners count):

E\* := max( πc·min(½, α − c)/α , max_v (π/2)(α + v)(c − v)/α ).

For d > 4π/E\*, Gap O on the critical line cannot be proved from (Z1), (Z2), (N) and RvM. E\* ≤ πc/(2α), with equality when α ≥ c + ½, for example at (1, 0.1), (1, 0.3) and (2, 1). Since c < α, 4π/E\* > 8 [corrected after review]. Values (`num/r12_g1_profiles.out`):

| (α, c) | (1, 0.1) | (1, 0.3) | (1, 0.45) | (1, 0.6) | (1, 0.9) | (0.6, 0.3) | (0.8, 0.6) | (2, 1) | (5, 4.7) |
|---|---|---|---|---|---|---|---|---|---|
| E\* | 0.157 | 0.471 | 0.707 | 0.864 (lone) | 1.100 (lone) | 0.530 (lone) | 0.884 (lone) | 0.785 | 1.445 (lone) |
| 4π/E\* | 80.0 | 26.7 | 17.8 | 14.5 | 11.4 | 23.7 | 14.2 | 16.0 | 8.7 |

These are E10's E\* times 2π. E10 measured straight cuts. Prop 3.1 covers curved cuts. So E10's two worst uniform configurations also obstruct curved cuts. Nothing shows that E\* is the worst case over all configurations [corrected after review]. In the 2-D lattice runs the best other line has drop ≤ 0.004n, so uniform configurations do not obstruct free lines.

**Consistency with Prop O2 [corrected after review].** The pair term of E\* is ≤ πc(α − c)/α ≤ πα/4, and the lone term is ≤ (π/2)(α + c)²/(4α) < πα/2. So E\* < πα/2 and 4π/E\* > 8/α > 4/α. The line-c obstruction never enters O2's range α < 4/d, and the two results do not contradict each other.

## 4. Free lines: the bridge obstruction

### 4.1 Construction

Take regions A, B, C, B, each of length ℓ = 2.5α (period 10α). Put P_w := (α² − c² − w(α − c))/α.
- **A:** pairs c ± w, density n. The averaged profile peaks at c − w with value πnP_w.
- **B (bridge):** on-line fraction λ₀ = c/α plus pairs c ± w, density n. The profile slope on (c − w, c) is πn[λ₀α − c]/α = 0, so B is flat at the level πnP_w on [c − w, c].
- **C:** on-line row, density nP_wα/(α² − c²), so it also peaks at πnP_w, at c.
- **Lone variant:** A is a lone row at v_L. B is lone plus on-line, with ratio (α + v_L)/(α − c) so that it is flat on [v_L, c].
- **Equal-density variant:** A has pairs c ± w_A with w_A = 0.6·w_C. C has on-line fraction λ_C = 1 − w_A(α − c)/(αw_C) plus pairs c ± w_C. Every region then has density n and the same peak.

### 4.2 Mechanism [S]

- **Every crossing passes a ridge at level M.** In A the ridge is at c − w, in C at c, and in B anywhere on the flat top. At the A/B and B/C transitions the bridge keeps the blended profile at level ≥ M. There is no A/C transition.
- **Every line falls below M − D_AC.** Within one period each line c′ meets A and C, so its minimum is at most M_AC := max_v min(u_A, u_C) = M − D_AC.
- Corollary 2.2 then gives drop ≥ D_AC − O(1) − 10κ, where D_AC = w·s_A s_C/(s_A + s_C), s_A = πc/α and s_C = πP_w/(α + c).
- **Gap:** at the 2-D transitions the blending weights depend on v. The measured π\* lies below M by 0.06n to 0.08n, so ε comes out at about 0.6 to 0.7 of the continuum D_AC.
- **Referee's reading [corrected after review].** The mechanism follows rigorously from Cor 2.2 together with the min-max duality for crossings. Only the size of the constant ε is numerical. §4.3 states the bridge through Cor 2.2.

**Why a = ½ is different [P].** At c = 0 a symmetric pair has a flat profile between its two members. Every symmetric population then has an even concave profile peaking at 0, so all populations share the ridge line 0 (round 7 Prop O11(b) [C]).

### 4.3 Numerics [N]

`num/r12_g2_obstruct.py`, collected in `num/r12_g2_summary.out`. Entries are Q(best)/n, the minimum over the line scan and over all crossings, with n = L/2π the maximal density.

**Line resolution [corrected after review].** The line scan of `r12_g2_obstruct.py` has step 0.05α. The L = 480 runs and the runs at (2, 1) refined it near the best line (`--fine`, step 0.005). The referee recomputed seven entries with lines of step 0.002α (`referee/review_r12/mine/bridge_check.py` and its outputs). The table gives the referee's values there, with the author's value in brackets. The other entries at L ≤ 240, apart from (2, 1), used the 0.05α line scan, which may overstate the minimum over lines by up to 0.02n, about 11%.

| bridge | α | c | L = 60 | 120 | 240 | 480 | slope at the largest L | continuum D_AC/n | mean/max density | d > |
|---|---|---|---|---|---|---|---|---|---|---|
| pairs | 1 | 0.3 | 0.0654 [0.078 coarse scan] | 0.1265 [0.126 coarse scan] | 0.1454 [0.157 coarse scan] | 0.158 | 0.171 [0.160 coarse scan] | 0.278 | 0.904 | 72 |
| pairs | 1 | 0.45 | 0.176 | 0.1713 [0.191 coarse scan] | 0.203 | 0.212 | 0.220 | 0.314 | 0.914 | 54 |
| lone | 0.6 | 0.3 | 0.125 | 0.1471 [0.153 coarse scan] | 0.170 | 0.174 | 0.178 | 0.222 | 0.858 | 62 |
| pairs | 2 | 1 | – | 0.1783 [0.177 refined scan] | 0.201 | – | 0.226 | 0.357 | 0.958 | 60 |
| equal density | 1 | 0.3 | 0.005 | – | 0.0664 [0.068 coarse scan] | 0.082 | 0.096 | 0.137 | 1 | 153 |
| equal density, jittered | 1 | 0.3 | – | – | 0.066 | – | – | – | 1 | – |

- **Slopes and thresholds [corrected after review].** The slope is the difference quotient between the two largest L. At (1, 0.3) the referee's dense value at L = 240 gives 0.171. The slopes of the (1, 0.45), lone and equal-density rows use a coarse-scan value at L = 240, so they may be biased low in the same way. The thresholds in the last column use the refined values at the largest L, 4π·0.904/0.158 = 71.9, then 54.2, 62.0 and 59.9 for the next three rows. So the thresholds are ≈ 55 to 72 (finite L, extrapolated in L). At those d and realistic T, n̄ lies far beyond L = 480.
- **Cor 2.2 form [corrected after review].** At (1, 0.3) the quantity (π\* − max_{c′} min_x U)/n is 0.109, 0.148, 0.155 and 0.165 at L = 60, 120, 240 and 480, and κP/n → 0. So ε_∞ equals a 2-D continuum minimax gap of about 0.16 at (1, 0.3). This is the cleaner asymptotic statement of the bridge (review §3.3).
- **Admissible κ [corrected after review].** The κ = 0.018 runs used `--fine`. At matched line resolution the drop is non-increasing in κ. At κ = 0.018 the drops are at least those at κ = 0.15 on the same line set (0.155 against 0.145 at (1, 0.3, L = 240)).
- **Wide strip.** η₀ = 0 in these runs. Since U″ ≥ U, the true drops are at least these. The reason is that Φ̃ is the S-envelope, which B3(b) step 3 needs because G′_s carries the S-Blaschke product (round 9 §2.3). So Φ̃ does not depend on η₀, while μ and U″ increase with η₀. Drops computed at η₀ = 0 are therefore lower bounds, and crossings of S″ contain crossings of S [corrected after review].
- **RvM.** The region-count deviations are O(log T), within RvM with per-sign C_S ≈ 0.16d.
- **The 1-D model [corrected after review].** `num/r12_g1_profiles.out` gives d_free = 40.9, 36.5, 48.6, 33.7 and 32.6 at (1, 0.3), (1, 0.45), lone (0.6, 0.3), (2, 1) and (5, 2.5). These values are not thresholds. The 1-D model gives 33. The 2-D runs give ε ≈ 0.56 to 0.78 of it, about d ≳ 55 to 60 at (2, 1).
- **Provenance [corrected after review].** The stored g2 outputs come from an earlier line list. Reruns reproduce π\*, Q(c) and Q(best) exactly, but the printed line-scan subsamples differ. The equal-density entry at L = 60 has no stored output.

### 4.4 Curves

An evaluation curve that follows c − w in A, c in C and any level in B has drop O(1) in the continuum model [S]. The bridge therefore obstructs lines, and evaluation curves remain open. They need an order-s B3 on curves, which is not written.

### 4.5 Scaling

D_AC ≈ πwc(α − c)/α² for small w. So in the continuum model a bridge of depth w obstructs degree d once w ≳ 4α²/(d·c(α − c)). (D) at a depth of that order, in one window per range, rules it out [S]. This is one sufficient form of real-part input, and other forms may also defeat the bridge (§7.1) [corrected after review].

## 5. A tilted symmetric pass

### 5.1 No conformal symmetrisation [P]

Suppose φ maps S″ conformally onto a domain D carrying an anticonformal reflection R that makes the image configuration symmetric. Then φ⁻¹∘R∘φ is an anticonformal involution of S″. Making the configuration symmetric does not by itself force this involution to fix the line c. An anticonformal involution of S″ is a reflection in a geodesic [M]. To be usable in Step 4 of SP it must swap the two boundary lines. It must then fix ±∞, so its geodesic is Im = 0 and the involution is conjugation, which preserves Λ only if Λ is symmetric about 0 [corrected after review]. Green functions are conformally invariant, so nothing is gained by changing the domain.

### 5.2 Lemma 5.1 [P] (no lone zeros)

Let A := U″ − U″∘σ on B. Then:
- (a) A is harmonic on B, because the poles cancel in pairs.
- (b) A = 0 on the line c, A = β := U″(· + i(2c − α″)) on the bottom line of B, and A = −β on the top line. Hence A ≥ 0 on H⁻ and A ≤ 0 above c. [M: Poisson representation in a strip for functions of logarithmic growth.]
- (c) The height average of A at level v ∈ [2c − α, c] is 2πn·c(c − v)/α for every symmetric population, whatever the depths [P]. A check over 2000 random populations gives error 7·10⁻¹⁵ [N] `num/r12_g4_asym_formula.out`. With η₀ > 0 it reads 2πn·c(c − v)/α″ on [2c − α″, c]. The check uses η₀ = 0 [corrected after review].

### 5.3 Theorem TSP [P modulo the [M] facts of Theorem SP and Carleman's principle] [corrected after review]

The first version also used the PWB inequality u(z) ≥ ∫u dω for superharmonic u. It is not needed, since u is harmonic on R and continuous on R̄ (repair (iii) of review §3.6) [corrected after review].

*Hypotheses.*
- c ∈ (0, α), Λ σ-invariant (no lone zeros), p ∈ ℝ, ε ∈ (0, 1], t > 0 [corrected after review: t ≥ 0 in the first version, and step 2 now needs t > 0]. Put α_c := α″ + c.
- Barrier h := ε cosh(π(x − p)/4α_c)·cos(π(v − c)/4α_c). It is σ-symmetric and ≥ (ε/√2)cosh(π(x − p)/4α_c) on S″. Put u := U″ + h.
- λ ∈ [U″(p + ic) + 2ε + t, U″(p + ic) + 3ε + t], chosen by the coarea step of Theorem SP.
- λ_max := U″(p + ic) + 3ε + t, the top of that range. X := (4α_c/π)arccosh(√2λ_max/ε), M_A := sup A on H̄⁻ ∩ {\|x − p\| ≤ X}, X₁ := (2(α″ − c)/π)log(8M_A/(πε)). These no longer depend on λ, which the coarea step chooses on a rectangle defined by X (repair (i)) [corrected after review].
- **Barrier condition (B̄):** A ≤ max(0, 2t − 2ε) at every point of H̄⁻ (bottom line included) with \|x − p\| < X₁ and u ≥ U″(p + ic) + 2ε + t. This form covers every λ of the range at once (repair (ii)), and Prop 5.3 verifies it in this form. If M_A ≤ πε/8, then X₁ ≤ 0 and (B̄) is empty. Step 2 treats that case separately [corrected after review].

*Conclusion.* There is a crossing Γ of S″ with:
- U″ ≤ max(λ, sup_{L ∩ {\|x−p\|<X}} U″) on Γ,
- \|Re w − p\| ≤ X on Γ,
- length ≤ 2α″ + 2c + 6X + 4I₀/ε, and weighted length as in Theorem SP (iv), with α_c and an extra 2c/√(α″ − c).

*Proof.*
1. Let D be the component of {u < λ} ∩ B containing p + ic. Call a point of D̄ on ∂B "good" if u < λ there.
2. Suppose some line of B has no good point. Let R be the component of D ∩ σ(D) containing p + ic. It is σ-invariant and bounded, and ∂R ⊂ ∂D ∪ σ(∂D). Use u(ζ) = u(σζ) + A(ζ) and A(σζ) = −A(ζ).
   - On ∂D ∩ B, u = λ.
   - On a line of B with no good points, u ≥ λ.
   - At a bottom-line point ζ ∈ ∂R whose mirror lies on the top line, u(ζ) ≥ u(σζ) + β(ζ) ≥ λ.
   - At a point ζ ∈ σ(∂D) above c, u(ζ) = u(σζ) − A(σζ), where σζ is a barrier point below c. The defect A(σζ) is ≤ max(0, 2t − 2ε) within X₁ by (B̄), and ≤ M_A beyond [corrected after review].
   - u is harmonic on R and continuous on R̄, so u(p + ic) = ∫_{∂R} u dω, where ω is the harmonic measure of R at p + ic [corrected after review].
   - ω is σ-symmetric, so the part of ∂R above c has ω ≤ ½. The part beyond X₁ has ω ≤ (8/π)e^{−πX₁/(2(α″−c))} ≤ ε/M_A.
   - Hence U″(p + ic) + ε = u(p + ic) ≥ λ − max(0, t − ε) − ε ≥ U″(p + ic) + ε + min(t, ε). Since t > 0, that is a contradiction [corrected after review].
   - If M_A ≤ πε/8, the part of ∂R above c has ω ≤ ½ and defect ≤ M_A, so it costs at most πε/16 < ε. The same contradiction follows without (B̄) [corrected after review].
3. So D has good points q_T on the top line (which is ∂S″) and q_B on the bottom line of B. Run Step 5 of Theorem SP starting from the segment [q_B, q_T] in place of the vertical segment. This gives a crossing of B inside D̄ with the stated length bounds.
4. Append the vertical segment from q_B down through the zero-free band L. ∎

### 5.4 Price

- **Proposition 5.3 (crude) [P].** By the maximum principle, A ≤ sup β on H⁻ and U″ ≤ sup β on L, both up to o(1) from exponential tails under (N). So the drop at a contact point is ≤ sup_W β + 3ε + (κ/α)X + O(η₀ log T). In (B̄) the bound A ≤ sup β costs only sup β/2. The crude price sup β comes from the L part [corrected after review].
- **Proposition 5.4 (sharp on lattices) [P] at sketch level [corrected after review].** On the lattice of Prop 3.1(a), (B̄) holds with t = πncw/α + O((log T)^{1/2}).
  - Near the lower row, A equals twice the tilt and the log spikes cancel.
  - The side walls lie beyond X₁ once the margin is about (ε·M_A)^{1/2}.
  - So TSP gives the tilt up to o(log T), matching Prop 3.1.
- **Proposition 5.5 ((N) constants) [P], with K evaluated [N].** sup β ≤ A·K_β·log T, where K_β := Σ_k sup_{[k,k+1]} sup_{v′∈[c−½, c+½]} G″(y + i(2c − α″), iv′). Prop 9.2's pointwise price U_c − U on the line c has the analogous constant K_92. Gap O holds where A·min(K_β, K_92) < 2. Values with η₀ = 0.05 (`num/r12_g3_constants.out`):

| (α, c) | (1, .25) | (1, .5) | (2, .5) | (2, 1) | (2, 1.4) | (5, .5) | (5, 2.5) | (5, 4.4) | (10, .5) | (10, 5) | (10, 9.4) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K_β | 3.43 | 7.74 | 4.00 | 6.33 | 8.07 | 3.46 | 10.6 | 9.56 | 3.30 | 18.3 | 10.0 |
| K_92 | 2.09 | 4.72 | 2.93 | 6.66 | 10.6 | 2.17 | 13.6 | 30.4 | 1.94 | 25.2 | 62.1 |

For ζ, A ≈ 0.38: a unit window holds at most (1/2π + 0.222)log T zeros by Trudgian's count as quoted in the README [C]. So the condition K < 5.26 holds at \|c\| ≤ 0.5 for every α in the table.

**The ζ claim [corrected after review].** The claim is [N] in α. Prop O2 covers α < 4. For α ≥ 4 and c ≤ ½ there are no lone zeros, and TSP alone suffices. The referee computed the constants at η₀ = 0.01, summing over enough windows. At c = 0.5, K_β = 3.54, 3.22, 3.17 and 3.15 and K_92 = 2.16, 1.71, 1.64 and 1.61 for α = 4, 20, 50 and 200. Even c = 0.75 gives A·min K ≤ 1.29 < 2 (`referee/review_r12/mine/constants_extend2.out`). So for ζ, Prop O2 (α < 4) and TSP with Prop 5.5 close \|a − ½\| ≤ 0.5 at every α tested (4 ≤ α ≤ 200) [constants N].

Laminar (mean-density) prices per unit density: crude TSP πc(α″ − c)/α″, Prop 9.2 π(η₀ + c(1 + c/α)), true tilt πcw/α. The crude TSP value πc(α″ − c)/α″ is sup A/2, the price of the B part. The laminar mean of β, which the L part costs, is 2πc(α″ − c)/α″ [corrected after review].

### 5.5 Check [N]

`num/r12_g3_tsp_check.py` → `num/r12_g3_tsp_L60.out`, with α = 1, c = 0.3, L = 60. Across the lattice, random pairs and the step configuration, λ\* − U ≤ t_ref at all 107 points.
- Lattice: true excess 3.86, t_ref 4.66, t_crude 6.26. The tilt is 4.50, and tilt − log 2 = 3.81.
- Random pairs: true excess ≤ 0.65, t_ref 4.70.
- Step: true excess 2.61, t_ref 8.50.

The price is valid, sharp for laminar configurations and pessimistic for others.

### 5.6 Lone zeros [S]

- With lone zeros, the asymmetry function on B (taking B = (2c − α, α)) is still harmonic.
- They sit in L and replace the last step (the descent through L) by a crossing condition. The lone lattice of Prop 3.1(b) shows the Θ(n̄) cost is real.
- (N) restricted to the band [c − ½, 2c − α) bounds the average of Σ_lone sup_v G″ over a window by πα″ times the lone count. Some vertical passage through L is therefore cheap.
- **Gap:** joining the TSP endpoint q_B to that passage inside the level set.

## 6. RH-type configurations [N]

All zeros on the line c, with holes of length H = 0.5 every 2 (mean density 0.75n), at L = 60, 120, 240:
- Line c drop/n: 0.0891, 0.0914, 0.0896 at c = 0.5, and 0.032 at c = 0.3. This fails on the line c for d ≳ 105.
- Best free line: ≤ 0.0014n.
- An RH-type bridge built from holes (`num/r12_g2_three_holes.out`) gives Q(best) ≈ 0. The equalised hole rows become too sparse.

So (D) does not rescue the critical line. Free lines handled every height irregularity tested.

## 7. Inputs

### 7.1 Real-part input [corrected after review]

The bridge has drop ∝ w and survives equal densities and jitter [N]. Inputs on heights alone do not suffice for framework (L) at large d [N]. Some input on the real parts is needed. (D) at depth ≍ 1/d is one sufficient form. For example, statistical homogeneity of the real parts across windows would also defeat the bridge. The bridge is compatible with (S) and with regular or jittered heights [N]. Compatibility with other height statistics is expected but untested.

### 7.2 Proposition 7.1 [S]

**Statement.** Assume:
- (D) in window form: for every δ, each [T, 2T] contains a window W of length (log T)² in which every zero has \|β − ½\| ≤ δ;
- (S) in window form: on W, \|N(t′) − N(t) − n̄(t′ − t)\| ≤ ε log T, with ε = ε(T) tending to 0 faster than 1/log log T (step 3) [corrected after review].

Then Gap O holds at a with exponent o(1), using straight cuts on the line c.

**Window existence [corrected after review].** The pointwise form of (S) in the README, with a bad set of measure o(T), does not by itself give a window of length (log T)² free of bad points. The windows follow from round 8 §4's own form of (S), which has (log T)^A-neighbourhoods built in. For ζ that form follows from Selberg Thm 6 for every A, through round 9 §1.3's grid step (sources_SD §0, every A through 2k > A + 1). For Dirichlet L-functions it follows from Fujii (V) plus a Minkowski step, a derivation marked [D] in sources_SD, with k = 2 and A < 3, which suffices for windows of length (log T)². (D) windows follow by pigeonhole.

**Sketch.**
1. **Replace levels by c.** Moving each zero to level c costs δ·\|∂G\|. Summed with (N), this is ≤ CδA log T·log(C/r) at \|v − c\| ≥ r.
2. **Laminar profile.** Integrate g_v(x − t) = G(x − t + iv, ic) against dN = n̄dt + dE. Here g_v is even and decreasing (round 7 §3.3 [C]), so \|∫g_v dE\| ≤ 2 sup\|E\|·g_v(0) ≤ 2ε log T·log(C/\|v − c\|). This gives \|U − 2πn̄G₁(v, c)\| ≤ C(ε + δ)log T·log(C/r).
3. **Near the line [corrected after review].** (N) does not give the count used in the first version, (r + δ)A log T. (S) gives at most (2r + δ)n̄ + 2ε log T zeros within distance 2r + δ of the cut point. They add at most that count times (2 log log T + C), at a cut ≥ (log T)⁻² from all zero heights. The term ε log T·log log T is not o(log T) at fixed ε. So ε = ε(T) must tend to 0 faster than 1/log log T, which the moment bounds behind (S) allow for ζ and Dirichlet L-functions. Otherwise the cut needs an averaging or moving argument.
4. **Line value.** U(y + ic) ≥ 2πn̄G₁(c, c) − C[ρ log(1/ρ) + (ε + δ)log(1/ρ)]A log T.
5. **Cut.** The tent G₁(·, c) peaks at c. At a contact point in W (Prop 3.7 started inside W [C]), with η₀ → 0, the drop is o(log T).

**Gaps [corrected after review].**
- Writing the estimates out uniformly, and moving the contact point off zero heights.
- The count of step 3, which needs ε = ε(T) ≪ 1/log log T or an averaging argument for the cut.
- Using the TSP crossing would avoid the move. It needs a localised TSP, because lone zeros outside W break its global hypothesis. A localised version looks feasible (A is harmonic on R), and it is not written.

Taking (D) at one fixed small depth δ₀ instead leaves a drop of about C(α, c)·A·δ₀ log(1/δ₀) log T [S, C not evaluated].

### 7.3 Known sources

| family | (S) | (D) |
|---|---|---|
| ζ | Selberg Thm 6 [C] | Selberg Thm 1, Montgomery [C] |
| Dirichlet | Fujii (V), secondary [C] | Montgomery Thm 1 [C] |
| Hecke, degree 2 | no source | every δ, zero-density note (review: holds) [C] |
| Hecke, degree n ≥ 3 | no source | only δ > ½ − 1/n [C] |

Pair correlation (Montgomery) is known only under RH [M], so it is unusable here.

### 7.4 (D) alone

Open. It removes the off-line obstructions. On the critical line, holes still cost Θ(n̄) (§6). Free lines removed every height-only obstruction tested, but there is no proof.

## 8. Effect on the status table

- **U6, a ≠ ½.**
  - Obstructed from (Z1), (Z2), (N) and RvM for d > 4π/E\* on the critical line [P].
  - Obstructed with free lines above thresholds ≈ 55 to 72 (finite L, extrapolated) [N], and also under (S) for d ≳ 150 [N] [corrected after review].
  - Closable for every d given (S) + (D) [S], subject to the step-3 gap [corrected after review]. That covers ζ and, through the secondary (S) source, Dirichlet L-functions.
- **Low degree [corrected after review].** None of the obstructions constructed here applies for d ≤ 8 (line c) or d ≲ 50 (free lines). O2, Prop 9.2 and TSP give partial bands. For ζ, Prop O2 (α < 4) and TSP with Prop 5.5 close \|a − ½\| ≤ 0.5 at every α tested (4 ≤ α ≤ 200) [constants N].
- **Edge case.** Prop B5 is unchanged.
- **Curves.** The evaluation-curve route would need B3 at order s on Lipschitz curves.

## 9. Files (all in `num/`, prefix `r12_`, except this note)

| file | content |
|---|---|
| `num/r12_g1_profiles.py` → `num/r12_g1_profiles.out` | E\*, thresholds and continuum bridge values |
| `num/r12_gpot.py` | potential, envelope and bottleneck routines (formula as in round 10's `num/r10_pot.py`), line scan, row builder |
| `num/r12_g2_obstruct.py` | the 2-D configurations (pairs, lone, holes, three, three_lone, three_eq, three_holes, `_jit`, `--fine`) |
| `num/r12_g2_lattice.out` | Prop 3.1 check |
| `num/r12_g2_L60.out`, `num/r12_g2_runA.out` … `num/r12_g2_runG.out`, `num/r12_g2_three_holes.out` | raw run outputs |
| `num/r12_g2_summary.out` | all bridge and hole results in one table |
| `num/r12_g3_tsp_check.py` → `num/r12_g3_tsp_L60.out` | the TSP check |
| `num/r12_g3_constants.py` → `num/r12_g3_constants.out` | K_β and K_92 |
| `num/r12_g4_asym_formula.py` → `num/r12_g4_asym_formula.out` | Lemma 5.1(c) |

The referee's re-runs of these scripts are in `referee/review_r12/run/`, and the referee's own checks are in `referee/review_r12/mine/` (review §6).

Caveats on the numerics: the strip is S″ = S (η₀ = 0), as in round 10. The bottleneck is computed on a grid. κ = 0.15, with κ = 0.018 checked. All drops are linear in n across L = 60 to 480. One referee instance has since checked the numerics, and its reruns reproduce π\*, Q(c) and Q(best). The stored g2 outputs come from an earlier line list, so their printed line-scan subsamples differ from a rerun [corrected after review].
