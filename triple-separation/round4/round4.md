# #7406, α = 0, s = 3: round 4, uniform hiding at s = 3

**Inputs read:**
- `round3/round3.md` and `round3/review_round3.md` in full, including the "Second round" section;
- `round2.md` §0, §2 and §2.4, with the scripts `s3_screens3.py` and `research_7406_mid/mpconf.py`, and their outputs;
- `bluesky/shed/notebook.md` E4 and E7, with `bs16_jac.py`, `bs16_phi.py` and their outputs;
- round 3's `certify_grid.out`.

**Rules kept.**
- No file of rounds 1–3, of the shed or of any checkout was modified. No repository was opened, and no git command was run.
- Nothing was fetched, and nothing from any recent proof or formalisation of RH, GRH or ERH was read or used.
- Every run used `nice -n 10` and `timeout`, with at most two processes, each under 30 minutes. [revised after review] Two runs did not. The driver `run_all.sh` ran `branch2.py` and `even_eq.py` with neither (review_round4 F4 item 4). Each takes seconds. The driver now runs both under `nice -n 10` and `timeout`.
- All new files are in `round4/`.

**Markers.**
- **[P]** proved on paper here.
- **[P+C]** proved, with a finite list of inequalities checked in ball arithmetic (python-flint 0.9.0 `arb`), listed in §3.4 and §4.3.
- **[N]** numerical, not part of any proof. Most of these numbers are nevertheless **ball enclosures**: rigorous for the stated finite configuration, given the kernel series of §1.1.
- **[S]** sketch.
- **[M]** from memory, not checked here.

**Revision.** [revised after review] This version applies the corrections of the referee report `review_round4.md` (its failures F1 to F4) and adds its unclear points U1 to U4 as open points. Each changed passage is marked [revised after review]. No [P] or [P+C] conclusion changed, and no output was regenerated. "review_round4 F1" and so on name the referee's items. The claims F1 and F2 of the table below are this round's own findings.

## 0. Results

| # | claim | status |
|---|---|---|
| R | The E4 observations are reproduced with independent code: my own kernel series, my own Φ, ball arithmetic. Φ-locality at R₀ = 10³ matches to all printed digits, and the tuning-Jacobian coupling matches at R₀ = 30, 10², 10³ and 10⁵ (extended to 10⁸) | **[N]** (§1) |
| F1 | **The tinker's "locality at rate R₀^{−1/2}" is not an R₀-law.** The measured per-level rate is c(R₀)², where c(R₀) is the per-level transfer factor of the **even (value/quadrupole) sector**. c = 0.059, 0.185, 0.315, 0.447, 0.845 and 1.37 at R₀ = 10², 10³, 10⁴, 10⁵, 10⁸ and 10¹². This fits c ≈ 0.0576·ln(R₀/43). c² ≈ R₀^{−1/2} holds only near R₀ = 10³ | **[N]** (§2) |
| F2 | **Uniform-in-depth hiding fails for the s = 3 family of round 2** (one tuned μ per level, ν = 4), and for its untuned version (μ = μ_∞ at every level), once R₀ > R_crit, with 10⁹ < R_crit < 10¹⁰ (fit 1.5·10⁹). The triple's **middle** zero has Φ growing by a factor c(R₀) per level: 15.9, 26.9, 40.1, 57.1, 79.7, 110.1, 151.4 for L = 1, …, 7 at R₀ = 10¹² (ball enclosures; the tuned family gives the same values to 4 digits). Extrapolated, it overtakes the bump R₀/(2.6 ln R₀) at L ≈ 65. So "max Φ ≤ C·R₀/log R₀ uniformly in L, with C independent of R₀" is false for this family, and the tinker's route cannot give Theorem B, which needs R₀ → ∞. [revised after review] The referee confirms this with independent code and finds it stronger than stated. At R₀ = 10¹² the middle zero's Φ keeps growing by 1.3672 per level up to L = 20, where it is 8884.62. Direct 18-level profiles give c(10⁹) = 0.9725 and c(10¹⁰) = 1.1041. So 10⁹ < R_crit < 10¹⁰ is measured directly, and R_crit ≈ 1.6·10⁹ (review_round4 §0, §3.3) | **[N]** (§2) |
| W | Where it fails: the round-2 family screens only the dipole (odd channel). The value channel (even) is left unscreened, and the exact energy identity (4.1) couples cumulative value and quadrupole with weight log R₀ | identity **[P]** (§4.1); mechanism **[S]** |
| S1 | **The s = 3 one-level structure.** The level map in "port" form is x′ = (I − Y)(I − mX)⁻¹x, with Y and X computed from the level alone. In the dipole channel, a Sherman–Morrison invariance gives the transmission (1 − q)/(1 + c_d p) + O(d² log 1/d). Here q and p are scale-free: they do not depend on R₀, on the scale d or on the inner cluster. So the s = 3 dipole screen is **one R₀-independent equation, q(μ, ν) = 1**, and no per-level tuning is needed. This corrects round 3 §6 item 2 [revised after review] for the dipole entry (I − Ŷ)₁₁ only (review_round4 F3). At s = 3 the value channel has an O(1) transfer per level, and e = 0 (§4) removes its dependence on log R₀. Also, (1 − q)/(1 + c_dp) is the level factor 1 − Y₁₁. The full one-level transmission also carries the inner factor 1/(1 − m₁₁X₁₁) of (3.2) (§3.3, consequence 3) | **[P]** for the dipole-truncated model (Lemmas 3.1–3.3); the kernel expansion is [M] + [N]-checked; the multipole corrections are [S] |
| C1 | μ_∞(ν = 4) = 2.98935876073925765298593490…, unique in a box of radius 10⁻³⁰. Numerically it is the R₀ → ∞ limit of the tuned interior μ_k of round 2 (§3.5, [N]) | **[P+C]** (§3.4) |
| S2 | **The s = 3 perfect screen (value and dipole)**: the system {q(μ, ν) = 1, e(μ, ν) = 0}. Here e = wᵀ(Γ₂ᵉ)⁻¹1 is the β → 2 limit of round 3's value equation Ŷ₀₀ = 1. Root on round 3's branch: **(μ\*, ν\*) = (1.44777129516704947243…, 6.71109741781024871623…)**; a second root is (4.63546793627780570342…, same ν\*). Both are certified with nonsingular Jacobian, together with positivity of the odd and even CPD-2 forms | roots **[P+C]** (§4.3); "e = 0 is the right condition" is **[S]** (formal β → 2 limit) + **[N]** |
| A | **Uniform hiding at s = 3 for the perfect screen.** At (μ\*, ν\*), with no tuning: max Φ and every level's Φ are constant in L to 9 digits. Values: R₀ = 10³ (L = 4–7): 51.6426747; R₀ = 10¹² (L = 4–7): 1.32168556·10¹⁰; R₀ = 10³⁰ (L = 5–8; h ≈ 10⁻²⁴¹ at L = 8): 5.31285658·10²⁷. The triple's Φ ≈ R₀/(2.7 ln R₀); the middle zero is 3.65, 14.4 and 36.0. The even transfer becomes R₀-independent, about 0.03 per level. [revised after review] The screen strings used support this only for R₀ ≲ 10³² (§5, review_round4 U4) | **[N]** (§5). **Not proved** |
| K | The Kantorovich argument asked for is not needed: the perfect screen requires no tuning. For the round-2 tuned system the Jacobian is diagonally dominant (inward coupling ≈ 20 ln R₀/R₀², outward 1.3/R₀²), so Kantorovich should give existence for every L; the Lipschitz constant was not computed. But the tuning acts only in the odd sector, so it cannot repair F2 | **[S]** (§7) |
| B | **Theorem B at s = 3, reduced** to a fixed-depth hypothesis (FD): for each L, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and D ≤ D_L, with a independent of L. The reduction takes R₀ = T_m^{K′} and lets L_m → ∞ slowly. Uniform-in-L hiding is not needed. FD holds numerically for both families (for ν = 4 the even sector costs only c(R₀)^L = (log R₀)^{O(L)}). FD is **not proved**; a proof plan is given. [revised after review] The referee finds that the plan understates steps 3 and 5. Steps 3 and 4 are one problem, the even chain (§6.3, review_round4 U1, U2) | reduction **[P]** given FD and the cited round-2/3 [P] items (§6); FD **[N]** + **[S]** |
| T | 2 < s < 3, as a continuum: not attempted. The locality idea adds nothing there, since round 3 is already uniform in L at each certified s. The E7 two-scale lead is recorded. New consistency check: round 3's certified screens at s = 2.85, 2.90 and 2.95 extrapolate to (1.4482, 6.717) at s = 3, against the certified (1.44777, 6.71110) | **[S]**, **[N]** (§8) |

**Bottom line.**
- The requested statement, uniform hiding at s = 3 for the round-2 family as R₀ → ∞, is **false numerically**. It fails in the unscreened even channel.
- The correct s = 3 object is the **two-parameter perfect screen (μ\*, ν\*)**, the s → 3⁻ continuation of round 3's screen. It is certified, and for it uniform hiding holds numerically up to R₀ = 10³⁰.
- Theorem B at s = 3 is proved **given FD**, a fixed-depth statement much weaker than uniform hiding. FD itself is still [N].

---

## 1. Reproduction of E4 [N]

### 1.1 Code

- `kser.py`: k_{3/2} = 2|x|K₁, k_{5/2} = (2/3)x²K₂ and k_{7/2} = (2/15)|x|³K₃.
  - Computed by the series DLMF 10.31.1 **[M]**, with a geometric tail bound, in `arb`.
  - `check_kernel.out`: the series agrees with the Lean subordination integral (`besselKernel_eq_integral_heatKernel`, by mpmath quadrature) to ≤ 1.6·10⁻³³ relative, at x ∈ [10⁻⁴, 2.5] and σ = 3/2, 5/2, 7/2. **[N]**
  - It also agrees with arb's `bessel_k` to ≤ 6.3·10⁻¹⁷⁷ at x ∈ {10⁻⁶, 0.1, 1.7, 3.9} (session check, not saved). The series is used for |x| ≤ 4 and `bessel_k` beyond.
- `s3lib.py`: configurations, Gram matrices, Φ² = 4σ²cᵀ(K_{5/2} − K_{7/2})c − uᵀGu (the formula of round 2 / `mpconf`, re-derived by the round-3 referee), and the round-2 tuning equations re-implemented from `s3_screens3.py`.
- Every Gram solve and Φ is a ball enclosure.
- Kernel expansion used below **[M, N-checked]**: k(x) = 2 + x² log|x| + κx² + ρ(x), with κ = γ_E − ½ − log 2 and ρ(x) ≈ −x⁴ log(1/|x|)/8. `check_kernel.out` gives ρ/(x⁴ log(1/x)) between −0.137 and −0.268 for x ≤ 0.3.

### 1.2 Φ-locality (`repro_E4_phi_1e3.out`, `locality_scan.out`)

- `solve_r2.py 1e3 2 6 fixed` reproduces `bs16_phi_1e3.out`:
  - level maxima 55.645889, 19.168055, …, 19.157655, 4.7177488;
  - relative changes 1.79·10⁻¹⁰, 9.49·10⁻⁸, 2.79·10⁻⁶, 8.22·10⁻⁵, 2.42·10⁻³, 0.984;
  - μ = 2.98936195, 2.98928153, …, 2.99115297.

  All agree with E4 to the printed digits.
- Per-level ratio of the interior changes at other R₀:

| R₀ | 30 | 10² | 10³ | 10⁴ | 10⁵ |
|---|---|---|---|---|---|
| ratio per level | irregular | 1/285 | 1/29.5 | 1/10 | 1/4.7–1/5.4 |
| R₀^{−1/2} | 0.18 | 0.1 | 0.032 | 0.01 | 0.0032 |
| c(R₀)² (§2) | n/a | 3.5·10⁻³ | 0.034 | 0.099 | 0.20 |

The rate **slows down** as R₀ grows. The E4 reading "≈ R₀^{1/2} per level" fits at R₀ = 10³ only.

### 1.3 Tuning Jacobian (`jac_check.py` → `jac_check.out`)

| R₀ | 30 | 10² | 10³ | 10⁵ | 10⁸ (new) |
|---|---|---|---|---|---|
| \|J_{k,k−1}/J_kk\| | 0.155 | 8.2·10⁻³ | 1.3·10⁻⁴ | 2.4·10⁻⁸ | 4.1·10⁻¹⁴ |
| ×R₀²/ln R₀ | 40.5 | 17.9 | 18.8 | 21.1 | 22.5 |
| \|J_{k,k+1}/J_kk\| | 1.8·10⁻⁴ | 1.33·10⁻⁵ | 1.3·10⁻⁷ | 1.3·10⁻¹¹ | 1.3·10⁻¹⁷ |

The E4 Jacobian numbers are correct. The inward coupling is ≈ 20 ln R₀/R₀², and the outward coupling is ≈ 1.3/R₀² (new). §3.5 explains why the tuning is this local.

## 2. The even-sector obstruction [N]

### 2.1 Lift profiles (`profile.py` → `profiles_nu4.out`)

For a zero ζ, put H_a := Σ_{i∈level a}|c_i(ζ)|t_i². This is the per-level part of the coefficient sum that controls Φ through Lemma 4.5 of round 3.

Take the triple's end zero, split into its even part E and odd part O, in the round-2 family (top 0.05):

| R₀ | odd H_a, a = 1, 2, 3, 4, 5 | even H_a: ratio per level |
|---|---|---|
| 10³ | 198, 9.9·10⁻³, 2.0·10⁻³, 3·10⁻⁷, 2·10⁻⁸ | 0.185 |
| 10⁵ | 1.21·10⁴, 6.1·10⁻³, 6.3·10⁻², 9.4·10⁻⁸, 3.3·10⁻⁷ | 0.447 |
| 10⁸ | 7.62·10⁶, 3.8·10⁻³, 23.2, 3.5·10⁻⁸, 7.1·10⁻⁵ | 0.845 |
| 10¹² | 5.10·10¹⁰, 2.6·10⁻³, 9.97·10⁴, 1.5·10⁻⁸, 0.195 | **1.37** |

What the profiles show:
- **Odd sector.**
  - The bump at the first outer level is ≈ R₀/log R₀.
  - Two levels later it is multiplied by a factor H_{k+3}/H_{k+1} = 1.0·10⁻⁵, 6.9·10⁻⁶, 5.2·10⁻⁶, 3.0·10⁻⁶ and 1.96·10⁻⁶ at R₀ = 10³, 10⁴, 10⁵, 10⁸ and 10¹² (≈ 5.5·10⁻⁵/ln R₀).
  - This factor is the O(1) coupling of round 3 §6 item 3. It is small and decreases with R₀.
  - **The odd sector is uniformly contracting.**
- **Even sector.**
  - H decays, or grows, by a constant factor c(R₀) per level outward.
  - The values are c = 0.0594 (10²), 0.185 (10³), 0.315 (10⁴), 0.447 (10⁵), 0.845 (10⁸) and 1.37 (10¹²), constant across levels to 3 digits.
  - From 10³ on they fit **c(R₀) ≈ 0.0576·(ln R₀ − 3.77)**, which gives 0.181, 0.313, 0.446, 0.844 and 1.374.
  - c = 1 at ln R₀ ≈ 21.1, i.e. **R_crit ≈ 1.5·10⁹**.
  - [revised after review] The referee measured c directly from 18-level profiles of the middle zero (`review/deep_*.out`). It is 0.8410, 0.9725, 1.1041 and 1.3672 at R₀ = 10⁸, 10⁹, 10¹⁰ and 10¹². Log-linear interpolation between 10⁹ and 10¹⁰ gives **R_crit ≈ 1.6·10⁹**, with no fit. The law c ≈ 0.0571(ln R₀ − 3.69) holds to 3 digits on [10⁸, 10¹²] and to 0.1% up to R₀ = 10⁵⁰ (review_round4 §3.3).
- The E4 rate is c²: (0.0594)² = 1/283, (0.185)² = 1/29.2, (0.315)² = 0.099 and (0.447)² = 0.20. The observed rates are 1/285, 1/29.5, 0.1 and 0.19–0.21.
  - The reason: a change of the outer boundary reaches a level at distance d through the even sector, both on the way in and on the way out (Φ² is quadratic in the lift).

### 2.2 Direct check on Φ (`even_mode.py` → `even_mode_*.out`)

The test zero is the triple's middle zero, whose lift is purely even. It uses the untuned family "inf", with μ_∞ at every level and ν = 4, and the round-2 tuned family "r2". Top-down, with the outer edge at 0.05:

| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| R₀ = 10¹², inf | 15.920395 | 26.949106 | 40.125209 | 57.114367 | 79.687622 | 110.10242 | 151.36960 |
| R₀ = 10¹², r2 | 15.921261 | 26.950071 | 40.126420 | 57.115958 | 79.689754 | 110.10530 | n/a |
| R₀ = 10¹⁰, inf | 13.266 | 19.744 | 25.505 | 31.116 | 36.818 | 42.751 | 49.022 |
| R₀ = 10⁹, inf | 11.939 | 16.638 | 20.094 | 22.888 | 25.248 | 27.293 | 29.094 |

- The ball radii are ≤ 5·10⁻⁶. So these are **rigorous enclosures** for those configurations, given the kernel series.
- The increment ratios are:
  - 1.19, 1.29, 1.33, 1.35, 1.36 at R₀ = 10¹², tending to c = 1.37;
  - 0.89, 0.97, 1.02, 1.04, 1.06 at 10¹⁰ (predicted c = 1.11);
  - 0.74, 0.81, 0.85, 0.87, 0.88 at 10⁹ (predicted c = 0.98).
- So 10⁹ < R_crit < 10¹⁰.
  - [revised after review] The referee confirmed both ends at depth L = 20 with independent code (arb's `bessel_k` and a different formula for Φ). The per-level ratio is 0.9725 at 10⁹ and 1.1041 at 10¹⁰, constant over 18 levels. At R₀ = 10¹² the middle zero's Φ continues as 207.563387, 284.227622 and 388.924112 at L = 8, 9 and 10, and reaches 8884.624928 at L = 20, while max Φ stays 1.429450784·10¹⁰ for every L ≤ 20 (review_round4 §3.3).
  - Below R_crit hiding is uniform in L numerically, but the constant degenerates as R₀ ↑ R_crit. At 10⁹ the middle zero's Φ is still rising at L = 20 (review_round4 §3.3).
- The scaled level values d_a²V(c_a) of the middle zero's lift alternate in sign with ratio −c (`even_mode_1e12_inf.out`).
- The maximum of Φ (the triple ends, 1.4294508·10¹⁰) does not move. The growth is in the middle zero.
  - Extrapolated, 151·1.37^{L−7} passes 1.43·10¹⁰ at L ≈ 65.
  - This is an **[N] extrapolation** of a clean geometric law. No run reaches L = 65. [revised after review] From the referee's value at L = 20 the crossover is L ≈ 65.7. Claim F2 does not need the crossover. At fixed R₀ > R_crit the middle zero's Φ is unbounded in L, and that alone refutes uniform hiding at that R₀ (review_round4 §3.3).
- The round-2 data already showed the effect: Φ(middle) = 27 → 40.1 at R₀ = 10¹² for L = 2 → 3 (`round2/s3_screens3_R1e12.out`). It was not remarked on.

**Consequence.** Theorem B at s = 3 needs R₀ = T^{K′} → ∞ (§6). For the round-2 family, no R₀-uniform bound max Φ ≤ C R₀/log R₀ holds for all L (numerically). So the route "certified bulk + locality at rate R₀^{−1/2} + Kantorovich" fails as stated: the locality it needs does not exist in the even sector at large R₀.

## 3. The one-level structure at s = 3

### 3.1 Port form of the level identity [P]

**Lemma 3.1.** [revised after review] Take the setting of round 3 Lemma 2.1: I a finite cluster, S a level with |w| ≥ 4 max_{t∈I}|t| for every w ∈ S, as in round 3, and T, Q, m as there. Put X := QᵀG_S⁻¹Q and Y := TᵀG_S⁻¹Q. These are computed **from the level alone**. Then for every inner zero ζ,

> M′(ζ) = (I − Y)(I − mX)⁻¹M(ζ),  with (I − mX)⁻¹ := I + mQᵀΣ⁻¹Q, Σ = G_S − QmQᵀ.  (3.1)

*Proof.* This is round 3 (2.2) with the point model taken empty: m_pt := 0, so R_pt = T, Σ_pt = G_S and δm = m. That proof uses only block inversion and push-through, Σ⁻¹Q = G_S⁻¹Q(I − mX)⁻¹. It needs Σ_pt = G_S invertible, which holds because G_S is a Gram matrix of distinct points. [revised after review] All products are finite sums of absolutely convergent series, by round 3 Lemma K2 in its Cauchy form |q_b(ξ)| ≤ k(0)(2/|ξ|)^b. Here q_b(ξ) := (−1)^b k^{(b)}(ξ)/b! is the b-th coefficient of the expansion k(ξ − t) = Σ_b q_b(ξ)t^b. The Cauchy form holds at σ = 3/2, because |k(z)| ≤ k(0) on the sector Ω = {|arg z| < π/4} of round 3 §1.2, where |e^{−z²/4r}| ≤ 1. With |w| ≥ 4 max|t| the series has ratio ≤ ½. ∎

[revised after review] Two corrections from review_round4 F1. The hypothesis was "|t| ≤ |w|/2". At |t| = |ξ|/2 the Cauchy majorant has ratio 1 and gives no convergence, so the hypothesis is now that of round 3 Lemma 2.1. The proof said that K2 "holds verbatim at σ = 3/2". Its quantitative form does not, since its constants A and C_ρ come from round 3 Lemma K1, where A has a pole and C_ρ contains 1/(1 − α) at α = σ − ½ = 1. Only the Cauchy form above is used. In the construction the ratio of scales is R₀/ν ≥ 4, so nothing downstream changes.

By parity, (3.1) splits into an even block and an odd block. In the **dipole truncation** (odd moments of order ≥ 3 dropped) it is the scalar identity

> M′₁ = (1 − Y₁₁)/(1 − m₁₁X₁₁) · M₁.  (3.2)

So the inner cluster enters only through the positive factor 1/(1 − m₁₁X₁₁), which equals det G_S/det Σ restricted to the odd dipole block. Whether the dipole is cancelled depends on the level alone.

### 3.2 Sherman–Morrison invariance [P]

**Lemma 3.2.** Let K be symmetric invertible, X, b ∈ ℝⁿ, c ∈ ℝ, q := XᵀK⁻¹b and p := XᵀK⁻¹X, with 1 + cp ≠ 0. Then

> 1 − Xᵀ(K + cXXᵀ)⁻¹(b + cX) = (1 − q)/(1 + cp).

*Proof.* (K + cXXᵀ)⁻¹ = K⁻¹ − cK⁻¹XXᵀK⁻¹/(1 + cp), so Xᵀ(K + cXXᵀ)⁻¹ = XᵀK⁻¹/(1 + cp). Hence Xᵀ(K + cXXᵀ)⁻¹(b + cX) = (q + cp)/(1 + cp). ∎

### 3.3 The homogeneous odd level data, and the screen equation

**Lemma 3.3.** For X, Y > 0 and 0 < d ≤ d₁:

> k(d(X−Y)) − k(d(X+Y)) = d²[Γ_o(X,Y) + c_d XY] + O(d⁴ log 1/d),  −2k′(dX) = d[b₀(X) + c_d X] + O(d³ log 1/d),

where:
- c_d := 4(log(1/d) − κ);
- Γ_o(X,Y) := (X−Y)² log|X−Y| − (X+Y)² log(X+Y), with Γ_o(X,X) := −(2X)² log(2X);
- b₀(X) := −4X log X − 2X.

*Proof.* Insert the expansion of §1.1. The x² log|x| and κx² terms give the displayed main terms exactly; for example (X+Y)² − (X−Y)² = 4XY multiplies log d and κ. The remainder ρ gives the O-terms. **[P]** given the expansion, which is **[M]** (DLMF series) and **[N]**-checked against the Lean integral. ∎

Now take the odd pair functionals p_X := (δ_{dX} − δ_{−dX})/2 on the level points ±dX (X ∈ {1, μ, ν}). Then:
- G_S = (d²/2)(Γ_o + c_d XXᵀ);
- the dipole far-field column is Q = (d/2)(b₀ + c_d X);
- the dipole moments are T = dX.

So Y₁₁ = Xᵀ(Γ_o + c_dXXᵀ)⁻¹(b₀ + c_dX), up to the remainders. Lemma 3.2 then gives:

> **1 − Y₁₁(d) = (1 − q)/(1 + c_d p) + O(d² log 1/d),  q := XᵀΓ_o⁻¹b₀,  p := XᵀΓ_o⁻¹X,**  (3.3)

provided det Γ_o ≠ 0 and 1 + c_dp ≠ 0. Both hold by (D2) below, since p < 0 and c_d > −1/p once log(1/d) > κ − 1/(4p).

**Consequences** [P, in the dipole truncation]:
1. **The perfect dipole screen at s = 3 is the single equation q(μ, ν) = 1.**
   - It does not depend on the scale d, on R₀ or on the inner cluster's compliance m₁₁.
   - It is the analogue of round 3's Ŷ^{hom}₁₁ = 1.
   - The log(1/d) of the s = 3 kernel enters only through the rank-one term c_d XXᵀ in the direction of the dipole functional, and Lemma 3.2 removes it.
2. **This corrects round 3 §6 item 2**, which said the screen defect becomes O(1/log(1/d)) at s = 3. That came from the value-only point model. In the port form the defect is O(d² log 1/d).
   - [revised after review] The correction holds for the dipole entry (I − Ŷ)₁₁ only (review_round4 F3). In the odd block the point model of round 3 and the port model coincide, because Q m_pt has only a column of order 0, which is even. So (I − Ŷ)₁₁ of round 3 equals 1 − Y₁₁ here, and at q = 1 it is O(d² log 1/d). The referee gets O(d²) from the Sherman–Morrison form of the error.
   - The correction does not apply to the value entry (I − Ŷ)₀₀. At s = 3 the value channel has an O(1) transfer per level, about 0.0317 at the perfect screen of §4 for every R₀ from 10⁴ to 10³⁰. The equation e = 0 of §4.2 removes its dependence on ℓ := log R₀. It does not make it tend to 0.
3. [revised after review] An untuned screen with q ≠ 1 transmits

   > (1 − q)/((1 + c_dp)(1 − m₁₁X₁₁)) ≈ (q − 1)/(4|p|ℓ),

   which is small by log R₀ only. The next level amplifies the dipole by R₀, so a logarithm is not enough. This is why q = 1 is needed.
   - The earlier text gave (1 − q)/(1 + c_dp) ≈ (1 − q)/(4|p| log(1/d)). That is the level factor 1 − Y₁₁ alone. Formula (3.2) multiplies it by the inner factor 1/(1 − m₁₁X₁₁) (review_round4 F2).
   - In the dipole truncation, for q near 1, X₁₁ ≈ ½(b₀ᵀΓ_o⁻¹b₀ + c_d), exact at q = 1, and m₁₁ ≈ 2/c_in for an inner cluster of scale d_in, with c_in := 4(log(1/d_in) − κ). So 1/(1 − m₁₁X₁₁) ≈ (log(1/d_in) − κ)/ℓ. This factor grows with depth as 1 + c_dp does, the two cancel, and the net transmission does not depend on the absolute depth.
   - [N] (`review/onelevel_transmission.out`, the referee's run). One untuned level around the triple, μ = μ_∞ + 10⁻⁴, ν = 4. M₁′/M₁ is the ratio of the triple's dipole moment after and before the level.

     | R₀, h | measured M₁′/M₁ | earlier formula (1 − Y₁₁ alone) | with the inner factor |
     |---|---|---|---|
     | 10⁶, 10⁻²⁰ | 6.55·10⁻⁸ | 1.98·10⁻⁸ | 6.67·10⁻⁸ |
     | 10⁶, 10⁻⁶⁰ | 4.87·10⁻⁸ | 4.94·10⁻⁹ | 4.96·10⁻⁸ |
     | 10⁶, 10⁻¹²⁰ | 4.57·10⁻⁸ | 2.32·10⁻⁹ | 4.66·10⁻⁸ |
     | 10¹², 10⁻¹²⁰ | 2.44·10⁻⁸ | 2.45·10⁻⁹ | 2.46·10⁻⁸ |

   - The conclusion is unchanged, and in fact stronger.
4. The neglected octupole terms are O((νd_{in}/d)²) relative, by round 3 K2. This produces the O(1) two-level factor of §2.1 (≈ 5.5·10⁻⁵/ln R₀). Bounding it rigorously is **[S]**: it is round 3 Lemma 4.2 with β = 2 and the new defect.

### 3.4 Computer-checked inputs, dipole screen [P+C] (`certify_s3.py` → `certify_s3.out`)

The script uses ball arithmetic at 400 bits; ν = 4 and ν = 667/100 are exact rationals; the box is B = c ± 10⁻³⁰ around a 60-digit centre; derivatives are forward-mode dual numbers evaluated on the whole box.

| check | ν = 4 | ν = 6.67 |
|---|---|---|
| (D1) Krawczyk for q(·, ν) − 1 on B: \|K − c\| | 4.2·10⁻⁵⁵ **PASS** | 2.9·10⁻⁵⁵ **PASS** |
| root μ | 2.98935876073925765298593490351… | 4.60979717634608261019656065553… |
| (D2) det Γ_o on B; q′; p | −1389.17; 0.0028015; −0.11551 | −26506.8; 0.0010078; −0.093653 |
| (D3) Γ_o positive definite on X^⊥ (minors) | 26.68, 160.46 **PASS** | 98.40, 2482.4 **PASS** |
| (D4) 1 < μ < ν | **PASS** | **PASS** |

- (D1) gives exactly one zero in B, by Krawczyk's theorem **[M]**.
- From (D2) and (D3): Γ_o has exactly one negative eigenvalue. Hence Γ_o + cXXᵀ is positive definite iff 1 + cp < 0, i.e. iff c > −1/p = 8.66 (at ν = 4). This is the level Gram's positivity at small d, now with an explicit threshold.

### 3.5 Why the round-2 tuning is local [S] + [N]

[revised after review] This section was labelled [P + N]. The identification of the round-2 tuning equations with q = 1 is a leading-order argument, so the section is [S] + [N] (review_round4 F4 item 5).

- The round-2 equations require the partial dipole of an anchor's odd lift to vanish. By (3.2)–(3.3), at leading order this is q = 1.
- The interior tuned μ_k therefore converge to μ_∞ as R₀ → ∞:
  - observed 2.9849547 (10²), 2.98928134 (10³), 2.98935875 (10⁵), 2.989358761 (10⁸ and 10¹²);
  - certified μ_∞ = 2.989358760739…
- The deviation is ≈ −10 ln R₀/R₀² (−4.4·10⁻³ at R₀ = 10², −7.7·10⁻⁵ at 10³). It comes from the octupole terms, which also produce the 20 ln R₀/R₀² Jacobian coupling of §1.3.
- **So no tuning is needed.** The fixed screen (μ_∞, 4) behaves like the tuned family: max Φ 1.42945·10¹⁰ against 1.429·10¹⁰ at R₀ = 10¹² (`fix_family_4.out`, `even_mode_1e12_inf.out`).

## 4. The value channel, and the perfect screen

### 4.1 An exact energy identity [P]

Let k_hom(x) := k(0) + x² log|x| + κx². Take any configuration whose points are grouped into levels n = 0, …, L at scales d_n with d_{n+1}/d_n = R₀, and any real coefficients c_p. Put:
- 𝒱_n, 𝔐_n, 𝒬_n := the cumulative value Σc_p, dipole Σc_pt_p and quadrupole Σc_pt_p², over all points in levels ≤ n;
- ℓ := log R₀;
- ℒ_pq := log(|t_p − t_q|/d_{max(n(p), n(q))}), with 0·log 0 := 0.

Then

> Σ_{p,q}c_pc_q k_hom(t_p − t_q) = k(0)𝒱_L² + (κ + log d_L)(2𝒱_L𝒬_L − 2𝔐_L²) + **2ℓ Σ_{n<L}(𝔐_n² − 𝒱_n𝒬_n)** + Σ_{p,q}c_pc_q(t_p − t_q)²ℒ_pq.  (4.1)

*Proof.*
1. Split log|t_p − t_q| = log d_{max(n(p),n(q))} + ℒ_pq.
2. Use Σ_{p,q∈A}c_pc_q(t_p − t_q)² = 2V_AQ_A − 2M_A² for any set A.
3. Group pairs by n = max(n(p), n(q)). The pairs with max = n contribute (2𝒱_n𝒬_n − 2𝔐_n²) − (2𝒱_{n−1}𝒬_{n−1} − 2𝔐_{n−1}²).
4. Sum by parts in n. ∎

Reading of (4.1), with the absolute scales log d appearing only at the top:
- The **odd chain** +2ℓΣ𝔐_n² is positive. It penalises every unscreened cumulative dipole by log R₀. This is why each level must cancel the dipole, and why the dipole screen equation is scale-free (§3.3).
- The **even chain** −2ℓΣ𝒱_n𝒬_n is **indefinite**. It couples cumulative value and cumulative quadrupole with weight log R₀.
  - A level that cancels the dipole but leaves the value-to-quadrupole response nonzero transmits even data with a factor linear in ℓ.
  - This is the observed c(R₀) ≈ 0.0576(ln R₀ − 3.77). That this chain is the cause is **[S]**: consistent with §2 and §4.4, not derived.

### 4.2 The even screen equation [S + N]

Round 3's value equation is Ŷ^{hom}₀₀ = r₀ᵀΓ⁻¹1 = 1, with Γ = |X|^β + |Y|^β − |X − Y|^β and r₀ = |X|^β. Expand in ε := 2 − β:
- Γ = 2XY − εΓ₂ + O(ε²), with Γ₂(X,Y) := X² log|X| + Y² log|Y| − (X−Y)² log|X−Y|;
- 2XY vanishes on the even sector, so Ŷ₀₀ = −ε⁻¹wᵀ(Γ₂ᵉ)⁻¹1 + O(1), with w = (X_i²).

So Ŷ₀₀ = 1 forces, in the limit,

> **e(μ, ν) := wᵀ(Γ₂ᵉ)⁻¹1 = 0,  Γ₂ᵉ(X,Y) = 2X² log X + 2Y² log Y − (X−Y)² log|X−Y| − (X+Y)² log(X+Y).**  (4.2)

- Reading: a constant (value) field produces no quadrupole response in the CPD-2 even model. This severs the ℓ-weighted value–quadrupole chain of (4.1).
- The derivation is a formal β → 2 expansion **[S]**. That (4.2) is the condition that removes the ℓ-dependence of the even transfer is **[N]** (§4.4).
- `even_eq.out` adds a curiosity **[N]**: along the dipole branch q = 1, e takes the same value on both μ-roots for a given ν, so e = 0 fixes ν\* alone.
  - [revised after review] The referee explains it as an exact symmetry [N] under the inversion x ↦ ν/x of {1, μ, ν}. For every (μ, ν) tested, e(ν/μ, ν) = e(μ, ν) to 50 digits, and the two certified roots of §4.3 satisfy μ₁μ₂ = ν\*. So the second root is the image of the first, the same screen read from the other end (review_round4 §3.4 item 5).

[revised after review] **Open point: e = 0 from the s = 3 kernel itself** (review_round4 U3). The referee confirms the formal β → 2 limit. In the same expansion the odd equation of round 3 has the limit q = 1, so the full limit of round 3's system is {q = 1, e = 0}. A direct continuation of round 3's branch to s = 2.99999 converges to (μ\*, ν\*) linearly in 3 − s [N] (review_round4 §3.4 items 1 to 3). What is missing is the s = 3 analogue of Lemma 3.2 for the even block. The referee's route starts from the even level Gram. With the even functionals (δ_{dX} + δ_{−dX})/√2 and k = 2 + x² log|x| + κx²,

> G^e(X, Y) = 4 + d²[−Γ₂ᵉ(X, Y) + a_X + a_Y],  a_X = 2X²(log(dX) + κ),

so log d enters only through the symmetric rank-two term in span{1, w}, w = (X²). The Woodbury identity is the rank-k form of the Sherman–Morrison formula of Lemma 3.2. Applied to that rank-two term, in the role Lemma 3.2 plays for the rank-one odd term c_dXXᵀ, it should show that the ℓ-dependent part of the level-to-level even transfer is proportional to e = wᵀ(Γ₂ᵉ)⁻¹1. That would make "e = 0 is the right condition" [P] in the truncated model. It is not done here.

### 4.3 Computer-checked inputs, perfect screen [P+C] (`certify_s3_star.py` → `certify_s3_star.out`)

The system is F = (q − 1, e) on B = c ± 10⁻³⁰ (50-digit centre, 500 bits), with Krawczyk preconditioned by the rational inverse of mid J(c).

| check | round-3 branch | second branch |
|---|---|---|
| (S1) Krawczyk \|K − c\| | 2.3·10⁻⁵³ **PASS** | 6.3·10⁻⁵⁴ **PASS** |
| μ\* | 1.44777129516704947243179155886… | 4.63546793627780570342783140636… |
| ν\* | 6.71109741781024871623979042860… | 6.71109741781024871623979042860… |
| J(c) | [[−0.0032484, 6.69·10⁻⁵], [−0.11926, 0.010668]], det = −2.67·10⁻⁵ | [[0.00099636, −0.00062252], [0.037249, −0.015060]], det = 8.2·10⁻⁶ |
| (S2) det Γ_o, det Γ₂ᵉ | −2624.8, −262.04 **PASS** | −27398.9, −2686.3 **PASS** |
| (S3) Γ_o > 0 on X^⊥; −Γ₂ᵉ > 0 on 1^⊥ (minors) | 1.27, 249.7; 1.28, 120.96 **PASS** | 99.96, 2560; 50.2, 1054 **PASS** |
| (S4) 1 < μ < ν | **PASS** | **PASS** |

- −Γ₂ᵉ restricted to 1^⊥ is the value-free even CPD-2 form, so (S3) is the even analogue of (D3).
- These are the only inequalities the computer checks in this round. Each takes under 0.1 s.

### 4.4 Locating the even condition numerically [N] (`even_scan*.out`, `branch2_profile*.out`)

Along the dipole branch (μ(ν), ν), the even transfer per level, measured as the middle-zero profile ratio, is:

| ν | 4 | 6 | 6.5 | **6.711 (ν\*)** | 7.5 |
|---|---|---|---|---|---|
| R₀ = 10⁴ | 0.315 | 0.060 | 0.014–0.040 (alternating) | **0.017, 0.045, 0.027, 0.034, 0.030** | 0.086 |
| R₀ = 10¹² | 1.37 | 0.28 | 0.075 | **0.016, 0.047, 0.027, 0.035, 0.030** | 0.31 |

- Away from ν\*, the transfer grows with ln R₀.
- At ν\* it is the same at R₀ = 10⁴ and 10¹² to two digits. The two-level product is ≈ 1.3·10⁻³.
- [revised after review] **Branch labels** (review_round4 F4 item 2). The earlier text put the ν = 4, 6 and 7.5 columns on the round-3 branch. The ν = 4 and ν = 6 values at R₀ = 10⁴ were taken from `even_scan.py`, whose start value 2.99 selects the large-μ roots μ = 2.989 and 4.193 of the second branch. `branch2_profile.out` gives the same two values on the round-3 (small-μ) branch, with μ = 1.338 and 1.431. At R₀ = 10¹² the ν = 4 value is 1.37 on both branches (`even_scan2.out` with μ = 2.989, `branch2_profile.out` with μ = 1.338), and the ν = 6 value is from the round-3 branch. The ν = 7.5 and ν\* columns are on the round-3 branch, and the ν = 6.5 column is on the second branch (`even_scan2.out`). By the inversion symmetry of §4.2 the even transfer is the same on both branches, so no number in the table changes.
- On the second branch the signed ratio changes sign between ν = 6.6 and 6.7 at every R₀ tested (`even_scan.out`). On both branches the ln R₀-growth vanishes near ν ≈ 6.7, consistent with ν\* = 6.711.

[revised after review] **Odd entries of `branch2_profile*.out` and `even_scan2.out`** (review_round4 F4 item 1). These files also print the odd profile of the triple's end zero, H_odd(end). Its large entries at even level distances come from a float/decimal mismatch in ν. `branch2_profile.py`, `even_scan2.py` and `even_scan.py` read ν as a Python float, solve q(μ, ν_float) = 1 in mpmath, which takes the binary value exactly, and then build the configuration with `arb(str(nu))`, the decimal value. For ν not exactly representable in binary this leaves a dipole defect |1 − q| between 10⁻²⁰ and 2·10⁻¹⁹ (`review/float_decimal_mismatch.out`), and the next level amplifies it.
- The entries are true values of slightly mistuned configurations. With ball radii printed, the file's configuration at ν\*, R₀ = 10¹², level 2 gives 53.8 ± 7·10⁻⁴ (`review/branch2_profile_radii.out`).
- The referee's values for the consistent configuration (`review/odd_profile.out`), at R₀ = 10¹²:

  | ν | level | in the file | consistent configuration |
  |---|---|---|---|
  | ν\* | 2 | 54 | 8.86·10⁻⁴ |
  | ν\* | 4 | 1.7·10⁻⁴ | 1.71·10⁻⁸ |
  | ν\* | 6 | 4.2·10⁻¹⁰ | 5.76·10⁻¹⁴ |
  | 6.6 | 2 | 1.3·10³ | 9.46·10⁻³ |

- The same mismatch gives the level-2 entries 1.3·10² at ν = 6.717 in `branch2_profile.out`, and 1.3·10³, 6.2·10² and 6.1·10² at ν = 6.65, 6.7 and 6.8 in `even_scan2.out`.
- ν = 4, 6, 6.5 and 7.5 are exact binary numbers and are unaffected.
- The even (middle-zero) columns are unaffected by parity, and the text cites only those.
- The comment line added by hand to `branch2_profile_star.out` ("odd-part midpoints lost precision") misdiagnoses the R₀ = 10³⁰ case. That case is the same mismatch, amplified by R₀.
- The outputs are kept as they were run. The repair, not applied here, is to pass ν as a string to both the solver and the configuration.

## 5. Uniform hiding at the perfect screen [N] (`fix_family_star*.out`)

The family Z\*(R₀, L): the triple h·{−½, 0, ½}, and levels ±d_j{1, μ\*, ν\*} with d_j = 0.05·R₀^{j−L}/ν\*, using the same screen at every level, with no tuning.

| R₀ | L | max Φ (triple ends) | interior level Φ | outer level | middle zero |
|---|---|---|---|---|---|
| 10³ | 4, 5, 6, 7 | 51.6426747 (all L) | 7.76 | 3.385 | 3.6528994 |
| 10¹² | 4, 5, 6, 7 | 1.32168556·10¹⁰ (all L) | 1.293·10⁹ | 3.386 | 14.417302 |
| 10³⁰ | 5, 6, 7, 8 (h ≈ 10⁻²⁴¹) | 5.31285658·10²⁷ (all L) | 4.892·10²⁶ | 3.386 | 36.014291 |

- All values are ball enclosures.
- The run at R₀ = 10³⁰ with L ≥ 5 used 1.6× the default precision (`PRECF=1.6`). With the default, the L = 7 ball blew up; it is not a reported value.
- The triple's Φ is R₀/(2.80 ln R₀), R₀/(2.74 ln R₀) and R₀/(2.73 ln R₀) at the three values of R₀.
- The large-μ screen (4.60979…, 6.67) behaves the same at R₀ = 10³, 10⁵, 10¹² and 10²⁰ for L = 1, …, 7 (`fix_family_667.out`).

**Status.** This is strong evidence for:

> **Conjecture A₃.** For (μ\*, ν\*) there are R₁ and C such that max Φ(Z\*(R₀, L, D)) ≤ C·R₀/log R₀ + C·D^{−1} log(1/D), for every L and every R₀ ≥ R₁, D ≤ D₁.

It is **not proved**. What a proof needs is in §6.3.

[revised after review] **Range of this evidence** (review_round4 U4). Φ(end) below is the row factor of the triple's end zero.
- `fix_family.py` uses ν = 6.7110974178102487162397904286 (29 digits) and μ rounded to 30 significant digits. The resulting dipole defect is |1 − q| = 5.1·10⁻³⁴ (`review/round_screen_defect.out`).
- At R₀ = 10³⁰ this changes Φ(end) by 2.0·10⁻¹⁰ relative, 5.312856578298810·10²⁷ against 5.312856577237507·10²⁷ for the exact screen (`review/screen_truncation.out`). So the 9-digit values of the table stand for the exact screen.
- At R₀ = 10⁴⁰ the same strings give Φ(end) = 8.8·10⁴⁷, against 4.0·10³⁷ for the exact screen. With μ perturbed by δμ the leak at L = 3 grows like (δμ)²R₀³/ℓ³ (`review/screen_sensitivity.out`), consistent with a per-level dipole amplification proportional to |1 − q|R₀/ℓ (§3.3, consequence 3).
- So the table supports A only for R₀ ≲ 10³², by the strings used. Any extension needs at least 2 log₁₀R₀ + 10 digits of the screen. The mathematics is unaffected, since (S1) certifies the exact root.
- The referee reproduced the table with independent code and extended it to L = 20 at R₀ = 10¹², with no change in 13 digits (review_round4 §3.3).

## 6. Theorem B at s = 3

### 6.1 The reduction [P, given FD]

**Hypothesis FD (fixed depth).** Fix a level shape: either (μ\*, ν\*), or (μ_∞, 4) with or without the round-2 tuning. There is a ≥ 1 such that for every L ≥ 1 there are R_L, C_L and D_L > 0 with

> max_ζ Φ_ζ(Z(R₀, L, D)) ≤ C_L·(R₀/D)^a  for all R₀ ≥ R_L and D ≤ D_L.

Here Z(R₀, L, D) is the triple plus L levels, top level at scale D, ratio R₀.

**Theorem B₃ (conditional).** Assume FD. Then there is a synthetic zero set Z ⊂ ℝ, of one angular type, that:
- satisfies the statement for every test;
- satisfies zero counting #(Z ∩ [t, t+1]) ≤ A₀ log(2 + |t|);
- satisfies `LineRelPolySep`;
- fails `LineTripleSep`. It contains triples at heights T_m → ∞ of diameter ≤ T_m^{−N} for every N and all large m.

*Proof.* Use the construction of round 3 §5.2, changed only in the clusters.
1. **Clusters.**
   - At T_m (T_{m+1} ≥ 3T_m), take D_m := δ_{T_m}/(4ν) and R₀(m) := T_m^{K′} with K′ ≥ 1 fixed.
   - Take L_m := max{L ≤ min(m, log T_m): R_L ≤ T_m^{K′}, D_L ≥ D_m, C_L ≤ T_m}.
   - For each fixed L the three conditions hold for all large m. So L_m → ∞.
2. **Cluster Φ.** By FD, Φ^{Z₀} ≤ C_{L_m}(R₀/D_m)^a ≤ T_m·(4νT_m^{K′}log(2 + T_m)/2π)^a, which is polynomial in T_m.
3. **The whole set.** Follow round 3 §5.2 on the finite truncations Z_n, with Lemma 5.2 there. Rank update, tool (a), (Φ2) and Lemma 5.1 bound the near background, the far background and the other clusters.
   - The only new point is the other-cluster sum. A zero w of cluster m′ has h_w ≥ h_{m′}/2, with h_{m′} = D_{m′}T_{m′}^{−K′L_{m′}}. So tool (a) gives Φ_w ≤ C h_w^{−β/2} = C h_w^{−1} ≤ C′T_{m′}^{K′L_{m′}} log T_{m′}.
   - Against the factor e^{−max(T_m,T_{m′})/3} of Lemma 5.1, Σ_{m′}exp(K′L_{m′} log T_{m′} − T_{m′}/3 + O(log T_{m′})) < ∞ uniformly in m, because L_{m′} ≤ log T_{m′}.
   - Hence sup_n Φ^{Z_n} ≤ T^{C}, so PolyΦ holds in the form Lemma 5.2(iii) needs, and Σ_z b_z < ∞ for every test.
4. **Zero counting.** A unit window holds ≤ (1/2π)log(2+|t|) + 2 background zeros and at most one cluster of 6L_m + 3 ≤ 6 log T_m + 3 zeros.
5. **Relative separation.** As in round 3 §5.2, item 3, by construction: within a level, gaps are comparable to isolation radii; levels are separated by the ratio R₀ ≥ 2ν.
6. **Failure.** The triple has diameter h_m = D_mT_m^{−K′L_m}. For each N, K′L_m > N + 1 for all large m. ∎

**Inherited inputs at the endpoint s = 3.**
- The cited round-2/3 [P] items are stated for σ ∈ (1, 3/2]: the moment lemma (1.1), ‖ℓ‖_{σ−1} ≤ Φ/√σ, tool (a), the converse row bound §1.6, and Lemma 5.2. They are taken at σ = 3/2 as given.
- Lemma K3 and Lemma 5.1 are proved for general σ > ½ from the subordination formula.
- A referee should confirm that no step of round 2 §1.2/§1.6 used σ < 3/2 strictly. I found none. [revised after review] The referee went through each step and confirms it (review_round4 §3.1).

**What changed relative to round 3.**
- Uniformity in L is **not** needed at s = 3: L_m may grow arbitrarily slowly. Only "no R₀-power loss per level" is needed.
- This is fortunate for the round-2 family. For it uniformity is false (§2), while FD still holds numerically, because the even growth c(R₀)^L = (O(ln R₀))^{L} is T^{o(1)} when L_m = o(log T_m/log log T_m).

### 6.2 Evidence for FD [N]

**ν = 4 families.** In every run of §2 (L ≤ 8, R₀ up to 10¹²) the maximum is the triple ends' value.
- It is ≈ R₀/(2.6 ln R₀) to 3% (1.4294508·10¹⁰ at R₀ = 10¹²), and it changes by < 3·10⁻⁵ relative from L = 1 to L = 7.
- The only L-growth is the middle zero's ≈ 16·c(R₀)^{L−1} (§2.2). That is (O(ln R₀))^L, not a power of R₀.

**Perfect screen.** §5.

### 6.3 What a proof of FD (or A₃) needs [S]

1. **Hierarchical scaled variables.**
   - Odd sector: per level, the cumulative dipole 𝔐_n plus two dipole-free coordinates.
   - Even sector: the cumulative value and quadrupole, plus one value-and-quadrupole-free coordinate.
   - Use (4.1) for the exact log-structure, and round 3 K2 at σ = 3/2 for the multipole tails. Then the scaled Gram is G̃ = G̃_∞(ℓ) + E with |E| ≲ R₀^{−2}ℓ^C + d² log(1/d).
2. **Odd channel.** By Lemmas 3.1–3.3, q = 1 makes G̃_∞(ℓ) transmit nothing in the dipole channel beyond the nearest level. Path counting in the Neumann series then gives (coefficient on level k+j) ≲ R₀^{−2⌊j/2⌋}ℓ^{Cj}.
   - In H-units this is R₀^{j−2⌊j/2⌋}ℓ^{Cj} ≤ R₀ℓ^{Cj}: the bump R₀/log R₀ at odd distances, O(1) at even ones. This matches §2.1.
   - [revised after review] **Open point: the depth factor** (review_round4 U2). By §3.3 consequence 3, the odd channel of each level carries the factor 1/(1 − m₁₁X₁₁) ≈ (log(1/d_in) − κ)/ℓ, which grows linearly with depth. At q = 1 it multiplies the O(d²) defect of (3.3) (the referee's bound) and is harmless. The path count above (a count of the terms of the Neumann series (I − N)⁻¹ = Σ_k N^k) must still check that no factor log(1/d) enters through the octupole feed. The numerics say it does not, since the two-level odd factor is the same at every depth (`profiles_nu4.out`). The plan should account for it.
3. **Even channel.** The transfer is ≤ Cℓ per level for any shape, which gives FD. For (4.2) it is ≤ C uniformly in ℓ, which would give A₃ if C < 1. The numbers give C ≈ 0.03.
4. **Invertibility of G̃_∞(ℓ) with poly(ℓ) bounds.**
   - The local blocks are positive by (D3)/(S3), and the odd chain is positive.
   - The even chain is indefinite. Its control needs a quantitative argument that I do not have: for instance, eliminate the value first, using the stiffness k(0)𝒱_L², or use the minimal-norm characterisation of the lifts.
5. **From moments and H to Φ.**
   - Round 3 Lemma 4.5 needs C_σ = sup(k(0) − k(x))/|x|^β < ∞, which fails at β = 2.
   - Replace it by the log-Hölder bound k(0) − k(δ) ≤ δ²(log(1/δ) + C). Lean has `besselKernel_zero_sub_le_log`, per round 2; not re-read here.
   - This gives H_log := Σ|c_i|t_i²(1 + log(1/|t_i|))^{1/2} in place of H, at a cost of at most √(L log R₀).

Step 4 is the one genuinely open point. Steps 1–3 and 5 are constant-chasing of the round-3 type.

[revised after review] **Open points in this plan** (review_round4 U1). The referee finds FD plausible and the plan understated in two steps.
- **Step 3 is not constant chasing.** "The even transfer is ≤ Cℓ per level for any shape" is the even-sector problem itself. The even chain has no small parameter, since c(R₀) ≈ 0.057ℓ exceeds 1 for R₀ > R_crit, so a Neumann-series path count does not apply. Steps 3 and 4 are one problem.
- **Step 5 loses √(L log R₀).** That is harmless for FD, where L is fixed, and would destroy uniformity in L. So step 5 as written serves FD only. A₃ would need the log-Hölder bound applied per level, with weights that sum.

The referee's repair is to split the plan in two. Both parts are open.
- **Plan for FD, at fixed L.** By (4.1) the leading-order scaled Gram G̃_∞(ℓ) is affine in ℓ, of fixed size 6L + 3. For each L, FD then needs two things.
  - (a) det G̃_∞(ℓ) is not identically zero as a polynomial in ℓ. Then ‖G̃_∞(ℓ)⁻¹‖ ≤ C_Lℓ^{k_L} for ℓ ≥ ℓ_L, and the error E, with |E| ≲ R₀⁻²ℓ^C, is absorbed.
  - (b) A hierarchical scaling in which Φ is controlled by poly(ℓ) times one factor R₀/D, with an exponent of R₀ that does not grow with L.

  (a) is a statement about a fixed finite matrix pencil (a matrix affine in the parameter ℓ) for each L. It is needed for every L, so it still needs a structural argument, or a positivity argument for G̃_∞(ℓ) on the relevant subspace. (b) is where the dipole screen enters, and it is the real content of FD.
- **Plan for A₃.** A bound on the even transfer per level that is uniform in ℓ, with spectral radius below 1. At ν\* the measured transfer is 0.0317.

## 7. The Kantorovich argument that was asked for [S]

The coordinator's step 3 asked for Newton–Kantorovich in ℓ^∞ for the L-level tuned system around the product of one-level solutions.
- **For the round-2 tuned system.**
  - Take the bulk solution μ_k = μ_∞ (certified, §3.4) and the boundary values from the one-level solution with the top edge.
  - The linear part is diagonally dominant: ‖D⁻¹N‖_∞ ≈ 20 ln R₀/R₀² + 1.3/R₀² (§1.3), 0.155 at R₀ = 30. The bulk guess μ_∞ misses the interior tuned values by ≈ 10 ln R₀/R₀² (§3.5).
  - I did not compute the Lipschitz constant of the Jacobian, so the Kantorovich quantity h = β·η·K is **not** checked. The statement that it would pass is [S].
  - Making ‖D⁻¹N‖_∞ rigorous for every L needs the odd-sector locality of §6.3 step 2.
  - **It would prove existence of the tuned screens for every L, and nothing about Φ.** The obstruction F2 is in the even sector, which the one-parameter tuning does not touch.
- **For the perfect screen (μ\*, ν\*):** there is nothing to solve. The screen is the same at every level and its one-level inputs are certified (§4.3); the multi-level content is all in A₃/FD.

So the computer-checked inputs this route needs are exactly (D1)–(D4) and (S1)–(S4). They are R₀-independent, and no "large R₀" certification is needed or meaningful: the obstruction appears as R₀ grows.

## 8. The continuum 2 < s < 3 [S]

- Round 3's proof is already uniform in L at each certified s. What is missing on the continuum is certification on intervals of s, not locality. The locality idea therefore adds nothing for s < 3.
- **E7 lead** (coordinator; recorded, not checked here):
  - near s = 2⁺, the rescaling μ = mε^{−1/2}, ν = nε^{−3/2} gives a triangular limit system with det 0.0059;
  - with an implicit-function argument this could cover (2, 2 + ε₀);
  - BS31's validated continuation would then cover [2 + ε₀, 2.95].
- **New at the s = 3 end [N].** Round 3's certified screens at s = 2.85, 2.90 and 2.95, (1.5463, 7.7341), (1.5112, 7.3557) and (1.4785, 7.0169), extrapolate quadratically to (1.4482, 6.717) at s = 3. The certified s = 3 perfect screen is (1.44777, 6.71110). So the branch appears to continue to s = 3, and the s → 3⁻ end may also be regular after the renormalisation of §4.2. Then a continuation on [2.95, 3] could join round 3's Theorem A to A₃. This needs:
  - (i) the uniform version of (C2) near s = 3, where round 3's γ → 0 because Γ → 2XY; the positivity must be restated on X^⊥ as in (D3)/(S3);
  - (ii) the s-uniform constants. **[S]**

## 9. Files (`round4/`)

**Part of a proof (ball arithmetic only):**
- `certify_s3.py` → `certify_s3.out`: (D1)–(D4), 400 bits, box 10⁻³⁰. Centres in `centres_s3.txt`. [revised after review] Its docstring stated the consequence (D3′) with the inequality reversed, "1 + cp > 0". It now reads 1 + cp < 0, as in §3.4 (review_round4 F4 item 3). Only the docstring changed, so the code and `certify_s3.out` are unchanged.
- `certify_s3_star.py` → `certify_s3_star.out`: (S1)–(S4), 500 bits, box 10⁻³⁰. Centres in `centres_s3_star.txt`.

**Numerical, not part of any proof** (driver `run_all.sh`, all under `nice -n 10`; total ≈ 15 min) [revised after review: two calls, `branch2.py` and `even_eq.py`, ran without `nice` and `timeout`. The driver now runs them under both. The stored outputs are those of the original run]:
- **Library:** `kser.py` (kernel series), `s3lib.py` (configurations, Gram matrices, Φ, round-2 equations).
- **Kernel check:** `check_kernel.py` → `check_kernel.out`, series against the Lean subordination integral.
- **Reproduction of E4:** `solve_r2.py` → `repro_E4_phi_1e3.out` and `locality_scan.out`; `jac_check.py` → `jac_check.out`.
- **The obstruction:** `profile.py` → `profiles_nu4.out`; `even_mode.py` → `even_mode_{1e9,1e10,1e12}_inf.out` and `even_mode_1e12_r2.out`.
- **Even-channel scans:** `even_scan.py` → `even_scan.out`; `even_scan2.py` → `even_scan2.out`; `branch2.py` → `branch2.out`; `branch2_profile.py` → `branch2_profile.out` and `branch2_profile_star.out`; `even_eq.py` → `even_eq.out`.
- **Uniform hiding at fixed screens:** `fix_family.py` → `fix_family_4.out`, `fix_family_667.out`, `fix_family_star.out` and `fix_family_star_1e30.out`.
- **Exploratory:** `explore_hom.py` → `explore_hom.out` (μ_∞ in floating point).
- [revised after review] The odd columns of `branch2_profile*.out` and `even_scan2.out` carry the float/decimal mismatch of §4.4. The referee's files are in `review/` and are described in `review_round4.md`.

Python-flint 0.9.0 and mpmath 1.4.1. Run with `PYTHONDONTWRITEBYTECODE=1`. Read-only inputs: none. The shed and round-2 scripts were read, not imported.

## 10. Limits

1. **Uniform hiding at s = 3 is not proved** for any family.
   - For the round-2 family it is **false** at R₀ > R_crit (§2). This is [N], with a rigorous enclosure at each tested (R₀, L) and a geometric extrapolation in L.
   - For the perfect screen it is [N] (§5). [revised after review] The screen strings used support it for R₀ ≲ 10³² only (§5, review_round4 U4).
2. **Theorem B at s = 3 is conditional on FD** (§6). The open analytic point is step 4 of §6.3, invertibility with poly(ℓ) bounds in the indefinite even chain. [revised after review] Step 3 of §6.3 is part of the same problem (review_round4 U1), and §6.3 now records separate plans for FD and for A₃.
3. **The structural lemmas.**
   - Lemma 3.3 rests on the DLMF series **[M]**, cross-checked [N] against the Lean subordination formula. A proof of the expansion from the subordination integral, as in round 3 K1 with α = 1, is routine and was not written.
   - (3.2)–(3.3) are exact only in the dipole truncation. The octupole corrections are [S].
   - [revised after review] Lemma 3.1 now assumes |w| ≥ 4 max|t| and uses round 3 K2 in its Cauchy form only (§3.1, review_round4 F1).
4. **The even equation (4.2)** comes from a formal β → 2 limit [S]. That it removes the ℓ-dependence of the even transfer is [N]. Its roots are certified [P+C]. [revised after review] A derivation from the s = 3 kernel itself is open. §4.2 records the referee's route through the Woodbury identity (review_round4 U3).
5. **The fit c(R₀) ≈ 0.0576(ln R₀ − 3.77)** uses six values of R₀, and R_crit ≈ 1.5·10⁹ comes from it. The bracket 10⁹ < R_crit < 10¹⁰ is from direct runs, but only up to L = 7. [revised after review] The referee measured both ends directly at depth 20, c(10⁹) = 0.9725 and c(10¹⁰) = 1.1041, which gives R_crit ≈ 1.6·10⁹ with no fit. Both values of R_crit are good to about 10% (review_round4 §3.3).
6. **Krawczyk's theorem and Sylvester's criterion are used as [M]**, as in round 3.
7. **Synthetic, not arithmetic.** Nothing here bears on the zeros of actual L-functions (round 3 §5.3).
