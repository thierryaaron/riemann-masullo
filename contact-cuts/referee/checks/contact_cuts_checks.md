# Two checks before publication

The scripts for these checks are in `referee/checks/`. The repository checkout could not be
read directly, so the Lean statements were read from local copies, which are cited by their file
names below and are not included. Trudgian's paper (arXiv:1206.1844) was read from a local text
copy, not included, and treated as data.

## Summary

1. **The halving step is correct, and so are the three thresholds, with one rounding error.**
   - Exact symmetry γ ↦ −γ (with multiplicity) turns Trudgian's count of both signs into a
     one-sided S-type bound. Its log T coefficient is half of his, and its main term is half of
     his. The only extra cost is a constant N₀/2 (zeros with γ = 0), which is o(log T).
   - So C_S = 0.1585·d enters Prop O10 exactly as the hypothesis requires: one-sided, per log T.
   - Recomputed with the referee script and with an independent implementation:

     | case | α* |
     |---|---|
     | real Dirichlet | 5.9727 |
     | Dedekind, d = 2 | 1.2171 |
     | Dedekind, d = 3 | 0.6911 |

   - **Rounding:** "1.22" is rounded up past the true 1.2171, so it should read 1.21. Likewise
     ζ's "14.36" should read 14.35; the true value is 14.3555, and the old 13.97 was also above
     its 13.9692.
2. **The finite-order argument is correct.**
   - `completedHeckeL_continuation_entire` does apply to the lifts χ ω with ω ≠ 1.
   - L = G⁻¹·Λ is legitimate; it is how the Lean code already identifies the continuation.
   - Nothing is wrong. Two Lean-level ingredients are not among the cited facts:
     - the Dirichlet-series bound |L(s)| ≤ ζ_F(Re s) for Re s > 1, in terms of the Lean
       definition of `finiteHeckeL`;
     - a Stirling-free bound Γ(x) ≤ exp(C x log x).
   - The trivial type ω = 1 is not covered and needs a pole factor.

---

## 1. The halving step and the thresholds α*

### 1.1 What Trudgian bounds (arXiv:1206.1844, §1 and §2)

N(T, χ) and N_K(T) count zeros with 0 < β < 1 and **|γ| ≤ T**, so both signs of γ.

- **Theorem 1** (T ≥ 1, χ primitive and nonprincipal mod k):
  |N(T, χ) − (T/π)log(kT/2πe)| ≤ 0.317 log kT + 6.401.
- **Theorem 2** (T ≥ 1): |N_K(T) − (T/π)log(d_K(T/2πe)^{n_K})| ≤ 0.317{log d_K + n_K log T} +
  6.333 n_K + 3.482.

### 1.2 Halving

Suppose the multiset of zeros is invariant under γ ↦ −γ. This holds when the L-function is real
on the real axis: real χ, and every ζ_K. Then

  N(T) = 2N⁺(T) + N₀,  with N⁺(T) = #{0 < γ ≤ T} and N₀ = #{γ = 0, 0 < β < 1}, a constant.

Writing M(T) for Trudgian's main term and E(T) for his error:

  |N⁺(T) − M(T)/2| = |N(T) − M(T) − N₀|/2 ≤ (E(T) + N₀)/2.

- **The main term is right.** M/2 = (T/2π)log(kT/2πe), or (T/2π)log(d_K(T/2πe)^{n_K}). Its
  density is (1/2π)(n_K log T + log d_K − n_K log 2π + O(1/T)), and (d/2π)log T with d = n_K is
  exactly the main term of Prop O10. The constant part of the density, (log d_K − d log 2π)/2π
  or (log k − log 2π)/2π, multiplies the window length H, so it is absorbed by the C₂H term of
  the hypothesis.
- **The error is right.**
  (0.317 n_K log T + 0.317 log d_K + 6.333 n_K + 3.482 + N₀)/2 = 0.1585·n_K·log T + O(1).
  For real Dirichlet characters it is 0.1585 log T + O(1).
- **Without symmetry the halving fails.** For complex χ, N(T, χ) = N⁺(T, χ) + N⁺(T, χ̄), so
  Theorem 1 bounds only the sum. The README says this correctly (README.md, line 111 of the first version).

### 1.3 How C_S enters Prop O10 (`docs/round7.md`:355–387)

- **Hypothesis.**
  |#{x ≤ γ ≤ x + H} − (d/2π)H log x| ≤ 2C_S log x + C₂H + o(log x), "where
  |S(t)| ≤ C_S log t + o(log t)".
  - This is a count at positive heights only.
  - It follows from the one-sided bound at both ends of the window, which is where the factor 2
    comes from.
  - The (log(x+H) − log x) and H²/x corrections are o(1) for H = (log T)².
  - So C_S is the **one-sided coefficient per log T**. That is exactly what §1.2 gives:
    C_S = 0.1585·d.
  - Lower-order terms do not change α*. They only set the starting height (§1.5).
- **Where it is used.** The proof uses only windows in [T/2, 4T] at positive heights: steps 1 and
  2 with y ≥ T/2. Zeros at γ = 0, trivial zeros and N₀ do not enter. For the cuts at negative
  heights, the same symmetry gives the same bound.
- **ζ.** For ζ the README uses 0.111 from arXiv:1208.5846, Corollary 1. There N(T) is already
  one-sided (0 < γ ≤ T), so no halving is needed. The coordinator's note is right. Halving
  Theorem 2 for K = ℚ would give the weaker 0.1585.
- **Remark: imprimitive characters.** Trudgian's Theorem 1 is for *primitive* characters. If the
  L-function in the formalisation has extra Euler factors (an imprimitive character), they add
  zeros on Re s = 0. At a = ½ and α ≥ ½ these lie in the strip. Their number in a window is O(H),
  so they are absorbed by C₂H, and C_S is unchanged. The README should say "the primitive
  character, or an imprimitive one, since the extra zeros only change C₂".

### 1.4 Recomputed thresholds (`referee/checks/thresh_check.py`)

Method: the β of Prop O10 at a = ½ is β = d/4 + (d/π)∫₀^{2πC_S/d} g₀(x, α)dx. I solved β = 1 with
the referee's `beta`/`thresh` from `referee/review_r6/mine/r7_threshold.py`, and independently
with scipy `quad` plus `brentq`.

| case | C_S | d | α* (referee script) | α* (independent) | README |
|---|---|---|---|---|---|
| ζ (one-sided count, 1208.5846) | 0.111 | 1 | 14.3555 | 14.3555 | 14.36 (rounded up) |
| real Dirichlet, halved | 0.1585 | 1 | 5.9727 | 5.9727 | 5.97 ✓ |
| Dedekind d = 2, halved | 0.317 | 2 | 1.2171 | 1.2171 | **1.22 (rounded up)** |
| Dedekind d = 3, halved | 0.4755 | 3 | 0.6911 | 0.6911 | 0.69 ✓ |
| for comparison, not halved: real Dirichlet / d = 2 / d = 3 | 0.317 / 0.634 / 0.951 | 1 / 2 / 3 | 2.617 / 1.029 / 0.669 | same | — |

- α* is a supremum: β < 1 for α < α*. Rounding it up overstates the range, so 1.22 should be
  1.21 and 14.36 should be 14.35.
- These are minor. The same rounding direction appears in README.md (first version), lines 63, 74 and 107–109.
- What the new thresholds add beyond Prop O2 (α < 2/d):
  - d = 1: [2, 5.97);
  - d = 2: [1, 1.217);
  - d = 3: [2/3, 0.691), a sliver.

### 1.5 Starting heights (`referee/checks/t0_check.py`, not in the README)

With the halved lower-order constants, the effective coefficient is C_S + c₀/log T. N₀/2 is
ignored. So β < 1 holds only from a starting height onward.

| case | α | needs log T > |
|---|---|---|
| real χ mod 5 | 4 | 78 |
| real χ mod 5 | 5.5 | 483 |
| d = 2, d_K = 5 | 1.05 | 38 |
| d = 2, d_K = 5 | 1.15 | 170 |
| d = 3, d_K = 23 | 0.675 | 61 |

The frozen statements allow any T₀, as the README already notes for ζ. It would help to say the
same for these cases.

---

## 2. A Hecke L-function nontrivial on C₁ is entire of finite order

### 2.1 Does `completedHeckeL_continuation_entire` apply to the #7406 lifts χ ω, ω ≠ 1? Yes

- **Its hypothesis.** It is used as `completedHeckeL_continuation_entire χ L hL hAgree hχ` with
  `hχ : χ.toMonoidHom.comp (ideleClassNorm F).ker.subtype ≠ 1`, `hL : MeromorphicNFOn L univ` and
  `hAgree : ∀ s : halfPlane, L s = completedHeckeL χ s`. In `bridge/Sec4b_main.lean`:486–490 it
  is the `¬ trivial` branch of a `by_cases`, and the trivial branch uses
  `completedHeckeL_continuation_simplePoles`. The same pattern is at
  `build_7351/ChunkB.lean`:503–508.
- **The lifts satisfy it.** `IsSpectralBasepointChoice χ` is `∀ ω, (χ ω).comp restriction = ω`,
  where `restriction` is `⟨(ideleClassNorm F).ker.subtype, continuous_subtype_val⟩`
  (`Ch10Sec2.lean`:644–645, 66–67). For ω ≠ 1 the hypothesis follows after unfolding the
  coercion of a continuous monoid hom; this is a one-line ext argument.
- **ω = 1 is not covered.** For the trivial type, (χ 1)|C₁ = 1 and χ 1 = |·|^{ip}. The finite
  L-function is ζ_F(s + ip), up to the sign convention, with a simple pole on Re s = 1. Then
  (s − s₀)L is entire of order 1, and the pole of Λ on Re s = 0 is cancelled by G. If #7406 needs
  finite order for every type, that case needs this one extra line.

### 2.2 Is L = Λ/G with Λ entire and 1/G entire legitimate? Yes

- **The lemma already exists.** It is
  `bridge_finiteHeckeL_continuation_eventuallyEq` and
  `bridge_finiteHeckeL_continuation_analyticAt_of_nontrivial` (`build_7351/ChunkB.lean`:483–511):
  - the normal-form continuation L_f of `finiteHeckeL` agrees with `(heckeGammaFactor ψ s)⁻¹ * Λ s`
    on punctured neighbourhoods everywhere, by the identity theorem from Re s > 1;
  - `differentiable_inv_heckeGammaFactor` makes the right side entire;
  - normal form then gives equality at every point, so L_f is entire.
- **Why it is right mathematically.** G is a finite product of Γ_ℝ(s + …) = π^{−(·)/2}Γ((·)/2) and
  Γ_ℂ(s + …) = 2(2π)^{−(·)}Γ(·). It never vanishes, and 1/Γ is entire. With Mathlib's junk value
  Γ = 0 at the poles, (·)⁻¹ = 0 there, which agrees with the entire 1/G.

### 2.3 The growth argument, step by step

I checked the conductor-scaled functional equation (`bridge/Sec4b_main.lean`:1860–1870). It
holds for any normal-form continuations L, Ldual of completedHeckeL χ and χ⁻¹, and reads
Ldual(1 − s) = C·exp(log A_χ·(s − ½))·L(s) with C ≠ 0. Here log A_χ =
`heckeLogDiscriminantConductor χ` is real.

1. **Re s ≥ 2.**
   - |L(s, χ)| ≤ Σ_𝔞 N𝔞^{−σ} = ζ_F(σ) ≤ ζ_F(2). This is right mathematically, since |χ| ≤ 1.
   - *Not among the cited Lean facts:* a lemma bounding `finiteHeckeL ψ s` by the Dedekind
     series. If it is an Euler product of unramified local factors, the bound is
     Π(1 − N𝔭^{−σ})^{−1}. If it is a finite-adele zeta integral, it follows from the
     Tate-thesis local computation.
   - Whichever definition is used, this is a small lemma, but it must exist.
2. **−c ≤ Re s ≤ 2.**
   - `finiteHeckeL_continuation_isBigO_exp` gives O(e^{B|t|}) for |t| ≥ t₀. I could not see its
     exact form, because AppB Sec1 was not available to the referee. Please check that it is stated for
     an arbitrary strip [σ₁, σ₂], not only near the critical strip.
   - On |t| ≤ t₀ the rectangle is compact and L is entire by §2.2, so L is bounded there.
3. **Re s ≤ −c, with c ≥ 1 and c large enough that every Gamma argument of G(s, χ) has real part
   ≤ −½.**
   - The functional equation gives
     L(s, χ) = C⁻¹ e^{log A(½ − s)} G(1 − s, χ⁻¹) L(1 − s, χ⁻¹) / G(s, χ).
   - This uses Λ(1 − s, χ⁻¹) = G·L(1 − s, χ⁻¹), which is valid because Re(1 − s) ≥ 1 + c > 1.
   - Each factor is bounded as follows:

     | factor | bound | why |
     |---|---|---|
     | e^{log A(½ − σ)} | ≤ e^{C\|s\|} | — |
     | L(1 − s, χ⁻¹) | ≤ ζ_F(2) | step 1, for the unitary χ⁻¹ |
     | G(1 − s, χ⁻¹) | ≤ Γ(x) for each Gamma argument | arguments have Re > 0; \|π^{−z/2}\|, \|(2π)^{−z}\| ≤ 1 |
     | Γ(x), x ≍ \|s\| | ≤ exp(C\|s\| log\|s\|) | see the note below |
     | 1/Γ(z) | ≤ Γ(1 − Re z)·e^{π\|Im z\|}/π | Mathlib reflection; \|sin πz\| ≤ e^{π\|Im z\|} |
     | 1/G(s, χ) | ≤ exp(C\|s\| log\|s\|) | Re(1 − z) ≥ 3/2 in the bound above; \|π^{z/2}\| ≤ 1 for Re z ≤ 0 |

   - The bound |Γ(z)| ≤ Γ(Re z) comes from `Complex.Gamma_eq_integral`.
   - The bound on Γ(x) is not among the cited facts. One way to get it is Γ(x) ≤ x^x for x ≥ 2,
     from monotonicity on [2, ∞) and Γ(n + 1) = n! ≤ nⁿ.
4. **Conclusion.** |L(s)| ≤ exp(C|s| log|s|) for |s| ≥ R. So L is entire of order ≤ 1. Λ = G·L is
   then also of order ≤ 1, which may be the form #7406 actually uses, since its zeros are those
   of `continuedCompletedHeckeL`.

**Verdict on 2.** Nothing in the argument is wrong. It is complete for ω ≠ 1, given:
- the series bound of step 1 in terms of the Lean definition of `finiteHeckeL`;
- an elementary bound for Γ on [2, ∞);
- the precise strip range of `finiteHeckeL_continuation_isBigO_exp`, to be checked.

The trivial type needs the pole factor (s − s₀).
