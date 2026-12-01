# Referee report on notebook entry E11 (a sharper Theorem 5.7, and BS25)

Adversarial referee, 1 December 2026. I read E11 (`notebook.md`, lines 400–456, not included) in full, the whole of `docs/writeup.md` §§1–6, `round9.md` §§0–2.6, the Gap O parts of `round8.md` (§1.3–1.4, §4) and `round6.md` (Prop O2), Lemma S9 of `round7.md`, `review.md` (B.1 and D), `review_r6.md` §3.4, `review_r8.md` and `review_r9.md` (§§0–3.1), and `ideas2.md` (not included; BS24–BS26). Markers: [C] checked by me in this report, [M] from memory, [N] numerical (script named), [O-ref] an argument of mine that nobody has refereed.

No web access, no Lean, no 2026 RH material. Everything I ran is in `referee/review_r11/`, under `nice -n 10 python3 -I`, at most two processes at a time.

---

## 0. Verdicts

| # | step of E11 | verdict |
|---|---|---|
| 1 | "Where the threshold comes from": Thm 5.7's factor (\|N\|\|K\|)^{1/2}T⁻² on the drops, (a3′) needs β₀ < 1, round 9 §2.6 says this is the only place | **holds** [C] |
| 2 | Split R_c = R_0 + R_{v,1} + R_{v,2} by Thm 3.2 on the line c | **holds** [C]. Each piece is a bounded operator M₀ → L²(dy) and the identity holds a.e. in y. [N] agreement to 10⁻⁸ |
| 3 | ‖R_0‖_HS ≤ C(α, c)(t₂ − t₁)^{1/2}, with no Q | **holds** [C]. "Its HS norm is …" should read "is at most (2π)^{−1/2}(t₂ − t₁)^{1/2}(‖k̃_+‖² + ‖k̃_−‖²)^{1/2}" |
| 4 | ‖R_{v,i}‖_{S₁} ≤ √π A₁(c, κ)Q_c(t_i), from the Minkowski step of Thm 3.4 | **holds** [C], with exactly Thm 3.4's constant. [N] the exact Minkowski integral ν_i is below √πA₁Q_c in every run |
| 5 | ‖𝒥_c1_{N_i}‖ ≤ ‖𝒥_c1_{N_i}‖_HS ≤ 4C_KL(2W)^{1/2}T⁻² | **holds** [C] |
| 6 | The part of R_{v,i} outside N_i "is Theorem 5.7's tail" | **holds after a repair** [C]. E11 quotes an operator-norm bound where a trace-norm bound is needed. Thm 5.7's tail computation is itself a Minkowski (nuclear) bound, so the same C_V e^{q_i}e^{−(π/4−κ)W/α} bounds ‖1_{N_i^c}R_{v,i}‖_{S₁}. It also covers the part inside the cluster, which Thm 5.7 never had to treat |
| 7 | The assembled bound | **holds after a repair** [C]. The tail of R_0 outside N is missing. It adds C(t₂ − t₁)^{1/2}T⁻⁴, harmless for every use |
| 8 | No \|K\|^{1/2} anywhere (in M₀) | **holds** [C]. The original proof used the rank \|K\| twice, both times only because Thm 3.4 gives an operator norm. [N] With the cut neighbourhoods fixed, ‖R_c‖_HS is the same at \|K\| = 18 and 34 (101.4, 101.5) and stays at 1.3–1.4‖R_c‖ as \|K\| goes from 31 to 121 |
| 9 | Order s, "the same split works on round 9's Ξ_v" | **fails as written** [C]. Round 9 uses Thm 5.7 at order s with Thm B3(b). There Π′^{(s)}_K = P′_s(Ξ_K ·) and the drop Q̂ enters through the projection term G′_s(ψ_i(Ξ_K − χ)U) (B3(b) step 3). E11's sketch treats only the multiplication term Ξ_KU. **A repair seems to work** [O-ref, §4]. With the uncapped weights of Lemma M3, each piece of B3(b)'s decomposition is Hilbert–Schmidt with the needed size and localisation |
| 10 | (a3′) then needs only β₀ < 2 | **holds in M₀** [C]. **At order s it holds if the §4 sketch holds** |
| 11 | a = ½ under (S): d ≤ 7 | **arithmetic holds** given row 10 [C]. Prop O12 gives d/4 + o(1) for α ≥ ½, Prop O2 gives αd/2 < d/4 for α < ½, and B4.1 transfers both to Q̂ with an o(1) loss. Caveat: (S) has a source only for d = 1, where Gap O was already closed |
| 12 | Prop O2 (upper count only): α < 4/d | **arithmetic holds** given row 10 [C]. This is the one unconditional gain |
| 13 | BS23 \|a − ½\| < 8α/d, BS26 δ < 4/d | **arithmetic holds**, **vacuous in part**. Both are capped by the domains of the underlying propositions (\|c\| < α, δ < α − \|c\|), and E10 shows lone zeros bind BS23 first |
| 14 | BS25: ∫_N‖Ψ_c‖² ≤ C²∫_{t₁/2}^∞τ⁻⁴ ≍ t₁⁻³, summability along t_{j+1} = t_j^{1+ε} | **holds** [C]. With E11 the constraint becomes β₀ < 2 with no ε-loss. One caveat outside E11: Lemma C2.2′ is stated for cluster ends in [T/2, 8T] and must be applied to long clusters through additivity (§5) |
| 15 | [N] τ²‖AGp_τ‖ = 0.413–0.424, so ∫_N‖Ψ‖² ≈ 0.058(t₁⁻³ − t₂⁻³) | **holds as a reading of `bs24_kink_kink.out`** (a notebook output, not included) [C]. Those are max-norm values, while Thm 5.7 measures Ψ_c in M₀ (cosh). The constant 0.058 is therefore a lower estimate. The τ⁻⁴ shape is unaffected |

**Bottom line.** In M₀, E11's sharper corner bound is correct after two small repairs to its tail terms, and with it the drops are multiplied by W^{1/2}T⁻² instead of (|N||K|)^{1/2}T⁻². So in M₀ the corner term needs only e^{Q} ≤ T^{2−δ}, and every Gap O threshold doubles. The project's corner term lives at Sobolev order s > 1, and round 9 feeds Thm 5.7 at order s through Thm B3(b). E11 does not prove the order-s version, and its one-line sketch misses the term that carries the drop. I give a sketch that I believe closes this (§4), using only lemmas round 9 and its referee have checked. So the doubling **stands in M₀ and stands at order s modulo writing out §4**. The concrete unconditional gain is Prop O2's range α < 4/d. The (S)-conditional gain (d ≤ 7) has no sourced instance beyond d = 1.

---

## 1. The setting, re-read [C]

- writeup §5.2. A G M_e Π′_K = 𝒥_c∘R_c, with R_c u := (Π′_KU)(· + ic) : M₀ → L²(dy) of rank ≤ |K|, and 𝒥_c g := ∫g(τ)Ψ_c(τ)dτ : L²(dy) → M₀, Ψ_c(τ) = AGp^{(c)}_τ. Then ‖𝒥_c1_I‖²_HS = ∫_I‖Ψ_c(τ)‖²dτ.
- Thm 5.5. ‖Ψ_c(τ)‖ ≤ C_KL⟨τ⟩⁻² for **every** τ ∈ ℝ and every |c| < α, uniformly in Λ.
- Thm 5.7's proof uses the rank twice.
  1. Main term: ‖𝒥_c1_NR_c‖₁ ≤ ‖𝒥_c1_N‖_HS‖1_NR_c‖_HS and ‖1_NR_c‖_HS ≤ |K|^{1/2}‖R_c‖.
  2. Tail: ‖𝒥_c1_{N^c}R_c‖₁ ≤ |K|·‖𝒥_c‖_HS·‖1_{N^c}R_c‖.
  
  Both conversions are needed only because Thm 3.4 bounds the *operator* norm of R_c. So the drops Q_i reach the corner bound multiplied by ‖𝒥_c1_N‖_HS|K|^{1/2} ≍ (|N||K|)^{1/2}T⁻² ≍ T(log T)^{1/2}T⁻² for dyadic clusters.
- round 9 §1.2. (a2′) carries C(width + W)^{1/2}|K|^{1/2}T^{β₀}T⁻², and (a3′) sums Σ_j(2^j)^{1/2+1/2+β₀−2}(log)^C, so β₀ < 1.
- round 9 §2.6. "for polynomial bounds (Lemma C2.2′, C2, C5 cosh): cuts with μ(t) ≤ C log T … for the corner term C3: cuts with Q̂_c(t) ≤ (1 − δ)log T." I checked the other uses of the cuts in C5.3: the cosh term and the fringes (Lemma C5.1), the middle term (Cor C2.3), the kernel sums (step 6, rank times O(T^{−N})), B6, Lemma C2.2′. Each needs only a polynomial bound on e^{μ}. The fringe corner terms of Remark C5.2′ do not enter C5.3. So E11's claim that Thm 5.7 is the only place where (1 − δ)log T enters is right.

## 2. The M₀ argument, step by step [C]

**Step 2, the split.** For y ∉ {t₁, t₂}, Thm 3.2 at ζ = y + ic gives R_cU(y) = 1_{(t₁,t₂)}(y)U(y + ic) + H U(y) + V₁U(y) + V₂U(y). The proof of Thm 3.4 bounds each of the four pieces as an operator M₀ → L²(dy). So R_c = R_0 + R_{v,1} + R_{v,2} as operators, with R_0 := identity part + horizontal sides. [N] For U = K(·, w₀) the two sides agree to 1.9·10⁻⁹ (no pair) and 1.1·10⁻⁸ (pairs ε = 0.05), and 4.3·10⁻¹⁰ in part 3 (`out_part1.txt`, `out_part3.txt`).

**Step 3, R_0 is Hilbert–Schmidt.**
- Identity part. For an RKHS, the map F ↦ ω(·)F(· + ic) into L²(dy) has HS² = ∫|ω(y)|²K(y + ic, y + ic)dy. With ω = 1_{(t₁,t₂)} and K(y + ic, y + ic) = (π/4α)sec(πc/2α) (F2, and I rederived it from the x-picture: ∫e^{−2cx}/(2cosh 2αx)dx = (π/4α)sec(πc/2α)), HS² = (t₂ − t₁)(π/4α)sec(πc/2α). [N] On the interior (t₁ + 5, t₂ − 5) the HS mass of the full R_c agrees with this value to within 2% in every run, pair or no pair, and to four digits when both cuts are good.
- Horizontal sides. u ↦ U(· ± iα)|_{(t₁,t₂)} has norm ≤ (2π)^{1/2} jointly in ±, multiplication by 1/B is unitary there, the kernel k̃(x ± iα − y − ic) on (t₁, t₂) × ℝ has HS norm (t₂ − t₁)^{1/2}‖k̃(· + i(±α − c))‖₂, and |B(y + ic)| ≤ 1. With the factor 1/2π this gives HS ≤ (2π)^{−1/2}(t₂ − t₁)^{1/2}(‖k̃_+‖² + ‖k̃_−‖²)^{1/2}, where ‖k̃(· + iβ)‖₂² = (π/4α)·2(π − π|β|/2α)/sin(π|β|/2α) (closed form, [C]). No zero enters, so no Q. As |c| → α the constant grows like (α − |c|)^{−1/2}.
- E11 writes "its HS norm is …", which is an upper bound up to the factor (2π)^{−1/2}. Immaterial.

**Step 4, R_{v,i} is nuclear.** R_{v,i} = ∫_{−α}^{α} f_v ⊗ ℓ_v dv with ℓ_v = evaluation at t_i + iv (‖ℓ_v‖ = K(t_i + iv, t_i + iv)^{1/2}) and f_v(y) = ±(1/2π)B(y + ic)k̃(t_i + iv − y − ic)/B(t_i + iv). The map v ↦ f_v ⊗ ℓ_v is continuous into S₁ off v = c and v = ±α and integrable, so the S₁-valued Bochner integral exists, equals R_{v,i}, and ‖R_{v,i}‖_{S₁} ≤ ∫‖f_v‖‖ℓ_v‖dv. The proof of Thm 3.4, step 3, bounds exactly this integral by √πA₁(c, κ)Q_c(t_i). So E11's step 2 is right, with Thm 3.4's constant.

**Step 5, the window.** On N_i = [t_i − W, t_i + W], |τ| ≥ t₁ − W ≥ T/2, so ‖𝒥_c1_{N_i}‖ ≤ ‖𝒥_c1_{N_i}‖_HS ≤ C_KL(2W)^{1/2}(T/2)⁻². Right.

**Step 6, the tails (repair).** The composition needs ‖𝒥_c1_{N_i^c}R_{v,i}‖_{S₁}. E11 quotes Thm 5.7's tail, which Thm 5.7 states as an operator norm and then multiplies by the rank. Here there is no finite rank. The repair is free. Thm 5.7's tail computation for the vertical side bounds sup_v‖1_{|y−t_i|≥W}f_v‖ times ∫‖ℓ_v‖dv, which is a bound on ∫‖1_{N_i^c}f_v‖‖ℓ_v‖dv, hence on ‖1_{N_i^c}R_{v,i}‖_{S₁}, by C_V(κ)e^{q_i}e^{−(π/4−κ)W/α} ≤ C_VT⁻⁴. It uses only |y − t_i| ≥ W and the envelope bound |B(y + ic)/B(t_i + iv)| ≤ e^{q_i}e^{(κ/α)|y−t_i|}, valid for every y. So it also covers the points of N_i^c inside the cluster. Then ‖𝒥_c1_{N_i^c}R_{v,i}‖₁ ≤ ‖𝒥_c‖·C_VT⁻⁴.

**Step 7, the assembled bound (repair).** E11 bounds 𝒥_cR_0 by ‖𝒥_c1_N‖_HS‖R_0‖_HS, which tacitly puts the range of R_0 inside N. The horizontal part leaks out of N. Its HS norm outside N is ≤ (2π)^{−1/2}(t₂ − t₁)^{1/2}(Σ_±∫_{|u|≥W}|k̃(u + iβ_±)|²du)^{1/2} ≤ C(t₂ − t₁)^{1/2}e^{−πW/4α} ≤ C(t₂ − t₁)^{1/2}T⁻⁴. So the correct statement is

‖A G M_e Π′_K‖_{S₁(M₀)} ≤ 4C_KL T⁻²[|N|^{1/2}C(α, c)(t₂ − t₁)^{1/2} + (2W)^{1/2}√πA₁(c, κ)(Q₁ + Q₂)] + C″(1 + (t₂ − t₁)^{1/2})T⁻⁴,

with C″ = C_KL(π/2)^{1/2}(2C_V(κ) + C(α, c)). The extra (t₂ − t₁)^{1/2}T⁻⁴ is summable in every application (dyadic, and t₁^{(1+ε)/2 − 4} for BS25).

**Step 8, |K|.** Both rank conversions of §1 are gone. In the Q-free part |K|^{1/2} becomes C(t₂ − t₁)^{1/2}, a gain of (log T)^{1/2} only. In the Q-part (|N||K|)^{1/2} becomes (2W)^{1/2}, a gain of T. That second gain is the whole point, and it is correct.

**Why this is plausible as well as correct.** Π′_K depends only on the partition of Λ, while Q_c(t_i) depends on where the cut sits in the gap. A large Q reflects either a genuinely ill-conditioned split near t_i or slack in the contour bound. In both cases the excess lives within W of t_i and has bounded effective rank in trace norm, which is what step 4 shows. The rank |K| counts the zeros of the whole cluster, and most of them are far from both cuts.

## 3. Numerical tests [N]

### 3.1 Test A: the structure of R_c (`referee/review_r11/e11_rc_hs.py`, outputs `out_part1.txt` … `out_part4.txt`)

Finite zero sets, α = 1, κ = 0.6. Π′_K = Σ_{q∈K}v_q ⊗ k_q^* is exact (Gram matrix of the kernels), so R_c, ‖R_c‖, ‖R_c‖_HS, ‖R_c‖₁ and the HS density h(y) = ‖R_c^*δ_y‖² are exact up to the y-quadrature (step 0.01). For each cut the script also computes ν_i := ∫‖f_v‖‖ℓ_v‖dv by quadrature (the exact Minkowski integral, i.e. the nuclear-norm bound of R_{v,i}), and √πA₁Q_c(t_i) from Thm 3.4's definitions (A₁(0, 0.6) = 1.1939 and A₁(0.6, 0.6) = 1.2481 reproduce the writeup's table). HSB0 is the step-3 bound for ‖R_0‖_HS.

The only way to make ‖R_c‖ large at fixed Λ is a genuinely ill-conditioned split, so the main runs put a pair of zeros at t_i ± ε/2 across each cut.

**Part 1** (c = 0, centre-line jittered lattice of spacing 0.5 on [0, 100], cuts t₁ = 30, t₂ = 60, pairs of size ε across both cuts).

| config | \|K\| | ‖R_c‖ | ‖R_c‖_HS | \|K\|^{1/2}‖R_c‖ | HSB0 + ν₁ + ν₂ | ν₁, ν₂ | √πA₁Q₁, √πA₁Q₂ | e^{q₁}, e^{q₂} | HS² within 5 of t₁, t₂ | interior HS² (identity part) |
|---|---|---|---|---|---|---|---|---|---|---|
| no pair | 59 | 1.756 | 4.83 | 13.5 | 10.7 | 0.53, 0.50 | 0.86, 0.79 | 1.0, 1.0 | 3.8, 3.8 | 15.71 (15.71) |
| ε = 0.2 | 61 | 1.760 | 4.96 | 13.8 | 11.1 | 0.59, 0.76 | 2.4, 4.0 | 6.6, 11 | 4.2, 4.7 | 15.71 (15.71) |
| ε = 0.05 | 61 | 3.898 | 6.72 | 30.4 | 15.8 | 2.6, 3.5 | 19, 32 | 106, 177 | 11, 18 | 15.71 (15.71) |
| ε = 0.01 | 61 | 18.94 | 24.1 | 147.9 | 42.4 | 14.0, 18.6 | 210, 351 | 2640, 4420 | 205, 361 | 15.85 (15.71) |

**Part 2** (pairs ε = 0.01, width 15, 30, 60).

| width | \|K\| | ‖R_c‖ | ‖R_c‖_HS | \|K\|^{1/2}‖R_c‖ | HSB0 + ν₁ + ν₂ | HS² within 5 of t₁, t₂ | interior HS² (identity part) |
|---|---|---|---|---|---|---|---|
| 15 | 31 | 14.80 | 20.8 | 82.4 | 35.6 | 205, 222 | 4.01 (3.93) |
| 30 | 61 | 19.39 | 26.3 | 151.4 | 46.1 | 379, 296 | 16.04 (15.71) |
| 60 | 121 | 21.17 | 28.1 | 232.9 | 52.0 | 451, 297 | 39.48 (39.27) |

**Part 3** (off-line zeros and a ≠ ½, width 30).

| config | \|K\| | ‖R_c‖ | ‖R_c‖_HS | \|K\|^{1/2}‖R_c‖ | HSB0 + ν₁ + ν₂ | ν₁, ν₂ | √πA₁Q₁, √πA₁Q₂ | e^{q₁}, e^{q₂} |
|---|---|---|---|---|---|---|---|---|
| offsets uniform in \|v\| < 0.8, c = 0 | 60 | 1.756 | 4.83 | 13.6 | 11.2 | 0.71, 0.82 | 1.12, 1.34 | 1.3, 1.8 |
| same zeros, c = 0.5 | 60 | 1.915 | 5.87 | 14.8 | 14.2 | 0.81, 1.85 | 1.45, 3.81 | 1.6, 6.6 |
| zeros on the line c = 0.5 | 58 | 1.879 | 5.73 | 14.3 | 13.1 | 0.68, 0.84 | 1.20, 1.51 | 1.3, 1.3 |
| same, plus vertically separated pairs (v = 0.9 / −0.3 and −0.6 / 0.2) at distance 0.02 across the cuts | 60 | 1.879 | 5.73 | 14.6 | 15.4 | 1.13, 2.68 | 2.57, 5.53 | 28, 69 |

The last row is instructive. The drops grow (e^{q} = 28 and 69) while R_c does not change at all (‖R_c‖ and ‖R_c‖_HS agree to four digits with the row above). Zeros that are close in height but far apart vertically do not make the split ill-conditioned. There the drop measures slack in the contour bound. E11's Q-term costs W^{1/2}T⁻²·Q in that case, while Thm 5.7 charges (|N||K|)^{1/2}T⁻²·Q for the same slack. Contour check: 4.3·10⁻¹⁰.

**Part 4** (blocks of 24 zeros at v = 0.95 and 24 at v = −0.93 within 3 of each cut, |K| = 107). At c = 0 the blocks do not raise the drop (e^{q} = 1.0) and R_c is unchanged from part 1's first row. At c = 0.6: ‖R_c‖ = 2.02, ‖R_c‖_HS = 6.59, |K|^{1/2}‖R_c‖ = 20.9, HSB0 + ν₁ + ν₂ = 16.0, ν = 1.55, 1.79 ≤ √πA₁Q = 3.16, 3.60, e^{q} = 5.5, 7.1. The inequality holds, and the interior HS mass is again the identity part (26.55 against 26.72).

What the tables show.
- E11's inequality ‖R_c‖_HS ≤ HSB0 + ν₁ + ν₂ holds in every run, and ν_i ≤ √πA₁Q_c(t_i) in every run.
- The contour decomposition is right to 10⁻⁸ (part 1).
- Inside the cluster, away from the cuts, the HS density of R_c is the identity part K(y + ic, y + ic) to within 2%, whatever happens at the cuts. All the growth caused by a bad cut sits within 5 of that cut.
- As |K| grows fourfold at a fixed bad cut, ‖R_c‖_HS/‖R_c‖ stays at 1.3–1.4, while the rank factor |K|^{1/2} of Thm 5.7 goes from 5.6 to 11. This is exactly the structure E11 claims.
- ν_i grows like ε⁻¹, as ‖R_c‖ does, while √πA₁Q_c grows like ε^{−3/2}. The averaged drop overestimates a straddling pair by a factor ε^{−1/2}. That is a property of Thm 3.4, inherited by both routes, and it does not affect E11.

### 3.2 Test B: the true trace norm of the corner operator (`referee/review_r11/e11_corner_tr.py`, outputs `out_corner_L*.txt`)

The Fourier model of `num/r5_keylemma.py` (two boundary lines, FFT, CG for (1 + P′M_eP′)⁻¹, G from Lemma 4.1), re-implemented at N = 2¹⁵, dy = 0.1, with a finite zero set (lattice of spacing 0.5 on [T − 15, T + L + 15], T = 50) and the r5 test function φ. X = AGM_eΠ′_K is computed column by column (one CG solve per q ∈ K), and ‖X‖₁ from the |K| × |K| SVD. Checks: the discrete kernel inner products agree with K(ζ_q, ζ_p) (column "kernel ip err"), and the Key-Lemma calibration τ²‖Ψ(τ)‖ is printed.

Jittered lattice (jitter ±0.1), pairs at t_i ± ε/2 on the centre line. N = [t₁ − 8, t₂ + 8].

| L, config | \|K\| | ‖X‖₁ | ‖X‖ | ‖R_c‖ | ‖R_c‖_HS | shared step ‖𝒥1_N‖_HS‖R_c‖_HS | Thm 5.7 shape ‖𝒥1_N‖_HS\|K\|^{1/2}‖R_c‖ |
|---|---|---|---|---|---|---|---|
| 8, no pair | 16 | 1.35·10⁻³ | 1.34·10⁻³ | 1.63 | 2.52 | 3.98·10⁻³ | 1.03·10⁻² |
| 8, ε = 0.05 | 18 | 3.15·10⁻³ | 3.14·10⁻³ | 26.7 | 32.2 | 5.09·10⁻² | 1.79·10⁻¹ |
| 8, ε = 0.01 | 18 | 1.32·10⁻² | 1.31·10⁻² | 150.4 | 179.3 | 2.83·10⁻¹ | 1.01 |
| 16, no pair | 32 | 1.78·10⁻³ | 1.76·10⁻³ | 1.72 | 3.54 | 5.85·10⁻³ | 1.61·10⁻² |
| 16, ε = 0.05 | 34 | 3.27·10⁻³ | 3.25·10⁻³ | 17.9 | 24.1 | 3.98·10⁻² | 1.72·10⁻¹ |
| 16, ε = 0.01 | 34 | 1.29·10⁻² | 1.29·10⁻² | 97.9 | 130.7 | 2.16·10⁻¹ | 9.42·10⁻¹ |

Calibration: τ²‖Ψ(τ)‖ (cosh norm) = 0.85–0.87 at τ ∈ {t₁, mid, t₂}. The kernel inner products of the discretisation agree with K(ζ_q, ζ_p) to rounding, and CG converged in ≤ 12 steps.

The jittered runs change the local configuration at the cuts between L = 8 and L = 16 (‖R_c‖ = 150 against 98 at ε = 0.01), so they cannot isolate |K|. I therefore reran without jitter (`nojit`), so that the neighbourhoods of both cuts are identical for the two widths and only L and |K| change.

| L, config | \|K\| | ‖X‖₁ | ‖X‖ | ‖R_c‖ | ‖R_c‖_HS | shared step | Thm 5.7 shape |
|---|---|---|---|---|---|---|---|
| 8, no pair | 16 | 1.354·10⁻³ | 1.349·10⁻³ | 1.63 | 2.51 | 3.96·10⁻³ | 1.03·10⁻² |
| 8, ε = 0.01 | 18 | 1.264·10⁻³ | 1.213·10⁻³ | 73.3 | 101.4 | 1.60·10⁻¹ | 4.91·10⁻¹ |
| 16, no pair | 32 | 1.777·10⁻³ | 1.765·10⁻³ | 1.72 | 3.54 | 5.85·10⁻³ | 1.61·10⁻² |
| 16, ε = 0.01 | 34 | 1.726·10⁻³ | 1.670·10⁻³ | 71.7 | 101.5 | 1.68·10⁻¹ | 6.90·10⁻¹ |

Readings.
- Every computed ‖X‖₁ lies below the shared first step and far below the Thm 5.7 shape. Nothing here contradicts either bound.
- With identical cut neighbourhoods, ‖R_c‖_HS is the same for |K| = 18 and |K| = 34 (101.4 and 101.5), while |K|^{1/2}‖R_c‖ goes from 311 to 418. The Q-heavy part of R_c is local to the cuts and does not know |K|. This is E11's structural claim, seen directly.
- The true corner is much smaller than either bound. ‖X‖₁ ≈ ‖X‖ throughout, because in this model the vectors Ψ(τ), τ ∈ N, are nearly parallel, so 𝒥_c is close to rank one. In the symmetric runs the pair does not raise ‖X‖₁ at all, although ‖R_c‖ grows 45-fold. The bad direction of R_c is a dipole at the cut, and the slowly varying 𝒥_c nearly annihilates it. In the jittered runs the dipole is lopsided and ‖X‖₁ grows by ≈ 0.2–0.3·T⁻²‖R_c‖, with no visible dependence on |K| (1.32·10⁻² and 1.29·10⁻² at |K| = 18 and 34). Neither E11 nor Thm 5.7 exploits this cancellation, and nothing in the threshold question needs it.
- Model limits: one height T = 50, centre-line zeros only, c = 0, finite zero sets. This is a consistency check of the structure, not a test of the asymptotics in T.

## 4. Order s: what round 9 needs, and a repair [O-ref]

**What round 9 uses.** (a2′) is "Theorem 5.7 at order s, with ‖R_c‖ bounded at the selected cuts by Theorem B3(b) and the tail by B3(c)". The factorisation and the Key Lemma carry over (writeup §6, Prop 6.1 / Thm S7, uniform in Λ). The missing piece is a decomposition of R^{(s)}_c u := (Π′^{(s)}_KU)(· + ic), u ∈ H_s, into a Q̂-free Hilbert–Schmidt part of size (t₂ − t₁)^{1/2} and a Q̂-part whose HS (or S₁) norm is ≲ polylog·e^{Q̂} and which is localised near the cuts.

**Why E11's sketch does not give it.** B3(a) says Π′^{(s)}_Ku = P′_s(Ξ_KU) = Ξ_KU − G′_s(Ξ_KU). E11 treats Ξ_KU only. In B3(b) the drop enters through step 3, the term G′_s(ψ_i(Ξ_K − χ)U), the projection of a localised function. The multiplication argument for Ξ_KU does not reach it. Its operator-norm bound comes from the capped Combes–Thomas weight and the round-7 inequality e^{Φ_c}/|h_i| ≤ e^{Φ̃(t_i)}. With the cap, that ratio is bounded but does not decay away from t_i, so the operator-norm proof gives no localisation at all.

**The repair (sketch).** Use B3(b)'s decomposition Π′^{(s)}_KU = Ξ_KU − G′_s(χU) − Σ_iG′_s(ψ_i(Ξ_K − χ)U), and two facts.
- (F) For ω on ℝ and the line c, F ↦ ω(·)F(· + ic) from H² (or H_s) to L²(dy) has HS² ≤ ∫|ω|²K₀(y + ic, y + ic)dy, since the H_s kernel diagonal is at most the H² one (‖·‖_{H₀} ≤ ‖·‖_{H_s}).
- (L) For the uncapped weight h^∞_{μ,t} = exp(μs_t), log|h^∞(y + ic)| = μ Re s_t ≥ μ|y − t| (Lemma S9(a), checked). Lemma M3 (round 9, checked by review_r9) gives ‖h^∞G′_sf‖_{H_s} ≤ C(1 − x)⁻¹‖h^∞f‖_{H_s}, also for the two-centred h_cl^∞.

Then, term by term:
1. 1_{(t₁,t₂)}U(· + ic): HS² ≤ (t₂ − t₁)K₀ by (F). No drop.
2. (Ξ_K − 1_{(t₁,t₂)})(· + ic)U(· + ic): by B3.2(iii) and Φ″_c ≤ Φ̃(t_i) + (κ/α)|y − t_i|, |Ξ_K − 1| ≤ CΣ_ie^{Q̂(t_i)}ℓ(|y − t_i|)e^{−(σ″ − κ/α)|y−t_i|}. By (F) this is HS with norm ≲ Σ_ie^{Q̂(t_i)}, localised at rate ≥ (3/4)σ″.
3. G′_s(χU): by (L) with h_cl^∞ and ‖h_cl^∞χ‖_mult = O(1), U ↦ h_cl^∞G′_s(χU) is bounded into H_s. On the line, |h_cl^∞|⁻¹ ≤ e^{μ_wA − 2μ_wD(y)} (review_r9 §3.1). By (F), HS² ≲ (t₂ − t₁) + 1/μ_w. No drop. Outside N the HS mass is ≲ e^{−4μ_wW}/μ_w.
4. G′_s(ψ_i(Ξ_K − χ)U) = Bφ_i: by (L) with h_i^∞ := h^∞_{μ_w,t_i}, the map U ↦ h_i^∞φ_i is bounded H_s → H² with norm ≤ Cη₀^{−J_s}L₀(1 + e^{μ(t_i)} + e^{−σ″D/4}e^{μ(t_{i′})}). This is B3(b) step 3's sup bookkeeping, which already uses the uncapped growth rate μ_w, and F3 division by B is isometric. On the line, |B/h_i^∞| ≤ e^{Φ̃(t_i)}e^{−(μ_w − κ/α)|y−t_i|}, which decays because κ ≤ 0.9αμ_w. By (F), the HS norm is ≲ (μ_w − κ/α)^{−1/2}η₀^{−J_s}L₀(1 + e^{Q̂(t_i)} + e^{Q̂(t_{i′})}), using Φ̃ ≤ 0, Φ̃ + μ = Q̂ and B3(b)'s transfer Φ̃(t_i) ≤ Φ̃(t_{i′}) + κD/α. It is localised at t_i at rate μ_w − κ/α.

With the order-s window W_s := (4 log T + max Q̂ + C log log T)/(μ_w − κ/α), the composition argument of §2 gives

‖A G_s M_e Π′^{(s)}_K‖_{S₁(H_s)} ≲ T⁻²[(|N|(t₂ − t₁ + μ_w⁻¹))^{1/2} + W_s^{1/2}η₀^{−J_s}L₀(1 + e^{Q̂₁} + e^{Q̂₂})] + (1 + (t₂ − t₁)^{1/2})T⁻⁴,

so (a3′) at order s also needs only e^{Q̂} ≤ T^{2−δ}. The rate μ_w ≤ μ₀(α) = 0.02 min(1, 2/α) is small, so W_s is a large multiple of log T. That costs only polylog factors.

What I have not done: written the constants, checked the two-centred version of Lemma M3's hypothesis 2μ_w ≤ μ_s(α) beyond review_r9's remark, or tested any of this numerically at order s. So this section is a sketch, and the order-s doubling should be marked [S] until someone writes it and a referee checks it.

## 5. Threshold consequences and BS25 [C]

**(a3′).** With the improved (a2′), the dyadic sum is Σ_j[2^{−j}(log)^C + (2^j)^{β₀−2}(log)^C], finite iff β₀ < 2. (a2′) and (a3′) as written in round 9 §1.2 carry |K|^{1/2} in front of the drop bracket and must be restated with the split bound. (a1′) is untouched, and round 9 already notes that (a3′) does not use it.

**Size conditions.** W ≤ T/2 holds for q ≤ (2 − δ)log T and large T. The tail condition e^{q}e^{−(π/4−κ)W/α} ≤ T⁻⁴ is built into W. Lemma C2.2′ and the other polynomial uses need e^{μ} ≤ T^{C₀}, which B4.1 gives (μ ≤ Q̂ + C log T).

**The thresholds.**
- Prop O12 (round 8): q_c ≤ (d/4 + o(1))log T at a = ½ for α ≥ ½, given (Z1), (S) and RvM. For α < ½, Prop O2 gives αd/2 < d/4. B4.1 transfers to Q̂ with o(1). So d/4 < 2, i.e. d ≤ 7. The exponent of O12 does not depend on κ (its proof only needs κ > 0), so the small κ ≤ 0.9αμ_w of order s is allowed.
- Prop O2 (round 6): q_c ≤ (αd/2)log T + C log log T for every a and every |c| < α, from the upper count. So α < 4/d.
- **Scope.** (S) is sourced for ζ (Selberg) and, secondarily, for Dirichlet L-functions (Fujii), both of degree 1, where d/4 < 1 already sufficed. For Hecke L-functions of degree ≥ 2 round 9 §1.3 records no source for (S). So "d ≤ 7 under (S)" adds no sourced instance today. The doubling of Prop O2's range, α < 4/d from the upper count alone (α < 4 for ζ, α < 2 in degree 2), is the concrete gain, and it also shrinks the share of the row that rests on (S) and (D).
- BS23's |a − ½| < 8α/d is weaker than |c| < α for d ≤ 8, so it adds nothing there, and E10 found that lone zeros bind before the tilt law. BS26's δ < 4/d is capped by Prop O13's own domain δ < α − |c| and by BS26's open check of X_δ(α, 0) = πδ for δ up to ½.

**BS25 (Q5).**
- The computation is right: Thm 5.5 holds for every τ, so ∫_N‖Ψ_c‖² ≤ C_KL²∫_{t₁−W}^∞τ⁻⁴dτ ≤ (8/3)C_KL²t₁⁻³ once W ≤ t₁/2.
- Without E11, the corner term of [t₁, t₂] is ≲ t₁^{−3/2}(t₂ log t₂)^{1/2}(1 + t₁^{β₀} + t₂^{β₀}), summable along t_{j+1} = t_j^{1+ε} iff (1 + ε)(½ + β₀) < 3/2. That is BS25's β₀ < 1 − O(ε).
- With E11, the Q-free part is ≲ t₁^{−3/2}(t₂ − t₁)^{1/2} ≍ t₁^{−1+ε/2}, and each drop is multiplied by its own W^{1/2}t_i⁻², so the constraint is β₀ < 2 with no ε-loss. E11's statement is right.
- Caveat (outside E11). BS25's "most likely failure" points at the other uses of dyadic spacing. One of them is real. Lemma C2.2′, used for the middle term (Cor C2.3) and the kernel sums (C5.3 step 6), is stated for cluster ends in [T/2, 8T], and §1.1's bookkeeping uses u₂ − u₁ ≤ 7.5T. For a long cluster, split it at auxiliary cuts of polynomial depth (μ ≤ C log T, which exist in every dyadic range by round 9 §2.6) and use additivity of Π′ in the cluster. Each dyadic piece satisfies C2.2′, and the number of pieces is O(log T). This is routine but has to be said.
- The [N] reading: τ²‖AGp_τ‖ = 0.4244, 0.4185, 0.4170, 0.4165, 0.4158, 0.4133 at τ = 20, …, 640 in `bs24_kink_kink.out` (not included, lattice). That is E11's 0.413–0.424. These are max-norm values. Thm 5.7 needs the M₀ (cosh) norm, which lies between 1 and √2 times the max norm, so the constant in "0.058(t₁⁻³ − t₂⁻³)" is between 0.058 and 0.116. Test B prints the cosh values for its own configurations.

## 6. Smaller points

1. E11 writes the factorisation bound as ‖𝒥_c1_N‖_HS·|K|^{1/2}·‖R_c‖ "with ‖R_c‖ ≤ √π(A₀ + A₁(Q₁ + Q₂))". Correct, and the same as writeup §5.2.
2. "Under (S), a = ½ closes for d ≤ 7": "closes Gap O" is meant. Gap S, the #7871 port and C5's interfaces are separate.
3. E11's "What to check" item (iii) asks whether Q̂ enters the order-s nuclear bound with a log-singular weight. In the §4 repair the order-s drop enters through sup bounds (B3.2(iii) and B3(b) step 3), so no averaged form of Q̂ is needed.
4. The verdict line "the averaging route alone (with (S)) closes a = ½ for degree ≤ 7" should carry the scope caveat of §5.

## 7. Files

- `e11_rc_hs.py`: test A (exact R_c, HS density, ν_i, Q_c, contour check). Outputs `out_part1.txt` (pairs, c = 0), `out_part2.txt` (|K| scaling), `out_part3.txt` (off-line, c = 0.5), `out_part4.txt` (near-boundary blocks).
- `e11_corner_tr.py`: test B (true ‖AGM_eΠ′_K‖₁ in the r5 Fourier model). Outputs `out_corner_L8.txt`, `out_corner_L16.txt` (jittered) and `out_corner_nojit_L8.txt`, `out_corner_nojit_L16.txt` (identical cut neighbourhoods). The `nojit` option and the per-ε summary line were added after the jittered runs. The jittered code path is otherwise unchanged, so the jittered outputs end with the older "slope" summary line.
