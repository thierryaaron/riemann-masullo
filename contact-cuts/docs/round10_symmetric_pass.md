# BS22: symmetric-pass cuts at a = ½, made precise

Round 10 (BS22 in the list of ideas this came from)

**Issue #7406, Gap O (cut selection) for the positive-width row of Theorem 10.4.3.5(2).** Worked out 1 December 2026, from `ideas2.md` (not included; BS22, BS23, BS25, BS27), `docs/round9.md` with `review_r9.md` (Theorem B3, Lemma B4, Prop B5, the status table), `round8.md`/`round7.md` (the drop, (Z1), (Z2), Props O8–O13, Theorem C5.3) and `writeup.md` (setting, Theorems 3.2, 3.4, 5.5, 5.7, Prop 3.7).

**Markers.**
- [P]: proved here, on paper. Each [P] names the facts from memory it uses, marked [M].
- [N]: numerical only; the script and output file in `num/` are named.
- [S]: sketch; the missing step is named.
- [M]: from memory, not checked against a source here.
- [O]: my own observation or heuristic, not proved.
- [C]: read in a file of this work (round files, the Lean checkout); the place is named.

No round file, ideas file or checkout was modified. The Lean checkout `rm-7406f` (HEAD `f95c2c52` when read) was only read with `grep`/`sed`/`git log`. No Lean was run. No web access. Nothing about any recent proof of RH, GRH or ERH was looked for or used, and nothing below assumes RH or GRH: the zeros may lie anywhere in the critical strip.

---

## 0. Results

| # | question | result | tag |
|---|---|---|---|
| 1 | Which B″, which symmetry | B″ is round 9's S″-Blaschke product (S″ = {\|Im ζ\| < α + η₀}) of **all** zeros of the type in the closed strip S̄, with full multiplicity, boundary zeros included; U″ = −log\|B″\|. At a = ½, (Z2) per type says (ω, b, γ) ∈ Z(χ) ⇔ (ω, −b, γ) ∈ Z(χ) with the same multiplicity, i.e. Λ̄ = Λ in strip coordinates, so U″(ζ̄) = U″(ζ) and U(ζ̄) = U(ζ). No (Z1) is needed for this. In Lean the order identity exists, privately: `introTrace_single_character_reflected_order` (`Ch01_Introduction/Sec4.lean:11547`) | [P]; Lean [C] |
| 2 | The wide-strip price on the evaluation line (pointwise B4) | **Lemma P.** On the line c = 0, 0 ≤ U″(x) − U(x) ≤ C_P(α)·η₀·Σ_ρ m_ρ e^{−π\|x−γ_ρ\|/4α″} ≤ C(α)·A·η₀·log(3 + \|x\|): **pointwise and linear in η₀**. BS22's δ_η = O(η₀ log(1/η₀) log T) is not needed; the log of Lemma B4 comes only from points near ∂S | [P]; [N] ratio max/η₀ = 41.4 constant over η₀ = 0.3…0.001 |
| 3 | **Theorem SP (symmetric pass)** | Let a = ½. For **every** axis point p that is not a zero and every ε ∈ (0, 1] there is a simple crossing Γ of S″, piecewise real-analytic with finitely many pieces, with (i) U″ ≤ U″(p) + 3ε on Γ; (ii) \|Re w − p\| ≤ X := (4α″/π)arccosh(√2(U″(p) + 3ε)/ε) on Γ; (iii) length L(Γ) ≤ 2α″ + 4X + 4I₀/ε; (iv) ∫_Γ\|Im w\|^{−1/2}\|dw\| ≤ 4√α″ + 4X/√α″ + 4I₁/ε, where I₀, I₁ ≤ C(α)[A(X + 3)log(3 + \|p\| + X) + (X + 1)(U″(p) + 3)] under the upper count (N). Proof: barrier h = ε Re cosh(π(ζ − p)/4α″), maximum modulus on the component of {U″ + h < λ}, reflection symmetry, and a coarea choice of the level λ | [P] (uses [M]: maximum modulus, Sard, coarea formula, Jordan curve theorem, connected boundaries of complementary components, arcs in paths) |
| 3′ | BS22's sketch | Right in substance. Four repairs: (a) p need **not** be the lowest axis point: every axis point has its own pass; the minimum is only needed for the drop, and a contact point does that; (b) BS22's barrier (rate ≍ 1/(α log T), minimum over a window) does not keep the crossing inside the window; a barrier **centred at p** with rate π/4α″ and amplitude ε does, with width X = O(log log T); (c) "finish by a short vertical segment" fails as stated; one needs a boundary point q of the component with h(q) < λ, which the maximum principle supplies; (d) step 5 (regularity) is proved by the coarea formula, not by a Crofton count | [P] |
| 4 | **Gap O at a = ½** | Take p a κ/α-contact point of U on the axis in [T, 2T] (Prop 3.7) and η₀ := 1/log T. The SP crossing Γ ⊂ [T, 2T] × (−α″, α″) has curved drop Q̂(Γ) := sup_{w∈Γ}[Φ̃(Re w) + U″(w)] ≤ η + 3ε + C(α)A + (4κα″/πα)log(2√2Λ_p/ε) = **O(log log T)** (Λ_p = U″(p) + 3ε = O(A log T)), so e^{Q̂(Γ)} ≤ C(α, A)(log T)^{4κα″/πα} with 4κα″/πα ≤ 0.23, and μ(Γ), L(Γ), ∫_Γ\|v\|^{−1/2} are O(log T·log log T). Exponent **0** (polylog), for every d, every α > 0, every s > 1. Inputs: (Z2) per type and the upper count (N). Not used: (Z1), the Riemann–von Mangoldt lower count, (S), (D) | [P] given row 5 |
| 5 | **B3 for curved cuts (B3′)** | Ξ_K := 1_R − B″(I₂ − I₁) with I_i over piecewise-C¹ crossings Γ_i is holomorphic on S″ and interpolates (local contour deformation, no Plemelj needed). B3(a)–(c) hold with e^{μ(t_i)} → ρ_i e^{μ(Γ_i)} and e^{Q̂(t_i)} → ρ_i e^{Q̂(Γ_i)}, where ρ_i = C(1 + L(Γ_i)/η₀ + ∫_{Γ_i}\|Im w − c′\|^{−1/2}\|dw\|)e^{2σ″X_i}: polylog for the SP crossings. The line bound needs the weighted length (iv): a curve running along the evaluation line would break the L² bound, and the coarea choice controls it | [P] (proof given as a list of changes to round 9 §2.2–2.3) |
| 6 | Theorem 5.7, C2.2′, C5.3 with curved cuts | The factorisation of writeup §5.2 and the Key Lemma do not see the cuts. Theorem 5.7′ holds with window N = [x₁ − X₁ − W, x₂ + X₂ + W]; C2.2′ holds for curved and mixed (curved/vertical) cuts; in C5.3 the fringe goes from Γ_j to the first #7871 grid height to the right of its shadow, at distance ≤ X_j + 3 | [P] given B3′ (and, as before, the #7871 port) |
| 7 | Do straight cuts suffice? | **Not provably, and not for every d.** A (Z2)-symmetric "well + guard" family (on-line zeros with a hole of length H = 0.4, an m-fold pair at ±½i over its centre, 2m ≈ 3.2× the removed count) satisfies (Z1), the upper count and an O(log T) counting error, yet every vertical cut has drop ≥ c·L with c = 0.99, 1.48, 2.02·10⁻³ at L = 120, 240, 480 (1.6·10⁻³ against the actual mean density at L = 480, still rising; the scout's own `analyse` gives the same 0.97 at L = 480), while the curved cut has drop 0. Continuum estimate in this family: ≈ 2·10⁻³. So vertical cuts would fail for d ≳ 600 (an extrapolation beyond L = 480, [S], and a statement about the vertical B3 certificate [revised after review]), and BS22's "drop ≈ 0 at the minimiser of the vertical maximum" is false as a general statement (true on every configuration of BS22's table) | [N] (`num/r10_dip_refine.py`), [S] (`num/r10_dip_theory2.py`) |
| 8 | Rows that close | Round 9 status table, a = ½: "Gap O, ζ / Dirichlet / ζ_K abelian / Hecke deg ≥ 2, a = ½", and "Gap O, Gap B range" at a = ½: **all close**, for every α > 0 and d, with exponent 0, from (Z2) + (N), given B3′ and the C5 port. Prop O10 (α\* = 14.35), O12/O13, (S), (D) and Hinz become unnecessary at a = ½. The frozen (b) `regularCuts` stays unused; (a1)/(a2) must be restated with curved (or "fuzzy-height") clusters; at a = ½ the restated (a1) holds for **every** β₀ > 0. This is the cluster form of #7406 (§8, review U2) [revised after review] | [P], refereed in `reviews/review_r10.md` [revised after review] |
| 9 | a ≠ ½ (BS23) | The proof breaks at one place: (Z2) reflects about Im ζ = c, S″ is symmetric about 0. What survives: (i) a **one-sided** pass from every point [P]; (ii) using the c-centred strip S_c ⊇ S″ gives Gap O with exponent ≤ C(α)A(\|c\| + η₀)/(α − \|c\|), i.e. for \|a − ½\| ≤ c₁(α)/d, every α [P, constant not evaluated]. The rest of U6 (the tilt π\|c\|w/α per off-line zero, BS23) is open; the edge case still needs (D) (B5) | [P]; [N] π\* − min = 0.77 and 3.64 at c = 0.3 |
| 10 | Numerics | Re-runs of the scout's scripts identical. In every (Z2)-symmetric test the minimax crossing level equals the axis minimum to 10⁻⁴ (Theorem SP); at c = 0.3 it exceeds it. The SP component reaches both lines with half-width just below X; on the well + guard at L = 240 and level U(p) + 0.125, no vertical line lies in it, but a crossing with a 0.033 jog does. Curved Ξ_K: interpolation to 10⁻⁷, continuity across Γ (jump ∝ offset), two curved representatives agree to 2·10⁻¹¹ | [N] |

**Review [revised after review].** The referee report `reviews/review_r10.md` checked every claim of this table. Its verdicts, by row:
- Rows 1, 2, 3′ and 4 hold [C]. The Lean citation of row 1 is as stated, and a public wrapper is needed.
- Row 3 (Theorem SP) holds after a one-line repair of the justification in Step 5.1 (F1, made in §4). Each [M] fact is used in a form that is true.
- Row 5 (B3′) holds. Step 5 needed a per-cut statement (F2, made in §6.1). B3′(b′) also carries e^{(κ/α)X}, so the factor that enters the corner term is ≤ C(log T)^{0.45}. It is still polylogarithmic.
- Row 6 holds [C], modulo the #7871 port as in round 9.
- Row 7 holds [N] and is robust in the referee's independent code (admissible κ, a spread guard, jittered zeros, the wide strip, another evaluation line). The threshold d ≳ 600 extrapolates beyond L = 480 and stays [S]. It concerns proofs through the vertical B3 certificate.
- Row 8 holds at status [P], refereed, for Gap O itself. The full a = ½ rows stay conditional on the #7871 port C0, the restated (a1″)/(a2″) (U1), uniformity over types (U5) and formalisation (U3, U4). They concern the cluster form of #7406 (U2).
- Row 9. Prop 9.1 holds. Prop 9.2 holds as a sketch, with its constant not evaluated.
- Row 10 was reproduced where the referee re-ran it. The numerics use κ = 0.15, outside the range B3 admits (F3, recorded in §7.2 and §10). No conclusion depends on it.

The count is three minor failures (F1, F2, F3), all repaired below, and five unclear points (U1 to U5), recorded in §6.4, §8 and §11. No conclusion of this note changed.

**Bottom line.**
- BS22 is right at a = ½. With the repairs of row 3′ the selection lemma is a theorem (Theorem SP, §4), and it gives curved cuts of polylogarithmic drop (§5). This is better than BS22's o(1) exponent.
- The cuts must be curved. Straight cuts cannot be proved to work in general (§7). The curved machinery (B3′, 5.7′, C5.3′) is a routine but real modification of round 9 (§6). Its only new analytic input is the regularity of Γ (length and weighted length), which Theorem SP supplies.
- At a = ½ the a = ½ rows of round 9's Gap O table close for **every degree and every width**, from (Z2) and the upper count alone (§8). For a ≠ ½ only a narrow strip |a − ½| ≲ 1/d is new (§9).

---

## 1. Setting and notation

Throughout, α > 0, s > 1, a = ½ unless stated, c := a − ½. Strip coordinates as in `writeup.md` §1: a zero ρ = (a + b) + iγ of the completed Hecke L-function of the type ω sits at ζ_ρ = γ − ib, and Λ is the multiset of zeros with |b| ≤ α (the frozen `Z(χ)`), with multiplicities m(ρ) (frozen `mult`).

- S := {|Im ζ| < α}; 0 < η₀ ≤ min(α/2, 1); α″ := α + η₀; S″ := {|Im ζ| < α″}; σ″ := π/4α″.
- G, G″: the Green functions of S, S″; G(ζ, w) = −log|b_w(ζ)| with the modulus formula F3 (`writeup.md` §2); G(·, w) := 0 for w ∈ ∂S.
- B: the S-Blaschke product of the interior zeros; U := −log|B| = Σ_{|v_ρ|<α} m(ρ)G(·, ζ_ρ). B″: the S″-Blaschke product of **all** of Λ (round 9 §2.2); U″ := −log|B″| = Σ_ρ m(ρ)G″(·, ζ_ρ). Φ := −U, Φ″ := −U″. Round 9: U″ ≥ U on S.
- (Z): finitely many zeros in every bounded height range. (N): Σ_{γ_ρ∈[x,x+1]} m(ρ) ≤ A log(3 + |x|) for all x. (N) implies (Z) and the convergence of B and B″ [C, writeup §1.2, round 9 §2.2].
- (Z2) at a = ½: Λ is invariant under ζ ↦ ζ̄ with multiplicities (§2). (Z1) (|β − ½| ≤ ½) is **not** used at a = ½.
- Evaluation line c (c = 0 at a = ½), Φ_c(y) := Φ(y + ic). Envelope Φ̃(t) := sup_y[Φ_c(y) − (κ/α)|y − t|], with 0 < κ ≤ 0.9αμ_w and μ_w ≤ min(μ_s(α), σ″/4) as in Theorem B3(b). Vertical drop of round 9: Q̂_c(t) = Φ̃(t) + μ(t), μ(t) := sup_{|v|<α″}U″(t + iv).

**Crossings and curved drop.**
- A *crossing* is a simple rectifiable arc Γ ⊂ S̄″ with one endpoint on each boundary line of S″, all other points in S″, and Γ ∩ Λ = ∅. S″ ∖ Γ has two components, *left of Γ* and *right of Γ* [M: Jordan curve theorem, applied to Γ closed up outside S″].
- For crossings Γ₁, Γ₂ with Γ₁ ⊂ left(Γ₂): R(Γ₁, Γ₂) := right(Γ₁) ∩ left(Γ₂), and the cluster K(Γ₁, Γ₂) := Λ ∩ R(Γ₁, Γ₂).
- Shadow: Re Γ ⊂ [x_Γ − X_Γ, x_Γ + X_Γ]. Length L(Γ). Weighted length W_c(Γ) := ∫_Γ |Im w − c|^{−1/2}|dw|.
- μ(Γ) := sup_{Γ∩S″}U″, and the **curved drop** Q̂_c(Γ) := sup_{w∈Γ∩S″}[Φ̃(Re w) + U″(w)]. For the vertical segment Γ = V″(t) these are round 9's μ(t) and Q̂_c(t).

**Which function is BS22's B″.** BS22 writes U = −log|B″| on "the wide strip S″ as in B3". That is the right choice: the downstream bound (Theorem B3) is in terms of 1/|B″| on the cut and of the S-envelope Φ̃ on the evaluation line, so the selection must control U″ on the cut and U on the line. The strip version U is symmetric too (§2), and the proof of Theorem SP should work for it as well (with local Schwarz reflection near ∂S), but it is not needed. The strip version is what the scout's numerics compute (they take S″ = S).

---

## 2. The symmetry at a = ½

**Lemma 2.1 [P, from (Z2)].** Let a = ½. For every type ω and every (b, γ), the zero (ω, b, γ) is in Z(χ) iff (ω, −b, γ) is, with the same multiplicity. In strip coordinates: Λ̄ = Λ as multisets. Consequently U″(ζ̄) = U″(ζ) and U(ζ̄) = U(ζ) on S″, resp. S.

*Proof.*
1. **(Z2) as an order identity.** For a unitary character χ and every s ∈ ℂ, ord_s Λ(·, χ) = ord_{1−s̄} Λ(·, χ). This is the functional equation Λ(1 − s, χ⁻¹) = ε(s)Λ(s, χ) with ε entire and zero-free, combined with Λ(s̄, χ⁻¹) = conj Λ(s, χ), which holds on Re s > 1 by the Euler product and everywhere by uniqueness of continuation [M for the classical statement; C for the Lean form, item 3].
2. **In frozen coordinates.** (ω, b, γ) ∈ Z(χ) means 0 < ord at s = (½ + b) + iγ of `continuedCompletedHeckeL (χ ω)`. Then 1 − s̄ = (½ − b) + iγ. So the zero at (b, γ) is matched by one at (−b, γ) with the same order, hence the same `mult`. |b| ≤ α is preserved, so Λ is preserved; no (Z1) is used.
3. **Strip coordinates.** ζ = γ − ib ↦ γ + ib = ζ̄. The modulus formula F3 is invariant under (v, v_m) ↦ (−v, −v_m), so G″(ζ̄, w̄) = G″(ζ, w) and G(ζ̄, w̄) = G(ζ, w). Summing over Λ = Λ̄ gives the symmetry of U″ and U. ∎

**The Lean form [C, read, not compiled].**
- `RiemannMasullo/Ch01_Introduction/Sec4.lean:11547`, **private** theorem `introTrace_single_character_reflected_order (χ : U𝔽) (s : ℂ) (h₁ : s.re < 1) : meromorphicOrderAt (continuedCompletedHeckeL χ) (1 - conj s) = meromorphicOrderAt (continuedCompletedHeckeL χ) s`.
- Its proof uses the public `completedHeckeL_continuation_functionalEquation` (`Ch03_IdelicZeta/Sec2.lean:4396`) and the private `introTrace_finite_conj_order` (:11529), `introTrace_finite_euler_conj` (:11491), `introTrace_conjugate_germ_order` (:11461), `introTrace_normalized_finite_order_eq_completed` (:11340). The file has no `sorry` (round 9 §3).
- The hypothesis Re s < 1 is harmless: for Re s ≥ 1 apply the lemma to s′ := 1 − s̄ (Re s′ ≤ 0 < 1), since 1 − conj s′ = s.
- **To do in Lean:** a public restatement (the frozen file cannot see a private declaration of another module), and the transfer to `Z(χ)`: (ω, b, γ) ↦ (ω, −b, γ) is a multiplicity-preserving involution of `Z(χ)` when a = ½. About 40–80 lines.

---

## 3. The price of the wide strip on the evaluation line

**Lemma P [P].** For x ∈ ℝ, w ∈ S̄ and 0 < η₀ ≤ α/2:
  0 ≤ (G″ − G)(x, w) ≤ C_P(α)·η₀·e^{−π|x − Re w|/4α″}.
Hence, under (N), for every x ∈ ℝ:
  0 ≤ U″(x) − U(x) ≤ C(α)·A·η₀·log(3 + |x|).

*Proof.*
1. **Interior w.** For |Im w| < α, (G″ − G)(·, w) is harmonic on S (the logarithmic poles cancel), bounded, continuous on S̄, with boundary values G″(·, w) on ∂S, where G = 0. So it is the Poisson integral of these values [M: bounded harmonic functions on a strip are Poisson integrals of their boundary values]. At a point x of the centre line the Poisson kernel of S is P(x; s ± iα) = (4α)⁻¹sech(π(s − x)/2α) ≤ (2α)⁻¹e^{−π|s−x|/2α} on each line [M; obtained from the kernel (2π)⁻¹ sin y/(cosh(x − t) − cos y) of {0 < y < π} at y = π/2].
2. **Mass of the boundary values.** By `writeup.md` Prop 3.8, step 2, applied in S″, ∫_ℝ G″(s + iv, w)ds = 2πG₁″(v, Im w), with G₁″(v, v′) = (α″ − max(v, v′))(α″ + min(v, v′))/2α″. At v = ±α and |Im w| ≤ α this is ≤ 2πη₀.
3. **Decay.** With S := sinh²(σ″(s − Re w)), A₁ := sin²(σ″(α − Im w)) and C₁ := cos²(σ″(α + Im w)), G″(s + iα, w) = ½log((S + C₁)/(S + A₁)). Here C₁ − A₁ = cos(2σ″α)cos(2σ″Im w) ≤ sin(πη₀/2α″) ≤ πη₀/2α″. So G″(s + iα, w) ≤ (πη₀/4α″)/S ≤ C(α)η₀e^{−2σ″|s − Re w|} for σ″|s − Re w| ≥ 1. The bottom line is the same.
4. **Combine.** Split the Poisson integral at |s − Re w| = 1/σ″. The near part is ≤ (2α)⁻¹e^{−π(|x − Re w| − 1/σ″)₊/2α}·2πη₀ by step 2. The far part is ≤ C(α)η₀∫e^{−π|s−x|/2α}e^{−2σ″|s−Re w|}ds ≤ C(α)η₀(1 + |x − Re w|)e^{−2σ″|x − Re w|}. Since 2σ″ = π/2α″ ≤ π/2α, both are ≤ C_P(α)η₀e^{−π|x−Re w|/4α″}.
5. **Boundary w.** For |Im w| = α, G(·, w) = 0 and G″(·, w) is the increasing limit of (G″ − G)(·, w_k) along interior w_k → w (G(ζ, w_k) → 0 for fixed ζ ∈ S). The bound passes to the limit.
6. **Sum.** U″(x) − U(x) = Σ_ρ m(ρ)(G″ − G)(x, ζ_ρ) ≤ C_P η₀ Σ_k e^{−π(|k|−1)/4α″} Σ_{γ_ρ∈[x+k, x+k+1]} m(ρ) ≤ C(α)Aη₀ log(3 + |x|) by (N). ∎

*Comparison.* The average of (G″ − G)(x, w) over x is exactly πη₀ for every w ∈ S̄ (step 2 at v = 0 with G₁ in S: 2π(G₁″(0, w) − G₁(0, w)) = πη₀). Round 9's D(η₀) ≈ η₀(1.9 log(1/η₀) + 4.5) is a sup over |v| ≤ α, and the logarithm comes from points near ∂S next to near-boundary zeros. On the evaluation line there is none. [N, `num/r10_pointwise_B4.py` → `num/r10_pointwise_B4.out`]: on a symmetric configuration with 25% of zeros at depth < 10⁻³ and 10% on ∂S, max_axis(U″ − U)/η₀ = 38.9, 40.5, 41.1, 41.3, 41.4, 41.4 for η₀ = 0.3 … 0.001, and the mean is 26.5η₀ against the predicted π·(density 8)·η₀ = 25.1η₀. The sup over |v| ≤ α decays only like 0.78 at η₀ = 10⁻³.

---
## 4. Theorem SP: the symmetric pass

**Theorem SP [P].**
- *Hypotheses.* a = ½; Λ ⊂ S̄ satisfies (Z), B″ converges, and Λ̄ = Λ (Lemma 2.1). Let p ∈ ℝ with U″(p) < ∞, and 0 < ε ≤ 1.
- *Notation.* Λ_p := U″(p) + 3ε; X := (4α″/π)·arccosh(√2Λ_p/ε) ≤ (4α″/π)log(2√2Λ_p/ε); R := [p − X − 1, p + X + 1] × [−α″, α″];
  h(ζ) := ε·Re cosh(π(ζ − p)/4α″) = ε·cosh(π(x − p)/4α″)·cos(πv/4α″)  (ζ = x + iv);
  u := U″ + h;  I₀ := ∫_{R∩S″}|∇u| dA,  I₁ := ∫_{R∩S″}|∇u|·|Im ζ|^{−1/2} dA.
- *Conclusion.* There is a crossing Γ of S″ (§1) with
  - (i) U″(w) ≤ u(w) ≤ U″(p) + 3ε for every w ∈ Γ ∩ S″;
  - (ii) |Re w − p| ≤ X for every w ∈ Γ;
  - (iii) L(Γ) ≤ 2α″ + 4X + 4I₀/ε;
  - (iv) W₀(Γ) = ∫_Γ|Im w|^{−1/2}|dw| ≤ 4α″^{1/2} + 4Xα″^{−1/2} + 4I₁/ε.
- *Size under (N).* I₀, I₁ ≤ C(α)[A(X + 3)log(3 + |p| + X) + (X + 1)Λ_p].

Nothing is assumed about p beyond U″(p) < ∞: **every** axis point has a pass at its own level.

*Proof.*

**Step 0 (the function).** Every zero of Λ is at distance ≥ η₀ from ∂S″. So B″ is holomorphic on S‴ := {|Im ζ| < α″ + η₀}: each factor b″_m extends there (its pole is at ζ̄_m ± 2iα″, at height ≥ α″ + η₀), and the convergence estimate of F3 holds on compacta of S‴ [C, writeup F3.3 with α″]. Hence U″ is continuous on S̄″ ∖ Λ, real-analytic on S″ ∖ Λ, = 0 on ∂S″, and = +∞ exactly on Λ.

**Step 1 (barrier).** h is the real part of an entire function, so it is harmonic. On S̄″, cos(πv/4α″) ≥ cos(π/4), so
  h(ζ) ≥ (ε/√2)cosh(π(x − p)/4α″) > 0,  h(p) = ε.
B̃ := B″·exp(−ε cosh(π(· − p)/4α″)) is holomorphic on S‴ with |B̃| = e^{−u}. And u(ζ̄) = u(ζ): U″ by Lemma 2.1, h because cos is even.

**Step 2 (choice of the level).** Put ū := min(u, Λ_p + ε) on Ω := R° ∩ S″. It is locally Lipschitz: u is smooth off Λ and ū is constant near Λ. By the coarea formula [M: Federer 3.2.12; Evans–Gariepy, Thm 3.11], for Borel g ≥ 0,
  ∫_{U″(p)+2ε}^{U″(p)+3ε} ∫_{{u=s}∩Ω} g dH¹ ds ≤ ∫_Ω g|∇u| dA,
because {ū = s} = {u = s} ∩ Ω for these s. Take g = 1 and g = |Im ζ|^{−1/2}. By Markov's inequality, each of the two sets
  {s : H¹({u = s} ∩ Ω) > 4I₀/ε},  {s : ∫_{{u=s}∩Ω}|Im ζ|^{−1/2}dH¹ > 4I₁/ε}
has measure < ε/4. By Sard's theorem [M: for C² functions ℝ² ⊃ U → ℝ the critical values have measure 0], the critical values of u on Ω ∖ Λ form a null set. Choose a regular value λ ∈ [U″(p) + 2ε, U″(p) + 3ε] outside both sets.

**Step 3 (maximum modulus).** Let C be the connected component containing p of the open set {ζ ∈ S″ : u(ζ) < λ}. It contains p because u(p) = U″(p) + ε < λ.
1. *C is bounded and lies in R.* C ⊂ {h < λ} ⊂ {cosh(π(x − p)/4α″) < √2λ/ε} ⊂ {|x − p| < X}, since λ ≤ Λ_p.
2. *On ∂C ∩ S″, u ≥ λ.* A point of ∂C ∩ S″ with u < λ would have a neighbourhood inside {u < λ} ∩ S″ meeting C, hence inside C. That contradicts ∂C ∩ C = ∅ (C is open). On Λ, u = +∞ and B̃ = 0.
3. *Claim: there is q ∈ C̄ ∩ ∂S″ with h(q) < λ.* Suppose not. On ∂C ∩ ∂S″ we have U″ = 0, so u = h ≥ λ there. With item 2, |B̃| ≤ e^{−λ} on all of ∂C. B̃ is holomorphic on the bounded open set C and continuous on C̄ ⊂ S̄″. The maximum modulus principle [M] gives |B̃(p)| ≤ e^{−λ}. But |B̃(p)| = e^{−U″(p)−ε} > e^{−λ}, since λ ≥ U″(p) + 2ε. Contradiction.
4. *A half-disc.* u is continuous on S̄″ near q with u(q) = h(q) < λ. So for some r_q > 0, N_q := D(q, r_q) ∩ S″ ⊂ {u < λ}. N_q is connected and meets C (q ∈ C̄), hence N_q ⊂ C.

**Step 4 (symmetry).** ι(ζ) := ζ̄ is a homeomorphism of S″ preserving {u < λ} (Step 1). So ι(C) is a component of that set containing ι(p) = p, i.e. ι(C) = C. Hence q̄ := ι(q) lies on the *other* boundary line, q̄ ∈ C̄, and N_{q̄} = ι(N_q) ⊂ C. Write q = x_q + iα″ and q̄ = x_q − iα″ (up to swapping the names).

**Step 5 (a short crossing in C̄).**
1. *The segment.* σ(s) := x_q + is, s ∈ [−α″, α″], joins q̄ to q. Points with |s| close to α″ (but < α″) lie in N_q ∪ N_{q̄} ⊂ C; the two end points are on ∂S″ and are joined to C inside N_q ∪ {q} and N_{q̄} ∪ {q̄}. On each interval of (−α″, α″) between consecutive s with σ(s) ∈ Λ, s ↦ u(σ(s)) is real-analytic, not ≡ λ (it is < λ at the end intervals and → +∞ at zeros), so it takes the value λ finitely often. [revised after review] Finiteness of {u∘σ = λ} alone does not cover σ⁻¹(ℂ ∖ C), because a point σ(s) with u < λ can lie in another component of {u < λ} (review F1). The argument runs through σ⁻¹(C) instead. It is open in (−α″, α″), and each of its components is an open interval whose finite endpoints map into ∂C ∩ S″ ⊂ {u = λ}. That set of parameters is finite, so σ⁻¹(C) has finitely many components. Hence σ⁻¹(ℂ ∖ C) is a finite union of closed intervals J₁ < … < J_k in (−α″, α″), possibly points, and their endpoints are mapped into ∂C.
2. *Complementary components.* Let E run over the components of ℂ̂ ∖ C. Then ∂E ⊂ ∂C, ∂E is connected [M: for a domain C ⊂ ℂ̂, every component of ℂ̂ ∖ C has connected boundary (unicoherence of the sphere)], and distinct E have disjoint boundaries (∂E ⊂ E, components are disjoint). So Σ_E H¹(∂E) ≤ H¹(∂C).
3. *Length of ∂C.* ∂C ⊂ S̄″ and ∂C ∩ S″ ⊂ {u = λ} ∩ Ω (item 2 of Step 3, and C ⊂ R°). ∂C ∩ ∂S″ lies on two segments of length ≤ 2X. So H¹(∂C) ≤ 4I₀/ε + 4X, and ∫_{∂C}|Im ζ|^{−1/2}dH¹ ≤ 4I₁/ε + 4X/√α″ (Step 2).
4. *Arcs on ∂E.* The set {u = λ} ∩ {|x − p| ≤ X} ∩ S̄″ is a compact real-analytic 1-manifold with boundary: λ is a regular value in S″; u extends real-analytically across ∂S″ (U″ by odd reflection, h is entire), and at a point q₀ ∈ ∂S″ with h(q₀) = λ one has ∂_xu(q₀) = ∂_xh(q₀) ≠ 0 because q₀ ≠ p ± iα″ (there h = ε/√2 < λ); on |x − p| = X, u ≥ Λ_p ≥ λ. So ∂C is a finite union of analytic arcs and loops and of segments of ∂S″. Each ∂E is a connected union of some of these pieces, so any two of its points are joined by an arc in ∂E made of finitely many pieces, of length ≤ H¹(∂E) and of weighted length ≤ ∫_{∂E}|Im ζ|^{−1/2}dH¹. (For general continua of finite length the same holds [M: Falconer, *The Geometry of Fractal Sets*, Lemma 3.12], but it is not needed.)
5. *Replacement.* Run along σ upwards. At the first interval J_i not yet removed, let E be the component of ℂ̂ ∖ C containing J_i, let J_j be the last interval contained in E, and replace σ between the lower end of J_i and the upper end of J_j by an arc in ∂E between these two points of ∂E. Continue after J_j. Each E is used at most once, so the resulting path π₀ from q̄ to q has image in C ∪ ∂C, length ≤ 2α″ + H¹(∂C) and weighted length ≤ 4√α″ + ∫_{∂C}|Im ζ|^{−1/2}dH¹.
6. *Truncation and arc.* Let τ₀ be the last time π₀ is on the bottom line and τ₁ the first later time it is on the top line. Between them π₀ stays in S″. Every path contains an arc between its endpoints, inside its image [M]. Call Γ the arc between π₀(τ₀) and π₀(τ₁).
7. *Properties.* Γ ∩ S″ ⊂ C̄ ∩ S″ ⊂ {u ≤ λ}, so u < ∞ there, Γ avoids Λ, and U″ ≤ u ≤ λ ≤ U″(p) + 3ε on Γ: this is (i). Γ ⊂ C̄ ⊂ {|x − p| ≤ X}: (ii). (iii) and (iv) follow from items 3–5. Γ is piecewise real-analytic with finitely many pieces (segments of σ, arcs of {u = λ}); this is the regularity B3′ uses.

**Step 6 (I₀ and I₁ under (N)).**
1. ∇_ζG″(ζ, w) has modulus σ″|coth(σ″(ζ − w)) − tanh(σ″(ζ − w̄))|. For σ″|Re(ζ − w)| ≥ 1 the two terms cancel to ≤ 4.7e^{−2σ″|Re(ζ−w)|} (as in round 7, Lemma S10, step 3). For σ″|Re(ζ − w)| < 1, |coth z| ≤ C(1 + 1/|z|) on |Im z| ≤ π/2, and |tanh z′| ≤ C/(σ″|ζ − w*|), where w* = w̄ ± 2iα″ is the pole, outside S″.
2. So ∫_{R∩S″}|∇G″(·, w)|dA ≤ C₂(α)e^{−2σ″d(w)}, with d(w) := dist(Re w, [p − X − 1, p + X + 1]). The same holds with the weight |Im ζ|^{−1/2}: ∫_{D(w,1)}|Im ζ|^{−1/2}|ζ − w|^{−1}dA is bounded uniformly in w (by symmetric rearrangement it is largest for Im w = 0, where it is finite).
3. Summing with (N): ∫_R|∇U″| and ∫_R|∇U″||Im ζ|^{−1/2} are ≤ C(α)A(X + 3)log(3 + |p| + X).
4. |∇h| ≤ (πε/4α″)cosh(π(x − p)/4α″) ≤ (π/4α″)·√2Λ_p·e^{π/4α″} on R, since ε cosh(πX/4α″) = √2Λ_p. Integrating over R gives ≤ C(α)(X + 1)Λ_p, with or without the weight. ∎

**Remarks.**
1. **Only ε, not the minimum.** BS22 takes p* = argmin of U″(+ barrier) on a window. The proof uses only u(p) < λ, so any p works. Minimality matters only for the drop, through the envelope Φ̃ (§5), and a contact point is the right notion there.
2. **Why the barrier must be centred.** BS22's barrier A cosh(π(z − x₀)/2α′) with α′ ≍ α log T and tiny A bounds the component, but the component may then extend over a range ≍ α′ log(λ/A), and the barrier variation along it is not small. With x₀ = p and α′ = 2α″, h(p) = ε and h ≥ 0, so the barrier costs at most ε. It confines the crossing to |x − p| ≤ X = O(α log(Λ_p/ε)).
3. **Why "finish by a short vertical segment" needs Step 3.3.** BS22 joins a point of C near ∂S″ to ∂S″ by a vertical segment, "since U″ is small there". But U″ need not be monotone in v near ∂S″, and C may approach ∂S″ only where h ≥ λ. Step 3.3 produces a boundary point with h(q) < λ, and Step 3.4 the half-disc.
4. **Regularity.** BS22's step 5 (a Crofton/Jensen count of level-curve length per box) is replaced by the coarea choice of λ. The weighted length (iv) is new and needed: the line bound of B3 integrates |k̃″(w − y − ic)| against dy, and ∫|k̃″(x + iv)|²dx ≍ 1/|v|. A crossing that runs along the evaluation line would destroy that bound (§6).
5. **The minimax level.** Every crossing meets the axis, so the least level of a crossing inside a window equals the least value of U″ on the axis there (up to ε and the barrier). In symmetric configurations "the mountain pass is on the mirror line", as BS22 says. [N, `num/r10_lemma_check.py` → `num/r10_lemma_check.out`]: π\* − min_axis U = 0.0000 in three symmetric configurations (random pairs, step, well + guard), and 0.77 and 3.64 when the zeros are symmetric about Im ζ = 0.3 instead (§9).
6. **Without symmetry** Steps 3 and 5 still give, for every point p of S″, a path from p to *one* line of ∂S″ inside {U″ ≤ U″(p) + 3ε} (§9).

---

## 5. Gap O at a = ½ with curved cuts

**Corollary 5.1 (curved cuts of polylogarithmic drop) [P, given B3′ for its use].**
- *Hypotheses.* a = ½; (Z2); the upper count (N) with constant A; 0 < κ ≤ 0.9αμ_w as in B3(b); η, ε ∈ (0, 1]; η₀ ∈ [(log T)^{−C₀}, min(α/2, 1)].
- *Conclusion.* For T ≥ T₀(α, κ, A, ε) there is a crossing Γ with Re Γ ⊂ [T, 2T] and
  - Q̂₀(Γ) ≤ η + 3ε + C(α)Aη₀log(3 + 2T) + (4κα″/πα)·log(2√2Λ_p/ε),
  - μ(Γ) ≤ Λ_p ≤ C₁(α)A log(3 + 2T) + C(α)Aη₀log(3 + 2T) + 3,
  - X ≤ (4α″/π)log(2√2Λ_p/ε), and L(Γ), W₀(Γ) ≤ C(α)ε⁻¹A·log(3 + 2T)·log(Λ_p/ε).
- *With η₀ := 1/log T and ε = η = 1:* Q̂₀(Γ) ≤ C(α, A) + (4κα″/πα)log log T, so
  e^{Q̂₀(Γ)} ≤ C(α, A)(log T)^{4κα″/πα},
  and L(Γ), W₀(Γ), η₀⁻¹, e^{σ″X} are all (log T)^{O(1)}. The same holds on [−2T, −T].

*Proof.*
1. **The point.** Prop 3.7 of the write-up on the line c = 0 [C, writeup §3.4; it uses only (N) and the interior zeros] gives an η-contact point p for Φ₀ = −U: U(y) ≥ U(p) − (κ/α)|y − p| − η for all y, with U(p) ≤ C₁(α)A log(3 + 2T). Its proof starts from a unit interval I ⊂ [T + D, 2T − D], D = (α/κ)(C₁A log(3 + 2T) + 1), and ends within D of I. Let X̄ := (4α″/π)log(2√2Λ̄/ε), where Λ̄ := C₁A log(3 + 2T) + C(α)Aη₀log(3 + 2T) + 3 bounds Λ_p (item 2). Taking I ⊂ [T + D + X̄, 2T − D − X̄], which is possible for T ≥ T₀ since D + X̄ = O(log T), gives p ∈ [T + X̄, 2T − X̄]. So the crossing below, which stays within X ≤ X̄ of p, lies in [T, 2T].
2. **The crossing.** Theorem SP at p. By Lemma P, U″(p) ≤ U(p) + C(α)Aη₀log(3 + 2T), which bounds Λ_p, X, L and W₀ (Step 6).
3. **The envelope.** By the contact property, for every x,
   Φ̃(x) = sup_y[−U(y) − (κ/α)|y − x|] ≤ sup_y[−U(p) + η + (κ/α)(|y − p| − |y − x|)] ≤ −U(p) + η + (κ/α)|x − p|.
4. **The drop.** For w ∈ Γ ∩ S″, |Re w − p| ≤ X and U″(w) ≤ U″(p) + 3ε, so
   Φ̃(Re w) + U″(w) ≤ [U″(p) − U(p)] + η + 3ε + (κ/α)X.
   Lemma P and the bound on X give the claim. ∎

**"Drop ε" versus the drop that B3 sees.** In BS22's sense, the excess of U″ along the cut over its value at the starting point, sup_Γ U″ − U″(p), the drop is ≤ 3ε: Theorem SP (i). The drop that enters B3′ is Q̂₀(Γ). Besides those 3ε it carries two more terms:
- the slope of the envelope over the horizontal excursion, (κ/α)X = O(log log T);
- the price of the wide strip at p, U″(p) − U(p) = O(Aη₀ log T) = O(A) for η₀ = 1/log T (Lemma P).

Both are harmless: e^{Q̂₀} is polylogarithmic.

**What this means for the corner term.** Theorem 5.7′ (§6.2) with B3′(b′) bounds the corner term of the cluster between consecutive such cuts in [2^j, 2^{j+1}] by (log 2^j)^{C}·2^{−j}. That is summable. [revised after review] B3′(b′) carries e^{(κ/α)X} besides e^{Q̂}, so the factor that enters is ≤ C(log T)^{0.45}, still polylogarithmic (review row 11). Gap O at a = ½ asked for e^{Q̂} ≤ T^{1−δ}; this gives e^{Q̂} ≤ (log T)^C, i.e. **exponent 0** in the sense of round 9's table (no o(1) term in the exponent at all).

**Why the averaging bound d/4 is beaten.** Props O10/O12 average q_c over t and pay ≈ π|v_m| per off-line zero (Prop O9). Corollary 5.1 never averages. It picks the contact point p, where the envelope is free, and goes around every off-line zero that sits above p, at the price ε. The symmetric step of round 7 (E17″), which forced d/4 on cuts *near* the step, is harmless because p is chosen freely in [T, 2T] (BS22's observation, now proved).

---
## 6. Downstream: B3, Theorem 5.7 and the assembly with curved cuts

The question is whether round 9's Theorem B3, the write-up's Theorem 5.7 (at order s) and Theorem C5.3 use the verticality of the cuts. They use it in three places only:
- the holomorphy of Ξ_K across the cuts (B3.1(a), Plemelj on a segment);
- the size bounds B3.2, through ∫_{−α″}^{α″}|k̃″(t_i + iv − ζ)|dv;
- the indexing of clusters, windows and fringes by the heights t_i.

The factorisation of writeup §5.2 (A G M_e Π′_K = 𝒥_c ∘ R_c) and the Key Lemma (Theorem 5.5 / S7, ‖A G p_τ^{(c)}‖ ≤ C⟨τ⟩⁻²) do not see the cuts at all. So curved cuts need a curved B3 and some re-indexing, and nothing else.

### 6.1 Theorem B3′ (the wide-strip idempotent for curved cuts)

**Theorem B3′ [P].**
- *Hypotheses.* The standing assumptions of round 9 §2: any zero set Λ ⊂ S̄ with (Z) and (N), s > 1, 0 < η₀ ≤ min(α/2, 1). Γ₁, Γ₂ are crossings of S″, piecewise C¹ with finitely many pieces, with Γ₁ ⊂ left(Γ₂); Re Γ_i ⊂ [x_i − X_i, x_i + X_i]; R := R(Γ₁, Γ₂), K := Λ ∩ R. Put μ_i := μ(Γ_i), L_i := L(Γ_i), and, for an evaluation line |c′| < α,
  ρ_i := (1 + L_i/η₀ + W_{c′}(Γ_i))·e^{2σ″X_i}.
- *Definition.* Ξ_K(ζ) := 1_R(ζ) − B″(ζ)[I₂(ζ) − I₁(ζ)], with I_i(ζ) := (1/2πi)∫_{Γ_i}k̃″(w − ζ)dw/B″(w), Γ_i oriented upwards, k̃″(u) = σ″/sinh(σ″u).
- *Conclusions.*
  - (a′) Ξ_K extends holomorphically to S″; Ξ_K − 1 vanishes to order ≥ m(ρ) at every ρ ∈ K and Ξ_K vanishes to order ≥ m(ρ) at every ρ ∈ Λ ∖ K. Π′^{(s)}_K u = P′_s(Ξ_KU), and ‖Π′^{(s)}_K‖ ≤ C_s(α)η₀^{−J_s}(1 + Σ_iρ_ie^{μ_i}).
  - (b′) For κ, μ_w as in B3(b):
    ‖(Π′^{(s)}_KU)(· + ic′)‖_{L²(dy)} ≤ C(α, s, c′)η₀^{−J_s}L₀(1 + Σ_iρ_ie^{(κ/α)X_i}e^{Q̂_{c′}(Γ_i)})‖u‖_{H_s},
    and λ^{(s)}_K ≤ C′(α, s, c′) times the same bracket.
  - (c′) For dist(y, [x₁ − X₁, x₂ + X₂]) ≥ W the integrand of (b′) is ≤ T_*⁻⁴‖u‖_{H_s} as soon as 2μ_wW ≥ 4 log T_* + max_i(μ_i + log ρ_i) + C log(η₀⁻¹L₀) + μ_wA.

For a vertical cut, L = 2α″, X = 0 and W_{c′} = ∫|v − c′|^{−1/2}dv ≤ 4√(2α″), so ρ ≍ 1/η₀ and B3′ is B3 up to one factor η₀⁻¹ (absorbed in round 9's η₀^{−J_s}).

*Proof.* Round 9's proof, with the following changes; every unlisted line is unchanged.

1. **B3.1(a′), holomorphy across Γ_i (replaces Plemelj).** Fix ζ₀ in the interior of Γ_i and a small disc D₀ ∋ ζ₀ on which f := 1/B″ is holomorphic (Γ_i avoids Λ). Let Γ′ coincide with Γ_i outside D₀ and run along ∂D₀ on the right of Γ_i inside D₀. For ζ ∈ D₀ off Γ_i, I_{Γ_i}(ζ) − I_{Γ′}(ζ) = (1/2πi)∮_{Γ_i − Γ′}k̃″(w − ζ)f(w)dw. The only pole of the integrand inside D₀ is w = ζ, with residue f(ζ), because k̃″(u) = 1/u + r(u) with r holomorphic on |Im u| < 4α″. The loop Γ_i − Γ′ runs clockwise round the part of D₀ to the right of Γ_i, so I_{Γ_i} = I_{Γ′} − f·1_{right(Γ_i)∩D₀} on D₀ ∖ Γ_i, and I_{Γ′} is holomorphic on D₀. Hence the left value of I_{Γ_i} minus the right value is 1/B″ (upward orientation), exactly as for a segment, and the indicator 1_R jumps by the compensating amount (+1 across Γ₂ going left, −1 across Γ₁): 1_R = 1_{right(Γ₁)} − 1_{right(Γ₂)}, and each term jumps only across its own curve because Γ₁ ⊂ left(Γ₂). So Ξ_K is continuous across Γ_i ∖ {endpoints} and holomorphic there. The endpoints are on ∂S″. (For a piecewise C¹ arc with finitely many pieces, small discs around an interior point, corners included, meet Γ_i in one sub-arc, which the deformation needs.) Polygonality is not needed. The integrals converge because f is bounded near ∂S″ (|B″| = 1 there).
2. **B3.1(b′).** Near ζ_ρ ∉ Γ₁ ∪ Γ₂, 1_R is locally constant and I_i is holomorphic. Unchanged.
3. **The kernel.** For |Im u| < 2α″, |k̃″(u)| ≤ C(α)(1 + 1/|u|)e^{−σ″|Re u|} (sinh² + sin² ≥ max(sinh²(σ″Re u), (2σ″|u|/π)²·c) for σ″|Re u| ≤ 1, and ≥ sinh²(σ″Re u) always).
4. **B3.2′(i), the sup.** For |Im ζ| ≤ α + η₀/2 and D := D(ζ, η₀/4), subharmonicity gives |Ξ_K(ζ)| ≤ 1 + avg_D|B″(I₂ − I₁)|. Since |B″| ≤ 1, |1/B″| ≤ e^{μ_i} on Γ_i, and avg_{ζ′∈D}|w − ζ′|⁻¹ ≤ 8/η₀,
   |Ξ_K(ζ)| ≤ 1 + C(α)Σ_i(1 + 8/η₀)e^{μ_i}∫_{Γ_i}e^{−σ″|Re w − Re ζ|}|dw| ≤ 1 + C(α)Σ_i(1 + L_i/η₀)e^{μ_i}.
   (Round 9 had the factor L₀ = log(2 + α/η₀) here; the cruder 1/η₀ is a polylog loss and is harmless.)
5. **B3.2′(ii), decay, per cut [revised after review].** For each i, and every ζ with |Im ζ| ≤ α + η₀/2 and dist(Re ζ, [x_i − X_i, x_i + X_i]) ≥ η₀/2,
   |B″(ζ)I_i(ζ)| ≤ C(α)(L_i/η₀)e^{μ_i}e^{−σ″dist(Re ζ, [x_i−X_i, x_i+X_i])}.
   This needs no condition on the distance from ζ to the other cut. The disc average of step 4 also gives, on all of S_{α+η₀/2},
   |Ξ_K(ζ)| ≤ 1 + C(α)Σ_iρ_ie^{μ_i}e^{−σ″|Re ζ − x_i|},
   since ∫_{Γ_i}e^{−σ″|Re w − Re ζ|}|dw| ≤ L_ie^{σ″X_i}e^{−σ″|Re ζ − x_i|}. Step 8 uses these per-cut bounds (review F2). When both distances are ≥ η₀/2 they give the two-cut form stated before,
   |Ξ_K(ζ) − 1_R(ζ)| ≤ C(α)Σ_i(L_i/η₀)e^{μ_i}e^{−σ″dist(Re ζ, [x_i−X_i, x_i+X_i])} ≤ C(α)Σ_iρ_ie^{μ_i}e^{−σ″|Re ζ − x_i|}.
6. **B3.2′(iii), the evaluation line (the one new estimate).** For y + ic′ ∉ Γ_i, |B″(y + ic′)/B″(w)| ≤ e^{Φ_{c′}(y) + U″(w)} ≤ e^{Φ̃(Re w) + (κ/α)|y − Re w| + U″(w)} ≤ e^{Q̂_{c′}(Γ_i)}e^{(κ/α)|y − Re w|}, using Φ″ ≤ Φ on S. So
   |Ξ_K − 1_R|(y + ic′) ≤ Σ_ie^{Q̂_{c′}(Γ_i)}F_i(y),  F_i(y) := (1/2π)∫_{Γ_i}e^{(κ/α)|y − Re w|}|k̃″(w − y − ic′)||dw|.
   Minkowski's inequality in L²(dy), translation invariance, and κ/α ≤ σ″/4 give
   ‖F_i(y)e^{(σ″/2)dist(y, [x_i−X_i, x_i+X_i])}‖_{L²(dy)} ≤ (1/2π)∫_{Γ_i}‖e^{(3/4)σ″|x|}k̃″(x + i(Im w − c′))‖_{L²(dx)}|dw| ≤ C(α)(L_i + W_{c′}(Γ_i)),
   because ∫e^{(3/2)σ″|x|}σ″²(sinh²(σ″x) + sin²(σ″v))⁻¹dx ≤ C(α)(1 + |v|⁻¹) for |v| < 2α″. For a vertical segment this is round 9's ℓ(|y − t_i|)e^{−(3/4)σ″|y−t_i|} ∈ L². **For a curve it needs W_{c′}(Γ_i) < ∞**: a crossing with a long piece close to the line c′ makes F_i large in L², even though Ξ_K itself is harmless there. This is why Theorem SP controls the weighted length.
7. **B3(a′).** B3.3 (multipliers) is unchanged. With step 4, ‖Π′^{(s)}_K‖ ≤ C′_sη₀^{−J_s}sup|Ξ_K| gives the bound.
8. **B3(b′).** In round 9's decomposition Π′U = Ξ_KU − G′_s(χU) − Σ_iG′_s(ψ_i(Ξ_K − χ)U), take the logistic χ, ψ_i, the weights h_i := h_{μ_w,x_i} (capped at max(1, 2|Φ̃(x_i)|)) and t_m with the **reference heights x_i** in place of t_i.
   - Step 1 uses step 6: ‖(Ξ_KU)(· + ic′)‖ ≤ (√(2πM) + K(ic′, ic′)^{1/2}C Σ_i(L_i + W_{c′}(Γ_i))e^{Q̂_{c′}(Γ_i)})‖u‖.
   - Step 2 is unchanged.
   - Step 3: the bracket e^{Φ_{c′}(y)}/|h_i(y + ic′)| ≤ e^{½}e^{Φ̃(x_i)} uses only the envelope at x_i, so it holds as stated. For sup|g_i|, g_i := h_iψ_i(Ξ_K − χ) (holomorphic on S_{α+η₀/2}), split Ξ_K − χ = (Ξ_K − 1_R) + (1_R − 1_{(x₁,x₂)}∘Re) + (1_{(x₁,x₂)}∘Re − χ). The first term is bounded by the per-cut bounds of step 5 [revised after review]. The second vanishes unless |Re ζ − x_{i′}| ≤ X_{i′} for some i′, and is ≤ 1, hence ≤ Σ_{i′}e^{σ″X_{i′}}e^{−σ″|Re ζ − x_{i′}|}. The third is round 9's. So round 9's three-region exponent bookkeeping applies verbatim with e^{μ(t_{i′})} replaced by ρ_{i′}e^{μ_{i′}}, giving sup|g_i| ≤ C(1 + ρ_ie^{μ_i} + e^{−σ″D/4}ρ_{i′}e^{μ_{i′}}), D := x₂ − x₁. Multiplying by e^{Φ̃(x_i)} and using
     Φ̃(x_i) + μ_i ≤ Q̂_{c′}(Γ_i) + (κ/α)X_i  (Φ̃ is κ/α-Lipschitz and |x_i − Re w| ≤ X_i on Γ_i)
     and Φ̃(x_i) ≤ Φ̃(x_{i′}) + (κ/α)D gives the bracket of (b′).
   - Step 4 (λ^{(s)} via Lemma 3.3 at order s) is unchanged.
9. **B3(c′).** Ξ_KU decays from the hull [x₁ − X₁, x₂ + X₂] by steps 5–6. For G′_s(Ξ_KU), use the uncapped two-centred weight h_cl^∞ with centres x₁, x₂ (or review_r9's large finite cap). Then sup|h_cl^∞Ξ_K| ≤ C(1 + Σ_iρ_ie^{μ_i}), and the gain is e^{−2μ_wW + μ_wA} at distance W from the hull. ∎

**Remark 6.1 (Ξ_K depends on the cut only through K) [P].** If Γ₂ and Γ₂′ have the same endpoints and K(Γ₁, Γ₂) = K(Γ₁, Γ₂′), the residue argument of step 1 (now with the region between Γ₂ and Γ₂′, which contains no zero) gives the same Ξ_K. Moving an endpoint along ∂S″ changes Ξ_K by B″(ζ)·(1/2πi)∫_{[q,q′]}k̃″(w − ζ)dw/B″(w), a bounded multiple of B″ because |B″| = 1 on ∂S″. [N, `num/r10_curved_xi.py` → `num/r10_curved_xi.out`]: two curved representatives with the same endpoints agree to 2·10⁻¹¹; a curved cut and a vertical cut with the same cluster but other endpoints differ by 1.5·10⁻⁴ (|B″| ≤ 6.6·10⁻³ at the test points). Π′_K depends only on K by definition; the remark says that the interpolant Ξ_K is also determined by K up to a bounded multiple of B″. The cut is only the certificate that bounds it.

### 6.2 Theorem 5.7′ (corner term) and C2.2′

**Theorem 5.7′ [P given B3′].** In the setting of Theorem 5.7 at order s (round 8 §1.4 step 4, round 9 §1.2), with cuts Γ₁, Γ₂ as in B3′, T := x₁ − X₁ > 0, the window W of B3′(c′) (with T_* := x₂ + X₂ + 3), N := [x₁ − X₁ − W, x₂ + X₂ + W],
and 4α/π ≤ W ≤ T/2 (true for large T, since W = O(log T) when μ_i, log ρ_i = O(log T)). Then
  ‖A G M_e Π′^{(s)}_K‖_{S₁} ≤ 4√π C_{KL,s}·(x₂ − x₁ + X₁ + X₂ + 2W)^{1/2}|K|^{1/2}·‖R_{c′}‖·T⁻² + C′|K|T⁻⁴,
with ‖R_{c′}‖ bounded by B3′(b′).

*Proof.* The proof of Theorem 5.7 with N as above. On N, |τ| ≥ T − W ≥ T/2, so the Key Lemma gives ∫_N‖Ψ_{c′}(τ)‖² ≤ 16C²_{KL,s}|N|T⁻⁴. ‖1_{N^c}R_{c′}‖ ≤ C T⁻⁴ by B3′(c′). The rank is |K| ≤ Σ_{γ_ρ∈[x₁−X₁, x₂+X₂]}m(ρ). ∎

**Lemma C2.2′ for curved and mixed cuts [P given B3′].** Round 9's proof applies to E = K(Γ₁, Γ₂) when the cuts lie in [T/2, 8T], ρ_ie^{μ_i} ≤ T^{C₀}, and (log T)^{−C₀} ≤ η₀. It only uses the decay B3.2′(ii) from the hull and B3.3. A vertical cut is a crossing, so mixed pairs (a curved cut and a #7871 grid height) are included.

### 6.3 The assembly (Theorem C5.3′)

**Theorem C5.3′ [P, modulo the #7871 port as in round 9].** Run C5.3 with:
- the cuts Γ_j of Corollary 5.1 in each dyadic range (both signs), Re Γ_j ⊂ [x_j − X_j, x_j + X_j];
- the clusters K_j := K(Γ_j, Γ_{j+1}), plus one finite central cluster;
- the fringes F_j := K(Γ_j, V″(g_j)), where g_j is the **first #7871 grid height ≥ x_j + X_j**. Consecutive grid heights are 1 to 3 apart (round 9 U5), so g_j − x_j ≤ X_j + 3, and Γ_j ⊂ left(V″(g_j)).

Then K_j = K′_j ∪ F_j ∖ F_{j+1} as multisets, where K′_j is the union of #7871 clusters between g_j and g_{j+1}. Step 2 (cosh part) uses Lemma C5.1 for the fringes via C2.2′ (mixed cuts); step 3 (middle) uses Cor C2.3 via C2.2′; step 4 (corner) uses Theorem 5.7′. The corner term of K_j is ≲ (2^j)^{1/2}(2^j·j)^{1/2}(log 2^j)^{C}2^{−2j} = O(j^C 2^{−j}), which is summable. Step 6 (kernel sums) is unchanged.

### 6.4 What changes in the frozen statements

- (a) and (c) choose clusters existentially (the `∃ (K : PontryaginDual C₁ × ℤ → Finset Z(χ))` at `scope_7406_poswidth2/Frozen.lean:253` and `:277`, in `clusters_of_regularCuts_of_bounds` and `clusters_of_regularCuts`; read). Curved clusters are admissible.
- (a1) and (a2) are indexed by height intervals, and round 9 already restated them as (a1′)/(a2′) at selected vertical cuts. With curved cuts they become statements about **partitions**. By Remark 6.1 the curve need not appear in the Lean statement. A "fuzzy height interval" form suffices [S: shape only, not elaborated]:
  ```
  /-- (a1″) local norms on a partition into fuzzy dyadic clusters, exponent β₀. -/
  def LocalNormBoundFuzzy (β₀ : ℝ) : Prop :=
    ∃ χ, IsSpectralBasepointChoice χ ∧ ∀ x f, Bases(χ, x, f) → ∀ ω : PontryaginDual C₁,
      ∃ (K : ℤ → Finset Z(χ)) (t X : ℤ → ℝ) (C : ℝ), StrictMono t ∧
        Pairwise (Disjoint on K) ∧ (∀ z : Z(χ), z.val.1 = ω → ∃ j, z ∈ K j) ∧
        (∀ j z, z ∈ K j → z.val.1 = ω ∧ t j - X j ≤ z.val.2.2 ∧ z.val.2.2 ≤ t (j + 1) + X (j + 1)) ∧
        (∀ j, 0 ≤ X j ∧ X j ≤ C * Real.log (2 + Real.log (2 + |t j|))) ∧
        (∀ j : ℕ, (t j ∈ Icc (2 ^ j) (2 ^ (j + 1))) ∧ (t (-(j : ℤ) - 1) ∈ Icc (-(2 ^ (j + 1))) (-(2 ^ j)))) ∧
        ∀ j, clusterLocalNorm a hα hs χ x f (K j) ≤ C * (1 + |t j| + |t (j + 1)|) ^ β₀
  ```
  (index ranges indicative, as in round 9's (a1′)). At a = ½ the route proves this for **every** β₀ > 0, which is the "for every β > 0" form of the frozen `LocalNormBound`, at selected (not `IsRegularCut`) clusters.
- (a2″) is (a2′) with the same partition and the corner bound of Theorem 5.7′. It is not written out yet. See the next item [revised after review].
- **Status of (a1″) and (a2″) (review U1) [revised after review].**
  - (a1″) as displayed is an existential statement. It is legitimate as an intermediate statement, and it matches the cluster-form target (`research_poswidth/lean/PosWidthFrozen.lean:78`) and the frozen (a), (c), which choose `K` existentially.
  - (a2″) must carry two fringe terms. With curved clusters the cosh part is no longer a sum over #7871 unit clusters inside the cluster. By C5.3′ it is the sum of b over the unit clusters of K′_j, plus the fringe F_j, minus the fringe F_{j+1}, with the curved fringes bounded through C2.2′.
  - The frozen (a1) `LocalNormBound` (`Frozen.lean:192–204`, universal over height intervals between `IsRegularCut` cuts, every β > 0) and (a2) `CornerBound` (`:208–221`, grid heights in [k, k + 1], factor 1 + λ_K) are not proved by this route as stated. Replacing them by (a1″), (a2″) and (a3″) changes frozen intermediate statements. That change is the coordinator's call, as round 9 U3 already said.
  - A cheaper variant exists in some cases. If the SP crossing separates no two zeros of interleaved heights, Remark 6.1 makes its cluster a height interval, and height indexing survives with a curved certificate. In general the crossing does separate such zeros, so the fuzzy form is the safe one.
- (b) `regularCuts` stays unused.
- **New Lean inputs** (BS27): Theorem SP (`exists_symmetricPass_crossing`) and B3′. For Lean the crossing should be polygonal: inscribe a polygon in Γ with vertices dense enough that it stays in {u < λ + ε} (Γ is compact in that open set) and avoids the line c′ except at transversal vertices; inscribed polygons have length ≤ L(Γ), and W_{c′} converges as the mesh → 0 [S]. Curve integrals then reduce to `intervalIntegral` along segments.

---
## 7. Straight cuts

### 7.1 What a straight-cut theorem would need

For the vertical cut at t the drop is Q̂₀(t) = Φ̃(t) + μ(t) ≥ sup_vU″(t + iv) − U(t). To get Q̂₀(t) small one needs a contact point t of U whose **vertical** line stays in {U″ ≤ U″(t) + small}. Theorem SP gives a crossing in that set, but nothing in its proof makes the crossing vertical: the component C may be a channel that has to go round an obstacle sitting above the axis minimum. BS22's [N] observation is that in all its test configurations a vertical crossing exists at the level of the axis minimum. The question is whether that can be proved.

### 7.2 It cannot, for every d: the well + guard family [N, S]

**The family** (a = ½, α = 1, (Z2), (Z1), the upper count; `num/r10_dip_refine.py`, `num/r10_dip_theory2.py`).
- On-line zeros (v = 0) at spacing 1/n, n = L/2π, except a **hole** of length H around each centre x_k = kP (P = 3). The hole is a well of the axis potential U, of depth ≈ nH log(2e/H).
- Over each centre an m-fold **guard** pair at x_k ± iw, with w ≤ ½, so (Z1) holds. Take m = round(f·removed/2), with f ≈ 3.2.
- *Mechanism.* At distance r from the guard, the vertical line at x_k + r has the spike m·log(w/2r) above the guard. The on-line background makes U at height w lower than on the axis by ≈ n(πw − h_H(w)). Let r_c be where the two balance. If the guard is light enough not to fill the well (2m·G(0, iw) < hole depth), the axis minimum stays near x_k, and every vertical line within r_c of it pays the spike, while those farther out pay the rise of the well: (2n/H − m/w²)r_c². The curved cut goes round the guard at no cost (Theorem SP).
- *Continuum estimate [S]* (`num/r10_dip_theory2.py`: logarithmic approximation of G, both constraints imposed): best straight drop ≈ 0.013·n, i.e. ≈ 2·10⁻³·L, at H ≈ 0.4, w = ½, mass ratio 2m/(nH) ≈ 3.2. Without the "well stays the global minimum" constraint the estimate is 0.009 L, but that configuration is not a counterexample (its axis minimum moves elsewhere, `num/r10_dip_refine.out`, last row).

**Numbers [N]** (`num/r10_dip_refine.py` → `num/r10_dip_scaling.out`, `num/r10_dip_refine.out`; exact drop q(t) = Φ̃(t) + sup_vU(t + iv) with the κ-envelope, κ = 0.15, over the whole period; the axis minimum is checked to sit in the well):

*The value of κ [revised after review].* κ = 0.15 lies outside the range that B3(b) admits, κ ≤ 0.9αμ_w with μ_w ≤ min(μ_s(α), σ″/4). At s = 2 and α = 1, Lemma S9(d) gives μ_s(1) = 0.02, so κ ≤ 0.018 (review F3). The scout's κ′ = 0.15 checked only the bound σ″/4. The vertical drop q(t) decreases as κ grows, so the admissible κ makes vertical cuts worse. The referee's rerun at κ = 0.018 gives min_t q = 0.3610 at L = 240, against 0.3536 at κ = 0.15 (`referee/review_r10/mine/wg_indep_L240_a.out`). The conclusions of this section are unchanged.


| L | m / removed | A_min | min_t sup_vU | best straight drop q | q / L | q / L_eff (actual mean density) | curved drop |
|---|---|---|---|---|---|---|---|
| 120 | 11 / 7 | 58.97 | 59.10 | 0.119 | 0.00099 | 0.00079 | 0 (Thm SP; grid π\* = A_min) |
| 240 | 24 / 15 | 120.05 | 120.41 | 0.354 | 0.00148 | 0.00114 | 0 |
| 480 | 50 / 31 | 241.46 | 242.44 | 0.970 | 0.00202 | 0.00156 | 0 |

Variations at L = 240 (`num/r10_dip_refine3.out`): f = 3.6 gives q/L = 0.00190; H = 0.5 (f = 3.2) gives 0.00155. The scout's own `analyse` (independent code path, cut grid 0.01, `num/r10_rerun/wellguard_scoutpipeline.out`) gives min q/L = 0.00224 at L = 240 (its coarser cut grid overestimates the minimum) and **0.00202 at L = 480 (min q = 0.9707, against 0.9703 here)** for f = 3.2. In both runs q(t\*) = min q at t\* = argmin of the vertical maximum.

- The ratio q/L grows with L towards the continuum value. The straight drop is a positive multiple of log T, while the curved drop is 0.
- *Admissibility.* (Z2) and (Z1) hold exactly. The guard adds an excess of (f − 1)·nH ≈ 0.9n zeros per period at one height, i.e. a local counting error O(log T): within the upper count (A ≈ 1.3–2× the mean density) and within an RvM error term O(log T). The mean density is 1.29 n; the column "L_eff" uses it.
- *Consequence.* In the class "(Z1) + (Z2) + upper count + RvM with O(log T) error", vertical cuts have exponent ≥ c·d with c ≈ 1.6·10⁻³ (and rising with L). They fail for d ≳ 600. **No proof that straight cuts suffice for every d can exist from these inputs.** [revised after review] Both statements concern proofs through the vertical B3 certificate. Nothing here bounds Π′_K from below. The threshold d ≳ 600 extrapolates the trend of q/L beyond L = 480 and is [S]. For small d (ζ, Dirichlet, low-degree Hecke) nothing here rules them out. But nothing proves them either, and the curved route makes the question moot.
- *The scout's specific claim.* "q(t\*) ≈ 0 at t\* = argmin_t sup_vU(t + iv)" is false in this family: q(t\*) ≥ min_t q > 0. It holds in every configuration of BS22's table: re-run `num/r10_rerun/rerun_bestcut_L40.out`, identical to the scout's.
- *Independent check (review §6) [revised after review].* The referee's own code, which imports nothing from `num/`, reproduces the drops to 0.4% at L = 120 and 240 and to four digits at L = 480. The failure persists at the admissible κ = 0.018, with the guard spread into distinct zeros, with jittered on-line zeros, in the wide strip (η₀ = 0.05, vertical excess 0.358 over the curved drop) and on the evaluation line c′ = 0.25.
- Earlier adversaries missed this family because the guard must be in a narrow window. If it is too light, the spike's reach r_c is tiny (`num/r10_dip_scan_L120.out`: drops ≤ 3·10⁻⁴ L). If it is too heavy, the well fills and the axis minimum moves (`num/r10_dip_refine2.out`: f ≥ 4 gives 0).

### 7.3 What is true

- **Curved = axis minimum** (Theorem SP, Remark 5): the minimax crossing level in a window equals min_axis U″ there, up to ε. In particular the best curved cut is never worse than the best straight cut, and in symmetric configurations it is exactly the axis minimum.
- **"Nearly straight" is free.** The SP crossing has horizontal excursion X = O(log log T). So a straight cut is off by at most an O(log log T)-wide detour, and the cluster K(Γ_j, Γ_{j+1}) differs from a height-interval cluster only by the zeros within X of the cut.
- The cost of curvature is entirely in §6 (B3′); there is no loss in the exponent.

---

## 8. Consequences: which rows close, given what

**Inputs at a = ½** (all per type ω, for the completed Hecke L-function `continuedCompletedHeckeL (χ ω)`):
- **(Z2)**: Lemma 2.1. Lean: private `introTrace_single_character_reflected_order` (`Ch01_Introduction/Sec4.lean:11547`), via the public `completedHeckeL_continuation_functionalEquation` (`Ch03_IdelicZeta/Sec2.lean:4396`). Needs a public restatement and the transfer to `Z(χ)` (§2).
- **(N), the upper count**: `sum_divisor_le_log_height_window` (`ForMathlib/Analysis/Meromorphic/VerticalStripZeros.lean:313`), instantiated as in `explicitFormulaCompletedHeckeL_summable_divisor_div_sq` (`AppB_AnalyticNT/Sec4b.lean:9293`, through the private `explicitZeroCount_companion` :9253 and `explicitZeroCount_line_two` :9278, and `finiteHeckeL_continuation_isBigO_rpow`, `AppB_AnalyticNT/Sec1.lean:2511`). The Hecke-L instantiation of the window form is not stated publicly. It is a short lemma copying that proof [C, read]. [revised after review] Correction (review U3). `explicitFormulaCompletedHeckeL_summable_divisor_div_sq` does not use the public log lemma. `Sec4b` does not import `VerticalStripZeros` (comment at `Sec4b.lean:8911`), and its private copy `explicitZeroCount_window_at_height` (`:9137`) has only the window bound K(1 + |t|)^{1/2}. So the log window for Hecke L is a **new** short lemma, in a file that imports both `Sec4b` and `VerticalStripZeros`. It copies the hypothesis-gathering part of `:9293`, together with the private companion and line-two lemmas, and applies the public log lemma in place of the private √t copy. Low risk [C].
- **Not used:** (Z1); the RvM lower count; (S); (D); Trudgian's constant; Hinz. (Z1) is still what Lean proves, but this route does not need it.

**Status table update** (round 9 §5 rows; "now" assumes B3′ (§6.1) is accepted by a referee, and keeps round 9's other factors: C0 port, C5, Sobolev cluster, formalisation). [revised after review] The referee has accepted B3′ and Theorem SP (`reviews/review_r10.md`), so the Gap O rows below are at status [P], refereed. The referee agrees with every row of this table except the formalisation row (U3, U4).

| round 9 row | round 9 | now |
|---|---|---|
| Gap O, ζ, a = ½, RvM alone (Prop O10) | every α < 14.35 (asymptotic) | **superseded**: every α > 0 |
| Gap O, ζ, a = ½ | ¼ + o(1) for every α; o(1) with (D) | **exponent 0 (polylog cut bound) for every α**, from (Z2) + (N) |
| Gap O, Dirichlet, a = ½ | the same, (S) secondary (Fujii) | **closed for every α**; the secondary (S) source (review r9 U4) is no longer on the path |
| Gap O, ζ_K abelian | the same, via factorisation [M] | **closed for every α**, directly per Hecke character; no factorisation |
| Gap O, Hecke deg ≥ 2 | only α < 2/d (Prop O2) | **at a = ½: closed for every α and every d**, subject to uniformity over types (U5 below) [revised after review] |
| Gap O, Gap B range \|c\| < α < \|c\| + ½ | a = ½: O2 for α < 2/d, O13 with (S) + (D) | **a = ½ (α < ½): closed** |
| Gap O, edge case \|a − ½\| = α | o(1) given (D) (B5) | unchanged (it has a ≠ ½ when α > 0) |
| U6 (a ≠ ½, near the edge, large dα) | open | open, except the new strip \|a − ½\| ≤ c₁(α)/A (§9.2) |
| Gap B | reduced to cut selection | at a = ½ the cut selection is done; B3′ replaces B3 |
| formalisation | (S), (D) as `Classical input` hypotheses | at a = ½ **no classical input**; new Lean work: Theorem SP and B3′ (BS27: 0.6–1.2k lines for SP, 2–4k for polygonal B3′; my estimate is similar), plus the (Z2) wrapper. [revised after review] The SP estimate is too low (U4 below), and the (N) instantiation is a new lemma (U3 above) |

**Scope (review U2) [revised after review].**
- In `rm-7406f` the open statement of #7406 is `spectralStripGeometricKernel_blocks_bddAbove` (`Ch10_TraceSpectral/Sec4b_Isolated.lean:1257` at HEAD `0c50c5c5`, `:1256` at `d2bcdae5`, proved by `sorry`). It asks for a trace-norm bound on Σ_{z∈K} R_z over **arbitrary** finite sets K of zeros [C].
- The same file proves `spectralStripGeometricKernel_blocks_bddAbove_pos_width_spacing` (docstring from `:1353`, theorem at `:1376`). At α > 0 that open statement implies a bound |M′(z)| ≤ C|z′ − z| for a simple zero z and a nearby zero z′ of the same type, and the docstring says no such bound is known [C].
- The cluster form of Theorem 10.4.3.5(2) (`LocalNormBound`, `CornerBound`, `regularCuts`, `clusterLocalNorm`) exists only in our frozen files (not included), `scope_7406_poswidth2/Frozen.lean` and `research_poswidth/lean/PosWidthFrozen.lean`, elaborated against `rm-7616`. `git grep` finds none of these names in `rm-7406f` [C].
- So "rows close" in this section means the cluster form, which is what rounds 7 to 9 and this note attack. Neither this note nor round 9 delivers the Lean open statement as written. Whether the cluster form is the accepted reading of #7406 at positive width is for the coordinator to confirm.

**Uniformity over types (review U5) [revised after review].** Gap O is per type ω. The cluster-form target bounds trace norms over unions of clusters of all types, i.e. over finite sets of pairs (ω, k). #7871 handles this with bounds b(ω, k) that decay in the conductor of χω (round 9 U3(iii)). The constants here are per type: A, T₀(α, κ, A, ε), e^{C(α)A}, and the central cluster below T₀. The assembly over infinitely many types needs them to grow at most polynomially in the analytic conductor q_ω of χω, against the rapid decay of the test in the type. With (N) in the form Σm ≤ C log(q_ω(3 + |x|)), every bound in this note is polylogarithmic in q_ωT, so this is likely routine. It is stated nowhere in rounds 7 to 9 or here [S]. The point is not specific to BS22.

**In words.** For a = ½, every α > 0, every s > 1 and every Hecke character of every number field, Gap O, the cut-selection input of (a1′)/(a2′), holds with polylogarithmic cut bounds. It needs only the symmetry of the zeros (functional equation + conjugation) and the Jensen upper count, both already in the Lean library in some form. The a = ½ instances of the row then depend only on round 9's remaining factors (the #7871 port C0, C5, the Sobolev cluster at non-even s, and formalisation) and on the referee's check of B3′. [revised after review] That check is done and B3′ holds. The review adds two conditions, the acceptance of the restated (a1″)/(a2″) (U1) and uniformity over types (U5), and the reading of #7406 as its cluster form (U2). BS12's motivation for (S)/(D) in degree 2 at a = ½ lapses (BS22's coordination note is confirmed). BS12 keeps its value for B5 (the edge case) and for U6.

---

## 9. a ≠ ½ (BS23): where the proof breaks, and what survives

**Where it breaks.** Exactly at Step 4 of Theorem SP. For a ≠ ½, (Z2) reflects the zeros about the line Im ζ = c (b ↦ −2c − b), while S″, G″ and the barrier are symmetric about Im ζ = 0. The reflection v ↦ 2c − v does not preserve S″, and it does not even preserve Λ (zeros near one edge of S̄ reflect out of it). So the component C need not reach the second boundary line. Steps 1–3 and 5 do not use the symmetry.

**Proposition 9.1 (one-sided pass) [P].** For any Λ (no symmetry), every p ∈ S″ ∖ Λ and ε ∈ (0, 1], there is an arc from p to ∂S″ (to one of the two lines) on which U″ ≤ U″(p) + 3ε, within |Re w − Re p| ≤ X, with length and weighted length as in Theorem SP.
*Proof.* Steps 1–3 and 5 of Theorem SP, with the barrier centred at Re p, and with σ replaced by the segment from p to q. ∎

So without symmetry, the crossing level from p is max(level to the top line, level to the bottom line), and only the smaller of the two is controlled.

**Proposition 9.2 (the c-centred strip) [P, constant C(α) not evaluated].**
- *Hypotheses.* |c| < α; (Z2) about the line c; (N). Let S_c := {|Im ζ − c| < α_c}, α_c := α″ + |c|, so S″ ⊂ S_c. Let Λ_c := Λ ∪ σ_c(Λ), where σ_c(ζ) := ζ̄ + 2ic is the reflection in the line c and the union is taken with maximal multiplicities. Λ_c ⊂ S_c consists of zeros of the same L-function, and Λ_c = Λ if α ≥ |c| + ½ and (Z1) holds. Let U_c be the S_c-potential of Λ_c.
- *Conclusion.* For every κ/α-contact point p ∈ [T, 2T] of Φ_c there is a crossing Γ of S″ with
  Q̂_c(Γ) ≤ η + 3ε + (κ/α)X_c + [U_c − U](p + ic),  and [U_c − U](x + ic) ≤ C(α)·A·(|c| + η₀)/(α − |c|)·log(3 + |x|).
  Hence Gap O holds at every a with |a − ½| < α and C(α)A|a − ½|/(α − |a − ½|) < 1 − δ: in particular for |a − ½| ≤ c₁(α)/A, with A ≍ d/2π.

*Proof.*
1. **The crossing.** U_c is symmetric under σ_c and superharmonic on S_c, and U_c ≥ U″ on S″: domain monotonicity G″ ≤ G_c on S″ × S″, and Λ_c ⊇ Λ. Theorem SP in S_c, with the barrier ε Re cosh(π(ζ − p − ic)/4α_c) (even under σ_c), gives a crossing of S_c within {U_c ≤ U_c(p + ic) + 3ε}. Its sub-arc between the last exit from {Im ≤ −α″} and the first entry into {Im ≥ α″} is a crossing Γ of S″ with μ(Γ) ≤ U_c(p + ic) + 3ε. §5, items 3–4, gives the first inequality.
2. **The price.** As in Lemma P, (G_c − G)(·, w) is harmonic on S with boundary values G_c(·, w) on ∂S. Here ∫_ℝG_c(s ± iα, w)ds = 2πG₁^{(c)}(±α, Im w) ≤ 2π(η₀ + 2|c|), from the 1-D Green function of (c − α_c, c + α_c). The Poisson kernel of S at height c is ≤ (π(α − |c|))⁻¹e^{−π|s−x|/2α}·C. Reflected zeros outside S̄ contribute G_c(x + ic, ζ′) with the same bound, since their S_c-depth is ≤ η₀ + 2|c|. Summing with (N) as in Lemma P gives the bound. ∎

*Remarks.*
- The **average** price per zero is exactly π(η₀ + |c|(1 + |c|/α)), for on-line zeros and for symmetric pairs c ± w alike. This is BS23's "π|c|(1 + |c|/α), which is worse" [P: 2π(G₁^{(c)}(c, ·) − G₁(c, ·)) summed over a pair]. It exceeds BS23's tilt π|c|w/α, which is [N, O] only.
- Prop 9.2 is weaker than BS23's conjectured range |a − ½| < 4α/d. But it is proved, it holds for every α (in contrast to Prop O2's α < 2/d), and it uses no (S) or (D).
- [N, `num/r10_lemma_check.out`] With zeros symmetric about c = 0.3 at L = 60, the minimax crossing level exceeds min_{line c}U by 0.77 (random pairs c ± w) and 3.64 (step), against 0.0000 in the symmetric controls. This is the tilt that §9 cannot remove.

**What remains for a ≠ ½.**
- U6: |a − ½| between c₁(α)/A and α, for large dα. Inputs that would do it: BS23's tilted lemma (open), or a pigeonhole form of (D) (BS23).
- The edge case |a − ½| = α: Prop B5 with (D) (ζ, Dirichlet). Degree ≥ 2 is open there.
- BS25 (sparse cuts) is not needed at a = ½, but it would help any a ≠ ½ route that finds good cuts only in a positive proportion of ranges.

---
## 10. Numerics

All runs used `nice -n 10` and a time limit under 20 minutes, at load average 25–45 on 4 cores. Model as in the scout's scripts: α = 1, strip Green function, zeros in strip coordinates, density n = L/2π, κ = 0.15 unless stated. [revised after review] κ = 0.15 is outside B3's admissible range κ ≤ 0.9αμ_w, which is κ ≤ 0.018 at α = 1 and s = 2 (review F3). The vertical drops only grow at the admissible κ (0.3610 against 0.3536 at L = 240, referee's rerun), and in Corollary 5.1 a smaller κ only lowers the exponent 4κα″/πα, to about 0.023. The scout's model uses one strip (S″ = S); Lemma P shows that the difference on the evaluation line is O(η₀ log T).

### 10.1 Re-runs of the scout's tests [N]

The scripts were copied unchanged to `num/r10_rerun/` (so that the scout's `adv_*.npy` are not overwritten) and run at L = 40:

| script | output | against the scout's |
|---|---|---|
| `gapO_bestcut.py 40` | `num/r10_rerun/rerun_bestcut_L40.out` | **identical** (all 9 rows: mean q/L 0.050–0.118, min q/L 0.000, q(t\*)/L 0.000, worst window 0.000–0.005) |
| `gapO_adversary.py 40` | `num/r10_rerun/rerun_adversary_L40.out` | **identical** (adversary's best 2·10⁻⁴, 1·10⁻⁴, 0) |
| `gapO_dip.py 40` | `num/r10_rerun/rerun_dip_L40.out` | **identical** (7 rows, min q/L 0.000) |

L = 80, 120 and 160 were not re-run, for time.

### 10.2 Theorem SP: the minimax crossing level [N]

`num/r10_lemma_check.py` → `num/r10_lemma_check.out`. L = 60, one period P (4 or 3) tiled 3 times. π\* is the grid bottleneck over crossings from the bottom line to the top line (binary search on λ plus connected components of {U ≤ λ}); "straight" is min_x sup_v U.

| configuration | min_{line c}U | π\* | π\* − min | best straight − min |
|---|---|---|---|---|
| (Z2) random pairs ±w | 19.212 | 19.212 | **0.0000** | 0.0000 |
| (Z2) step (pairs \| on-line) | 16.511 | 16.511 | **0.0000** | 0.0012 |
| (Z2) well + guard (f = 3.2) | 29.557 | 29.557 | **0.0000** | 0.0031 |
| zeros symmetric about c = 0.3, random pairs | 16.667 | 17.432 | 0.7653 | 0.7653 |
| zeros symmetric about c = 0.3, step | 13.678 | 17.319 | 3.6411 | 3.6411 |
| no symmetry, random | 15.053 | 15.054 | 0.0009 | 0.0009 |

- Symmetry forces π\* = min_axis U, as Theorem SP says.
- Symmetry about the wrong line costs the tilt (§9).
- A random asymmetric configuration happens to have no tilt. The theorem needs symmetry, and the converse is not claimed.
- The same equality π\* = A_min holds in every row of `num/r10_dip_L120.out` (the first dip runs, L = 120).

**The geometry of the SP component** (`num/r10_sp_geometry.py` → `num/r10_sp_geometry.out`, ε = 1, λ = U(p) + 2.5ε, p = the axis minimum, barrier as in Theorem SP, 8-neighbour grid with Dijkstra inside C):

| configuration | U(p) | C reaches both lines | half-width of C | X | shortest crossing in C | max U on it − U(p) |
|---|---|---|---|---|---|---|
| random pairs, L = 60 | 18.87 | yes | 5.21 | 5.25 | 2.00 (vertical) | 1.28 |
| well + guard, L = 60 | 29.56 | yes | 5.73 | 5.76 | 2.00 | 1.46 |
| random pairs, L = 120 | 35.84 | yes | 5.94 | 5.98 | 2.00 | 1.44 |
| well + guard, L = 120 | 58.97 | yes | 6.56 | 6.58 | 2.00 | 1.07 |

- C hugs the barrier: near ∂S″, U is small, so C spreads along the boundary until h ≈ λ. Its half-width is just below X, as (ii) predicts.
- At this generous level the shortest crossing is vertical. The length bound (iii) (1.5·10³–5.6·10³ here) is very loose; only its polylogarithmic order matters.
- **Tight level** (`num/r10_sp_geometry.py tight` → `num/r10_sp_geometry_tight.out`): well + guard at L = 240, ε = 0.05, so λ = U(p) + 0.125 lies below the straight-cut excess 0.35. The grid is restricted to |x − p| ≤ 1, at 1600 × 321 points.
  - C still reaches both lines.
  - **No vertical line lies in C.**
  - The shortest crossing inside C has length 2.00 and a horizontal excursion of only 0.033: a small jog round the guard.
  - The maximum of U on it is U(p) + 0.074 ≤ U(p) + 2.5ε.
  - This is the configuration of §7 seen from the curved side: the curve is cheap, the straight line is not.

### 10.3 Lemma P [N]

`num/r10_pointwise_B4.py` → `num/r10_pointwise_B4.out` (symmetric, 800 zeros on [−50, 50], 25% at depth < 10⁻³, 10% on ∂S):

| η₀ | 0.3 | 0.1 | 0.03 | 0.01 | 0.003 | 0.001 |
|---|---|---|---|---|---|---|
| max_axis (U″ − U) | 11.68 | 4.049 | 1.234 | 0.4132 | 0.1242 | 0.0414 |
| ratio to η₀ | 38.9 | 40.5 | 41.1 | 41.3 | 41.4 | 41.4 |
| mean_axis (U″ − U)/η₀ | 26.6 | 26.6 | 26.5 | 26.5 | 26.5 | 26.5 |
| sup_{\|v\|≤α}(U″ − U) (coarse grid) | 18.8 | 9.41 | 4.29 | 2.94 | 1.70 | 0.78 |

Linear in η₀ on the axis, as Lemma P says. The predicted mean is π·8·η₀ = 25.1η₀; the window edge accounts for the excess. The off-axis sup decays much more slowly, which is round 9's D(η₀).

### 10.4 B3′: the curved idempotent [N]

`num/r10_curved_xi.py` → `num/r10_curved_xi.out`. α = 1, η₀ = 0.2. On-line zeros at spacing ¼ with a hole |x| < 0.45, a triple guard pair at ±0.5i, and 20 random off-line pairs. Γ₂ is a 9-segment polygon through the axis at x = 0 that goes round the guard; Γ₁ is the best vertical cut in [−7, −2]. Quadrature: 400 Gauss nodes per segment, with singularity subtraction.
- **Interpolation:** |Ξ_K − 1| ≤ 8.2·10⁻⁸ on K (52 zeros), |Ξ_K| ≤ 1.7·10⁻⁵ off K, at offset 10⁻⁷ from each zero.
- **Holomorphy across Γ₂:** the Γ₂-part J = 1_{left(Γ₂)} − B″I₂ changes by 0.637 at normal offset 10⁻³ and by 0.0637 at 10⁻⁴: linear in the offset, so it is continuous, although the indicator alone jumps by 1.
- **Dependence on the cut only through K (Remark 6.1):** two different curved Γ₂ with the same endpoints agree to 2.0·10⁻¹¹. Γ₂ and the vertical cut at 0.22 (same K, other endpoints) differ by 1.5·10⁻⁴, a multiple of |B″| ≤ 6.6·10⁻³.
- **Size:** μ(Γ₂) = 15.30 against min_axis U″ = 14.76 (Theorem SP level plus the price of a hand-drawn polygon). |Ξ_K − 1_R| on the axis decays like 0.23, 7.3·10⁻³, 4.2·10⁻⁵ at distance 0.5, 1, 2 from the cut.

### 10.5 Straight cuts: the well + guard adversary [N, S]

| script → output | content |
|---|---|
| `num/r10_dip_adversary.py` → `num/r10_dip_L120.out` | first attempt (hole + pair, count-neutral): straight drop 0–10⁻⁴ L; π\* = A_min in every row |
| `num/r10_dip_scan.py` → `num/r10_dip_scan_L120.out` | 140-point scan over H, w, f (hole window only): best 3·10⁻⁴ L |
| `num/r10_dip_theory.py`, `num/r10_dip_theory2.py` | continuum estimate; with the global-minimum constraint the best is 2·10⁻³ L at H ≈ 0.4, w = ½, f ≈ 3.2 |
| `num/r10_dip_refine.py` → `num/r10_dip_refine.out`, `num/r10_dip_scaling.out`, `num/r10_dip_refine2.out`, `num/r10_dip_refine3.out` | exact q over the whole period: 0.00099 L, 0.00148 L, 0.00202 L at L = 120, 240, 480 (f = 3.2, H = 0.4, w = ½); f ≥ 4 fills the well (0) |
| `num/r10_rerun/wellguard_scoutpipeline.py` → `num/r10_rerun/wellguard_scoutpipeline.out` | the same family through the scout's own `analyse` (independent code path) |

Two caveats.
- The first `dip_refine` version restricted q to the hole window. That gave a spurious 0.11 L for f = 11.6, where the axis minimum had moved to the period boundary. The corrected script scans the whole period and prints argmin A.
- The v-grid (99 points plus 81 around w) and x-grid (3000 per period) can only *under*-estimate sup_vU. Since A_min is computed on the same grid, the straight drops are, if anything, too small.

### 10.6 Other scripts

- `num/r10_pot.py`: shared routines (potential, envelope, bottleneck).
- `num/r10_test_pot.py`: smoke test (random symmetric, L = 80: A_min = min ubar = π\* = 20.104, q_straight = 0, q_curved = 10⁻⁴).
- `num/r10_explore_rows.py`: continuum two-row model, min E = 0 in all 126 cases. Rows never defeat straight cuts, because each row's fluctuation has mean zero.

---

## 11. Points for the referee, and limits

1. **B3′ is new.** [revised after review] The referee checked it line by line and it holds (`reviews/review_r10.md` §3), with the presentational repair F2 made in step 5. Before the review, most at risk were:
   - step 6, the weighted length W_{c′} in the L² line bound;
   - step 8, the three-region bookkeeping with reference heights x_i, the shadow factor e^{2σ″X} and the inequality Φ̃(x_i) + μ_i ≤ Q̂(Γ_i) + (κ/α)X_i.
   Everything else is round 9 verbatim. If B3′ failed, Theorem SP would still stand, but it would have no downstream use: by §7 a vertical certificate cannot be guaranteed. (Remark 6.1 does not help here. The SP cluster is in general not a height interval, so no vertical cut produces it.)
2. **Theorem SP uses [M] facts:**
   - the maximum modulus principle on a bounded open set;
   - Sard's theorem (C², ℝ² → ℝ);
   - the coarea formula for locally Lipschitz functions;
   - the Jordan curve theorem (left/right of a crossing);
   - connected boundaries of complementary components of a plane domain (unicoherence);
   - every path contains an arc.
   All are textbook facts; none was checked against a source here. Step 5 uses finiteness of the components of a compact analytic level set, argued in item 4.
3. **Constants not evaluated:** C_P(α) (Lemma P), C(α) in Step 6, C(α) in Prop 9.2. Only their T-independence is used at a = ½.
4. **The exponent of the polylog.** e^{Q̂} ≤ C(log T)^{4κα″/πα}, with κ/α ≤ 0.9μ_w ≤ 0.225σ″, so the power is ≤ 0.23. Together with η₀^{−J_s}, L, W and e^{2σ″X}, the cut bound is (log T)^{O(J_s)}. That is harmless for the dyadic sum, whose margin is T^{−1}.
5. **Prop 3.7's contact point** uses the interior zeros' S-potential U. That matches the envelope Φ̃ in B3(b), which is the S-envelope. Lemma P converts U(p) to U″(p).
6. **Lean.**
   - (Z2) exists only as a private lemma.
   - The window upper count for Hecke L is not instantiated publicly.
   - Theorem SP and B3′ are not formalised (BS27 estimates 0.6–1.2k and 2–4k lines).
   - The polygonal approximation of the SP crossing is [S].
   - The restated (a1″)/(a2″) are shapes only and change frozen intermediate statements (the coordinator's decision, as round 9 U3).
   - [revised after review] (a2″) is not written yet and must carry the fringe terms of C5.3′ (§6.4, review U1).
   - [revised after review] The log-window count for Hecke L is a new short lemma (§8, review U3).
   - [revised after review] **The Lean estimate for Theorem SP is too low (review U4).** BS27 sized a lemma with maximum modulus and path-connectedness only. Theorem SP also uses the coarea formula, Sard's theorem for ℝ² → ℝ, the boundary-connectedness of complementary components, the cross-cut form of the Jordan curve theorem and the structure of compact analytic level sets. To the referee's knowledge [M], Mathlib has none of the first four in the form used. The length and weighted-length bounds cannot be dropped, because ρ_i enters B3′(b′) linearly, and a crossing of length T^c would cost T^c. A discrete alternative may be cheaper [S, not written out]. An adaptive grid near the zeros, with cell size comparable to the distance to the nearest zero, should give a polygonal crossing in {u ≤ λ + ε} of polylogarithmic length, because the excluded discs have radius ≥ T^{−C} and the window holds O(X log T) zeros. No new line count is given here.
7. **Scope.** The result is for the a = ½ instances only. The row as stated needs every admissible a; for a ≠ ½ §9 adds only |a − ½| ≲ 1/d. [revised after review] It is also for the cluster form of #7406. The Lean open statement `spectralStripGeometricKernel_blocks_bddAbove` asks for more, and at α > 0 it implies a zero-spacing bound that its own file calls unknown (§8, review U2).
8. **The straight-cut counterexample** is [N], with a [S] continuum estimate. It shows that a proof from (Z1) + (Z2) + (N) + RvM cannot work for all d. It says nothing about actual L-functions. [revised after review] The claim is about proofs through the vertical B3 certificate, and the threshold d ≳ 600 is an extrapolation [S] (review row 24).
9. **Uniformity over types** [revised after review] is open in the sense of §8 (review U5). Likely routine, not written.
10. **The numerics' κ** [revised after review] is 0.15, outside B3's admissible range (κ ≤ 0.018 at α = 1). The admissible value only strengthens §7 (review F3).

---

## 12. Files (all in `num/`, except this note)

| file | role |
|---|---|
| `docs/round10_symmetric_pass.md` | this note |
| `num/r10_pot.py` | potentials, envelope, grid bottleneck (shared) |
| `num/r10_lemma_check.py` → `num/r10_lemma_check.out` | π\* = min_axis U under symmetry; the tilt without it (§10.2) |
| `num/r10_sp_geometry.py` → `num/r10_sp_geometry.out`, `num/r10_sp_geometry_tight.out` | the SP component: reach, width vs X, shortest crossing (§10.2) |
| `num/r10_pointwise_B4.py` → `num/r10_pointwise_B4.out` | Lemma P (§10.3) |
| `num/r10_curved_xi.py` → `num/r10_curved_xi.out` | B3′ checks (§10.4) |
| `num/r10_dip_adversary.py` → `num/r10_dip_L120.out`; `num/r10_dip_scan.py` → `num/r10_dip_scan_L120.out`; `num/r10_dip_refine.py` → `num/r10_dip_refine*.out`, `num/r10_dip_scaling.out`; `num/r10_dip_theory.py`, `num/r10_dip_theory2.py` | the well + guard family (§7, §10.5) |
| `num/r10_explore_rows.py`, `num/r10_test_pot.py` | exploratory |
| `num/r10_rerun/` | unchanged copies of the scout's scripts, their re-run outputs, and `wellguard_scoutpipeline.py` |
