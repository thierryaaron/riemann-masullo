# BS12: referee report

**Issue #7406, idea BS12.** Adversarial referee. 1 December 2026.

**What I read.**
- `docs/zero_density_quadratic.md` in full (435 lines), with `num/zdq_bs12_checks.py` and `num/zdq_out_bs12_checks.txt`.
- `docs/round8.md` §4 (hypothesis (D), Props O12–O14); `docs/round9.md` §2.5 (Lemma B4, Cor. B4.1, Prop B5) and §5 (sources and status tables); `reviews/review_r9.md` §3.3 (B5); `docs/sources_SD.md` §§0, 2.1, 2.4.
- Local sources: the Montgomery 1969 text layer, pp. 346–347 (Theorem 1 (4)–(5)); Hinz 1976 p. 168, from a locally rendered page image (not included); Büthe §4.2 (a local text copy, not included; Hecke Γ-factors); the head of Palojärvi (a local text copy, not included).
- The Lean checkout `rm-7406f`, read with `sed` and `grep` only. Its HEAD is now `ace59032`; the note read `e35b3574`. `git diff e35b3574 HEAD` touches none of the cited files (`Ch03_IdelicZeta/Sec2.lean`, `AppB_AnalyticNT/Sec1.lean`, `ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean`, `ForMathlib/NumberTheory/NumberField/HeckeLFunction.lean`). Mathlib (`.lake/packages/mathlib`, `fc4f59e5`) was read the same way.

**Rules followed.**
- No web access. No recent proof of RH, GRH or ERH was searched for or read.
- No Lean was run. All Python ran under `nice -n 10 python3 -I`.
- The only file I wrote is this one. My check scripts ran from a temporary directory, which I deleted afterwards; the two short ones are reproduced in the Appendix.

**Marks.**
- [C]: I checked it myself (in the source, by hand, or numerically).
- [M]: from my memory.
- Mathematical facts written without a mark are ones I re-derived line by line.

---

## 0. Verdict table

| # | item (BS12) | claim | verdict |
|---|---|---|---|
| L | Lean/Mathlib inputs (L1)–(L8) (§2.1) | statements as quoted | **holds** [C]. The exact statements are quoted in §3.1. (L2) and (L4) are O-bounds on the filter `atHeight ⊓ 𝓟(re⁻¹' Icc a b)`, so they are uniform in Re s on the strip. The import closure of the three cited files (170 project modules) has no `sorry` and no `axiom` (comment-stripped regex) |
| 2.1–2.3 | poles, Φ, zeros | holomorphy and zero-freeness at large height; ord_ρ L = ord_{1−ρ} L\* | **holds**. Mathlib's junk value Γ(−m) = 0 never arises, since everything is at height > H_χ. The Mathlib Γ facts used (`Complex.differentiableAt_Gamma`, `Complex.Gamma_ne_zero`, `Gammaℝ_ne_zero_of_re_pos`) exist [C] |
| 2.4–2.6 | d_k ≪ m^ε; \|λ\|, \|μ_L\| ≤ d_n; the weight W | as stated | **holds**. The injection (j_v) ↦ (f_v j_v) into weak compositions is correct |
| 2.7 | mean values | ∫_{len H}\|Σ_{[M,2M)}a_m m^{it}\|² ≤ (2H + 48M)Σ\|a_m\|²; dyadic factor log₂N + 1 | **holds**. I re-derived every constant: the triangle transform, K = 4M/H, Σ min(1, K²/h²) ≤ 3K, and 2H + 12HK = 2H + 48M. Adversarial numerics give a worst ratio of 0.40, with the limit ½ at M = 1, H → ∞ |
| 2.8 | Littlewood's lemma | full proof | **holds**. The slit orientation, the ±iπ jump and the branch independence are all correct |
| 2.9 + L8 | argument bound via Jensen | \|arg h\| ≤ π(log 2B/log 2 + 3/2) | **holds**. It matches Mathlib's `AnalyticOnNhd.sum_divisor_le` exactly: `AnalyticOnNhd` on `closedBall c \|R\|`, f c ≠ 0, 1 ≤ M, bound on `sphere c \|R\|`, 0 < \|r\| < \|R\|; the conclusion bounds Σᶠ divisor on `closedBall c \|r\|` by log(M/‖f c‖)/log(R/r) |
| A | smoothed AFE, any degree | exact identity L = S₁ + ΦP_N − E₁ − E₂ − E₃ | **holds: it is an exact identity** [C]. The residue bookkeeping and signs are right. Uniform in \|t\| ≥ H_A, Z > 0 and N ≥ 1. Checked numerically to 10⁻¹³ (self-dual, the note's run) and to 10⁻¹² on a **non-self-dual** case (my run, §4.2) |
| 4.1 | mean square, degree 2 | ∫_I\|L(σ+it)\|² ≪ T^{1+ε} for σ ∈ [½, 1) | **holds**. The dual sum has length N = T^{1+ε₁} and is handled directly: \|Φ\|² ≍ T^{2−4σ} times ∫\|P_N\|² ≪ T^{ε}(TN^{2σ−1} + N^{2σ}) gives T^{2−2σ+O(ε₁)}. E₁ and E₂ are as claimed. This is the n = 2 case of the degree-n bound T^{max(1, n(1−σ))} |
| R | the reduction | ∫_J\|f_X(σ₀+it)\|² ≪ T^ε(TX^{1−2σ₀} + Y^{2−2σ₀} + T^{1+θ}X^{2−2σ\*}Y^{−2(σ₀−σ\*)}) + C′ | **statement holds; written proof has a one-line gap (F1)**. The term W(1/Y) − 1 and the "≤ 1" pointwise errors are not accounted for after integration over J. The repair uses Lemma 2.6. **No effect on T1**, where Y = T^{1+κ} |
| T1 | Carlson in degree 2 (§6) | N_χ^±(σ; T) ≪ T^{4σ(1−σ)+ε} | **holds** [C]. The choices X = T^κ, Y = T^{1+κ} balance all three terms at T^{1−κ²} = T^{4σ₀(1−σ₀)}. With η > 0 and worst-case σ\*, σ₀′ the bookkeeping gives ≤ T^{1−κ²+10η}, hence T^{4σ(1−σ)+14η} with 14η < ε. This was confirmed by randomised check, 2·10⁵ cases, 0 violations |
| D | Corollary 2 | (D) at every δ > 0 with c(δ) = 2δ² | **holds**. ε = 2δ² lies in (0, 2δ) as T1's proof requires. β < ½ − δ goes to L\* = L(·, χ⁻¹) at height −γ (Lemma 2.3(iii)). Zeros with β ∉ [0, 1] are absent at large height |
| 7.1 | mean square, degree n | ≪ T^{max(1, n(1−σ))+ε} | **holds** (exponents re-derived, §4.3) |
| 7.2 | (D) in degree n | for δ > ½ − 1/n, every unitary χ | **holds** |
| 7.3 | where Prop R stops | AFE + MV feeds Prop R iff σ₀ > 1 − 1/n | **holds as a statement about Prop R** (the condition θ < (σ₀−σ\*)/(1−σ₀) is necessary and sufficient for Prop R to save a power). "The obstruction is the mean square" is method-relative: see U4 |
| 7.4 | (S) out of reach | [O] | no objection; nothing depends on it |
| §8 | status-table changes | edge-case row closed for quadratic fields, every type | **holds, with two corrections**: B5 and B4 *were* refereed (review_r9: holds), not "unrefereed" (U2); and (N) is a generic Lean theorem, not yet instantiated for Hecke L (U3) |
| [M] | "no [M] item is used in any proof" | — | **holds** [C]. All 12 [M] items are attributions or context. Unmarked facts in proofs are standard analysis or Mathlib facts that I located (U6) |
| num | `zdq_bs12_checks.py` | outputs as reported | **reproduced byte-for-byte** (`diff` empty, 1 min 26 s) |

**Bottom line.** (D) for the Hecke L-function of every unitary Hecke character of a quadratic field (finite order or Größencharakter) is **established on paper**, with c(δ) = 2δ². The proof uses only the project's Lean statements (L1)–(L5), Mathlib and elementary analysis. One write-up gap (F1) needs a one-line repair and does not touch the application.

---

## 1. Failures

### F1 (minor; statement true; repaired here). Prop R, steps 2–4: some O(1) terms are not integrated

**What the note writes.**
- Step 2: "|W(1/Y) − 1| ≤ C₁".
- Step 2: the tail k > max(X, K) is "pointwise ≤ … ≤ 1".
- Step 1: "|E₃′| ≤ C T^{40}e^{−T²/16} ≤ 1".
- Step 4 then collects only the T^ε factors.

**Why this is a gap.** A pointwise bound of size O(1), integrated over J (|J| ≈ T), gives O(T). That is not covered by "+C′". Nor is it covered by the three main terms in general: when X > 1, Y^{2−2σ₀} < T and X^{2−2σ\*}Y^{−2κ′} < T^{−θ}, the stated right side is o(T).

**Repair (one line each).**
- Lemma 2.6 gives |W(1/Y) − 1| ≤ C_B Y^{−B}. Take B = 1: the contribution is ≤ 3C₁²|J|Y^{−2} ≤ C T Y^{−2κ′}. This is ≤ C T^{1+θ}X^{2−2σ\*}Y^{−2κ′}, since X ≥ 1 and κ′ < 1.
- The note's own computation gives the tail as ≤ C Y^{1+η}T^{−(ε/2)(B−2)} ≤ C T^{−14} for B ≥ 2 + 50/ε, not merely ≤ 1.
- E₃′ is ≤ T^{−1} for large T.
- With these, the integrated errors are O(1), and the statement of Prop R holds as written.

**Effect.** None on T1, Corollary 2 or Theorem 7.2. In §6, Y = T^{1+κ}, so W(1/Y) − 1 = O(T^{−B}) anyway. Prop 4.1 does not have the problem: it states its errors as ≤ T^{−1} pointwise.

No other failure was found.

---

## 2. Unclear points

- **U1. Prop A's input list is slightly understated** (in the brief more than in the note).
  - Prop A also uses holomorphy of Φ on Re s < 1 (Lemma 2.2(i)). This comes from the *definition* (L5), plus Mathlib's facts that Γ is holomorphic off the non-positive integers and never zero. It does not come from the three named theorems.
  - The note does list (L5) in §2.1, and the Mathlib facts exist [C]. So it is a wording point, not a gap.
- **U2. B5 and B4 are not "unrefereed".** §0 row R9 and §8 say "B5 itself and Lemma B4 are round 9 [P], unrefereed". But `review_r9.md` §3.3 and its summary (l. 26, 384) record both as **holding**, B5 "given (D) and the upper count". Update the wording.
- **U3. "(N) is in Lean" needs one instantiation.**
  - `sum_divisor_le_log_height_window` (VerticalStripZeros.lean:313) is generic. Its hypotheses are `MeromorphicOn Λ`, `MeromorphicNFOn L`, ord Λ ≤ ord L, `StripGrowth(L)`, L(σ+it) ≠ 0 eventually, and `InverseGrowth(L, σ, k)`.
  - `grep` finds no use of it for Hecke L in the checkout.
  - Each hypothesis follows at once:
    - (L2) gives `StripGrowth`;
    - at σ = 2, |1/L| ≤ Σ|μ_L(m)|m^{−2} by Lemma 2.5, which gives `InverseGrowth` with k = 0 and non-vanishing;
    - for Λ = γ_χL, ord Λ ≤ ord L because γ_χ has no zeros.
  - So "(N) holds for Hecke L via a short instantiation" is accurate; "is in Lean" is not quite. This affects only §8.
- **U4. "The obstruction is the mean square" (n ≥ 3) is relative to Prop R.**
  - Prop 7.3 shows that the threshold 1 − 1/n is exact *for Prop R*. Prop R bounds M_X pointwise on Re = σ\* (|M_X| ≤ X^{1−σ\*+η}).
  - Prop 7.3 says nothing about reductions that take the mean value of L·M_X as a whole, or about large-values methods (Halász–Montgomery–Huxley, as in Hinz).
  - Theorem 7.2 itself is correct. The note's hedge ("[P] for the method; [M] that nothing stronger is known", M6–M7) is the right status. The §0 wording "the obstruction is the mean square" should carry the same qualifier.
- **U5. Uniformity in χ** (the note's own row U). All constants come from Lean O-bounds and are ineffective in χ. This is fine for B5, which is stated per type. It would need explicit (L2) and (L4) if #7406 ever needs uniformity over infinitely many types.
- **U6. Unmarked standard facts used in proofs.** None is from memory in the [M] sense; I located or re-derived each.
  - Γ holomorphic and zero-free off the non-positive integers: Mathlib `Complex.differentiableAt_Gamma` (Gamma/Deriv.lean:75) and `Complex.Gamma_ne_zero` (Gamma/Beta.lean:427).
  - Products of absolutely convergent Dirichlet series.
  - Cauchy's theorem on a slit rectangle, and log of a zero-free function on a simply connected domain.
  - W(y) = ½erfc(½ log y), used only numerically. It is confirmed indirectly: the AFE matches to 10⁻¹³ with this W.
- **U7. Cosmetic.**
  - Two Mathlib lemmas cited in (L7), `Ideal.sum_ramification_inertia` and `Ideal.absNorm_eq_pow_inertiaDeg'`, exist but are now `@[deprecated]`.
  - The script's docstring still says "Lemma E3" and "E2, E3 negligible", although the note calls the lemma 2.7 and E₂ is computed.
  - Prop R's cap X, Y ≤ T^{10} restricts the y of Prop 7.3(a) when σ₀ > 0.95. Replacing 10 by any fixed power removes this.

---

## 3. Step-by-step notes on the brief's seven points

### 3.1 Prop A and the Lean statements (brief item 1)

**Exact Lean statements** [C].
- `finiteHeckeL_continuation_functionalEquation` (Ch03/Sec2.lean:4474):
  - inputs: L, Ldual in `MeromorphicNFOn … univ`, equal to `finiteHeckeL χ`, `finiteHeckeL χ⁻¹` on `re⁻¹' Ioi 1`;
  - conclusion: `∃ ε, Differentiable ℂ ε ∧ (∀ s, ε s ≠ 0) ∧ L =ᶠ[codiscreteWithin univ] (fun s ↦ finiteHeckeReflectionFactor χ ε s * Ldual (1 - s))`.
  - `finiteHeckeReflectionFactor χ ε := toMeromorphicNFOn (fun s ↦ (ε s)⁻¹ * (heckeGammaFactor χ⁻¹ (1 - s) / heckeGammaFactor χ s)) univ` (:687).
- `finiteHeckeReflectionFactor_isBigO_on_strip` (AppB/Sec1.lean:2989):
  - same inputs, plus that ε and `hEq`, and a < b;
  - conclusion: `finiteHeckeReflectionFactor χ ε =O[atHeight ⊓ 𝓟 (re⁻¹' Icc a b)] fun s ↦ |s.im| ^ (finrank ℚ F * (1/2 - s.re))`.
- `finiteHeckeL_continuation_isBigO_rpow` (AppB/Sec1.lean:2511): `∃ M > 0, L =O[atHeight ⊓ 𝓟 (re⁻¹' Icc a b)] fun s ↦ |s.im| ^ M`.
- `atHeight` is the local notation `comap (abs ∘ im) atTop`. Each O-bound therefore gives one constant C and one height H, valid for **all** s in the closed strip with |Im s| ≥ H. This is exactly the uniformity in t (and in Re s) that Props A, 4.1 and R use.

**The identity.** Write g(u) = L(s+u)e^{u²}Z^u/u on −A ≤ Re u ≤ 1.
1. The vertical lines carry no poles: L is holomorphic on Re > 1, and on Re < 0 through Φ·L\*(1−·). Lemma 2.1(i) needs Lemma 2.2(i) only, so there is no circularity.
2. The horizontal sides vanish by (L2) and e^{−V²}.
3. The residues are L(s) at u = 0, plus the finitely many poles z₀ of L, which have bounded height.
4. On Re u = −A, L\*(1 − s − u) = P_N + R_N absolutely.
5. Moving J_N to Re u = ε₀ < 1 − σ crosses only u = 0, with residue Φ(s)P_N(s). Φ is holomorphic on Re < 1.
6. Hence L = S₁ − (E₁ − ΦP_N) − E₂ − E₃. The signs agree with the note.

**The E₃ bound.**
- (Re z − σ)² ≤ (A + 2)².
- |Im z − t| ≥ |t|/2 once H_A ≥ 4(H + 1).
- Z^x ≤ Z² + Z^{−A−1} for x ∈ [−A − ½, 3/2], in both cases Z ≥ 1 and Z ≤ 1.

**E₁ and E₂.** They are terms of the identity, not error terms, and are bounded only in Prop 4.1. They use Lemma 2.2(iii)/(iv) (that is, (L4) plus holomorphy on Re < 1) and Lemma 2.5. No Stirling formula enters.

**χ-dependence.**
- H_A, C_A and every later constant depend on χ through (L2), (L4), the pole set of L and H_χ.
- They also depend on σ and A, never on t, Z or N.
- The choice of ε does not matter: Φ = L/L\*(1−·) is determined as a meromorphic function.

### 3.2 Prop 4.1 (brief item 2)

All exponents re-derived [C]. With Z = T, N = T^{1+ε₁}, ε₀ = (1 − σ)/2:

| term | exponent of T (up to O(η)) | bound |
|---|---|---|
| S₁ head | max(1, (1+ε₁)(2−2σ)) | ≤ 1 + ε₁ |
| S₁ tail (B ≥ 4/ε₁) | pointwise ≤ T^{−2} | — |
| ΦP_N | max(2−2σ+ε₁(2σ−1), 2−2σ+2σε₁) | ≤ 1 + 2ε₁ |
| E₁, \|v\| ≤ T/4 | (2−4σ−4ε₀) + 2ε₀ + (1+ε₁)(2σ+2ε₀) | = 2−2σ+ε₁(2σ+2ε₀) ≤ 1 + 4ε₁ |
| E₁, \|v\| > T/4 | ≤ T⁴N⁴e^{−T²/16} | ≤ 1 |
| E₂ | 1 − σ + η + ε₁(σ + η − A) | ≤ −1 for A ≥ 2 + 3/ε₁ |

- At σ = ½: |Φ| ≍ 1, and the dual polynomial of length T^{1+ε₁} has mean square ≪ T log N + N ≪ T^{1+ε₁+o(1)}. So T^{1+ε} is right, and the dual sum *is* handled.
- The degree-n analogue (Prop 7.1, Z = T^{n/2}) gives ΦP_N ≍ T^{1+(n/2)(1−2σ)} + T^{n(1−σ)}, which is T^{max(1, n(1−σ))}. At n = 2 and σ ≥ ½ the maximum is 1. Consistent.
- The E₁ factors Z^{2ε₀}·T^{−4ε₀}·N^{2ε₀} cancel as claimed.

### 3.3 Lemma 2.7 (brief item 3)

Lemma 2.7 is the mean-value lemma; it is distinct from Prop A's error term E₃.

**Part (i).**
- w = 2(1 − |t − c|/H)₊ ≥ 1 on the window.
- ŵ(ξ) = 2e^{iξc}H·sinc²(ξH/2), so |ŵ| ≤ 2H min(1, 4/(ξH)²).
- |log(m/k)| ≥ |m − k|/(2M).
- At most two k for each h = |m − k|.
- Σ_{h≥1}min(1, K²/h²) ≤ 3K in both regimes: K²π²/6 for K < 1, and K + K²/⌊K⌋ ≤ 3K for K ≥ 1.
- Total: 2H + 4H·3K = 2H + 48M.

**Part (ii).**
- Blocks [2^j, 2^{j+1}) for 0 ≤ j ≤ ⌊log₂N⌋ number at most log₂N + 1.
- Cauchy–Schwarz over the blocks, then (i) with 2^j ≤ m.
- The m^{−it} sign is handled by conjugating the coefficients.

**Numerics.** On aligned coefficients a_m = m^{−ic} (the worst case for a window centred at c), M ∈ {1, …, 1000} and H ∈ [0.1, 100], the largest ratio is 0.403 (M = 1, H = 100; it tends to ½ as H → ∞ when M = 1). So the constant 2 in 2H is not sharp but is safe.

### 3.4 Prop R and the choice of X, Y (brief item 4)

**Where the exponent comes from.**
- The mollified mean square picks up T^{1+θ}X^{2−2σ\*}Y^{−2κ′} from the shift to Re = σ\*.
- The shift uses (MS_θ) and the *pointwise* bound |M_X(σ\* + iτ)| ≤ CX^{1−σ\*+η}.
- With σ\* → ½, X = T^κ and Y = T^{1+κ}, all three terms are T^{1−κ²}, and 1 − κ² = 4σ₀(1 − σ₀). This is Carlson's exponent; the note's script, part (c), and my check (§4.3) confirm it.

**Uniformity.**
- c(κ′) ≤ e^{κ′²}√π/κ′ is uniform for κ′ ∈ [σ₋ − σ\*, σ₊ − σ\*].
- 1/(2σ₀ − 1 − 2η) is uniform because 2η < σ₋ − ½. In §6, η_R = η/60 and σ₋ − ½ = κ/2 − η > η.
- The residue bound E₃′ is uniform in σ₀.

**Other checks.**
- J + v ⊂ [T/2, 3T] for |v| ≤ T/4 and T ≥ 8.
- a_X(1) = 1 and a_X(k) = 0 for 1 < k ≤ X.
- |a_X| ≤ d_{2n}.
- The only defect is F1.

### 3.5 From T1 to (D) (brief item 5)

**Right side.** Take σ = ½ + δ and ε = 2δ² ∈ (0, 2δ). Then N ≤ C T^{1−4δ²+2δ²} = C T^{1−2δ²}.

**Left side.**
- At height ≥ H′ (≥ H_χ, and beyond the pole heights of L and L\* on [−1, 2]), L = Φ·L\*(1−·) holds identically and Φ is zero-free.
- So a zero ρ with β < ½ − δ and T ≤ γ ≤ 2T gives a zero 1 − ρ of L\* of the same order, with real part > ½ + δ and height in [−2T, −T].
- T1 for χ⁻¹ ∈ U[F] (proved for all χ) at negative heights bounds these.

**Edge cases.**
- |β − ½| ≥ ½ is impossible at large height (Lemma 2.3(i), (ii)).
- Low heights contribute O(1).
- Zeros of the completed and explicit-formula versions agree at height > H_χ (Lemma 2.3(iv), and the r9 U1 `rfl` link).

This is (D) in the form round 8 states it, and in the form B5 step 3 uses (both off-line sides; review_r9 §3.3).

### 3.6 Littlewood and Jensen (brief item 6)

**Jensen.** Mathlib's `AnalyticOnNhd.sum_divisor_le` (JensenFormula.lean:384) reads:
- hypotheses: 0 < |r|, |r| < |R|, 1 ≤ M, `AnalyticOnNhd ℂ f (closedBall c |R|)`, f c ≠ 0, and ‖f z‖ ≤ M on `sphere c |R|`;
- conclusion: Σᶠ_u divisor f (closedBall c |r|) u ≤ log(M/‖f c‖)/log(R/r).

The note's (L8) is this statement, with "analytic on the closed disc" meaning analytic at each point of it. That holds in every use, because h is holomorphic on a larger region at large height.

**Lemma 2.9.**
- G(z) = ½[h(z + iT′) + conj h(conj z + iT′)] is analytic on the conjugation-symmetric disc.
- G = Re h on the real axis, G(x₁) ≥ ½, and |G| ≤ B.
- Jensen with radii (r, 2r) allows at most log(2B)/log 2 real zeros.
- Each of the ≤ k + 1 pieces keeps h in a closed half-plane minus 0, so the argument moves by ≤ π per piece.

**Lemma 2.8.**
- The domain R minus the slit is simply connected, with the slit touching ∂R only on the left edge.
- The upper side of the slit is run eastward and the lower side westward, with jump 2πi(β_j − σ₀).
- Im F is continuous along P (bottom, right, top).
- A change of branch by 2πk cancels between the two horizontal integrals.

**Application in §6.**
- Re h ≥ ¾ on Re = 2, so the principal branch there gives corner values in (−π/2, π/2), as Lemma 2.9 needs.
- B ≤ T^C by (L2) on [−1, 5] and |M_X| ≤ X³.
- Every zero of L in the window is a zero of h = LM_X(2 − LM_X) of at least the same order. The other zeros of h have β ≥ σ₀′ and only add non-negative terms.

### 3.7 [M] audit

- §9 lists M1–M12. Each appears only as an attribution (Carlson, Littlewood, Montgomery–Vaughan, Iwaniec–Kowalski), as context (dihedral forms, GL(2) literature, (S)), or as the note's own "nothing stronger is known" (M6–M7). None is a premise of Lemma 2.1–2.9, Prop A, 4.1, R, 7.1, Theorem 1, 7.2, Corollary 2 or Prop 7.3. **The claim holds.**
- Settled locally:
  - **M11.** "Littlewood" does not occur anywhere in Mathlib's source at `fc4f59e5`. The project's two mentions are unrelated (Hardy–Littlewood maximal function; Littlewood's gap theorem in a docstring). Consistent with M11.
  - **M12.**
    - Montgomery 1969, Theorem 1 (4)–(5), p. 346: the (Q²T)^{3(1−σ)/(2−σ)} and (Q²T)^{2(1−σ)/σ} bounds with (log QT)^{13} are visible in the text layer.
    - Hinz p. 168: sums over Nq ≤ Q and primitive characters of the narrow ideal class group mod q, so finite order only. This matches the note.
    - Hinz's single-modulus threshold δ > ½ − 1/(2n) (sources_SD [C]) is worse than Theorem 7.2's δ > ½ − 1/n. That is not suspicious: Hinz's bounds are large-sieve averages, uniform in Q.
  - Büthe §4.2: the Γ-factors Γ((s + iφ_j + n_j)/2) at real places and Γ(s + iφ_j + |n_j|/2) at complex places. They agree with (L5) and with d_L = r₁ + 2r₂ = n, the degree in (L4).

---

## 4. Numerics (brief item 7)

### 4.1 The note's script

`nice -n 10 python3 -I num/zdq_bs12_checks.py` reproduces `num/zdq_out_bs12_checks.txt` **byte for byte**:
- (a) worst ratio 0.1564;
- (b) |diff| = 5.99·10⁻¹⁵, 9.96·10⁻¹⁴ and 5.05·10⁻¹⁵, with |E₂| ≈ 1.7–3.8·10⁻⁴;
- (c) e₁ = e₂ = e₃ = 4σ₀(1 − σ₀).

The (b) check is sensitive to the signs of E₁ (|E₁| ≈ 0.1–0.9) and E₂. However, ζ_{ℚ(i)} is self-dual, so it cannot detect a λ ↔ λ\* mix-up.

### 4.2 Independent check of Prop A on a non-self-dual L-function [C]

- **Setup.** L(s, χ) for the odd complex character mod 5 with χ(2) = i (degree 1; Prop A is "any degree"). Φ(s) = (τ(χ)/(i√5))(π/5)^{s−½}Γ((2−s)/2)/Γ((1+s)/2), λ\* = χ̄, and E₃ = 0.
- **Functional equation.** Holds to 3·10⁻²¹.
- **Results.**

| s | Z | N | A | \|L − AFE\| | \|E₁\| | \|E₂\| |
|---|---|---|---|---|---|---|
| 0.5 + 40i | 10 | 60 | 2 | 9.9·10⁻¹³ | 1.62 | 2.2·10⁻³ |
| 0.7 + 25i | 7 | 40 | 3 | 2.2·10⁻¹⁴ | 0.46 | 4.8·10⁻³ |

- **Sensitivity.** Using χ in place of χ̄ in P_N changes ΦP_N by 2.5–3.3. So the dual bookkeeping is confirmed.
- Script in the Appendix (A.1).

### 4.3 Exponent bookkeeping with η > 0 [C]

The script draws 2·10⁵ random (σ, ε), with η = ε/16, σ\* ∈ (½, ½ + η] and σ₀′ ∈ [σ₀ − η, σ₀]. It checks:
- σ\* < σ₋;
- max of the three terms, plus Prop R's η, is ≤ 1 − κ² + 10η;
- the right edge is ≤ 1 − κ²;
- 1 − κ² + 10η ≤ 4σ(1−σ) + 14η, and 14η < ε.

Result: **0 violations**. The same script checks every exponent of Prop 4.1 (10⁵ cases, 0 violations), the E₂ condition at A = 2 + 3/ε₁, and the exponents of Prop 7.1 for n = 3, 4, 5. Script in the Appendix (A.2).

---

## 5. Summary

**Is (D) for quadratic Hecke L-functions now established on paper? Yes.**
- For every quadratic field F and every unitary Hecke character χ of F (finite order or Größencharakter, any infinity type), and every δ > 0: #{ρ : |β − ½| > δ, T ≤ ±γ ≤ 2T} ≪_{χ,δ} T^{1−2δ²}.
- The proof is Carlson's method:
  1. a smoothed approximate functional equation, which is an exact identity;
  2. the degree-2 mean square ≪ T^{1+ε} on every line σ ∈ [½, 1), with the dual sum of length T^{1+ε₁} handled directly;
  3. a mollifier reduction;
  4. Littlewood's lemma, with Jensen from Mathlib.
- I checked every step. The only defect (F1) is a write-up gap in Prop R: O(1) pointwise terms are not integrated. It is repaired in one line by Lemma 2.6 and does not touch the application.
- The analytic inputs are exactly the Lean statements (L1)–(L5) as quoted. They are read, not compiled, and their import closure contains no `sorry` and no `axiom`.
- No [M] item is used.

**Consequences for round 9's table.**
- The row "Gap O, edge case |a − ½| = α" closes for quadratic fields, every type, through B5. B5 was refereed and holds (U2).
- Its other input, (N), holds after a short instantiation of the generic Lean upper count (U3).
- The same remaining factors apply as for ζ and Dirichlet: the #7871 port, the formalisation and C5.
- The rows needing (S) (Gap O for Hecke degree ≥ 2 at a = ½, and the Gap-B range) are unchanged, as the note says.

**Degree n ≥ 3.** Theorem 7.2 ((D) for δ > ½ − 1/n, every unitary χ) holds. Prop 7.3 correctly shows that this is the limit of *Prop R* fed by AFE + mean values. "The obstruction is the mean square" should be read as relative to that reduction (U4).

**Uniformity in χ.** Not addressed, as the note says (U5). It is not needed for B5 per type.

---

## Appendix: check scripts (run from a temporary directory, now deleted)

### A.1 `afe_dual.py`: Prop A for a non-self-dual L-function

```python
import mpmath as mp
mp.mp.dps = 20
q = 5; chi = [0, 1, 1j, -1j, -1]; a = 1            # odd character mod 5, chi(2) = i
chib = [mp.conj(c) for c in chi]
tau = mp.fsum(chi[n % q] * mp.exp(2j * mp.pi * n / q) for n in range(1, q))
eps = tau / (1j**a * mp.sqrt(q))
Phi = lambda z: eps * (mp.pi / q)**(z - 0.5) * mp.gamma((1 - z + a) / 2) / mp.gamma((z + a) / 2)
L = lambda z: mp.dirichlet(z, chi); Ld = lambda z: mp.dirichlet(z, chib)
W = lambda y: mp.erfc(mp.log(y) / 2) / 2
for (sig, t, Z, N, A) in [(0.5, 40, 10, 60, 2), (0.7, 25, 7, 40, 3)]:
    s = mp.mpc(sig, t)
    S1 = mp.fsum(chi[m % q] * W(mp.mpf(m) / Z) * mp.power(m, -s) for m in range(1, 60000))
    PN = lambda z: mp.fsum(chib[m % q] * mp.power(m, z - 1) for m in range(1, N + 1))
    RN = lambda z: Ld(1 - z) - PN(z)
    e0 = (1 - sig) / 2
    f1 = lambda v: (lambda u: Phi(s+u)*PN(s+u)*mp.exp(u*u)*mp.power(Z, u)/u)(mp.mpc(e0, v))
    f2 = lambda v: (lambda u: Phi(s+u)*RN(s+u)*mp.exp(u*u)*mp.power(Z, u)/u)(mp.mpc(-A, v))
    E1 = mp.quad(f1, [-8, -3, 0, 3, 8]) / (2*mp.pi); E2 = mp.quad(f2, [-8, -3, 0, 3, 8]) / (2*mp.pi)
    print(sig, t, abs(L(s) - (S1 + Phi(s)*PN(s) - E1 - E2)), abs(E1), abs(E2))
```

### A.2 `expo.py` (core): §6 exponent bookkeeping

```python
import numpy as np
rng = np.random.default_rng(7); bad = 0
for _ in range(200000):
    sig = rng.uniform(0.5001, 0.9999); eps = rng.uniform(1e-6, 2*sig - 1)*0.999999
    eta = eps/16; s0 = sig - eta; k = 2*s0 - 1
    ss = rng.uniform(0.5, 0.5 + eta); assert ss < s0 - eta
    s0p = rng.uniform(s0 - eta, s0); X, Y = k, 1 + k
    e1 = 1 + X*(1 - 2*s0p); e2 = Y*(2 - 2*s0p); e3 = 1 + eta + X*(2 - 2*ss) - 2*Y*(s0p - ss)
    eR = 1 - 2*X + 2*X*(eta/60)
    ok = (max(e1, e2, e3) + eta <= 1 - k*k + 10*eta + 1e-12 and eR <= 1 - k*k + 1e-12
          and 1 - k*k + 10*eta <= 4*sig*(1 - sig) + 14*eta + 1e-12 and 14*eta < eps)
    bad += (not ok)
print("violations:", bad)       # 0
```
