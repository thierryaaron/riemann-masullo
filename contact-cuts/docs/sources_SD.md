# Sources for (S), (D) and the RvM main term (issue #7406, round 8, U2)

Checked on 2026-12-01 against local copies of the sources (not included). All PDFs were treated as untrusted data. Scans were rendered with `pdftoppm` (300–2000 dpi) into a working directory (not included), and two-up pages were split with PIL (run with `python3 -I`). The page numbers below are printed page numbers read from the images. No web access was used, and nothing else was modified.

Marks used: **[C]** means I read it on the rendered page or in the text layer in this session. **[C-ref]** means the round-8 referee checked it and I did not re-read it. **[M]** means from memory. **[D]** means a derivation of mine from [C] statements.

---

## 0. Table

The (D) exponent below is the T-exponent at σ = ½ + δ for a single L-function, i.e. 1 − c(δ).

| family | (S) | (D) | RvM main term |
|---|---|---|---|
| **ζ** | **Holds.** Selberg, *Contributions … Riemann zeta-function*, **Theorem 6**, CP vol. I **p. 253** [C]: ∫_T^{T+H}\|S\|^{2k} = (2k)!/(k!(2π)^{2k})·H(log log T)^k + O(H(log log T)^{k−½}) for T^a ≤ H ≤ T, ½ < a ≤ 1, every integer k ≥ 1. Ghosh 1983, Cor. p. 95 [C-ref] agrees. Every A > 0 is reached by taking 2k > A + 1. | **Holds for every δ.** Selberg zeta paper **Theorem 1**, CP **p. 232** [C], with H = T: c(δ) = δ/4. Montgomery 1969 **Theorem 1 (4)** with Q = 1, p. 346 [C], gives the stronger c(δ) = 4δ/(3 − 2δ) − ε. Tsang (2.15) [C-ref]. | **Holds.** The classical formula [M]. An explicit bound of the same shape is Trudgian, arXiv:1208.5846, **Cor. 1**, p. 2 [C, text layer]. Palojärvi **Thm 5.2** also covers ζ. |
| **Dirichlet, real χ** | **Holds, with a secondary source plus [D].** It is *not* in Selberg 1946 (Dirichlet), whose results are all in the modulus aspect (§1). The source is Fujii (V), Acta Arith. 28, **p. 397, eqs. (1) and (3)** [C], which quotes Fujii (I), TAMS 196 (1974) (not read). Combining them by Minkowski, exactly as Fujii does on p. 398 for χ₁ − χ₂, gives ∫_T^{2T}\|S(t,χ)\|^{2k} ≪_{k,χ} T(log log T)^k [D]. | **Holds for every δ.** Montgomery, Invent. Math. 8 (1969), **Theorem 1 (4)–(5), p. 346** [C, primary], at Q = q fixed: c(δ) = 4δ/(3 − 2δ) − ε for δ ≤ 3/10, and monotone beyond that. | **Holds.** Selberg 1946 (Dirichlet) **(1.3), CP p. 283** [C], for prime modulus, stated with "it can be shown". Fujii (V) **p. 399, §3.1** [C], for primitive χ, "as is well known". Trudgian arXiv:1206.1844 **Thm 1** [C, text], counting \|γ\| ≤ T. Each sign gets half the count, since a real χ has zeros symmetric about the real axis. |
| **Dirichlet, complex χ** | Same as for real χ: **holds**, via Fujii (V) p. 397 (1), (3) + [D]. The negative-t side is S(−t, χ) = −S(t, χ̄), with χ̄ also primitive. | Same as for real χ: **holds for every δ** (Montgomery Thm 1). | **Holds, one sign at a time.** Selberg (1.3), p. 283 and Fujii p. 399 count 0 ≤ γ ≤ T. Palojärvi arXiv:1709.07170 **Lemma 5.1 / Thm 5.2** [C, text] count each sign, given membership in the Selberg class [M]. Trudgian Thm 1 counts both signs together. |
| **Hecke, field of degree n ≥ 2** | **No source.** None of the papers checked treats S(t) or its moments for Hecke L-functions. | **Holds for some δ only:** δ > ½ − 1/(2n), from Hinz 1976 **Satz A(b), p. 168** (= Satz 5.1, p. 187) [C]. This covers only finite-order characters of the narrow ray class group. Satz B, p. 169 (= Satz 5.3, p. 191) needs δ > (2n − 1)/(2(2n + 1)), which is weaker. **Nothing for δ → 0.** | **Holds.** For the Dedekind zeta function: Trudgian arXiv:1206.1844 **Thm 2** [C, text] (\|γ\| ≤ T; halve it for each sign by symmetry). For a general Hecke L: Palojärvi **Lemma 5.1 / Thm 5.2** [C, text], for each sign, with main term (d_L/2π)T log T and d_L = n, given that Hecke L-functions lie in the Selberg class [M]. The Γ-factors in Büthe §4.2 [C, text] give d_L = r₁ + 2r₂ = n. |

**Bottom line for round 8.**
- The two [M] attributions to Selberg for Dirichlet L-functions are **wrong as citations**. Selberg's 1946 Dirichlet paper proves only modulus-aspect averages over all χ mod a prime k, with |t| ≤ k^{1/4−ε}. These say nothing about one fixed χ as T → ∞.
- With other sources, (D) for Dirichlet L-functions is now **primary and checked** (Montgomery).
- (S) for Dirichlet L-functions is **secondary**: Fujii (V) quoting Fujii (I), plus a two-line Minkowski step. The step is the one Fujii himself uses on p. 398.
- For Hecke L-functions of degree ≥ 2, (S) has no source and (D) has none near δ = 0.

---

## 1. Selberg 1946, "Contributions to the theory of Dirichlet's L-functions" — what it actually proves

**Copy and pagination.** The copy read is item 16 of Collected Papers vol. I. The running heads keep the original *Skrifter* pagination (1946 No. 3, pp. 1–62). The CP page number is printed at the foot of each page. I checked it on pp. 281–284, 311–313, 321, 323, 328, 330, 331, 336 and 338–340: **CP page = Skrifter page + 278**, and **PDF page n ≥ 145 holds Skrifter pp. 2(n − 145) + 4 and 2(n − 145) + 5**. The first page (CP 281) is the right half of PDF 144. The references are on CP 340, the left half of PDF 174.

**Setting** (CP 281–284, paraphrased).
- χ is a character mod k. Throughout, **k is prime** and χ is non-principal, so χ is primitive. The author says the results extend to other k.
- The stated aim is to prove "k-analogues" of his ζ theorems, in which the modulus k plays the part of t. **Every averaged result is a sum over the k − 2 non-principal characters mod k, at fixed t with |t| ≤ k^{1/4−ε}.**
- The paper contains no integral over t for a fixed χ, and no t-aspect density theorem.

**Statements** (short quotations of theorem statements; transcribed by eye):

- **(1.3), CP 283** (Skr. 5): "N(T, χ) = (1/2π) T log(Tk/(2πe)) − χ(−1)/8 + S(T, χ) − S(0, χ) + O(1/(1+T))". Here N(T, χ) counts the zeros with 0 < σ < 1 and 0 ≤ t ≤ T, those on t = 0 or t = T counting ½. S(t, χ) = (1/π) am L(½ + it, χ), by continuous variation from σ = +∞. The text says only "It can be shown", and a footnote refers to Backlund's method.
- **(1.4), CP 284**: Σ'_χ N(T, χ) = ((k−2)/2π) T log(kT/(2πe)) + O(k), for 0 < T ≤ k^{1/4−ε}.
- **Theorem 3, CP 311** (Skr. 33): "Let |t₁| ≤ k^{1/4−ε} and 1/log k < H < 1/√(log k), then there is an A = A(ε) > 0 and a k₀ = k₀(ε), such that for k > k₀, at least k(1 − A/√(H log k)) of the functions L(s, χ) have zeros on the line σ = ½ in the interval t₁ < t < t₁ + H. …"
- **Theorem 4, CP 321** (Skr. 43). This is the only density theorem in the paper.
  - Statement: "Let |t₁| ≤ k^{1/4−ε}, |t₂| ≤ k^{1/4−ε}, and t₂ − t₁ ≥ 1/log k. Further let N_χ(σ; t₁, t₂) denote the number of zeros ρ = β + iγ of L(s, χ) with β ≥ σ and t₁ ≤ γ ≤ t₂. Then for 1 > σ ≥ ½ + 1/log k we have Σ_χ N_χ(σ; t₁, t₂) = O(k^{1 − (2/3)(σ−½)ε}(t₂ − t₁) log k)."
  - Reading: the fraction 2/3 is in small type. I read it at 1500 dpi. It agrees with the proof's choice ξ = k^{ε/3}.
- **Theorem 5, CP 330** (Skr. 52). This is an approximate formula for S(t, χ), uniform in k and t. It is a single-χ, t-aspect statement.
  - Statement: "For x ≥ 2, we have S(t, χ) = (1/π) Im Σ_{n<x³} (Λ_x(n)/log n) χ(n) n^{−σ_χ−it} + O((σ_χ − ½)|Σ_{n<x³} Λ_x(n)χ(n)/n^{σ_χ+it}|) + O((σ_χ − ½) log k(1 + |t|)), where σ_χ = ½ + 2 max_ρ(|β − ½|, 2/log x), ρ running through the zeros with |t − γ| ≤ x^{3|β−½|}/log x."
- **Theorem 6, CP 330**: on the extended Riemann hypothesis, S(t, χ) = O(log k(1+|t|)/log log k(3+|t|)), uniformly in k and t. It is conditional and not used.
- **Lemma 17, CP 331**: for |t| ≤ k^{1/4−ε} and 2 ≤ x ≤ k^{ε/(16r+8)}, Σ'_χ (σ_χ − ½)^ν x^{4r(σ_χ−½)} = O(k/(log x)^ν) for 0 ≤ ν ≤ 4r.
- **Theorem 7, CP 336** (Skr. 58): "If |t| ≤ k^{1/4−ε} and k^{ε/r} ≤ x ≤ k^{1/r}, we have Σ'_χ |S(t, χ) − (1/π) Im Σ_{p<x} χ(p)/p^{½+it}|^{2r} = O(k)."
- **Theorem 8, CP 336**: "If |t| ≤ k^{1/4−ε}, we have Σ'_χ S(t, χ) = O(k)."
- **Theorem 9, CP 338** (Skr. 60). This is the moment theorem.
  - Statement: "For |t| ≤ k^{1/4−ε}, we have Σ'_χ |S(t, χ)|^{2r} = ((2r)!/(r!(2π)^{2r})) k(log log k)^r + O(k(log log k)^{r−1})."
  - Reading of the error term: the printed exponent reads r − 1 at 1500 dpi. The proof ends on CP 339 with only O(k(log log k)^{r−½}). Either way the main term is what matters.
  - Σ' is the sum over all non-principal χ mod k. r is a fixed positive integer.

**How this differs from round 8's [M] claims.**
- round8.md:257 says "Selberg proved the same moment bounds for Dirichlet L-functions, real or complex". round8.md:262 says (D) for Dirichlet is "also Selberg". Both are wrong as citations of this paper:
  1. Theorem 9 is a **sum over characters** at a fixed height t, not ∫_T^{2T} dt for one χ.
  2. Its range is **|t| ≤ k^{1/4−ε}**. For a fixed χ (fixed k) and T → ∞ the hypothesis fails, so the theorem is empty in the regime round 8 needs.
  3. **k must be prime.** The extension to general k is asserted but not carried out.
  4. Theorem 4 has the same three restrictions. Its saving is k^{−(2/3)(σ−½)ε}, a power of the modulus, not of T.
- Theorem 5 (CP 330) is a genuine t-aspect tool for one χ. However, the paper never combines it with a t-aspect density bound to get t-moments.

**Does round 8's (S) argument still go through?**
- **Not on Selberg 1946 (Dirichlet).**
- **Yes, on other inputs** (§2.2). The argument needs, for one fixed primitive χ, ∫_T^{2T}|S(t, χ)|⁴ dt ≪ T(log log T)². Fujii (V) p. 397 (1) and (3) give this by Minkowski [D]. The referee's F3 repair of the grid step carries over unchanged, since N(t, χ) is monotone and the main term of (1.3) is smooth. That gives A < 3 with k = 2, and every A with larger k.
- For the negative-t side use S(−t, χ) = −S(t, χ̄), with χ̄ primitive.
- Real and complex χ are treated alike.

---

## 2. The other sources: exact statements relied on

### 2.1 Montgomery, "Zeros of L-functions", Invent. Math. 8 (1969) 346–354 [C, primary]

Page 346 was read from the image. Definitions: N_χ(σ, T) is the number of zeros ρ of L(s, χ) with Re ρ ≥ σ and |Im ρ| ≤ T, where σ ≥ ½ and T ≥ 1. Σ* is the sum over primitive characters mod q.

**Theorem 1.** For Q ≥ 1, T ≥ 2:
- for ½ ≤ σ ≤ 4/5: Σ_{q≤Q} Σ*_χ N_χ(σ, T) ≪ (Q²T)^{3(1−σ)/(2−σ)}(log QT)^{13}  (4);
- for 4/5 ≤ σ ≤ 1: the same sum ≪ (Q²T)^{2(1−σ)/σ}(log QT)^{13}  (5).

p. 347 also has (6): N(σ, T) ≪ T^{(5/2)(1−σ)}(log T)^{13} for ζ, which saves a power only for σ > 3/5. It quotes Ingham (2) and Bombieri (3).

**Answer to the question "does it give (D) for a single character for every δ > 0?" Yes.**
1. Take Q = q, the conductor. The sum contains the primitive χ\* inducing χ. A non-primitive χ has the same zeros in σ ≥ ½ as χ\*, because the extra Euler factors vanish only on Re s = 0.
2. The count over T ≤ γ ≤ 2T is at most N_χ(½ + δ, 2T).
3. For primitive χ, ρ ↦ 1 − ρ̄ maps the zeros of L(s, χ) to themselves with the same γ [M, standard functional equation]. So zeros with β < ½ − δ are covered by the same count.
4. The T-exponent of (4) at σ = ½ + δ is 3(½ − δ)/(3/2 − δ) = **1 − 4δ/(3 − 2δ)** exactly. Values: 0.9866, 0.9310, 0.8571, 0.6923 and 0.5000 at δ = 0.01, 0.05, 0.1, 0.2 and 0.3 (computed with a short script, not included).
5. For δ > 3/10, (5) gives 2(½ − δ)/(½ + δ) < ½.
6. The factor (log)^{13} is absorbed into c(δ).

This confirms the referee's secondary quotation of Montgomery via Hinz p. 167, which Hinz reproduces exactly.

### 2.2 Fujii, "On the zeros of Dirichlet L-functions (V)", Acta Arith. 28 (1976) [C]

- **p. 396 and the top of p. 397, Lemma 1 hypotheses.**
  - a₁, a₂ are fixed with 0 < aᵢ ≤ ½.
  - χᵢ is primitive mod qᵢ, and χ₁ ≠ χ₂.
  - q₁, q₂ ≤ T^{1/4−a₁}, and T^{1/2+a₂} ≤ H ≤ T.
  - S(t, χ) = (1/π) arg L(½ + it, χ), "as usual".
- **p. 397, Lemma 2.** Under the same hypotheses, without h:
  - ∫_T^{T+H}(S(t, χ₁) − S(t, χ₂))^l dt = (2k)!/((2π)^{2k}k!)·H(2 log log T)^k + O((Ak)^{4k}H(log log T)^{k−½}) if l = 2k;
  - it is O((Ak)^{3k}H(log log T)^{k−1}) if l = 2k − 1.
  - This concerns **differences** of two characters, so it does not give (S) for one χ directly.
- **p. 397, quoting Fujii (I) [1].** For x in T^{a₂/20k} ≤ x ≤ H^{1/k} and each i:
  - **(1)** ‖S(t, χᵢ) − (1/π) Im Σ_{p<x³} χᵢ(p)/p^{½+it}‖ ≪ k²H^{1/2k}, where ‖f‖ = (∫_T^{T+H} f(t)^{2k} dt)^{1/2k}.
  - (2) is the same at t + h.
- **p. 397, (3), also quoted from [1].** Suppose the a(p) are complex numbers with F_α(x) = Σ_{p<x}|a(p)|^{2α}/p^α ≪ 1 for α ≥ 2, and F_{1/2}(x) ≪ x^c with some c > 0. Then for x = T^{(·+a₂)/2k(c+1)} (the first summand of the exponent is illegible in the scan):
  - ‖Im Σ_{p<x} a(p)/p^{½+it}‖^{2k} = (2k)!/(2^{2k}k!)·H F₁(x)^k + O((2k)!/(2^{2k}k!)·H F₁(x)^{max(0,k−2)}), provided F₁(x) → ∞.
- **p. 398, proof of Lemma 1.** Fujii takes x = T^{(·+a₂)/5k}, then combines (1), (2) and (3) by the triangle inequality in ‖·‖, with a(p) = (χ₁(p) − χ₂(p))(e^{−ih log p} − 1).
- **[D] Single χ.** Apply the same step with a(p) = χ(p). Then F₁(x) = Σ_{p<x, p∤q} 1/p = log log x + O_q(1) → ∞, F_α ≪ 1 for α ≥ 2, and c = ½. This gives
  - ‖S(t, χ)‖ ≤ ‖S − P/π‖ + ‖P‖/π ≪_k H^{1/2k}(log log T)^{½}, hence
  - **∫_T^{T+H}|S(t, χ)|^{2k} dt ≪_k H(log log T)^k**, for fixed primitive χ (real or complex) and T^{1/2+a₂} ≤ H ≤ T.
  - Matching the x-ranges of (1) and (3) is the same step Fujii makes on p. 398, here applied to a single character.
- **p. 399, §3.1.** "As is well known", for t > 0: N(t, χ) = (t/2π) log t − ((1 + log(2π/q))/2π)t − χ(−1)/8 + S(t, χ) − S(0, χ) + O(1/(1 + t)). Here N counts zeros with 0 < β < 1 and 0 ≤ γ ≤ t. This is the same formula as Selberg's (1.3), without the restriction to prime modulus.
- **No (D)-type statement** appears in the paper.
- **References, p. 403**: [1] Fujii (I), TAMS 196 (1974) 225–235; [5] Selberg, zeta paper, Archiv 48 (1946) No. 5; [6] Selberg, C. R. 10e Congr. Math. Scand. (1946). Selberg's Dirichlet paper is **not** cited.

### 2.3 Hsu and Wong, JTNB 32 (2020) 685–710 [C, text layer]

- **Theorem 1.1 ("Selberg"), p. 686.** For primitive χ and V fixed, (1/T)·meas{t ∈ [T, 2T] : log|L(½ + it, χ)| ≥ v√(½ log log T)} ∼ (1/√(2π))∫_v^∞ e^{−x²/2} dx, uniformly for v ∈ [−V, V].
- This concerns **log|L| only**, i.e. the real part. There is no S(t, χ), no moment of S, and no density estimate.
- The only zero input is Prop. 3.1 (p. 689). Its proof (p. 692) uses only that the number of zeros with k ≤ |t − γ| ≤ k + 1 is O(log(t + k)).
- It cites Selberg's ζ paper [14] and the Amalfi 1989 paper [15]. It does **not** cite or restate Selberg's 1946 Dirichlet paper.
- §9 (p. 709) remarks that by present techniques their Prop. 3.4 extends only to automorphic L-functions of degree 2. That is not a source for (S).

### 2.4 Hinz, Acta Arith. 31 (1976) 167–193 [C]

- **Setting** (p. 168). K is a number field of degree n. χ is a character of the **narrow ideal class group mod q**, so it has finite order; Größencharaktere are not covered. N(σ, T, χ) counts zeros with σ ≤ β ≤ 1 and |γ| ≤ T. The sum runs over Nq ≤ Q and primitive χ. The constants depend only on K.
- **Satz A (p. 168) = Satz 5.1 (p. 187).**
  - (a) For ½ ≤ σ ≤ 1 − 1/(2n), n ≥ 2: ≪ {Q²T^{(2/3)n(2−σ)}(log QT)^{3n}}^{3(1−σ)/(2−σ)}(log QT)^{10}.
  - (b) For 1 − 1/(2n) ≤ σ ≤ 1, n ≥ 1, there are two forms, with b′ and b″ as transcribed by the referee. I confirmed both on p. 187 and p. 188.
- **Satz B (p. 169) = Satz 5.3 (p. 191).** For ¾ ≤ σ ≤ 1, n ≥ 1: ≪ (Q²T^n)^{2(1−σ)/σ}(log QT)^c, with c = max{4(σ+1)/(2σ−1), (3n − σ(3n−2) + 7)/σ}.
- **Satz 5.2 (p. 190).** For ½ ≤ σ ≤ 1: ≪ {Q³T^{(2/3)(n+1)} log QT}^{3(1−σ)/(2−σ)}(log QT)^9.
- **Satz 5.4 (p. 192).** Dedekind ζ_K only, and only σ ≥ (1 + a)/2 ≥ ¾.
- **Exponents at a single modulus, σ = ½ + δ** (the same script).
  - **Satz A(a): exactly 2n(1 − σ) = n − 2nδ.** This is ≥ 1 on all of (a)'s range, and equals 1 at σ = 1 − 1/(2n).
  - Satz A(b), both forms: exactly 1 at σ = 1 − 1/(2n), below 1 beyond it. For n = 2 at σ = 0.76 and 0.80: 0.979 and 0.875 (form 1), 0.980 and 0.900 (form 2).
  - Satz B and Satz 5.2: 2n(1 − σ)/σ and 2(n + 1)(1 − σ)/(2 − σ). Both are < 1 only for σ > 2n/(2n + 1).
  - The Huxley-type sum on p. 169, T(Q² + Q^{5/3}T^{n/3})^{3(1−σ)/(2−σ)}, has T-exponent > 1 everywhere.
- **Conclusion.** (D) holds for a single finite-order Hecke character of K, n ≥ 2, **only for δ > ½ − 1/(2n)**: δ > ¼ for n = 2, δ > ⅓ for n = 3, δ > 3/8 for n = 4. It does not hold for small δ. This agrees with the referee.
- Hinz contains **no S(t) and no moments**.
- Local zero counts on p. 187 (quoting Fogels Lemma 5 and Huxley 1971 Lemma 1): N(½, t+1, χ) − N(½, t, χ) ≪ log{Q(|t| + 1)}.

### 2.5 Jutila, Acta Arith. 16 (1969) 207–216 [C]

- **Definition, p. 207.** N(α, T, q, χ) counts the zeros in the rectangle printed as "1 − α ≤ σ ≤ 1, |t| ≤ T", with α ≥ ½.
- **Theorem 1, p. 208.** The sum (1.2), Σ_{q≤X}Σ*_χ N(α, T, q, χ), is
  - ≪ (X⁷T⁴)^{(1−α)/α} log^{c₁}(X + T)  (1.4), and
  - ≪ (X⁵T²)^{(1−α)/α} T log^{c₂}(X + T)  (1.5).
- **Reading of the rectangle.** As the referee notes, the bounds and Bombieri's (1.3) as quoted, with exponent 4(1−α)/(3−2α), make sense only with α as the left edge.
- **At a single modulus:**
  - (1.4) has T-exponent 4(1−α)/α, which is < 1 only for α > 4/5.
  - (1.5) has T-exponent 1 + 2(1−α)/α ≥ 1.
  - Neither gives (D). They are not needed, given Montgomery.

### 2.6 Selberg's ζ paper (same CP volume) [C]

CP p. = internal p. + 213; this was read from the printed foot numbers on CP 232, 233, 253 and 254.

- **Theorem 1, CP 232.** "If T^a ≤ H ≤ T, where ½ < a ≤ 1, we have N(σ, T + H) − N(σ, T) = O(H(H/√T)^{(1−2σ)/4} log T), uniformly for ½ ≤ σ ≤ 1."
  - With H = T this is T^{1−(σ−½)/4} log T. This is exactly round 8's [M] form, so c(δ) = δ/4.
  - The corollary line "In particular N(σ, T) = O(T^{1 ∓ (1−2σ)/8} log T)" has a sign that prints like "−" in this copy. Read literally, that exponent is ≥ 1, so it must be "+". The first part of the theorem gives the bound regardless.
- **Theorem 6, CP 253.** "If T^a ≤ H ≤ T, where ½ < a ≤ 1, we have ∫_T^{T+H}|S(t)|^{2k} dt = (2k)!/(k!(2π)^{2k}) H(log log T)^k + O(H(log log T)^{k−½})", with the same for ∫_0^T.

### 2.7 The other sources

- **Trudgian, arXiv:1206.1844v4** [C, text]:
  - **Thm 1.** For T ≥ 1 and χ primitive non-principal mod k: |N(T, χ) − (T/π) log(kT/(2πe))| ≤ 0.317 log kT + 6.401. N counts 0 < β < 1, |γ| ≤ T.
  - **Thm 2.** |N_K(T) − (T/π) log(d_K(T/(2πe))^{n_K})| ≤ 0.317{log d_K + n_K log T} + 6.333n_K + 3.482.
- **Trudgian, arXiv:1208.5846v2**, **Cor. 1** [C, text]: for T ≥ T₀ ≥ e, |N(T) − (T/2π) log(T/(2πe)) − 7/8| ≤ 0.111 log T + 0.275 log log T + 2.450 + 0.2/T₀.
- **Palojärvi, arXiv:1709.07170v2** [C, text]:
  - For L in the Selberg class (Ramanujan, analytic continuation, functional equation with Re μⱼ ≥ 0, Euler product), **Lemma 5.1 / Thm 5.2** give |N_L^±(T₀, T) − (d_L/2π)T log(T/e) − (T/2π) log(λQ²)| ≤ c_{L,1} log T + c_{L,2}(T₀) + c_{L,3}(T₀)/T.
  - N^+ counts T₀ < Im ρ ≤ T and N^− counts −T ≤ Im ρ < −T₀. d_L = 2Σλⱼ.
  - Remark 5.4 gives the same for (T, 2T].
  - It covers RvM, not (S) or (D).
- **Zaman, arXiv:1502.05679v4** [C, text]. Its density results (Thm 1.5, N(λ)) count characters with a zero near σ = 1 and |t| ≤ 1. There is nothing near σ = ½, and no S(t).
- **Büthe, arXiv:1308.6704v4** [C, text]:
  - §4.2 gives the functional equation of a Hecke Größencharakter L-function, with Γ((s + iφⱼ + nⱼ)/2) at the r₁ real places and Γ(s + iφⱼ + |nⱼ|/2) at the r₂ complex places.
  - So d_L = r₁ + 2r₂ = n.
  - There is no (S) and no (D).
- **Hinz, Acta Arith. 38** (pp. 210–211 read) [C]. It is about the zero-free region and primes in short intervals (θ = 1 − 1/(2n+1)). It has no density near ½.
- **Further texts:** Conrey 1989 (ζ only). One further text file was empty.

---

## 3. A derivation for abelian fields (not a source)

[D] If K/ℚ is abelian, ζ_K = ∏_χ L(s, χ\*) over the n characters of its character group [M, class field theory, not checked against a source]. Then:
- N_K is the sum of the N(·, χ\*), for each sign;
- the argument terms add;
- (S), (D) and RvM for ζ_K follow from the Dirichlet rows, using (S) with ε/n for each factor and a union bound.

This does not reach Hecke L-functions of non-trivial characters of K, nor non-abelian K.

---

## 4. What is checked and what is from memory

**Checked here [C], from the page images or text layers listed in §5:**
- every Selberg 1946 (Dirichlet) statement in §1;
- Selberg ζ Theorems 1 and 6;
- Montgomery Theorem 1 and (6);
- Fujii (V) Lemmas 1 and 2, (1)–(3), the p. 398 proof step, the p. 399 RvM formula and the references;
- Hinz Satz A, Satz B, Satz 5.1–5.4, the definitions, and the p. 167 quotation of Montgomery;
- Jutila Theorem 1;
- Hsu–Wong Thm 1.1, Prop. 3.1, the references and §9;
- Trudgian Thm 1, Thm 2 and Cor. 1;
- Palojärvi Lemma 5.1, Thm 5.2 and Remark 5.4;
- Zaman Thm 1.5;
- Büthe §4.2;
- every exponent computation (the script of §2.1, not included).

**Checked by the round-8 referee only [C-ref]:** Ghosh 1983 Cor. p. 95, and Tsang 1986 (2.15).

**From memory [M]:**
1. ρ ↦ 1 − ρ̄ preserves the zeros of a primitive L(s, χ), and the zeros of an imprimitive L(s, χ) in σ > 0 are those of L(s, χ\*).
2. Hecke L-functions (finite order or Größencharakter, primitive) lie in the Selberg class. Palojärvi applies to them only through this.
3. The exact RvM identity for ζ, with error O(1/T).
4. The class-field-theory factorisation in §3 (not checked against a source).
5. That Fujii (I) (TAMS 196, 1974) itself proves the single-χ moment theorem. I have not seen it; the single-χ bound above is my [D] from its quotations in (V). [Audit note: checked only in part. Page 225 of Fujii (I), the only page of it that was read, states its Main Theorem for differences S(t + h, χ) − S(t, χ) only. The single-χ statement is not on that page. Fujii (V), p. 397, says that (1) and (3) were seen in Fujii (I).]
6. No source for (S) for Hecke L-functions of degree ≥ 2 is known to me. [Audit note: checked only in part. No source for (S) was found among the sources checked. For (D), Hinz (§2.4) saves a power only for σ > 1 − 1/(2n), and the Kaczorowski–Perelli bound quoted by Pintz, arXiv:2408.00617, (1.6) and (1.7), concerns only σ > 3/4.]

**Derivations [D]:**
- the single-χ moment bound from Fujii (1) and (3);
- the (D) reductions from the sums over q ≤ Q, χ to a single χ;
- §3.

---

## 5. Pages read

The page images and text layers were local working copies. They are not included.

- **Selberg CP vol. I, Dirichlet paper:**
  - PDF pages 144–174 at 300 dpi, with the running heads and the feet;
  - at 450–500 dpi:
    - CP 281, 282, 283, 284;
    - CP 311 (Thm 3), 312, 313 (§4);
    - CP 321 (Thm 4, with three zooms);
    - CP 323 (§5), 328, 330 (Thms 5–6), 331 (§6, Lemma 17);
    - CP 336 (Thms 7–8), 338 (Thm 9, with two zooms), 339, 340 (references).
  - Earlier crops of some of these pages.
- **Selberg CP vol. I, ζ paper:**
  - CP 232 (Thm 1, with two zooms);
  - CP 233, 253 (Thm 6), 254;
  - also PDF pages 111–131.
- **TOC:** the two pages of the volume's table of contents.
- **Fujii (V):**
  - all pages;
  - p. 396, p. 397 (Lemmas 1–2, with a zoom), p. 397 ((1)–(3));
  - p. 398, with two zooms.
- **Montgomery:** p. 346, p. 347.
- **Hinz 1976:**
  - p. 167, pp. 168–169 (with four zooms);
  - three further PDF pages (3, 4 and 6);
  - pp. 178–193.
- **Hinz 1980:** pp. 210–211.
- **Jutila:** p. 207, p. 208.
- **Text layers:** Hsu–Wong, Trudgian ×2, Zaman, Büthe, Palojärvi.
