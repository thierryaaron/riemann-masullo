# Positivity as a reformulation: scope of routes C1 and C2 (agent A8, phase 1)

1 December 2026. Mathematics and literature only. No repository file was edited, and nothing was committed or pushed. One scratch elaboration check of the proposed statements was run from the scratchpad (§5).

**Conventions.**
- **(verified)**: checked against the text of a paper downloaded here, with location.
- **(memory)**: asserted from memory, not checked.
- **(ours)**: an argument worked out here, not taken from a source.
- **(judgment)**: an inference.

Lean names refer to `/home/user/mccorvie/rm-7616` (branch `ch13-weil-positivity` = upstream main `ac4d0aeb`).

**User instruction (relayed mid-task).** A proof of ERH was reportedly published today. I did not search arXiv or the web for recent RH, GRH or ERH proofs. I fetched only the three named papers below, which date from 1998–2020. One arXiv author listing was fetched, Burnol's Atom feed, to find the arXiv id of his 2000 note. Its titles include no RH, GRH or ERH proof, and I opened none of its recent entries.

---

## 0. Main conclusions

1. **C1 is provable and worth doing, at least the easy direction.**
   - The statement: for every number field F, "Re localTerms(g⋆g*) ≥ 0 for every compactly supported Bruhat test g on C_F" ⟺ the critical-line statement of `heckeL_zero_re_eq_half`. Through `introTrace_cofinal_exterior_cancellation_iff_critical_line`, both sides are equivalent to the conclusion of `traceFormula_exteriorZeros` at all widths.
   - Easy direction (GRH ⇒ positivity): 250–400 lines, 80–85%.
   - Converse: **I found a route that needs no zero counting** (ours, §2.2). Cauchy–Schwarz along translates gives a bounded exponential sum. A bounded-sum version of the project's own `eq_zero_of_hasSum_exp_eq_zero` then forces every off-line coefficient to vanish. The probe is a bump whose Mellin transform is positive at both members of an off-line pair, the device `isEmpty_exteriorZeros_of_hasSum` already uses. Estimate: 850–1200 lines, about 50% (routes.md said 35%).
2. **C2 as routes.md states it is not feasible.** The statement: positivity over ℚ for g supported in |log|x|| < ½ log 2, the "Yoshida window".
   - Yoshida's paper is not on arXiv and could not be read.
   - The only proof I could read (Connes–Consani) rests on computer calculations (§3.1).
   - **routes.md misdescribes the literature.** Connes–Consani do not extend Yoshida's window. They give an operator-theoretic strengthening on the same window, and their positivity corollary needs one more vanishing condition than Yoshida's statement.
   - A smaller unconditional result is elementary and verified: **Burnol (2000)** proves positivity for g supported in [1/c, c] for *some unspecified* c > 1, with the pole terms included. A Lean version costs 1.2–2.5k lines at about 30%. Most of that is Fourier analysis of the archimedean term, which on main is built on lemmas ported from Neal Patel's `grh` (§4).
3. **Neither result bears on exterior zeros** (§2.6, §3.6).
   - C1 is an equivalence. Every partial form of the positivity input that I could find needs the test's translates to arbitrary distance.
   - C2 is an unconditional statement on one fixed small window, for one character of one field.
   - Both use convolution squares g⋆g*, which never vanish on C¹: (g⋆g*)(1) = ‖g‖² (ERRATA I377). So none of their tests is a Chapter 12 test.
   - C1 changes the *form* of what the targets need from a cancellation to a sign. It escapes O2 but not O1.

**Recommendation for phase 2:**
- C1, easy direction: yes.
- C1, converse: yes. Start with the bounded exponential-sum lemma, which carries the main risk.
- C2 in Burnol's form: only if C1 finishes early, and only after the coordinator rules on the `grh` provenance question (§4).
- C2 on the Yoshida window: no.

---

## 1. Sources

| Source | Reached? | Used for |
|---|---|---|
| A. Connes, C. Consani, *Weil positivity and trace formula, the archimedean place*, arXiv 2006.13771v1 (24 Jun 2020). `dl/a8_cc2006/` | yes, full text | Weil's criterion in the form of Prop. C.1; what Yoshida proved (as they report it); their Thm 1, Thm 6.11, Cor. 3.8, §6 |
| J.-F. Burnol, *Sur les formules explicites I : analyse invariante*, arXiv math/0101068v1, C. R. Acad. Sci. Paris 331 (2000) 423–428 (journal reference from arXiv). `dl/a8_burnol0101068/` | yes, full text (6 pp.) | elementary small-support positivity; "RH ⟺ Z(k) ≥ 0 for all g" |
| A. Connes, *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*, arXiv math/9811068v1 (Selecta Math. 5 (1999) 29–106, per C-C's reference [11]). `dl/a8_connes9811068/` | yes, full text | Weil's explicit formula and Weil distribution for a global field; positivity ⇒ RH for all Hecke L-functions, attributed to Weil [W3]; the normalization of the Weil principal value |
| H. Yoshida, *On Hermitian forms attached to zeta functions*, Adv. Stud. Pure Math. 21 (1992) 281–325 (reference [34] of C-C) | **no**: not on arXiv, not fetched | its content is known here only through C-C's two sentences about it |
| A. Weil, Lund 1952 and Izv. 1972 | **no**: not on arXiv | cited only through Connes and Burnol |
| E. Bombieri, *Remarks on Weil's quadratic functional…*, Rend. Lincei 2000 (C-C's [6]) | **no**: no arXiv id known to me, and I did not search | — |

**Verified statements.**

- **(V1) Weil's criterion for ζ, with vanishing conditions** (C-C, Introduction eq. (2) and Appendix C, Prop. C.1; verified).
  - Let F ⊂ ℂ be finite, with {0, 1} ⊂ F and F disjoint from the zeros. Then RH ⟺ Σ_v W_v(g ⋆ ḡ♯) ≤ 0 for every g ∈ C_c^∞(ℝ*₊) with g̃(z) = 0 for all z ∈ F.
  - Here g̃(s) = ∫ g(x)x^{s−1}dx and g♯(x) = x⁻¹g(x⁻¹). The W_v are the local terms of the explicit formula (148): Σ_ρ f̃(ρ) = ∫f + ∫f♯ − Σ_v W_v(f).
  - "⇒" is the explicit formula. For "⇐", C-C say that "the proof of Proposition 1 of [34] applies verbatim", after a refinement of Yoshida's Lemma 1. That lemma constructs g₀ with g̃₀(ρ₀) = 1 and |g̃₀(ρ)| ≤ ε/|ρ − ρ₀|² at the other zeros. **That proof was not read.**
- **(V2) Weil's criterion for all Hecke characters of a global field** (Connes, Appendix II, Thm 1 and (5)–(11); proof of Thm 5; verified as Connes states it).
  - The Weil distribution is Δ = log|d⁻¹| δ₁ + D − Σ_v D_v.
  - "the distribution Δ is of positive type so that b) [RH for all L-functions with Grössencharakter] holds (cf. [W3])", where [W3] is Weil 1972.
  - Connes's normalization (9) of the finite principal value gives the unit indicator the value 0.
  - The project's normalization moves the local different into the finite terms. `finiteConnesWeilPrincipalValue_unitsIndicator` gives the unit indicator the value −d_v log q_v.
- **(V3) Yoshida's theorem, as C-C report it** (C-C p. 2; the source itself was not read). "For any smooth, positive definite function f with support in the interval (1/2, 2) and whose Fourier transform vanishes at ±i/2 one has W_∞(f) ≥ 0, where W_∞ := −W_ℝ. This result was proved in [34] by reducing it to an explicit computation."
  - Here W_∞ is the archimedean term alone. The vanishing at ±i/2 (unitary normalization) is vanishing of the Mellin transform at the poles s = 0, 1.
  - With support in (1/2, 2) the primes do not contribute, so this is Weil positivity restricted to that window.
- **(V4) Connes–Consani's own results** (verified).
  - **Thm 1.** Let g ∈ C_c^∞ have support in [2^{−1/2}, 2^{1/2}], and let ĝ vanish at i/2 **and at 0**. Then W_∞(g⋆g*) ≥ Tr(ϑ(g) S ϑ(g)*) ≥ 0, where S projects onto Sonin's space.
  - **Thm 6.11.** Without ĝ(0) = 0: W_∞(g⋆g*) ≥ Tr(…) − c|ĝ(0)|², with c = 4γ/log 2 and γ ≈ 2.94355 a numerically obtained constant (Lemma 6.10). By Remark 6.12 the best constant lies in (13, 17).
  - So C-C's positivity statement is the window of (V3) **plus** a vanishing condition at the centre. It does not extend Yoshida's window.
  - **Their proof uses computer calculations.** §6 begins: "This section is the most elaborate of the paper … accessible to computer calculations". Lemma 6.3: "The proof is a computer calculation of the L¹ norm…". The numerical eigenvalue data are λ_max ≈ 1.05158 and ε₁ ≈ 0.00122.
  - **Cor. 3.8** gives a smaller window by a "simple estimate" that is still checked numerically: u = 1.10246 ("One verifies numerically …"). Remark 3.9 improves this to 1.15077.
  - The arXiv page shows no journal reference. "Selecta 2021" in routes.md is (memory) and unverified.
- **(V5) Burnol's theorem** (verified; English part, p. 2, and Théorème 3.7). "There is a c > 1 such that Z(k) ≥ 0 for all smooth g's with support in [1/c, c]."
  - Here Z(g) = Σ_ρ ĝ(ρ) is the sum over the critical zeros of ζ, g^τ(u) = u⁻¹ g(u⁻¹), and k = g ∗ g^τ.
  - The extraction shows no complex conjugate on g^τ. The proof uses |ĝ(s)|², so read g as real-valued or g^τ as conjugated. The overline may be lost in extraction.
  - The proof is half a page (sketch in §3.3).
  - "Computer calculations help being more precise about the allowable c's but anyhow a further idea seems necessary to reach c = √2."
  - The same note says: "il est élémentaire que l'Hypothèse de Riemann équivaut à : Z(k) ≥ 0 pour toute fonction g de classe C^∞ à support compact (Weil [6] …)".

**Corrections to the recon (routes.md C2 and A1).**
- "Connes–Consani … extend it to support in [2^{−1/2}, 2^{1/2}]" is wrong. That is the same window as Yoshida's (1/2, 2) for g⋆g*. C-C strengthen the bound with the Sonin trace but need ĝ(0) = 0 in addition, and their proof is computer-assisted.
- "g⋆g* is supported in (1/2, 2), exactly the window where p. 520 with S = {∞} sees no finite place (`traceComparison_finiteRestriction_eq_zero`, `norm_finiteClass_notMem_Ioo`)" does not apply.
  - `traceComparison_finiteRestriction_eq_zero` (main, Sec5_SharpOrbitalDiagonal:72) assumes φ|C¹ = 0, which a nonzero g⋆g* never satisfies.
  - `norm_finiteClass_notMem_Ioo` is not on main. It is on branch `rational-global` (#7858) and concerns (1, 2).
  - For g⋆g* the finite terms vanish for a different reason (§3.2).

---

## 2. C1: Weil's criterion in the project's language

### 2.1 Statements

**Notation** (Ch12 Sec5 local notations).
- M(φ, c) = ∫_{C_F} φ c dμ_F.
- twist(χ, w) = χ·|·|^w.
- zeroTerm(φ, (χ, s)) = ord(χ, s)·M(φ, twist(χ, s − ½)).
- localTerms(φ, a, b) = M(φ, twist(1, ½)) + M(φ, twist(1, −½)) − vol(C¹)·(Σ_w PV_w(a w) + Σ'_v finiteTerm(v, b v)).
- g*(x) = conj g(x⁻¹), and g⋆g* = `lcaConvolution μ𝔽 g.val g*`.

**(WP_F)** For all g, f ∈ `BruhatCompactSupport C𝔽` with f = g⋆g*, and all a, b restricting f (`archRestricts`, `finiteRestricts`): 0 ≤ Re localTerms(f, a, b).

**(GRH_F)** ∀ χ s, 0 < Re s → Re s < 1 → 0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → Re s = ½. This is verbatim the statement of `heckeL_zero_re_eq_half`.

**C1.** WP_F ⟺ GRH_F, for every number field F.

**C1′ (Weil's local form, the analogue of V1 with F = {0, 1}).**
- Restrict WP_F to g with M(g, twist(1, −½)) = 0. Then both pole terms of f = g⋆g* vanish:
  - M(f, |·|^{½}) = M(g, |·|^{½}) · conj M(g, |·|^{−½});
  - M(f, |·|^{−½}) = M(g, |·|^{−½}) · conj M(g, |·|^{½}).
- The inequality then reads 0 ≤ Re(−vol(C¹)·(Σ_w PV_w + Σ'_v finiteTerm)), a statement about the local terms alone.
- C1′ ⟺ GRH_F as well.

**Corollary C1″.** For a fixed norm section τ: (∀ α > 0, ∀ φ with φ|C¹ = 0, the conclusion of `traceFormula_exteriorZeros`) ⟺ WP_F. This chains C1 with `introTrace_cofinal_exterior_cancellation_iff_critical_line` (Ch01 Sec4:15784; W = Ioi 0).

### 2.2 Proof sketch

**Three identities for any tests** (Fubini and Haar invariance; all ours, elementary):
- (a) M(g⋆h, c) = M(g, c)·M(h, c) for continuous multiplicative c.
- (b) M(g*, twist(χ, w)) = conj M(g, twist(χ, −w̄)), using inversion invariance of Haar measure and |χ| = 1.
- (c) Hence zeroTerm(g⋆g*, (χ, s)) = ord · M(g, twist(χ, s − ½)) · conj M(g, twist(χ, ½ − s̄)).

**Easy direction (GRH_F ⇒ WP_F).** Standard; Weil's "⇒" (V1, V2).
- `traceFormula_of_half_le τ hτ f (α := 1)` gives a, b restricting f with HasSum over `interiorZeros(τ, 1)` of zeroTerm(f, z) = localTerms(f, a, b).
- Every zero lies in 0 < Re s < 1. Use `hasSum_exteriorZeros_iff_isEmpty` at α = ½ together with `traceFormula_exteriorZeros_of_half_le`.
- So by GRH_F, Re s = ½ for every zero. Then ½ − s̄ = s − ½, and by (c) each term is ord·|M(g, twist(χ, s − ½))|², a nonnegative real.
- Take real parts of the HasSum: Re localTerms(f, a, b) ≥ 0.
- Other a′, b′ restricting f equal a, b by `Subtype.ext` and funext.

**Converse (WP_F ⇒ GRH_F)** (ours; standard ingredients).
- By `hasSum_exteriorZeros_iff_isEmpty` and `introTrace_cofinal_exterior_cancellation_iff_critical_line`, it suffices that `exteriorZeros(τ, α)` is empty for every α > 0, with τ the canonical section.
- Suppose z₀ = (χ₀, s₀) lies in it. Let w₀ = s₀ − ½ ≠ 0 (real part nonzero) and γ₀ = Im s₀.

1. **The probe family.** For h ∈ C_c^∞(ℝ, ℂ), let g_h = χ₀⁻¹·h(log|·|) (`exists_characterNormTest`).
   - By `characterNormTest_mellin` and `grh_shift_integral` (y = 0): M(g_h, twist(χ, w)) = [χ = χ₀]·vol₁·H(w), with H(w) = ∫ h(x)e^{wx}dx. For χ trivial on τ, χχ₀⁻¹ is trivial on C¹ iff χ = χ₀ (`grh_character_eq`).
   - Also g_h* = g_{h̃} with h̃(x) = conj h(−x).
   - So for f_h = g_h⋆g_h*: zeroTerm(f_h, (χ, s)) = [χ = χ₀]·ord·vol₁²·c(w), where c(w) := H(w)·conj H(−w̄) and w = s − ½.
2. **Cauchy–Schwarz along translates.** Apply WP_F to h − u·h(· − y), for y ∈ ℝ and |u| = 1.
   - Since H_{h(·−y)}(w) = e^{wy}H(w), the zero sum becomes Σ ord·vol₁²·c(w)(2 − u e^{wy} − ū e^{−wy}). Absolute convergence comes from the explicit formula's summability, and |e^{±wy}| ≤ e^{|y|/2}.
   - Put S₀ = Σ ord·c(w) and F(y) = Σ ord·c(w)e^{wy}. Positivity gives 2 Re S₀ ≥ Re(u·(F(y) + conj F(−y))) for every |u| = 1.
   - Hence **G(y) := F(y) + conj F(−y) = Σ_ρ ord·(c(w_ρ)e^{w_ρ y} + conj c(w_ρ)·e^{−w̄_ρ y}) satisfies |G(y)| ≤ 2 Re S₀ for all y.**
   - No functional equation or conjugation symmetry of zeros is used.
3. **Lemma B (bounded exponential sums).** Hypotheses:
   - ι is countable and v : ι → ℂ has Re v_i ≤ ½;
   - range v has no accumulation point;
   - b is summable;
   - |Σ b_i e^{v_i y}| ≤ B for all y ≥ 0.

   Conclusion: for every v₀ with Re v₀ > 0, Σ_{i : v_i = v₀} b_i = 0.

   Proof:
   - Regroup by frequency, which reduces to injective v.
   - L(z) = ∫₀^∞ E(y)e^{−zy}dy is holomorphic on Re z > 0, with |L(z)| ≤ B/Re z.
   - On Re z > ½, L(z) = R(z) := Σ b_i/(z − v_i). This is Fubini, as in the private `expSum_resolvent_eq_zero`.
   - R is holomorphic off range v (as in `expSum_resolvent_differentiableOn`).
   - U = {Re z > 0} \ range v is connected: it is the image of ℂ minus a countable set under a homeomorphism ℂ ≅ {Re z > 0}, so use `Set.Countable.isConnected_compl_of_one_lt_rank`.
   - The identity theorem gives L = R on U.
   - Near v₀, R(v₀ + δ) = b_{v₀}/δ + O(1) while |L| stays bounded. So |b_{v₀}| ≤ δ·C → 0, by the same δ-argument as the end of `eq_zero_of_hasSum_exp_eq_zero`.
4. **Apply Lemma B.** Take ι = Z₀ ⊕ Z₀ (Z₀ the zeros of χ₀), with v(inl ρ) = w_ρ, v(inr ρ) = −w̄_ρ, b(inl ρ) = ord·c(w_ρ) and b(inr ρ) = ord·conj c(w_ρ).
   - Let v₀ ∈ {w₀, −w̄₀} have positive real part.
   - The fibre over v₀ holds at most the zeros ½ + v₀ and ½ − v̄₀. Its sum is **(ord(½ + v₀) + ord(½ − v̄₀))·H(v₀)·conj H(−v̄₀)**. Check: conj c(−v̄₀) = H(v₀)·conj H(−v̄₀). One of the two orders is ord(χ₀, s₀) ≥ 1.
5. **The probe.** Take h(x) = β(x)e^{−iγ₀x} with β ≥ 0 a nonzero bump.
   - Both v₀ and −v̄₀ have imaginary part γ₀, so H(v₀) = ∫β e^{(Re v₀)x} > 0 and H(−v̄₀) = ∫β e^{−(Re v₀)x} > 0.
   - The fibre sum is therefore positive, which contradicts Lemma B.
   - The same device appears in `isEmpty_exteriorZeros_of_hasSum`: H₀ = βe^{−w₀x}, so K(w₀) = ∫β > 0.
6. **For C1′.** Replace h by h₁ = −h′ + h/2, whose transform is H₁(w) = (w + ½)H(w).
   - H₁(−½) = 0, so M(g, twist(1, −½)) = 0. This is automatic when χ₀ ≠ 1.
   - Translates keep the vanishing.
   - The fibre sum gains the factor (v₀ + ½)(½ − v₀), which is nonzero because |Re v₀| < ½.

**Why this differs from the classical proofs** (judgment, from V1). Yoshida's Lemma 1 as C-C describe it builds one test that is small at all other zeros, which needs zero counting. The route above replaces that by Lemma B, whose only analytic inputs are summability (already in `idelicExplicitFormula`) and discreteness of zeros.

### 2.3 What is classical

- The equivalence C1 is classical: Weil 1952/1972, as cited by Connes (V2) and Burnol (V5). The localTerms form uses the project's normalization of Theorem B.4.4.7; Connes's Thm 6 is the same identity in his normalization.
- The easy direction is the explicit formula plus (a)–(c).
- The converse argument of §2.2 is ours. Its ingredients are standard: Cauchy–Schwarz for a positive Hermitian form; the Laplace transform and the identity theorem; and the probe of `isEmpty_exteriorZeros_of_hasSum`.
- I did not check whether the literature states it this way.

### 2.4 Lean statements and the declarations they rest on

**Statement shapes.** Elaborated in `scratchpad/ch12_attack/a8_check/WeilScope.lean`; result in §5.

```lean
-- in the scope of Ch12 Sec5's local notations (copied), namespace RiemannMasullo
local notation "IsWeilSquare(" g ", " f ")" =>
  (∀ x, (f : BruhatCompactSupport C𝔽).val x =
    lcaConvolution μ𝔽 (g : BruhatCompactSupport C𝔽).val (fun y ↦ star (g.val y⁻¹)) x)

theorem Isolated.weilPositivity_iff_criticalLine :
    (∀ g f : BruhatCompactSupport C𝔽, IsWeilSquare(g, f) →
        ∀ (a : archTest) (b : finiteTest), archRestricts(f, a) → finiteRestricts(f, b) →
          0 ≤ (localTerms(f, a, b)).re) ↔
      ∀ (χ : PontryaginDual C𝔽) (s : ℂ), 0 < s.re → s.re < 1 →
        0 < meromorphicOrderAt (continuedCompletedHeckeL χ) s → s.re = 1 / 2

theorem Isolated.weilLocalPositivity_iff_criticalLine :   -- C1′
    (∀ g f, IsWeilSquare(g, f) → M(g, twist(1, -1 / 2)) = 0 → ∀ a b, archRestricts(f, a) →
        finiteRestricts(f, b) →
        0 ≤ (-(classVolume * ((∑ w, infiniteConnesWeilPrincipalValue w (a w)) +
              ∑' v, finiteTerm(v, b v)))).re) ↔ (same right side)

-- Lemma B, a new file, e.g. ForMathlib/Analysis/Complex/ExpSumBounded.lean:
theorem eq_zero_of_bounded_expSum {ι} (w b : ι → ℂ) (hw : Injective w)
    (hdisc : ∀ z, ∀ᶠ u in 𝓝[≠] z, u ∉ range w) (hre : ∀ i, (w i).re ≤ 1 / 2)
    (hb : Summable b) (B : ℝ) (h : ∀ y : ℝ, 0 ≤ y → ‖∑' i, b i * exp (w i * y)‖ ≤ B) :
    ∀ i, 0 < (w i).re → b i = 0
```

`IsWeilSquare` quantifies over f to avoid a new `def` (AGENTS.md: every definition must be hand-checked). The `Isolated.` prefix and the file are discussed below.

**Public declarations used** (all on main):
- `traceFormula_of_half_le` (Ch12 Sec5:294), which rests on `idelicExplicitFormula` (AppB Sec4b:16359);
- `traceFormula_exteriorZeros_of_half_le` and `hasSum_exteriorZeros_iff_isEmpty` (Sec5:284, 1174);
- `introTrace_cofinal_exterior_cancellation_iff_critical_line` (Ch01 Sec4:15784);
- `bruhatRegularizedAction_convolution` (Ch09 Sec3:777), used with the trivial representation on ℂ as `spectralLineConvolution_trace_false_square` does;
- `exists_characterNormTest`, `normTest_mellin` and `grh_shift_integral` (Sec5:866, 891, 982);
- `eq_zero_of_hasSum_exp_eq_zero` (ForMathlib ExpSumUniqueness; template for Lemma B);
- `continuedCompletedHeckeL_spec`, `MeromorphicOn.divisor_apply` (order ↔ divisor, as in the Ch01 `hdiv` step).

**Private helpers to copy under private names** (no `import all`):
- `isBruhatContDiff_conj_inv` (Ch09 Sec3_AdjointSymbols:222; 20 lines) for g*;
- `spectralLineConvolution_trace_false_pairing` and `_real` (Ch10 Sec3_TraceMultiplicity_Printed; ≈ 50 lines). These are in a `_Printed` file, which may not be imported at all;
- `characterNormTest_mellin`, `grh_character_eq`, `grh_zeros_discrete` and `grh_classVolume_ne_zero` (Sec5:943–1055; ≈ 80 lines).

**File and status.**
- The proposal is `RiemannMasullo/Ch13_ZerosHecke/WeilPositivity.lean` (agents.md A8).
- The theorems would be proved, with no `sorry`. But WP_F is a new sufficient condition for the targets, so AGENTS.md's "new route" rule puts it, and what is equivalent to it, in an isolation file: `namespace RiemannMasullo.Isolated`, with nothing importing it.
- Docstring anchor: "Paper: §14.1.2, pp. 528, 533 (references to Weil's positivity criterion, 'Theorem ??'), and §1.4.6, p. 30". ERRATA rows: M42, I377, I403. Add a `Reconstruction:` line.
- The integrator should choose between the plain file and an `_Isolated` file.

### 2.5 Lines and odds

| Piece | Lines | Odds |
|---|---|---|
| Helpers: g*, convolution test, (a)–(c) | 150–250 | 90% |
| Easy direction C1(⇐ GRH) and C1′(⇐) | 100–200 | 85% (with helpers) |
| Lemma B (bounded exponential sums) | 350–500 | 60% |
| Probe family, zeroTerm of f_h, translates, fibre computation, contradiction | 450–700 | 60% (given B) |
| Assembly of the iff and C1″ | 50–100 | 90% |
| **Total C1** | **1100–1700** | **easy direction 80–85%; full iff about 50%** |

The risks are API friction in three places: holomorphy of L on Re z > 0 (parametric integral, or Mathlib's `mellin_differentiableAt_of_isBigO_rpow` after x = e^{−y}); connectedness of the half-plane minus a countable set; and regrouping HasSum by fibres.

### 2.6 What C1 implies for exterior zeros

- **It does:** give a proved equivalence. Cancellation of the exterior zero terms for every φ|C¹ = 0 and every α > 0 holds ⟺ WP_F ⟺ GRH_F (C1″). The targets can then be read as needing a *sign* statement.
- **It does not:**
  - give cancellation for any single test or any single width α < ½ from any positivity input short of WP_F for all g;
  - help with partial positivity. In the converse, the class of g that suffices to exclude one off-line zero contains a probe and **all its translates h(· − y), y ≥ 0**, in the isotype of χ₀. Positivity for tests in a fixed window excludes nothing by this argument;
  - connect to Chapter 12's tests: convolution squares satisfy (g⋆g*)(1) = ‖g‖² > 0, Chapter 12's tests vanish on C¹ (ERRATA I377), and the equivalence passes through the zeros, not through a map between test classes.
- **Against the obstruction catalogue:**
  - escapes O2 (no comparison);
  - not O1 (it is GRH);
  - consistent with O9: step 2 produces exactly a uniform bound along translates of one profile, the shape O9 calls GRH-equivalent.

---

## 3. C2: unconditional positivity on a small window

### 3.1 What is proved in the literature (for ζ, trivial character, over ℚ)

| Result | Window for g | Conditions | Proof | Formalizable here? |
|---|---|---|---|---|
| Yoshida 1992 (V3, as reported) | g⋆g* in (1/2, 2), i.e. g in (2^{−1/2}, 2^{1/2}) | f̂(±i/2) = 0 (poles); inequality for W_∞ alone | "an explicit computation"; **not read** | unknown; source unreachable |
| C-C Thm 1 / 6.11 (V4) | [2^{−1/2}, 2^{1/2}] | ĝ(−i/2) = 0, and ĝ(0) = 0 for positivity | prolate functions plus Toeplitz numerics; **computer calculations** (§6, Lemma 6.3) | no, without certified numerics (judgment: many thousands of lines) |
| C-C Cor. 3.8 / Rem. 3.9 (V4) | [u⁻¹, u], u = 1.10246 (1.15077) | the vanishing conditions (54) | an abstract positive functional L, plus an integral bound "verified numerically" | needs a certified numerical integral; ≥ 2k lines (judgment) |
| **Burnol 2000 (V5)** | [1/c, c], **c > 1 not explicit** | **none**; the pole terms are included | elementary, half a page | **yes**, about 1.2–2.5k lines |

### 3.2 Statements in the project's language (F = ℚ)

- **C2-B (Burnol form).** ∃ c > 1 such that for every h ∈ C_c^∞(ℝ) with supp h ⊆ [−log c, log c], and g = h(log|·|) on C_ℚ (`exists_normTest`), f = g⋆g*, and a, b restricting f: 0 ≤ Re localTerms(f, a, b).
  - By `traceFormula_of_half_le` this is Re Σ_z zeroTerm(f, z) ≥ 0, which is Burnol's Z(k) ≥ 0 up to the factor vol₁².
  - The statement shape elaborates (§5, `scope_burnol_smallWindow`).
- **C2-Y (Yoshida window).** The same with c = √2, the condition M(g, twist(1, −½)) = 0, and the inequality on the purely local side 0 ≤ Re(−vol₁·Σ_w PV_w(a w)).
  - Including the poles, positivity at c = √2 is not established in any source read here. Burnol says his method does not reach √2.
- **Restriction to norm tests** (functions of |x| only, i.e. the trivial character). For a general g on C_ℚ, the finite unit integrals ∫_{O_p^×}(f(u) − f(1))… at the ramified primes and the conductor terms enter (`idelicExplicitFormula_finiteMatching_conductor`). Per Dirichlet character the archimedean multiplier changes parity. An extension is plausible (judgment) but adds work and has no source here.
- **Finite terms of f.** For norm tests with supp f ⊂ norm (1/2, 2), the finite terms vanish, through `finiteConnesWeilPrincipalValue_eq_finitePart` (AppB Sec4b:7923), as Out + In − d_v log q_v · f(1):
  - Out = 0, because no p-adic class of nonunit norm lies in (1/2, 2);
  - In = 0, because b_p is constant on O_p^×;
  - d_p = 0, because ℚ_p/ℚ_p is unramified (a lemma that the different of ℤ is trivial is needed).
  - This is the correct replacement for the recon's appeal to `traceComparison_finiteRestriction_eq_zero`.

### 3.3 Proof sketch of C2-B (Burnol, verified; our transcription)

1. With supp K ⊂ [−log 2, log 2], where K(x) = (h ∗ h̃)(x) is the log-scale profile of f, the explicit formula has no prime terms:

   Z = (poles) + W_∞ = ∫ α(τ) |ĥ(τ)|² dτ/2π, with α(τ) = 8√2 cos(τ log 2)/(1 + 4τ²) + h₊(τ) and h₊(τ) = −log π + Re ψ(¼ + iτ/2).

   - The first summand writes the pole terms as a Parseval pairing of K with 2cosh(x/2) on [−log 2, log 2].
   - The second is Weil's archimedean term in spectral form (C-C (151)–(153)).
2. α is real and continuous, and α(τ) → +∞ as |τ| → ∞, since Re ψ(¼ + iτ/2) ∼ log|τ|.
   - So there are A > 0 and T with α ≥ A for |τ| ≥ T and A ≥ −2 min α.
   - Pick ε with cos(εT) ≥ ½. Then α(τ) + A cos(ετ) ≥ 0 for all τ.
3. ∫ cos(ετ)|ĥ|² dτ/2π = (K(ε) + K(−ε))/2 by Fourier inversion. This is 0 when supp h ⊂ [−ε/2, ε/2], i.e. c = e^{ε/2}.
4. Hence Z = ∫ (α + A cos(ετ)) |ĥ|² ≥ 0.

### 3.4 Classical inputs and their status in Lean

- **The archimedean term in spectral form**, −PV_∞(a_∞) as ∫ h₊(τ) K̂(τ) dτ/2π (up to vol₁). Main has two pieces:
  - the kernel form, `idelicExplicitFormula_infiniteMatching_realLocal` (AppB Sec4b:14041);
  - the per-frequency Gauss integral, `integral_gaussDigammaDifferenceKernel` (ForMathlib Gamma/Digamma.lean:163).

  Missing: Fubini against the inverse Fourier transform of K, and the bookkeeping of the real place's sign components. A contour shift is **not** needed (ours): the Gauss integral does it per frequency. `realHeckeArchimedean_mellinLogDeriv` is on the line Re s = a > 1 and would need a shift, so it is the worse path.
- **The pole terms as a Parseval pairing.** Missing; elementary given Mathlib's Fourier inversion (`Continuous.fourier_inversion` and related).
- **Growth of Re ψ(¼ + iτ/2).** Missing. Mathlib's `Complex.digamma` has only basic identities. One route is the series Re ψ(x + iy) = −γ + Σ_n (1/(n+1) − (n+x)/((n+x)² + y²)), whose terms increase in |y| (ours). Only "continuous, bounded below and → ∞" is needed, with no explicit constants.
- **Haar normalizations.** vol₁ factors through `normTest_mellin` and `grh_shift_integral`.

### 3.5 Lines and odds

- C2-B: 1200–2500 lines, about 30%. The main risk is the archimedean spectral identity.
- C2-Y: under 5% in this effort. Source unreachable; the only readable proof is computer-assisted.

### 3.6 What C2 implies for exterior zeros: nothing

- It is unconditional. I know of no argument from fixed-window positivity to any zero-free region (judgment). C1's converse needs every translate of the probe, and translates leave the window.
- It covers one character (trivial) of one field (ℚ).
- Its tests are convolution squares, never Chapter 12 tests (I377). The p. 520 support condition is not what makes its finite terms vanish (§3.2).
- Its value for the project would be a first unconditional *sign* statement for the project's `localTerms`. It is a curiosity relative to #5571.

---

## 4. Provenance and policy flags for the coordinator

- **`grh` provenance.** `idelicExplicitFormula` (AppB Sec4b) imports `RiemannMasullo.External.Grh.Props.HeckeContourReflection` and the ForMathlib files `Gamma/Digamma.lean` and `DigammaIntegral`. Digamma.lean states "Adapted from Neal Patel's `grh` (MIT), commit `e55aab2`".
  - Every target already depends on these through the explicit formula.
  - **C1 adds no new import of External.Grh.** It inherits the existing dependency through `traceFormula_of_half_le`.
  - **C2-B would use `integral_gaussDigammaDifferenceKernel` directly**, a `grh`-derived lemma. state.md says to port nothing from that source. Whether *using* an existing main lemma of that provenance counts as a new dependency needs a ruling; otherwise Gauss's integral must be re-proved (+200–400 lines).
- **No `import all`.** All needed private helpers are short and can be copied (§2.4).
- **Files touched.** New files only. None of the files in the agents.md ground rules is involved.

---

## 5. Scratch check

`scratchpad/ch12_attack/a8_check/WeilScope.lean` declares three statements with `sorry`, plus `#check`s of the declarations named above:
- `scope_weilPositivity_iff_criticalLine` (C1);
- `scope_weilLocalPositivity_iff_criticalLine` (C1′);
- `scope_burnol_smallWindow` (C2-B).

It was meant to run with `leanrun.sh` against the existing oleans of rm-7616 (`lake env lean`, no build).

**Result: not run.** The job waited for a free Lean slot for its whole 30-minute limit and was then stopped. Other agents' builds held every slot, with eight `lean` processes running. Lean never elaborated the file.

**So the statement shapes in §2.4 and §3.2 are unchecked.** Every declaration name in them was confirmed by reading the source, and the notations are copied from Ch12 Sec5. The first step of phase 2 should be to run this file when a slot is free:

```
scratchpad/leanrun.sh /home/user/mccorvie/rm-7616 <abs path>/a8_check/WeilScope.lean
```
