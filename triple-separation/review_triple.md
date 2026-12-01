# Referee report on `attack_triple/report.md` (#7406, α = 0, 2 < s ≤ 3: does the statement imply `LineTripleSep`?)

Adversarial referee. I read `report.md` (352 lines) in full, the definitions in `Sec4b_LineTripleSep.lean` and `Sec4b_LineRelSep.lean`, and the reused machinery in `research_7406_mid/` (`lib.py` `kern_mp`, `mpconf.py` `analyse`, `run_rows_screened.py`, `out_rows_screened.txt`, `out_check_lib.txt`). I opened the Lean files read-only; no repository was modified and no git command was run.

I checked every [P] step by hand and re-ran a representative subset of the numerics. Copies, re-runs and my own checks are in `referee/` (outputs) and `referee/mycheck.py`; the checks are `mycheck.py` (kernel, precision, tuning accuracy). Nothing was fetched, and nothing from the November 2026 RH formalisation was used. Statements from memory are marked **[M]**.

**Erratum (round 4, added after review).** U3 below accepted the s = 3 assembly of report §3.5, with R₀ = T^{K′} and L ≍ c log T levels of the family of report §3.4 (geometric levels of ratio R₀ with screens ±d_k{1, μ_k, 4}, one tuned μ_k per level). Round 4 (`round4/round4.md` §2) and its referee (`round4/review_round4.md` §3.3 and §4) found that this family does not hide uniformly in depth at s = 3. Its maximum of Φ, at the triple's ends, stays ≈ R₀/(2.6 ln R₀). Φ of the triple's middle zero grows by a factor c(R₀) per level, where c(R₀) ≈ 0.057 ln(R₀/40) is the per-level transfer factor of the even (value and quadrupole) sector [N]. Once R₀ exceeds R_crit ≈ 1.6·10⁹, where c = 1, the middle zero's Φ is unbounded in L [N]. With L ≈ c₀ log T the middle zero's Φ is superpolynomial in T, so the assembly fails for this family, and the claimed sharpness of the T^{−c log T} rate at s = 3 is open. It would follow from Conjecture A₃ of round 4, uniform hiding in depth for the perfect s = 3 screen (μ\*, ν\*) ≈ (1.4478, 6.7111), which solves both the dipole equation q = 1 and the value equation e = 0 of round 4. A₃ is [N]. Round 4 §6.1 replaces the assembly by slowly growing L_m together with the fixed-depth hypothesis FD, which says that for each number L of levels, max Φ ≤ C_L(R₀/D)^a for R₀ ≥ R_L and outer scale D ≤ D_L, with a independent of L. Given FD, Theorem B of round 3 holds at s = 3. FD is open. The report below is otherwise left as written.

---

## 0. Verdicts at a glance

| claim | verdict |
|---|---|
| (a) First-moment lemma §2.1, max Φ ≥ c n^{−3/2} r^{β/2} d^{1−β} | **holds**. Every step is checked (§3.1). It needs only a Φ bound, not link (R) |
| (Φ1), (Φ2), (Φ3) and the row formula | **hold**. (Φ1) needs (x − ζ)²ℓ_ζ ∈ H, which is automatic for finite Z |
| (b) Chain, weak triple separation exp(−Q^c) (s < 3) and Q^{−C log Q} (s = 3) | **holds given (R) and zero counting**. One stopping rule is misstated (F4) |
| (c) Hidden triples: Φ bounded down to h = 10⁻²⁵⁶; threshold ρ\* = 2(β−1)/β sharp | **holds numerically**. Every re-run reproduces digit for digit, the precision is stable, and the tuning requirement is confirmed |
| (d) Reduction: statement + `LineKSep(A)` ⇒ `LineTripleSep` | **holds given (R)**. The chain arithmetic is correct |
| (R), A2′ (statement ⇒ Φ ≤ CQ^K) | **unclear** [S + N]. Tested only on single-level screened pairs at h ≥ 3·10⁻⁴. All positive conclusions depend on it (U1) |
| §3.5, assembly into an infinite counterexample | **unclear** [S]. The one cited localisation result has hypotheses these configurations violate (F2), and one cited inequality is a non sequitur (F1) |
| (e) "No proof from the analytic content alone" | **overstated** in §0 and §5 relative to the evidence (F5). Correctly qualified in the outcome table (0.9) and in §7 |

Count: **5 failures** (one substantive for the assembly, F2; the rest wording, labels or a stopping rule), **4 unclear points**. Everything else holds.

---

## 1. Failures

### F1. §3.5(i) cites (Φ2) for "every Φ is bounded" (report.md:285)

(Φ2) is |t − ζ||ℓ_ζ(t)| ≤ √k(0)Φ_ζ. It bounds the far field Λ *by* Φ and says nothing that bounds Φ. So for the infinite configuration the only support for "Φ bounded outside the clusters" is the single background run (`background_check.out`: one regular lattice of 100 zeros, spacing 0.05, around one cluster).

A scaling argument would help and is missing. For a regular background of spacing δ, Φ of a lattice zero should behave like δ^{3/2−σ}, which stays bounded for s ≤ 3; that is my own estimate.

### F2. §3.5(ii): the localisation it cites does not apply to these configurations (report.md:286, :296; §1 :84)

The rows of the synthetic family are summable only if the lifts are localised. (Φ3) gives b_z ≤ C_φΦ_z, which with bounded Φ gives boundedness, not decay. (Φ2) gives only |ℓ_ζ(t)| ≲ Φ/|t − ζ|. That tail is ≍ Φ/T at heights where the test's transform is O(1), so it sums to Σ (log T)/T = ∞.

The report invokes "the localisation of lifts (#7921)". By its own description (:84), #7921 proves localisation "for the converse", i.e. in the direction LinePolySep ⇒ statement, which assumes polynomial separation. These configurations violate LinePolySep by design. So the cited result cannot be used as is: a localisation estimate valid in the presence of super-polynomially tight hidden clusters is a new statement.

It is plausible: outside a cluster the screened cluster acts like one zero, and cardinal interpolants on a dense regular background decay exponentially. But it is the main point at which §3.5 could fail. At s = 3 it carries more weight, because the triple's own Φ grows like R₀/ln R₀ ≍ T^{K′} and the localisation must beat that.

### F3. Status labels understate the dependence on (R) (report.md:40, :42, :160–164)

- **§0 item 1.** It labels the direct approach "[P, §2.2]", but §2.2 is "[P given (R)]".
- **§2.4** is labelled [P], and so is the §0 claim that "hiding a triple of diameter h with **all rows** ≤ E takes Θ(log log(1/h) − log log E) extra zeros". The chain runs on Φ ≤ E. Converting a row bound into a Φ bound is exactly link (R).

So these are [P] for a Φ bound and [P given (R)] for a row bound.

### F4. §2.3: the chain's stopping rule (report.md:148)

"The chain stays within distance 3 of its start, so it stops after m ≤ N steps" does not follow from the three cases. In a dense background (e.g. a lattice of spacing < 1), once d_i ≳ spacing, case (A) (ρ_i < 2d_i) can repeat indefinitely. Case (C) is never reached and the diameter keeps growing.

The fix is to stop as soon as d_i ≥ 1. Before that, every added zero lies within d_i + 2 < 3 of the start, so m ≤ N, and λ_m ≤ 0 (or the case-(C) bound). The conclusion is unchanged. Note also that the hidden constant in "O(1)·a(s)^N" contains a/(a − 1), which blows up as s → 3; the separate s = 3 argument handles that.

### F5. Claim (e) is stated more strongly in §0 and §5 than the evidence supports (report.md:17, :317)

§0 opens with "The statement does not imply `LineTripleSep` by any argument that uses only what it says about the lifts…", and §5 asks to document the implication as "not reachable from the analytic content". The supporting evidence is weaker:
- finite clusters [N] (up to 189 zeros; s = 3 up to 6 levels);
- an assembly [S] with the open localisation step of F2;
- exact tuning at arbitrary depth [S].

The outcome table (0.9) and §7 ("Synthetic is not arithmetic"; (ii) and (iii) sketched) state it correctly. Also, "analytic content" is not defined. The precise claim is: *for a synthetic zero set satisfying the statement (in the sense Σ_z b_z < ∞ for every test), zero counting and relative separation, `LineTripleSep` can fail; this is numerically established for finite clusters, and the assembly is a sketch.* §0 and §5 should say that.

---

## 2. Unclear points

### U1. Link (R) / A2′, and exactly what depends on it

(R) claims that the statement implies Φ_ζ ≤ C(1 + |γ|)^K.
- **The argument** is a gliding-hump test with b_ζ ≥ c·|M′(ζ)|·Φ_ζ − ‖(x − ζ)²m̃ℓ_ζ‖, where the second term must be lower order. The report says it needs the #7921 localisation, with the same hypothesis issue as F2.
- **The numerics** (`research_7406_mid/out_rows_screened.txt`, `out_check_lib.txt`) are double precision: a pair plus *one* screen level at h = 10⁻³ and 3·10⁻⁴, inside an integer lattice, with row/linearised ∈ [0.997, 1.005]; and single configurations with ratio 0.999–1.011. Nothing tests the deep, multi-level clusters, which is exactly the regime where the lower-order term could fail to be lower order.

**Depends on (R):**
- §2.2 in row form;
- §2.3, weak triple separation as a consequence of the statement;
- §2.4 if E bounds rows;
- §2.5, the reduction;
- §0's "What the method does prove", and the outcome row "Reduced to a named statement";
- §5's "provable replacements" (`LineWeakTripleSep` and `statement ∧ LineKSep(A) ⇒ LineTripleSep`), whose missing piece is A2′.

**Does not depend on (R):**
- Lemma 2.1;
- (Φ1)–(Φ3);
- the hidden-triple numerics and the threshold scan;
- the refutation in §3, which uses only the upper bound (Φ3), as the report says in §7.

### U2. Exact tuning at arbitrary depth (report.md:219, :349)

I confirmed the required accuracy (`review_triple/run/pert.out`). At h = 10⁻¹²⁸, s = 2.5, ρ = 0.75, I perturbed μ by a relative ε:

| ε | Φ on the triple | max Φ |
|---|---|---|
| 10⁻⁶ | 3.2·10⁶ (triple reappears) | 3.2·10⁶ |
| 10⁻⁹ | 0.14 | 1.54 |
| 10⁻¹² | 2.5·10⁻⁶ | 1.54 |

That matches the stated threshold h^{0.078} ≈ 10⁻¹⁰.

For h = exp(−T^c) the screens must therefore be exact to exp(−0.078T^c). My heuristic is that the homogeneous screens suffice at every depth, because the kernel's inhomogeneity enters at relative size ≍ d₁^{2−β} = h^{ρ(2−β)} = h^{0.375} ≪ h^{0.078}. The success at 10⁻²⁵⁶ with 60-digit homogeneous constants is consistent with that. But the level-interaction corrections are not estimated, and the implicit-function-theorem tuning is [S].

### U3. s = 3

The family needs L ≍ c log T levels with R₀ = T^{K′}; the numerics cover L ≤ 6 (R₀ = 10⁵) and L ≤ 4 (R₀ = 10⁸). [Erratum (round 4): with L ≍ c log T the middle zero of this family has Φ superpolynomial in T, because it grows by a factor c(R₀) per level [N]. Round 4 §6.1 uses slowly growing L with the fixed-depth hypothesis FD instead, and FD is open. See the erratum at the top.] The per-level Newton tuning converges to the same μ = 2.989359 at every inner level, which is encouraging. At s = 3 the triple itself is not hidden: Φ ≈ R₀/(2.6 ln R₀) ≍ T^{K′}. So the summability in §3.5(ii) rests entirely on localisation (F2).

### U4. Background realism

Only one regular lattice (spacing 0.05, 100 zeros, |t| ≤ 2.5) at one scale has been tested. Irregular backgrounds, varying density, and other clusters elsewhere are untested. The "invisible from outside" result (background max Φ 0.8293 with and without the cluster, to 4 digits) is convincing for that lattice.

---

## 3. What holds

### 3.1 The first-moment lemma (§2.1): every step checked

1. **Duality.**
   - f = (x − t̄)χ((x − t̄)/r) equals u on C (|w − t̄| ≤ d ≤ r) and 0 on Z ∖ C (|w − t̄| ≥ 2r, χ(±2) = 0).
   - P_V f interpolates f on Z because V^⊥ = Θ, and Σ_{w∈C} u_wℓ_w ∈ V interpolates too. Uniqueness (V ∩ Θ = 0) gives P_V f = Σ u_wℓ_w, hence D_ζ = ⟨ℓ_ζ, f⟩ = Σ u_w⟨ℓ_ζ, ℓ_w⟩.
   - Cauchy–Schwarz with (1 + τ²)^σ = (1 + τ²)^{(σ−1)/2}(1 + τ²)^{(σ+1)/2}.
2. **Scaling.**
   - f̂(η) = r²ĝ(rη). After τ = rη, ‖f‖²_{σ+1} = r³(4π²)⁻¹∫|ĝ|²(1 + τ²/r²)^{σ+1} ≤ r^{1−2σ}‖g‖²_{σ+1}, for r ≤ 1.
   - So ‖f‖_{σ+1} ≤ K_χ r^{−β/2}, with β = 2σ − 1 = s − 1.
3. **Schur complement.**
   - ℓ_ζ ∈ V and ℓ_ζ ⊥ V_F (it vanishes on F), so ℓ_ζ ∈ V ⊖ V_F = span{e_w}.
   - ⟨ℓ_ζ, e_v⟩ = ℓ_ζ(v) = δ_{ζv}, hence the Gram matrix of the lifts is S⁻¹.
   - uᵀSu = ‖(1 − P_{V_F})Σu_wk_w‖² ≤ uᵀG_CCu, i.e. S ≤ G_CC.
4. **Moment bound.**
   - (uᵀu)² ≤ (uᵀSu)(uᵀS⁻¹u).
   - Σu = 0 gives uᵀGu = −Σu_vu_w(k(0) − k(v − w)) ≤ C_σd^β‖u‖₁², and C_σ < ∞ for β < 2.
   - uᵀS⁻¹u = Σu_ζD_ζ ≤ ‖u‖₁ max|D|.
   - ‖u‖₁ ≤ √n‖u‖₂, and ‖u‖₂ ≥ d/√2 from the two extreme points.
   - Result: max|D| ≥ d^{1−β}/(√2C_σn^{3/2}).
5. **Combination.** With (Φ1): c_s = √σ/(√2C_σK_χ). At s = 2.5, n = 3 this is ≈ 0.0057, matching the report's ≈ 0.006.
6. **s = 3.** It needs d ≤ 1 and the monotonicity of x² log(e/x) on (0, 1]. Both hold.
7. **Scope.** The lemma uses only Z ∖ C ∩ (t̄ − 2r, t̄ + 2r) = ∅. Tuned outer zeros cannot defeat it, as claimed.

### 3.2 (Φ1)–(Φ3) and the rows

- **(Φ1).**
  - With ζ = 0, ⟨ℓ, x²ℓ⟩ = 0 (V ⊥ Θ). Integration by parts gives ∫|ℓ̂′|²W = −Re∫ℓ̂ conj(ℓ̂′)W′ = ½∫|ℓ̂|²W″.
  - W″ = 2σ(1 + τ²)^{σ−2}(1 + (2σ − 1)τ²) ≥ 2σ(1 + τ²)^{σ−1} for σ ≥ 1, so Φ ≥ √σ‖ℓ‖_{σ−1}.
  - The integration by parts needs (x − ζ)²ℓ_ζ ∈ H: automatic for finite Z, which is all the numerics use; an assumption for infinite Z.
- **The numerical Φ is exact.** `analyse` computes Φ² = 4σ²cᵀK₂c − uᵀGu, with c = G⁻¹e_z and K₂ = K_{σ+1} − K_{σ+2}. I derived this formula independently by expanding ‖Σc_j(x − t_z)k_j‖² with the reproducing property: the middle term vanishes because Gc = e_z. It does not rely on (Φ1).
- **(Φ2).** It is the pointwise bound with ‖k_t‖ = √k(0).
- **(Φ3).** M − M(ζ) = (x − ζ)m, and multiplication by m is bounded on H^σ for σ ≤ 2 with norm ≲ ‖m‖_{C²} ≲ ‖M‖_{C³}.
- **The row formula.** P_V(Mℓ_ζ) = M(ζ)ℓ_ζ, so G(Mℓ_ζ) = (M − M(ζ))ℓ_ζ, and the rank-one trace norm is √k(0)‖(M − M(ζ))ℓ_ζ‖.
- **Uniqueness of the basis.** At α = 0 and s ≤ 3 each zero carries one jet (⌈(s−1)/2⌉ = 1), so the Markushevich basis is unique.

### 3.3 The chain (§2.3) and the reduction (§2.5), given (R)

- **Case (A).** The new zero is within 2d_i of t̄_i, so d_{i+1} ≤ 3d_i.
- **Case (B).** r = ρ_i/2 satisfies d_i ≤ r ≤ 1, and the window condition holds with χ(±2) = 0. This gives ρ_i ≤ 2(E/κ_n)^{2/β}d_i^{1/a} with a = β/(2(β − 1)), and d_{i+1} ≤ 2ρ_i.
- **Case (C).** r = 1 gives d_i ≥ (κ_n/E)^{1/(β−1)}.
- **The recursion.** λ_i ≤ a(λ_{i+1} + Λ_E) also covers case (A), since a ≥ 1 and Λ_E ≥ log 3.
- **s = 3.** λ_i ≤ λ_{i+1} + log(12E/κ) + log(1 + λ_i), with λ_i ≤ λ₀ because the diameter is nondecreasing. This gives λ₀ = O(N log(NE)).
- **Zero counting.** With N ≲ A₀ log Q (zeros within distance ≈ 3): exp(−CK log Q·Q^{A₀ log a}) for s < 3, and Q^{−CK log Q} at s = 3.
- **§2.5.** `LineKSep(3)` ⇒ `LineKSep(A)`, so the family weakens as A grows. Stopping the chain at |C| = A gives the exponent a^{A−3}(B + O(K)), or B + (A − 3)(K + o(1)) at s = 3.
- **Over ℚ.** Combined with `blocks_bddAbove_line_mid_iff_linePolySep_rat_iff` (Lean, read), the statement is equivalent to `LinePolySep` under `LineKSep(A)`, as claimed.
- **(iv) of §3.5.** It agrees with the Lean definition of `LineRelPolySep` (`Sec4b_LineRelSep.lean:519`): any pair isolated at radius ρ needs gap ≥ cρ^N Q^{−N}. In the layered configurations every isolated pair has gap ≍ its isolation radius, and the triple's internal pairs are isolated only at radius ≲ h.

### 3.4 Numerics: re-run, all identical

| re-run | result |
|---|---|
| `triple_screens.py` 2.5, 0.75, asym, h = 10⁻³², 10⁻⁶⁴, **10⁻²⁵⁶** | max Φ = 0.9158, 1.147, 1.029; triple Φ 1.47·10⁻³, 1.47·10⁻⁵, 1.47·10⁻¹⁷: **identical** to `hp.out` |
| same at ρ = 0.62 (below threshold), 10⁻³²–10⁻¹²⁸ | 1.932, 25.46, 4425 (B = 13.2, 174, 3.02·10⁴): **identical** |
| s = 2.25, ρ = 0.3, 10⁻⁶⁴; s = 2.75, ρ = 0.9, 10⁻³² (153 zeros) | 1682; 2.11: **identical** |
| `background_check.py` h = 10⁻³² | cluster 0.2156, background 0.8293 = background around a single zero: **identical** |
| `s3_screens3.py` R₀ = 10⁵, L = 1, 2, 3, 6; R₀ = 10⁸, L = 2 | max Φ 3386 (resp. 2.134·10⁶); μ_k = 2.989359 (inner) and 2.991233 (outer); residuals ≤ 10⁻³⁸: **identical** |
| **mine:** kernel `kern_mp` vs quadrature | agreement to 10⁻³¹ at d = 0.3 and 2. At d = 10⁻³, K(0) − K(d) agrees to 10⁻⁶–10⁻⁷, which is my quadrature's tail truncation |
| **mine:** precision, h = 10⁻⁶⁴ at 366 and 549 digits | max Φ and triple Φ identical to 12 digits |
| **mine:** tuning accuracy (U2) | the stated requirement h^{0.078} confirmed |

**Readings that hold.**
- The rows (Φ) stay bounded above the threshold ρ\* = 2(β − 1)/β. That is exactly where the lemma's bound d_k^{β/2}d_{k−1}^{1−β} = d_{k−1}^{ρβ/2+1−β} stays bounded.
- Below ρ\*, Φ/B is constant (0.146–0.147) over 224 orders of magnitude. So the lemma's scale is sharp, and so is the exp(−T^c) shape for the method.

### 3.5 Arithmetic, §4 [M]

I agree from memory that:
- no polynomial lower bound for gaps between distinct zeros is known, even under GRH [audit note: not checked against a source];
- simplicity of all zeros is open;
- pair and n-level correlations (Montgomery, Rudnick–Sarnak) are averages and cannot exclude rare tight clusters [audit note: checked only in part, see the audit note in report §4];
- zero counting, unconditional or under GRH, bounds counts only in windows of length ≫ 1/log T. [Audit note: checked only in part. The error terms of the zero counts are O(log T) unconditionally (Trudgian, arXiv:1206.1844, Theorem 1, and Selberg, Collected Papers vol. I, p. 85, (1.1)) and O(log T/log log T) under GRH (Selberg, Collected Papers vol. I, p. 330, Theorem 6, for Dirichlet L-functions of prime modulus). So they control windows of length about 1/log T or more. That nothing better is known was not checked against a source.]

So `LineKSep(A)` is open, and the reduction is to a strictly weaker but still open statement.

---

## 4. My probabilities

| outcome | report | mine | reason |
|---|---|---|---|
| Synthetic refutation holds: some synthetic Z satisfies the full statement (Σ b < ∞ for every test), zero counting and relative separation, and fails `LineTripleSep` | 0.9 | **0.8** | Finite-cluster numerics are solid and reproduced. The assembly needs a localisation estimate outside #7921's hypotheses (F2), plus uniform tuning at depth (U2) and many levels at s = 3 (U3) |
| Reduction statement + `LineKSep(A)` ⇒ `LineTripleSep` correct as written | 0.8 | **0.7** | The chain and the lemma are proved; (R) is [S] and untested in the deep multi-level regime the chain must handle (U1) |
| Weak triple separation exp(−Q^c) / Q^{−C log Q} follows from the statement | — | **0.7** | Same dependence on (R) |
| `LineKSep(A)` known for Dirichlet L-functions | ≈ 0.02 | **≈ 0.02** | [M], agree (audit note: not checked against a source) |
| An unconditional proof of statement ⇒ `LineTripleSep` is found | ≈ 0.02 | **≈ 0.02–0.03** | It would need arithmetic input or a property of the statement not visible in the rows. Heuristically (GUE) the conclusion is true for actual zeros, so the implication is likely true, just not provable by this route |

These are modelled judgements, not results.

---

## 5. Short summary

- **The core mathematics holds.** I verified the first-moment lemma step by step (duality, scaling, the Schur complement with S ≤ G_CC, the moment bound with Σu = 0), as well as (Φ1)–(Φ3), the row formula, the chain's case analysis and the `LineKSep` reduction.
- **The hidden-triple numerics are what they claim.** Every re-run of `hp.out` (including 10⁻²⁵⁶), `background_check` and `s3_screens3` reproduces digit for digit. Precision is stable at 1.5× the digits, the Bessel kernel is correct, and the stated tuning accuracy h^{0.078} is confirmed by perturbation. The threshold ρ\* = 2(β − 1)/β is sharp for the method.
- **The positive results all hang on link (R)** (statement ⇒ Φ ≤ CQ^K): weak triple separation, the direct approach in row form, and the reduction. (R) is a sketch, supported only on single-level screened pairs at moderate scales. The labels in §0 item 1 and §2.4 hide this dependence (F3).
- **The refutation does not need (R)**, but its assembly into an infinite configuration (§3.5) is a sketch.
  - Summability needs localisation of the lifts, and the cited #7921 localisation is proved under polynomial separation, which these configurations violate by design (F2).
  - The cited (Φ2) does not bound Φ (F1).
  - Tuning at depth (U2) and the number of levels at s = 3 (U3) are untested beyond what was run.
- **The chain's stopping rule is misstated (F4)**; the fix (stop at d_i ≥ 1) leaves the bounds unchanged.
- **(e) is overstated in §0 and §5 (F5).** The table (0.9) and §7 state it correctly.
- **My numbers.** Synthetic refutation 0.8; reduction 0.7; `LineKSep` known ≈ 0.02; unconditional proof ≈ 0.02–0.03.
