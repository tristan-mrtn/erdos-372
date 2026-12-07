# Research dossier, round 2: checking and formalizing an elementary proof (Erdős problem #372)

You are helping with a research project. Read the whole dossier, then work on the specific angle given at the end of the message.

## The problem

Let P(n) denote the largest prime factor of n, with P(1) = 1. There are infinitely many n with P(n) > P(n+1) > P(n+2). Erdős and Pomerance (1978) asked for this; Balog (2001, Studia Sci. Math. Hungar. 38, 45–50) proved it, with ≫ √x solutions up to x, all of the form n = m² − 2 (as stated by Tao and Teräväinen, 2019). We have not been able to read Balog's paper; according to secondary sources it uses sieve methods.

**Our goal is a machine-checked proof in Lean 4 / Mathlib.** The official statement is `Erdos372.erdos_372` in google-deepmind/formal-conjectures:

```lean
theorem erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite
```

## The elementary argument found in round 1

In round 1, four independent requests to a model proposed the same elementary proof in the family n = x² − 2, n + 1 = (x − 1)(x + 1), n + 2 = x². Call x a *peak* if P(x) > P(x − 1) and P(x) > P(x + 1).

1. If x ≥ 3 is not a peak and P(x² − 2) > x + 1, then n = x² − 2 is a solution.
2. Two consecutive integers are never both peaks, so a subset of [3, X] with more than X/2 elements contains a non-peak.
3. Hence it suffices to prove the **density statement**: for all large X (infinitely many X suffice), more than half of the x ∈ [3, X] have a prime factor of x² − 2 larger than X + 1.

Steps 1–3 are already proved in Lean (file `lean/Erdos372/PisteB.lean` of our project, theorem `erdos_372_of_densite`). The remaining hypothesis, in our Lean syntax:

```lean
def HypDensite : Prop :=
  ∀ N : ℕ, ∃ X ≥ N,
    X < 2 * ((Finset.Icc 3 X).filter (fun x => X + 1 < maxPrimeFac (x ^ 2 - 2))).card
```

The density statement is the analytic core. Chebyshev's argument on ∏(x² − 2) gives a proportion ≥ 1/2 − o(1), which is classical (Nagell 1921, Cassels 1960; see Maynard–Rudnick, arXiv:1910.13218, Theorem 2.1 and its remark). Going strictly above 1/2 needs one more idea: Write-up A uses bounded cofactors and the Chinese remainder theorem, Write-up B a second-moment (Turán) bound.

Numerics (our script, x ≤ 10⁶): the proportion of x ∈ [3, X] with P(x² − 2) > X + 1 is 0.693, 0.697, 0.697, 0.697 for X = 10³, 10⁴, 10⁵, 10⁶; peaks have density ≈ 0.336; (Σ_{x ≤ X} log s_x − X log X)/X ≈ −2.09 (s_x the (X+1)-smooth part of x² − 2); Σ_{p ≤ y, p ≡ ±1 (8)} log p / p − ½ log y ≈ −1.297 for y = 10⁷. All exact claims of the write-ups (small cases, root counts mod p^j, non-adjacent peaks, every non-peak x with a large prime factor gives a solution) were confirmed up to 10⁶.

## Write-up A (round 1, request t1; not peer-reviewed)

**Headline.** I believe this angle gives a complete elementary proof, in the family n = x² − 2 (so n + 2 = x² is a perfect square and n + 1 = (x − 1)(x + 1)). It is short and I rechecked each step by hand, but it has not been machine-checked, so please treat it as a proof to be verified.

#### 1. Idea

Take (n, n+1, n+2) = (x² − 2, (x − 1)(x + 1), x²). Then P(n+2) = P(x) and P(n+1) = max(P(x−1), P(x+1)) ≤ x + 1.

- **P(n+1) > P(n+2)** holds unless x is a strict local maximum of P. Two consecutive integers cannot both be strict local maxima, so this fails for at most half of the x ≤ X.
- **P(n) > P(n+1)** holds whenever x² − 2 has a prime factor > X + 1. Chebyshev's product method applied to ∏(x² − 2) gives this for at least X/2 − O(X/log X) values of x ≤ X.
- Half against half is a tie. The tie is broken by a lower-order term: when x² − 2 = s·p with p > X + 1 prime, the cofactor s is rarely bounded, because "(x² − 2)/s is prime" has density zero by pure periodicity. This lifts the Chebyshev count to X/2 + X/log X.

Pigeonhole then gives at least X/log X values x ≤ X with P(x² − 2) > P(x² − 1) > P(x²). The proof is non-constructive: it does not say which x work.

#### 2. Proof

**Theorem.** There is X₀ such that for every integer X ≥ X₀, at least X/log X integers x ∈ [3, X] satisfy P(x² − 2) > P(x² − 1) > P(x²). Hence there are infinitely many n with P(n) > P(n+1) > P(n+2), and at least √N/log N of them up to N for large N.

**Notation.** Let I = {3, …, X} and f(x) = x² − 2. For x ∈ I write f(x) = s_x·ℓ_x, where s_x collects the prime powers p^v ∥ f(x) with p ≤ X + 1. Since f(x) < (X+1)², ℓ_x is 1 or a single prime p_x > X + 1. Let A = {x ∈ I : ℓ_x > 1}. Let M be the set of x ∈ I with P(x) > P(x−1) and P(x) > P(x+1). Constants C₁, C₂ below are absolute.

**Step 0 (reduction).**
- If x ∈ A, then P(x² − 2) = p_x > X + 1 ≥ x + 1 ≥ P((x−1)(x+1)).
- If x ∈ I \ M, then P(x) < P(x−1) or P(x) < P(x+1). The inequalities are strict because x − 1 ≥ 2 and consecutive integers are coprime. So P(x² − 1) > P(x) = P(x²).
- M contains no two consecutive integers, so |M| ≤ ⌈(X−2)/2⌉ ≤ (X−1)/2.

So every x ∈ A \ M gives a solution n = x² − 2, and it suffices to show |A| ≥ X/2 + X/log X.

**Step 1 (small primes).** Claim: Σ_{x∈I} log s_x ≤ X log X + C₁X.

Let N(q) = #{x ∈ I : q | x² − 2}. Then Σ_x log s_x = Σ_{p ≤ X+1} log p · Σ_{j≥1} N(p^j).
- p = 2: x² − 2 is odd for odd x and ≡ 2 (mod 4) for even x. The contribution is at most (X/2 + 1) log 2.
- p odd, 2 a non-residue mod p (p ≡ ±3 mod 8): N(p^j) = 0.
- p ≡ ±1 (mod 8): x² ≡ 2 (mod p^j) has at most two solutions mod p^j. Indeed, if x² ≡ y² then p^j | (x−y)(x+y), and p cannot divide both factors since p ∤ 2x. So N(p^j) ≤ 2X/p^j + 2, and N(p^j) = 0 when p^j > X². Therefore Σ_j N(p^j) log p ≤ 2X log p/(p−1) + 4 log X.

Summing over p ≤ X + 1 with p ≡ ±1 (mod 8):
- by (E2) below, Σ 2X log p/(p−1) ≤ 2X(½ log(X+1) + O(1)) = X log X + O(X);
- by Chebyshev (E1), 4 log X · π(X+1) = O(X).

**Step 2 (large primes carry mass X log X).** Since log X! ≥ X log X − X,

Σ_{x∈I} log f(x) ≥ 2X log X − 2X − O(1).

Also Σ_{x∈I} log f(x) = Σ_{x∈I} log s_x + Σ_{x∈A} log p_x, and for x ∈ A, log p_x = log f(x) − log s_x ≤ 2 log X − log s_x. With Step 1:

  (★) 2 log X · |A| ≥ X log X − C₂X + Σ_{x∈A} log s_x.

In particular |A| ≥ X/3 once log X ≥ 3C₂.

**Step 3 (bounded cofactors are rare).** Claim: for fixed K and ε > 0, #{x ∈ A : s_x ≤ K} ≤ εX for X ≥ X₀(K, ε).

By (E2), Σ 1/q over primes q ≡ ±1 (mod 8) diverges. Choose z so that the product of (1 − 2/q) over such q in (K, z] is below ε/2, and let Q be the product of these q. Take X ≥ max(z, 2Q/ε). If x ∈ A and s_x ≤ K, then no such q divides f(x) = s_x·p_x: q ∤ s_x because q > K ≥ s_x, and q ≠ p_x because q ≤ z < X + 1 < p_x. So x avoids both roots of t² ≡ 2 modulo each q. By CRT the number of such x ≤ X is at most (X/Q + 1)·∏(q − 2) ≤ X·∏(1 − 2/q) + Q ≤ εX.

This uses only a fixed finite set of moduli and periodicity; no sieve with growing parameters.

**Step 4 (conclusion).** Take K = exp(4C₂ + 8) and ε = 1/12. For large X, at least X/3 − X/12 = X/4 elements of A have s_x > K, so Σ_{x∈A} log s_x ≥ (X/4)(4C₂ + 8) = C₂X + 2X. Then (★) gives 2 log X·|A| ≥ X log X + 2X, i.e. |A| ≥ X/2 + X/log X. Hence |A \ M| ≥ X/log X. ∎

**What is and is not proved (as the angle asks).**
- Proved: P(n) > P(n+1) for more than half of x ≤ X, by X/log X; and P(n+1) > P(n+2) for every x that is not a strict local maximum of P.
- Not proved: the pattern for any explicit infinite sequence of x. In particular not for x = p^k, which are the even-K cases of your families (p^K − 2, p^K − 1, p^K). Chebyshev's method needs a full interval of x and says nothing about sparse subsequences.
- Not proved: a positive proportion of x. That would need Step 3 with K = X^η, i.e. an upper-bound sieve of Brun type.
- For p = 2 the family statement is exactly "P(2^k − 1) is not eventually strictly increasing in k". Any ε > 0 with P(2^k − 1) > 2^{εk} infinitely often would suffice (so would infinitely many Mersenne primes), but I could not prove anything of this kind elementarily.

**Relation to Balog.** The dossier describes Balog's triples as (m² − 1, m², m² + 1); the family here is (m² − 2, m² − 1, m²). I could not check his paper. It is possible that his argument has this skeleton with a sieve where I use Step 3, so please check before claiming novelty.

#### 3. External results used

- **(E1) Chebyshev's upper bound:** π(x) ≤ C·x/log x for x ≥ 2, with an absolute constant C.
- **(E2) Mertens' theorem for primes in arithmetic progressions, modulus 8:** for each odd h, Σ_{p ≤ x, p ≡ h (mod 8)} log p / p = ¼ log x + O(1). I recall this as Theorem 7.3 in Apostol's *Introduction to Analytic Number Theory*; please check the numbering. I use two consequences:
  - Σ_{p ≤ x, p ≡ ±1 (8)} log p/p = ½ log x + O(1);
  - Σ_{p ≡ ±1 (8)} 1/p diverges (each block √Y < p ≤ Y contributes at least 1/8 for large Y).

  Equivalently: Mertens' first theorem plus Σ_{p≤x} χ(p) log p/p = O(1) for χ = (2/·). The only input is L(1, χ) > 0, which is visible by grouping: 1/(8k+1) − 1/(8k+3) − 1/(8k+5) + 1/(8k+7) > 0.
- **(E3) Second supplement to quadratic reciprocity:** for odd p, 2 is a square mod p iff p ≡ ±1 (mod 8).
- **(E4)** log X! ≥ X log X − X, and the Chinese remainder theorem.

Nothing else: no sieve, no Bombieri–Vinogradov, no Zsigmondy, no Størmer.

#### 4. Weakest step and confidence

- **Most error-prone:** the bookkeeping in Step 1. One must check that all O(X) terms are uniform, especially the "+2 per prime power" term (bounded by 4 log X·π(X+1)), and that C₂ does not depend on K.
- **Most novel:** Step 3 combined with (★). I tested it against the heuristic truth: |A| ≈ X·log 2 and Σ_{x∈A} log s_x ≈ (2 log 2 − 1)·X log X, both consistent with (★).
- **External caveat:** an argument this short for something Erdős and Pomerance flagged as missing deserves independent checking and a literature check against Balog.

Confidence that the argument is correct as written: about 85%.

#### 5. Numerical checks

1. **Hand check, 3 ≤ x ≤ 20.** The pattern at n = x² − 2 holds exactly for x = 4, 6, 8, 9, 12, 14, 15, 16, 18, 20. For example, x = 18 gives (322, 323, 324) with P = 23, 19, 3. For X = 20 I get |A| = 13 and |M| = 7, where M = {3, 5, 7, 11, 13, 17, 19}.
2. **Main inequality.** For X = 10³, …, 10⁶ compute a(X) = #{3 ≤ x ≤ X : P(x² − 2) > X + 1}, m(X) = #{strict local maxima of P in [3, X]}, and sol(X) = #{x ≤ X : pattern at x² − 2}. Check a(X) > X/2 ≥ m(X) and sol(X) ≥ a(X) − m(X). Heuristically a(X)/X ≈ log(2 − 2/log X) (about 0.62 at 10⁶), m(X)/X ≈ 1/3, and sol(X)/X is roughly one half.
3. **Step 1.** Compute (Σ_{x ≤ X} log s_x − X log X)/X and check that it stays bounded as X grows.
4. **Step 3.** For K = 10, 10², 10³, compute #{x ∈ A : s_x ≤ K}/X and check that it tends to 0 as X grows (expected order log K/log X).
5. **(E2).** Check that Σ_{p ≤ Y} χ(p) log p/p, with χ(p) = +1 for p ≡ ±1 and −1 for p ≡ ±3 (mod 8), stays bounded up to Y = 10⁸.
6. **Consistency with your data.** x = p^k gives K = 2k in your families. For p = 2 the even K in your list should be exactly the k with the pattern at x = 2^k. The failures K = 16, 22, 26 match P(2¹⁵−1) = 151 < 257, P(2²¹−1) = 337 < 683, and P(2²⁵−1) = 1801 < 8191.

## Write-up B (round 1, request t4; not peer-reviewed)

### An elementary proof via n = m² − 2 (no sieve, no simultaneous primes)

I believe the argument below is a complete elementary proof, and it also gives ≫ √X solutions n ≤ X. It has not been machine-checked or independently refereed; I checked each step and the small cases by hand. A proof this short for a problem Erdős and Pomerance left open deserves scrutiny before you rely on it.

On your angle: I did not find a way to make the linear (Kim-type) construction work with Dirichlet, Linnik, Chen, Brun–Titchmarsh or Bombieri–Vinogradov. As the dossier notes, with B prime one needs A prime too, and with a general cofactor one still needs two primes in a linear relation sℓ + 1 = bq. The way out is to leave linear forms. The only analytic input in the end is Mertens' theorem for primes ≡ ±1 (mod 8), which is weaker than any item on your list.

#### 1. Idea

Take (n, n+1, n+2) = (m² − 2, (m−1)(m+1), m²). Three elementary facts combine:

- **Chebyshev's trick for quadratics.** Comparing Σ_{m≤x} log(m² − 2) ≈ 2x log x with the contribution x log x + O(x) of primes ≤ x shows that at least about half of the m ≤ x have a prime factor ℓ > x of m² − 2. For those m, P(n) > m + 1 ≥ P(n+1) automatically.
- **Pigeonhole on peaks.** For such m the pattern holds unless m is a "peak", meaning P(m) > P(m−1) and P(m) > P(m+1). Two consecutive integers cannot both be peaks, so peaks have density at most 1/2.
- **Tie-break by a second moment.** "At least 1/2" against "at most 1/2" is a tie. A Turán–Kubilius variance bound shows most m have a medium-size prime factor of m² − 2, so ℓ ≤ x^(2−ε) for most m. This pushes the Chebyshev count up to (1/2 + δ)x.

#### 2. Proof

**Theorem.** There are δ > 0 and x₀ such that for every integer x ≥ x₀, at least δx integers 3 ≤ m ≤ x satisfy P(m² − 2) > P(m² − 1) > P(m²). Hence #{n ≤ X : P(n) > P(n+1) > P(n+2)} ≫ √X.

**Notation.** Let x be a large integer and Q the set of primes ≡ ±1 (mod 8). Let G_x be the set of m ∈ [1, x] such that m² − 2 has a prime factor ℓ_m > x. Since m² − 2 < x², this prime is unique and occurs to the first power.

**Lemma 0 (local counts).**
- For p ∈ Q and j ≥ 1, m² ≡ 2 (mod p^j) has exactly 2 solutions mod p^j (second supplementary law plus Hensel).
- For odd p ∉ Q there are no solutions.
- For p = 2 there is one solution mod 2 and none mod 4.
- For distinct p, q ∈ Q there are 4 solutions mod pq (CRT).

So the number of m ≤ x with p^j | m² − 2 is at most 2x/p^j + 2, equals 2x/p + θ with |θ| ≤ 2 for j = 1, and equals 4x/(pq) + θ' with |θ'| ≤ 4 for pq.

**Lemma M (Mertens for ±1 mod 8).** Σ_{p∈Q, p≤y} (log p)/p = ½ log y + O(1). By partial summation, for 2 ≤ y₁ < y₂ this gives Σ_{p∈Q, y₁<p≤y₂} 1/p ≥ ½ log(log y₂ / log y₁) − O(1/log y₁). (Proof sketch in Section 3.)

**Step 1 (Chebyshev).** Claim: W(x) := Σ_{m∈G_x} log ℓ_m ≥ x log x − C·x.

- Since m² − 2 ≥ (m−1)² for m ≥ 2, we have Σ_{2≤m≤x} log(m² − 2) ≥ 2 log((x−1)!) ≥ 2x log x − O(x).
- Write this sum as Σ_p log p · Σ_{j≥1} #{m ≤ x : p^j | m² − 2}. Primes p > x contribute exactly W(x).
- The prime 2 contributes at most (x/2) log 2.
- Primes p ≤ x in Q, with j < 2 log x / log p, contribute at most Σ_{p∈Q, p≤x} log p · [2x/p + 2x/(p(p−1)) + 4 log x / log p].
- By Lemma M, Chebyshev's π(x) = O(x/log x) and convergence of Σ log p / p², this is at most x log x + O(x).

Subtracting gives the claim.

**Step 2 (second moment).** Fix ε = 1/100. Let 𝒫 = Q ∩ (x^ε, x^(1/3)], let f(m) = #{p ∈ 𝒫 : p | m² − 2}, and let μ = Σ_{p∈𝒫} 2/p.

- By Lemma M, μ ≥ log(1/(3ε)) − o(1) = log(100/3) − o(1) > 3.4 for large x.
- By Lemma 0, Σ_{m≤x} f(m) = μx + O(x^(1/3)).
- By Lemma 0, Σ_{m≤x} f(m)² = Σ f(m) + Σ_{p≠q} (4x/(pq) + O(1)) ≤ μx + μ²x + O(x^(2/3)).
- Hence Σ_{m≤x} (f(m) − μ)² ≤ μx + O(x^(2/3)).
- Therefore Z(x) := #{m ≤ x : f(m) = 0} ≤ x/μ + O(x^(2/3)) ≤ x/3 for large x.

**Step 3 (|G_x| exceeds x/2).** If m ∈ G_x and f(m) ≥ 1, some p ∈ 𝒫 divides m² − 2. Since p ≤ x^(1/3) < ℓ_m, we get p·ℓ_m | m² − 2, so ℓ_m < x^(2−ε). Otherwise ℓ_m < x². Hence

  x log x − Cx ≤ W(x) ≤ (2 − ε) log x · |G_x| + ε log x · Z(x) ≤ (2 − ε) log x · |G_x| + (ε/3) x log x.

So |G_x| ≥ x(1 − ε/3)/(2 − ε) − O(x/log x) = 0.50083…·x − O(x/log x) ≥ 0.5005x for large x.

**Step 4 (peaks and conclusion).**
- G_x ⊂ [3, x], since m = 1, 2 give −1 and 2.
- Call m ≥ 3 a peak if P(m) > P(m−1) and P(m) > P(m+1). If m and m+1 were both peaks, then P(m) > P(m+1) > P(m), which is absurd. So [3, x] contains at most (x−1)/2 peaks.
- Therefore at least 0.0005x integers m ∈ G_x are not peaks.

For such m, put n = m² − 2:
- P(n) = ℓ_m > x ≥ m. Also ℓ_m ≠ m + 1, because m² − 2 = (m+1)(m−1) − 1. So P(n) > m + 1 ≥ P((m−1)(m+1)) = P(n+1).
- P(m) ≠ P(m±1), since consecutive integers ≥ 2 are coprime. As m is not a peak, max(P(m−1), P(m+1)) > P(m). That is, P(n+1) > P(m²) = P(n+2).

Distinct m give distinct n ≤ x², which proves the theorem. ∎

#### 3. External results used

1. **Chebyshev's bounds**: ψ(y) = O(y) and π(y) = O(y/log y).
2. **Mertens' first theorem**: Σ_{p≤y} (log p)/p = log y + O(1).
3. **Second supplementary law of quadratic reciprocity** (2 is a square mod an odd prime p iff p ≡ ±1 mod 8), **Hensel's lemma** for simple roots, and **CRT**.
4. **Mertens' theorem in arithmetic progressions, modulus 8 only**: Σ_{p≤y, p≡h (mod k)} (log p)/p = (1/φ(k)) log y + O(1) for gcd(h, k) = 1. This is the core of Shapiro's elementary proof of Dirichlet's theorem (Apostol, *Introduction to Analytic Number Theory*, Ch. 7; I believe it is Thm 7.3, please check the number). I use k = 8 and h = 1, 7.

For modulus 8, item 4 can be proved directly:
- Let χ be the character mod 8 with χ(±1) = 1 and χ(±3) = −1. Its partial sums lie in {−1, 0, 1}.
- So L = Σ χ(n)/n converges with tail O(1/t), and Σ_{n≤y} χ(n) log n / n = O(1).
- L > 0, because each block 1/(8k+1) − 1/(8k+3) − 1/(8k+5) + 1/(8k+7) is positive.
- Using log n = Σ_{d|n} Λ(d): Σ_{n≤y} χ(n) log n / n = L·Σ_{d≤y} χ(d)Λ(d)/d + O(ψ(y)/y).
- Hence Σ_{p≤y} χ(p) log p / p = O(1). Combine with item 2 via 1_Q(p) = (1 + χ(p))/2.

Nothing else is used: no sieve, no Dirichlet for general moduli, no Linnik, Chen, Brun–Titchmarsh or Bombieri–Vinogradov. The variance bound in Step 2 is proved inline.

#### 4. Weakest step and confidence

- **Step 3 margin.** The gain over 1/2 is small (0.0008) and needs μ > 2 strictly. This is a main-term gain (μ ≈ 3.5 for ε = 1/100), so I consider it robust, but it is the only place where the lower-bound half of Lemma M is needed.
- **Step 1 bookkeeping.** The prime-power and "+2" error terms must total O(x). They do, by π(x) log x = O(x).
- **Non-technical risk.** The argument is surprisingly simple for a problem with this history. I have not checked whether it appears in the literature.

Confidence that the argument is correct as written: about 85%.

#### 5. Numerical checks

I have not run these; they are suggestions, and the "expected" values are heuristic predictions.

1. **Hand-checked solutions** (m = 4, 6, 8, 9, 12, 14, 15, 16, 18): n = 14, 34, 62, 79, 142, 194, 223, 254, 322. For example, 254 = 2·127, 255 = 3·5·17, 256 = 2⁸.
2. **Frequency in the family.** For m ≤ 10⁶, compute the fraction with P(m² − 2) > P(m² − 1) > P(m). The theorem needs only ≥ 0.0005; I expect roughly 40–50%, far above Balog's family at 1.6%.
3. **Step 1.** Compute |G_x|/x for x = 10³, …, 10⁶ (heuristically near log 2 ≈ 0.69, and it must exceed 0.5). Check that (x log x − W(x))/x stays bounded.
4. **Step 2.** Compute #{m ≤ x : m² − 2 has no prime factor in (x^0.01, x^(1/3)]}/x. It must be ≤ 1/μ ≈ 0.29, and should be much smaller in practice.
5. **Lemma M.** Check that Σ_{p≤y, p≡±1 (8)} (log p)/p − ½ log y stays bounded for y up to 10⁸.
6. **Step 4.** Check that the fraction of peaks m ≤ x is ≤ 1/2 (expected ≈ 1/3), and that every non-peak m ∈ G_x gives a solution.

## Lean context

- Lean 4 v4.33.1, Mathlib v4.33.1 (commit 0df444a, August 2026), formal-conjectures commit 599cfdf.
- `Nat.maxPrimeFac` (formal-conjectures, `FormalConjecturesForMathlib/Data/Nat/MaxPrimeFac.lean`) comes with `Nat.maxPrimeFac_dvd`, `Nat.le_maxPrimeFac`, `Nat.maxPrimeFac_le`, `Nat.maxPrimeFac_mul`, `Nat.maxPrimeFac_pow`, `Nat.prime_maxPrimeFac_of_one_lt`.
- Declarations we verified in Mathlib v4.33.1:
  - `Mathlib/NumberTheory/Chebyshev.lean`: `Chebyshev.psi`, `Chebyshev.theta` (notation ψ, θ), `Chebyshev.theta_le_log4_mul_x : 0 ≤ x → θ x ≤ log 4 * x`, `Chebyshev.psi_le : 1 ≤ x → ψ x ≤ log 4 * x + 2 * √x * log x`, `Chebyshev.psi_le_const_mul_self : 0 ≤ x → ψ x ≤ (log 4 + 4) * x`, `theta_le_psi`, `psi_sub_theta_le`, `psi_eq_sum_mul_log_prime`, and lower bounds `psi_ge`, `theta_ge`.
  - `ZMod.exists_sq_eq_two_iff (hp : p ≠ 2) : IsSquare (2 : ZMod p) ↔ p % 8 = 1 ∨ p % 8 = 7` (with `[Fact p.Prime]`).
  - `Nat.factorization_factorial` (Legendre's formula), `Stirling.le_log_factorial_stirling : n ≠ 0 → n * log n - n + log n / 2 + log (2 * π) / 2 ≤ log n !`.
  - Abel summation: `sum_mul_eq_sub_integral_mul` and variants (`Mathlib/NumberTheory/AbelSummation.lean`).
  - Dirichlet: `ArithmeticFunction.vonMangoldt.not_summable_residueClass_prime_div` (the primes of an invertible residue class have a non-summable Σ Λ(n)/n), `Nat.forall_exists_prime_gt_and_eq_mod`; Dirichlet characters and L-functions, including non-vanishing at s = 1.
  - `Mathlib/NumberTheory/SelbergSieve.lean` exists (we have not checked its content).
- **Not in Mathlib:** Mertens' theorems (no declaration mentions Mertens), hence no estimate of Σ_{p ≤ x} log p / p, in progressions or not.
