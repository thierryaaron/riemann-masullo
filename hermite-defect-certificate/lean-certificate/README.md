# Stage 0: the Lean-form certificate for B1 on 3 < s ≤ 5

This directory holds the exact data from which the Lean proof of `LineCapHermiteDefect`
(`RiemannMasullo/Ch10_TraceSpectral/Sec4b_LineCapPairs.lean:111`, checkout 42b57ac8) will be built.
It implements Stage 0 of `plan.md`. Nothing here touches the repository.

There are two certificates:
- `cert_K8.json`, the main one. It has 11 intervals covering s ∈ [2.875, 5.0625] ⊇ (3, 5] and is
  used for Stage B. It uses closed forms with the constants π, Γ(1/16), Γ(1/8), Γ(1/4), nested
  square roots and 16th roots of 2 and 3.
- `cert_exact_K8.json`, the exact-arithmetic one. It has 1 interval covering s ∈ [4, 135/32] =
  [4, 4.21875] and is used for Stage A. It needs only exact L² norms and rational root bounds checked
  by integer powers. There are no Γ, π or trigonometric constants.

Both are checked in exact rational arithmetic from the stored data alone by `verify_cert.py` and
`verify_exact.py`. Both print `ALL CHECKS PASSED` (`verify_K8.log`, `verify_exact_K8.log`).

## 1. What is certified

Notation, as in the published certificate (`../README.md` §1 to §3):
- s is the Sobolev order and σ = s/2 = 2 + δ.
- Δ is the Hermite defect at a cap pair.
- The rescaled interpolants are g (data (1, −1) at 0) and g₀ (data (1, 0) at 0), with zero data at
  2 and at every other zero. All other zeros lie outside (−2, 2).
- η is the half-gap. The weight is (η² + τ²)^σ, the rescaled form of the Lean weight (1 + τ²)^{s/2}. Then
  Δ = η g(1) and F₀(m) = g₀(1).

For each row k of the table in §4, and for every s in that row's s-interval with 3 < s ≤ 5,
every configuration of zeros, and every cap pair with half-gap 0 < η ≤ η₀(k):

  g(1) ≥ LBη(k),   |g₀(1) − 1/2| ≤ F0η(k).

Hence `LineCapHermiteDefect` holds at s with η₀ = η₀(k) and c = c(k) = min(LBη/2, 1/(1/2 + F0η))
(the column c, rounded down). The reason is that |γ′ − γ| = 2η, so |Δ| = η g(1) ≥ (LBη/2)|γ′ − γ|,
and ‖F₀(m)‖ ≤ 1/2 + F0η ≤ 1/c.

## 2. The argument, and the role of every number

Steps 2.1 to 2.4 and 2.7 to 2.8 are those of the published certificate (its README §3.1 to §3.6).
Step 2.6 is new: it replaces the published finite-gap bound by one that needs no closed form at the
order δ − 1.

**2.1 Data per interval.** Each interval has:
- a rational μ
- the function Ψ = |t − 1| − 1/2 + μ on (0, 2), zero elsewhere
- a test function χ
- two walls functions f and f00.

All of them are piecewise polynomials on [−2, 0], [0, 1], [1, 2] with dyadic rational
coefficients (multiples of 2⁻²⁰, μ a multiple of 2⁻¹⁶), of degree ≤ K = 8 (Ψ of degree 1). They
are stored in `cert_K8.json` as coefficient lists of t^i on each piece (pieces "0", "1", "2"). The
basis coefficients they came from are stored too (`coef_chi`, `coef_f`, `coef_f00`), for
information only.

**2.2 Midpoint identity.** For every g with data (1, −1) at 0 and (0, 0) at 2:

  g(1) = 1/4 − μ/2 + ½⟨Ψ, g″⟩.

For data (1, 0) at 0: g₀(1) = 1/2 + ½⟨Ψ, g₀″⟩.

This is README §3.1 with ψ₂ = (|t − 1| − 1/2)/2 and p = μ/2. The verifiers check it exactly on
random polynomials with the right data.

**2.3 Orthogonality.** χ is orthogonal to 1 and t on [−2, 0] and on [0, 2] separately (checked
exactly). So its two-fold primitive X has compact support in [−2, 2] and vanishes with X′ at −2,
0 and 2 (checked). X is therefore an admissible variation, and ⟨χ, g″⟩_W = ⟨X, g⟩ = 0, with
W(τ) = (η² + τ²)^σ/τ⁴.

**2.4 Walls competitors.**
- V, the two-fold primitive of f, has compact support in [−2, 2] with V(0) = 1 and V′(0) = −1.
- V₀, the two-fold primitive of f00, has compact support with V₀(0) = 1 and V₀′(0) = 0.

Both are checked exactly. So ‖g‖ ≤ ‖V‖ and ‖g₀‖ ≤ ‖V₀‖ in the η-weighted norm.

**2.5 Cauchy-Schwarz.**

  g(1) ≥ 1/4 − μ/2 − ½√(D_η² N_η),   |g₀(1) − 1/2| ≤ ½√(D_η² N0_η).

Here D_η² = P_η − 2B + R_η, with:
- P_η = (2π)⁻¹∫|Ψ̂|²τ⁴(η² + τ²)^{−σ}
- R_η = (2π)⁻¹∫|χ̂|²W
- N_η = (2π)⁻¹∫|f̂|²W, and N0_η the same with f00
- B = ⟨Ψ, χ⟩_{L²}, an exact rational.

**2.6 Comparison with the scale-free model (new).** Write Q(u, s) = (2π)⁻¹∫|τ|^{2s}|û|². For
0 < η ≤ 1 and δ ∈ [δ_a, δ_b] ⊂ [−1, 1]:
- P_η ≤ Q(Ψ, −δ), since (η² + τ²)^σ ≥ |τ|^{2σ}.
- R_η ≤ Q(χ, δ) + E(χ), N_η ≤ Q(f, δ) + E(f) and N0_η ≤ Q(f00, δ) + E(f00), where
  E(u) ≤ Ec·η²·(2‖U₂‖² + ‖u‖²). Here U₂ is the two-fold primitive of u, and both L² norms are
  exact rationals (`A_*` and `L2_*` in the json). Ec is a rational with
  Ec ≥ (2 + δ_b)·2^{max(δ_b, 0)}.

Derivation, with σ = 2 + δ ≥ 1:
- (η² + τ²)^σ − |τ|^{2σ} ≤ σ η² (η² + τ²)^{σ−1}, by the mean value theorem.
- (η² + τ²)^{σ−1} ≤ 2^{max(δ,0)}(|τ|^{2σ−2} + η^{2σ−2}), by subadditivity if σ − 1 ≤ 1 and by
  convexity if σ − 1 ≥ 1.
- |τ|^{2δ−2} ≤ τ⁻⁴ + 1, since −4 ≤ 2δ − 2 ≤ 0.
- η^{2σ−2} ≤ 1.
- (2π)⁻¹∫|û|²τ⁻⁴ = ‖U₂‖², because û = −τ²Û₂.

`check_finite_gap.out` confirms the bound by direct quadrature for χ, f and f00 of three
intervals, at η = η₀ and η = 1. The true E is 3 to 30 times smaller than the bound.

**2.7 Convexity in δ.** With the data fixed:
- Q(Ψ, −δ) − 2B + Q(χ, δ) is convex in δ.
- Q(f, δ) and Q(f00, δ) are log-convex.

So on an interval each is at most its larger endpoint value. The endpoint values are the forms
P(x), R(x), N(x), N0(x) at x = δ_a, δ_b.

**2.8 Closed forms (Lemma C.1, README §3.5).**

  Q(u, s) = c(b) Σ_{d ∈ {1,2,3,4}} R_d d^q,

where:
- b = 2K + 2 − 2s and q = b − 1, with K = 1 for Ψ and K = 8 otherwise
- c(b) = 1/(2Γ(b)cos(πb/2))
- Γ(b) = Γ(b₀)·∏_{i<n}(b₀ + i), with b₀ ∈ (0, 1]
- R_d is an exact rational, computed from the jumps of u.

Each form record in the json stores:
- b, q, b₀ and n
- the rational factor ∏(b₀ + i) (`gamma_poly`)
- the reduction cos(πb/2) = ±T (`cos_sign`, `trig_const`)
- the brackets R_d
- the resulting rational enclosure, and a claimed upper bound (`claim_upper`, 10 decimals)

The conditions of the lemma, (H) for jumps and (L) for moments, are checked exactly for every
form. At δ = 0 the enclosure is a single rational, and it equals the exact L² norm (a check of the
bracket code).

**2.9 What is checked exactly** (by `verify_cert.py`, for each interval):
- every claimed form bound is ≥ the upper end of the recomputed enclosure
- D2u = max over the endpoints of (claim P − 2B + claim R), N2u = max claim N and
  N02u = max claim N0
- LB0 > 0 with D2u·N2u ≤ (1/2 − μ − 2·LB0)² and 1/2 − μ − 2·LB0 ≥ 0 (no square roots)
- D2u·N02u ≤ 4·F0dev0²
- the same two inequalities at η₀, with D2u + Ec η₀² W_χ and N2u + Ec η₀² W_f (or W_f00), where
  W_u = 2‖U₂‖² + ‖u‖²
- 0 < c ≤ LBη/2 and c·(1/2 + F0η) ≤ 1
- consecutive intervals share endpoints, δ_a < δ_b, and the union covers [3, 5]
- regularity from the data, not from the label: χ, f and f00 must be continuous (C² profiles)
  on every interval with δ_b ≥ 0, that is reaching s ≥ 4; the printed class is the verified one
- at δ = 0 every enclosure is a single rational equal to the exact L² norm ‖u‖² (8 forms), a
  check of the bracket code that uses no constant
- the per-form metadata (b, q, b₀, n, ∏(b₀ + i), the cos reduction, the constant names) and the
  stored primitives `x_chi`, `V_f`, `V_f00` agree with the recomputation. Lean recomputes all of
  them in any case; nothing in Lean will read them from the json.

`verify_exact.py` checks the same items for the exact certificate, and computes its s-interval
from δ (the json `s` field is checked against 4 + 2δ).

The verifiers recompute everything from the json data, but they share `lfcore.py` with the
generators, so they are independent of the generator in data, not in code. The code-independent
checks are §8 (arb, Fourier quadrature) and the referee's own evaluator
(`stage0_review/forms_indep2.out`).

## 3. The constants

Every constant is a rational interval obtained by steps a Lean proof can take. `verify_cert.py`
re-checks each one by its defining inequality.

| constant | lower | upper | rel. width | source in Lean |
|---|---|---|---|---|
| π | 3.141592 | 3.141593 | 3.2e-07 | `Real.pi_gt_d6`, `Real.pi_lt_d6` |
| √2, a1 = √(2+√2), a2 = √(2+a1) | 16 decimals | | 1e-16 | squares; a1, a2 are `sqrtTwoAddSeries 0 2`, `0 3` |
| cos(π/8) = a1/2 | | | 1e-16 | `Real.cos_pi_over_two_pow 2` |
| cos(π/4) = √2/2 | | | 1e-16 | `Real.cos_pi_div_four` |
| sin(π/8), sin(π/16), sin(π/32) | | | ≤ 3.1e-15 (sin(π/32): 3.06e-15) | `Real.sin_pi_over_two_pow_succ 1, 2, 3` (√(2 − √2)/2, √(2 − a1)/2, √(2 − a2)/2) |
| √π = Γ(1/2) | 1.77245366653 | 1.77245394863 | 1.6e-07 | `Real.Gamma_one_half_eq`, squares |
| Γ(1/16) | 15.4792747642 | 15.4830469818 | 2.4e-04 | Bohr-Mollerup at n = 256 |
| Γ(1/8) | 7.5318743068 | 7.5355457101 | 4.9e-04 | Bohr-Mollerup at n = 256 |
| Γ(1/4) | 3.6233998446 | 3.6269331496 | 9.7e-04 | Bohr-Mollerup at n = 256 (see below) |
| Γ(3/4) | 1.2249693696 | 1.2261642708 | 9.7e-04 | `Real.Gamma_mul_Gamma_one_sub`: π√2/Γ(1/4) |
| Γ(7/8) | 1.0894201736 | 1.0899515572 | 4.9e-04 | reflection: π/(sin(π/8)Γ(1/8)) |
| Γ(15/16) | 1.0400581586 | 1.0403119466 | 2.4e-04 | reflection: π/(sin(π/16)Γ(1/16)) |
| 2^{k/16}, 3^{k/16}, k = 0..15 | 16 decimals | | 1e-16 | r¹⁶ ≤ 2^k ≤ r′¹⁶, by `norm_num` |

The Bohr-Mollerup bounds are n^x n!/∏_{m≤n}(x + m) ≤ Γ(x) ≤ (n + 1)^x n!/∏_{m≤n}(x + m) for
0 < x ≤ 1 (`Real.BohrMollerup.ge_logGammaSeq`, `le_logGammaSeq`, `Real.convexOn_log_Gamma`; the two
generic lemmas are in `ProbeGamma.lean`). The values of n^x are:
- 256^{1/16} = √2 (its lower bound is used)
- 256^{1/8} = 2
- 256^{1/4} = 4.

The upper bounds use rationals r with r^{1/x} ≥ 257. The verifier checks the Γ bounds directly:
(lo·∏/n!)^{1/x} ≤ 256 and (hi·∏/n!)^{1/x} ≥ 257.

What is already proved in Lean: `ProbeGamma.lean` proves the two generic sandwich lemmas and the
looser bound 3.6225 < Γ(1/4) < 3.6293 (with 257^{1/4} < 4.004). The tabulated intervals, including
[3.6233998446, 3.6269331496] for Γ(1/4), still need a Lean proof: the same proof at n = 256 with
the 12-decimal bounds on 257^x. That is chunk (b) of Stage B.

Which constants each interval uses:

| δ-interval | Γ values | trigonometric value |
|---|---|---|
| [−9/16, −7/16] | Γ(1/8), Γ(7/8) | sin(π/16) |
| [−7/16, −3/8] | Γ(1/4), Γ(3/4), Γ(1/8), Γ(7/8) | sin(π/8), sin(π/16) |
| [−3/8, −1/4], [1/4, 3/8] | Γ(1/2), Γ(1/4), Γ(3/4) | cos(π/4), sin(π/8) |
| [−1/4, −1/8], [1/8, 1/4] | Γ(1/2), Γ(1/4), Γ(3/4) | cos(π/4), cos(π/8) |
| [−1/8, 0], [0, 1/8] | Γ(1), Γ(1/4), Γ(3/4) | cos(π/8) |
| [3/8, 7/16] | Γ(1/4), Γ(3/4), Γ(1/8), Γ(7/8) | sin(π/8), sin(π/16) |
| [7/16, 15/32] | Γ(1/16), Γ(15/16), Γ(1/8), Γ(7/8) | sin(π/32), sin(π/16) |
| [15/32, 17/32] | Γ(1/16), Γ(15/16) | sin(π/32) |

## 4. Results (the finite-gap table)

Values are rounded toward safety: lower bounds and η₀ down, upper bounds up.
- "C1" means the profiles X and V are C¹, which is what `FracAdmissible` needs at sobM s = 1,
  that is s < 4.
- "C2" means χ, f and f00 are continuous (checked), so X and V are C². This covers sobM s = 2,
  that is 4 ≤ s ≤ 5.

| s-interval | profiles | μ | g(1) ≥ (η → 0) | \|g₀(1) − 1/2\| ≤ (η → 0) | η₀ | g(1) ≥ (η ≤ η₀) | \|g₀(1) − 1/2\| ≤ (η ≤ η₀) | c |
|---|---|---|---|---|---|---|---|---|
| [23/8, 25/8] | C1 | −1/2 | 0.0858 | 0.3391 | 89/1024 | 0.0429 | 0.3672 | 0.0214 |
| [25/8, 13/4] | C1 | −12075/32768 | 0.1093 | 0.2563 | 25/256 | 0.0546 | 0.2943 | 0.0273 |
| [13/4, 7/2] | C1 | −8307/32768 | 0.0585 | 0.2321 | 79/1024 | 0.0292 | 0.2523 | 0.0146 |
| [7/2, 15/4] | C1 | −375/4096 | 0.0875 | 0.1432 | 115/1024 | 0.0437 | 0.1737 | 0.0218 |
| [15/4, 4] | C2 | −1247/32768 | 0.0529 | 0.1400 | 55/512 | 0.0264 | 0.1579 | 0.0132 |
| [4, 17/4] | C2 | −267/65536 | 0.0770 | 0.1095 | 71/512 | 0.0385 | 0.1348 | 0.0192 |
| [17/4, 9/2] | C2 | 527/65536 | 0.0686 | 0.1077 | 77/512 | 0.0343 | 0.1301 | 0.0171 |
| [9/2, 19/4] | C2 | 583/65536 | 0.0380 | 0.1227 | 17/128 | 0.0190 | 0.1353 | 0.0095 |
| [19/4, 39/8] | C2 | 39/8192 | 0.0387 | 0.1221 | 81/512 | 0.0193 | 0.1352 | 0.0096 |
| [39/8, 79/16] | C2 | 167/65536 | 0.0325 | 0.1257 | 155/1024 | 0.0162 | 0.1368 | 0.0081 |
| [79/16, 81/16] | C2 | 0 | 0.0072 | 0.1396 | 75/1024 | 0.0036 | 0.1421 | 0.0018 |
| [4, 135/32] (exact certificate) | C2 | 0 | 0.0117 | 0.1515 | 67/1024 | 0.0058 | 0.1555 | 0.0029 |

Uniform over (3, 5], from the main certificate: c = 0.0018 and η₀ = 75/1024. `LineCapHermiteDefect`
quantifies c and η₀ per s, so no uniform pair is needed in Lean:
- Stage A proves the hypothesis on [4, 135/32] from the exact certificate, with c = 0.0029 and
  η₀ = 67/1024 there; this is a milestone and is not combined with the main certificate;
- Stage B proves it on all of (3, 5] from the main certificate, per interval (c ≥ 0.0018,
  η₀ ≥ 75/1024).
Were both used on [4, 135/32], the uniform pair over (3, 5] would be c = 0.0018 with
η₀ = 67/1024.

Notes:
- η₀ was chosen as the largest multiple of 1/1024 that keeps half of the η → 0 bound.
- The δ-intervals are the eleven of `plan.md` §2.1, with endpoints in (1/32)ℤ.
- The end intervals straddle s = 3 and s = 5, so no logarithmic kernel occurs.
- The coefficients were optimised at an interior point of each interval (`opt_point`), the best
  of three or four candidates, then rounded.

## 5. The exact-arithmetic certificate near s = 4 (`cert_exact_K8.json`)

Hölder's inequality in τ gives, for 0 ≤ δ ≤ 1:
- Q(u, δ) ≤ ‖u‖^{2(1−δ)}‖u′‖^{2δ} for continuous u = χ, f, f00
- Q(Ψ, −δ) ≤ ‖Ψ‖^{2(1−δ)}‖Ψ₁‖^{2δ}, where Ψ₁ is the primitive of Ψ. It needs ∫Ψ = 0, so μ = 0.

All these L² norms are exact rationals (stored as `l2_pairs`). As functions of δ the right sides
are exponentials. So with fixed data, D² (a sum of two of them minus 2B) is convex, N² is
log-linear, and both are at most their endpoint values.

At δ = 7/64 the value a^{57/64}b^{7/64} is bounded above by a 12-decimal r with r⁶⁴ ≥ a⁵⁷b⁷ (an
integer power check). At δ = 0 the values are exact.

The rest is identical to §2:
- the same identity, μ = 0
- continuous χ, f and f00 from the C2 basis, so the profiles are C²
- the same finite-gap bound, with Ec ≥ (2 + 7/64)·2^{7/64}.

The result is s ∈ [4, 135/32] with c = 0.0029 and η₀ = 67/1024. The next interval [135/32, 17/4]
gives LB0 = 0.0052 and is rejected by the acceptance threshold `LB_MIN = 0.01` of `make_exact.py`.
Beyond that the bound fails (`make_exact_K8.log`). For Lean, this certificate needs only:
- Hölder (`MeasureTheory.integral_mul_le_Lp_mul_Lq_of_nonneg`)
- Plancherel for u′ and for the primitive
- integer powers.

## 6. What the Lean stages will take from here

Stage A states one proposition per s, of this shape:
- data: μ, χ, f, f00 as above, with the exact properties of §2.1 to §2.4 and the regularity of
  §4
- rationals D̄, N̄, N̄₀, η₀ ∈ (0, 1], L > 0 and F
- for every η ∈ (0, η₀], the η-weighted integrals satisfy P_η − 2B + R_η ≤ D̄, N_η ≤ N̄ and
  N0_η ≤ N̄₀
- D̄·N̄ ≤ (1/2 − μ − 2L)², 1/2 − μ − 2L ≥ 0, and D̄·N̄₀ ≤ 4F².

It derives `LineCapHermiteDefect` from that proposition.

The certificates give D̄ = D2u + Ec η₀² W_χ, N̄ = N2u + Ec η₀² W_f and N̄₀ = N02u + Ec η₀² W_f00,
with L = LBη and F = F0η. Stage A discharges the proposition on [4, 135/32] from
`cert_exact_K8.json` (§5). Stage B discharges it on the eleven intervals from `cert_K8.json`.

## 7. Files and how to run

| file | role | run time |
|---|---|---|
| `lfcore.py` | exact core: polynomials, jumps, Lemma C.1 brackets, rational intervals, the constants | |
| `make_cert.py` | optimise (floating point, via `../certify/b1_cert.py`), round, compute everything exactly, write `cert_K8.json` | about 7 s |
| `verify_cert.py` | re-check `cert_K8.json` from the stored data alone (exact; does not import the published code) | about 1 s |
| `make_exact.py`, `verify_exact.py` | the same for `cert_exact_K8.json` | about 2 s, about 1 s |
| `crosscheck_fourier.py` | every form recomputed by direct Fourier quadrature with the referee's evaluator (`../independent_check/indep_fourier.py`), against the enclosure and the claim | about 10 min |
| `check_finite_gap.py` | quadrature check of the finite-gap bound of §2.6 (sanity only) | about 1 min |
| `*.log`, `*.out` | outputs of the runs above | |

The commands run from this directory:

    python3 make_cert.py 8 && python3 verify_cert.py cert_K8.json
    python3 make_exact.py 8 && python3 verify_exact.py cert_exact_K8.json
    python3 crosscheck_fourier.py cert_K8.json
    python3 check_finite_gap.py

Requirements: Python 3 with `fractions`. `make_*` and the cross-checks also need numpy, scipy,
mpmath and python-flint, as the published certificate does.

## 8. Checks performed

- **Exact verification.** `verify_K8.log` and `verify_exact_K8.log` both report ALL CHECKS
  PASSED.
- **Ball arithmetic.** Every one of the 88 forms of `cert_K8.json` has its arb value (published
  closed-form code, 400 bits, true Γ values) inside the rational enclosure (`arb_inside` in the
  json).
- **Fourier quadrature.** All 88 forms lie inside their enclosures and below their claims (§9).
- **Finite-gap bound.** `check_finite_gap.out` reports ok in all 18 cases.

## 9. Fourier cross-check summary

`crosscheck_fourier_K8.out` (about 10 min) recomputes all 88 forms by direct Fourier quadrature.
Its summary is given by `python3 summarise_crosscheck.py crosscheck_fourier_K8.out`. The
summariser uses the script's exact comparison for interval enclosures and compares the 8 point
enclosures on the printed 16-digit values, to relative 1e-15:

    forms: 88, outside the enclosure or above the claim: 0, max relative deviation from the centre: 1.23e-04

The deviation from the centre reflects only the width of the Γ intervals, at most 9.7e-04.

The run's own last line counts 8 forms as "outside". These are the 8 forms at δ = 0, whose
enclosure is a single exact rational (the L² norm). The quadrature matches it to relative
2e-40 to 2e-41. That run compared with zero tolerance. `crosscheck_fourier.py` now allows
relative 1e-25 on the exact values for such point enclosures; the referee's fresh run with it
reports 0 of 88 outside (`stage0_review/crosscheck_rerun.out`).
