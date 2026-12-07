# t4-entree-minimale

- Lot : `msgbatch_01WVAqFMQ3z7Etdihiz7tfe1`
- Modèle : `claude-fable-5-2`, effort `high`, max_tokens 128000
- Jetons : entrée 2365, sortie 68252 (dont réflexion 63968)
- Coût : 1.3745 $
- Fin : `end_turn`

---

## Réponse

# An elementary proof via n = m² − 2 (no sieve, no simultaneous primes)

I believe the argument below is a complete elementary proof, and it also gives ≫ √X solutions n ≤ X. It has not been machine-checked or independently refereed; I checked each step and the small cases by hand. A proof this short for a problem Erdős and Pomerance left open deserves scrutiny before you rely on it.

On your angle: I did not find a way to make the linear (Kim-type) construction work with Dirichlet, Linnik, Chen, Brun–Titchmarsh or Bombieri–Vinogradov. As the dossier notes, with B prime one needs A prime too, and with a general cofactor one still needs two primes in a linear relation sℓ + 1 = bq. The way out is to leave linear forms. The only analytic input in the end is Mertens' theorem for primes ≡ ±1 (mod 8), which is weaker than any item on your list.

## 1. Idea

Take (n, n+1, n+2) = (m² − 2, (m−1)(m+1), m²). Three elementary facts combine:

- **Chebyshev's trick for quadratics.** Comparing Σ_{m≤x} log(m² − 2) ≈ 2x log x with the contribution x log x + O(x) of primes ≤ x shows that at least about half of the m ≤ x have a prime factor ℓ > x of m² − 2. For those m, P(n) > m + 1 ≥ P(n+1) automatically.
- **Pigeonhole on peaks.** For such m the pattern holds unless m is a "peak", meaning P(m) > P(m−1) and P(m) > P(m+1). Two consecutive integers cannot both be peaks, so peaks have density at most 1/2.
- **Tie-break by a second moment.** "At least 1/2" against "at most 1/2" is a tie. A Turán–Kubilius variance bound shows most m have a medium-size prime factor of m² − 2, so ℓ ≤ x^(2−ε) for most m. This pushes the Chebyshev count up to (1/2 + δ)x.

## 2. Proof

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

## 3. External results used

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

## 4. Weakest step and confidence

- **Step 3 margin.** The gain over 1/2 is small (0.0008) and needs μ > 2 strictly. This is a main-term gain (μ ≈ 3.5 for ε = 1/100), so I consider it robust, but it is the only place where the lower-bound half of Lemma M is needed.
- **Step 1 bookkeeping.** The prime-power and "+2" error terms must total O(x). They do, by π(x) log x = O(x).
- **Non-technical risk.** The argument is surprisingly simple for a problem with this history. I have not checked whether it appears in the literature.

Confidence that the argument is correct as written: about 85%.

## 5. Numerical checks

I have not run these; they are suggestions, and the "expected" values are heuristic predictions.

1. **Hand-checked solutions** (m = 4, 6, 8, 9, 12, 14, 15, 16, 18): n = 14, 34, 62, 79, 142, 194, 223, 254, 322. For example, 254 = 2·127, 255 = 3·5·17, 256 = 2⁸.
2. **Frequency in the family.** For m ≤ 10⁶, compute the fraction with P(m² − 2) > P(m² − 1) > P(m). The theorem needs only ≥ 0.0005; I expect roughly 40–50%, far above Balog's family at 1.6%.
3. **Step 1.** Compute |G_x|/x for x = 10³, …, 10⁶ (heuristically near log 2 ≈ 0.69, and it must exceed 0.5). Check that (x log x − W(x))/x stays bounded.
4. **Step 2.** Compute #{m ≤ x : m² − 2 has no prime factor in (x^0.01, x^(1/3)]}/x. It must be ≤ 1/μ ≈ 0.29, and should be much smaller in practice.
5. **Lemma M.** Check that Σ_{p≤y, p≡±1 (8)} (log p)/p − ½ log y stays bounded for y up to 10⁸.
6. **Step 4.** Check that the fraction of peaks m ≤ x is ≤ 1/2 (expected ≈ 1/3), and that every non-peak m ∈ G_x gives a solution.

---

## Réflexion renvoyée par l'API (résumé, non vérifié)

> Résumé de la réflexion du modèle, produit par l'API : ce n'est pas la réflexion complète, et rien n'y est vérifié. Ne rien en citer sans l'avoir testé (`scripts/`).

I'm trying to find infinitely many n where P(n) > P(n+1) > P(n+2), ideally with only elementary tools. I'm thinking about adapting the Erdős–Pomerance style argument used for the increasing pattern, and I'm considering what the reversed inequality would require.

I'm checking the reverse pattern against the Erdős–Pomerance construction: with n = p^(2^k0), the factors of n−1 all stay below p, which gives the increasing run. The same shape doesn't transfer directly to the decreasing case, since the neighbors p^(2^k)±1 can't be forced into the right order. So I'm looking at a different construction that picks a prime in an arithmetic progression.

I'm still working out a construction where the pattern comes from a prime q in an arithmetic progression, with n+1 = q·m, and I'm weighing whether a minimality or pigeonhole argument might force the decreasing run.

I'm assuming the pattern only occurs finitely often, which would mean no two descents can sit back to back for large n. I'm now considering whether a construction at a prime p, or at n+2 = 2^k where P(n+2) = 2, could force a contradiction through the global structure.

I'm checking whether P(2^k - 1) keeps strictly increasing for large k, which would follow if the decreasing pattern never occurs, and I'm asking whether that growth clashes with the divisibility of 2^{mk} - 1 by 2^k - 1.

I'm checking whether P(2^k − 1) can keep growing, since 2^k − 1 has primitive prime divisors that are at least about 2k+1, so the growth alone doesn't settle it. I'm testing the odd-k case, where 2^{k−1} − 1 factors into two terms, to see whether it forces P(2^{k−1} − 1) above P(2^k − 1).

I'm checking the even-K cases, where the value P(2^{K-1}-1) seems to exceed P(2^K-1), and I'm considering whether the odd-versus-even split in the exponent decides whether the pattern keeps recurring.

I'm weighing whether a construction built on Dirichlet's theorem, combined with a pigeonhole or minimality argument, could produce the decreasing run with only elementary tools, since the Erdős–Pomerance setup doesn't transfer to this direction.

I'm setting the residue classes aside for now: with u=1, n becomes 6r+1, n+1 is 2(3r+1), and n+2 is 3(2r+1). My aim is to build n+1 around a large prime factor q and keep n+2 smooth, and I'm wondering whether a form of Chen's theorem for linear forms could supply the needed primes, though I'm not yet sure the exact citation holds.

I'm trying to recall the right reference here, since I'm not certain whether Halberstam–Richert covers a general linear form ap+b being a product of two primes. I'm leaning toward a construction where A is much larger than B, so that P(A) can exceed B without A itself having to be prime.

I'm weighing a construction where n+1 = b·q with q prime, which forces n = bq − 1 to have a prime factor ℓ > q, so that bq − 1 = sℓ with s < b. That turns the problem into finding two primes q and ℓ in a linear relation, which looks like a twin-prime-type obstacle, though I recall Maynard–Tao's flexibility might help.

I'm noting that any such n would give a pair of primes tied by a linear relation, sℓ + 1 = bq with ℓ > q, and that the cofactors s and b can grow with n rather than being fixed. Balog's m² − 1 construction is the kind of flexibility I'd need to exploit, so I'm looking at whether an exponential-type family could supply those primes.

I'm now trying a simpler route: take n = p prime, where P(p) = p already exceeds P(p+1) for free, so the whole question reduces to finding infinitely many primes p with P(p+1) > P(p+2). I'm considering whether choosing p in a suitable residue class could force p+2 to be smooth enough to make that happen.

I'm now considering the counting route: assuming P(p+1) < P(p+2) for all large primes p, I want to see whether a Chebyshev-style count over primes p ≤ x can rule that out.

I'm looking at the Sophie Germain-style case, where p+1 = 2q with q prime, so P(p+1) is about (p+1)/2 and that beats P(p+2) unless p+2 is prime. That means I'd need two primes at once, and I'm considering whether Chen's theorem could supply infinitely many primes p with (p+1)/2 in P2, then compare P(p+2) against the square root of (p+1)/2 to see if that settles it.

I'm now thinking about a different route: a prime p where p+1 has two large prime factors, so P(p+1) is at least about √(p/2), and then I'd need p+2 to have a smaller largest prime factor. I can't force that through a congruence, since the modulus is fixed, so this alternative isn't settled yet.

I'm looking at Kim's approach, where Maynard–Tao gives two primes at once across several linear forms, and I'm wondering whether choosing the forms carefully turns that into a solution. I suspect the honest answer is that this route doesn't reach Dirichlet's theorem alone, and I'm still checking whether a genuinely elementary proof is possible, since this is an open-style problem.

I'm considering a route through primes in arithmetic progressions: fixing a modulus and looking at primes p ≡ −2 mod something, so that p+2 picks up a forced smooth factor. I'm noting that primes of the form 3^k − 2 or m² − 2 would do the job, but their infinitude is unknown, so that route doesn't work.

I'm using Linnik's theorem to bound the size of the cofactor t when p+2 is forced into a fixed residue class, so P(p+2) is controlled by max(P(M), t). The problem is that p+1 = Mt − 1 gives no such control, so I'm looking instead at a contrapositive: if only finitely many descents P(n) > P(n+1) occur, the descents must be isolated, with no two in a row past some bound.

I'm reconsidering the density picture: if no two consecutive n are descents, the descent set can have density at most 1/2, and the known results on these descent densities don't push past that bound. So a density-based contradiction would need a lower bound above 1/2, which doesn't look available. I'm turning to the other option, looking for some structure that isolated descents would force.

I'm working through what the reversed case would imply if only finitely many descents happen: no double descents past some bound, so the relevant values of P(n) are forced into a pattern. I'm testing special shapes, like n+1 a power of 2 or n+2 a power of 2 times a power of 3, to see what inequalities they force on P at nearby values.

I'm checking the case n = 2^k: if the pattern P(n) > P(n+1) > P(n+2) fails, then P(2^k - 1) keeps growing with k, so I'm testing whether the descent structure forces that.

I'm working out what the powers of 2 force: if P(2^k − 1) keeps strictly increasing, then b_k = P(2^k + 1) has to beat the previous term in the chain. I'm considering how that comparison with the neighboring values of P(2^k + 2) and P(2^k + 3) constrains the descents near each power of 2.

I'm checking whether the pattern b_k increasing forces a contradiction: with k = 3m, the factorization of 2^{3m}+1 gives a cofactor whose P-value has to exceed every earlier P(2^j ± 1), which I'm testing against the growth of those values.

I'm using the Aurifeuillian factorization of 2^(4m+2)+1 to say that b_(4m+2) equals the largest prime factor of one of its two factors. Then I'm looking for some k where 2^k − 1 splits into many small cyclotomic pieces while 2^(k−1) − 1 does not, since that would give a_k < a_(k−1). I'm guessing k should be highly composite with k−1 prime, and noting that the largest cyclotomic value Φ_k(2) is the piece that would be hardest to keep small.

Since exponent families alone look hopeless, I'm considering combining the "no double descent" consequence with other constructions, starting from the general rule that a descent at N−1 forces an ascent at N−2.

I'm testing whether choosing N = m²+1 with m² + 1 very smooth could make the descent pattern at N−2, N−1, N hold, since that would force P(m²−1) > P(m) > P(m²+1). The catch is that I'd need m²+1 to be smooth, and nothing I know guarantees that for infinitely many m.

I'm trying to find a construction where m²+1 is smooth enough, below P(m), to make the pattern hold. Schinzel-type cyclotomic splittings would make P(m²+1) small, but they also make P(m) small, which is the wrong direction. Balog's sieve approach is the one that actually handles it.

I'm testing whether the Dirichlet-style setup can work if I write n as u times a large prime p, so that the pattern P(n+1) > P(n+2) only needs to hold for the cofactor structure rather than for p itself. The open question is how to control P(n+1) and P(n+2) at the same time when both depend on the same n.

I'm considering whether a family where m runs through a progression could force P(m) > P(m+1), but that fails since m+1 can be prime. So I'm turning to polynomial families instead, with n+1, n+2 and n as polynomials in t, where the factorization of one value is rich enough to keep its largest prime factor small.

I'm considering a polynomial family where n+1 = b·L(t) with L(t) linear and prime by Dirichlet, while n+2 = c·L'(t) with a larger constant c, so the smaller linear factor L' keeps P(n+2) below P(n+1).

I'm testing a family where n+1 = 4B and n+2 = 5T, so the factor of 4 keeps the smaller-prime condition workable while B is the one that has to be prime.

I'm looking at a split where n = 20r+3 gives n+1 = 4(5r+1) and n+2 = 5(4r+1), with B = 5r+1 needing to be prime. The remaining question is whether P(20r+3) can exceed 5r+1, which holds if 20r+3 is itself prime or if dividing out a factor of 3 leaves a prime cofactor still above 5r+1.

I'm weighing how a density argument on the descent set would fall short. Guaranteeing that a large prime factor of n sits alongside a smooth n+2 at the same time is exactly what Dirichlet-type arguments can't give me, so I'm stuck on the simultaneity requirement.

I'm weighing whether a counting argument over multiples of a large prime q could work: for each b below q, I'd want bq − 1 to carry a prime factor above q while bq + 1 stays q-smooth. Since bq − 1 is under q², it can have at most one such large factor, so the question becomes how many b actually deliver that, which is the kind of counting Erdős and Pomerance used for the increasing pattern.

I'm weighing a density argument: if each of the three conditions (P(n) large, P(n+1) in a middle range, P(n+2) small) has a known positive density, maybe their intersection is nonempty. I'm checking whether Brun–Titchmarsh-style sieve bounds on the bad cases could make that work.

I'm considering a density pigeonhole: if three events each had density above 2/3, their intersection would be nonempty. But the densities here (from the Dickman-type ρ values) sum to exactly 1, so the pigeonhole fails and this route is out.

I'm weighing Chen-style options: if n = uA with A prime, then B = (n+1)/(u+1) is the awkward factor, since a semiprime B only has largest prime factor around sqrt(B). To beat it, T would have to be forced to have a smaller largest prime, perhaps by making T a perfect square or following some polynomial form.

I'm considering whether a Chen-style argument could help here: if p is prime and p+1 or a nearby linear form splits into two large primes, the largest-prime-factor comparison might be forced. I'm also noting that the linear form needs to be fixed in advance, and Chen's theorem is the standard source for that kind of guarantee.

I'm trying to see whether a p-and-p+2 setup can be made to fit a fixed identity, and it doesn't work directly since the coefficients don't match. So I'd need to restrict p to a residue class, and that's where Chen's theorem in arithmetic progressions would have to come in.

I'm checking the Chen-style route again: even if B is a semiprime, its largest prime factor only guarantees a bound near sqrt(B), and nothing stops T from having a larger prime factor, so that doesn't settle the comparison. I'm considering whether forcing T to be a perfect square would make its largest prime factor small enough to help.

I'm now looking at Bombieri–Vinogradov on its own, to see whether it can give primes p where P(p+1) is large, say above p^{1/2+δ}. Goldfeld-style results with Brun–Titchmarsh suggest that a positive proportion of shifted primes have that property, which would be a cleaner starting point than the earlier constructions.

I'm working out the Goldfeld-style bound: the sum of log q over primes q dividing p+1 with q above x^{1/2} should be about half of x, and since each p contributes at most log(x+1), that forces a positive proportion of primes to have P(p+1) > p^{1/2}.

I'm checking the counting for primes p+2 next: the large prime factors above √x contribute about x/2 in total log weight, so each such prime adds at least half of log x per prime, which caps how many primes can have their largest factor that big.

I'm now bounding the tail: Brun–Titchmarsh gives a sum over large prime factors q that diverges near q ≈ x, so I'd need a separate sieve bound for the case p+2 = qm with m small, which each contributes about x/(m log²x).

I'm now weighing how a combined density bound might work: I'd need the proportion of primes with P(p+1) above p^α added to the proportion with P(p+2) below p^{1/2} to exceed 1. The known results on shifted primes with small largest prime factor are deep, so that step is where the argument gets hard.

Pigeonhole on the density sums fails here too, since the heuristic proportions add up to exactly 1. So I'm considering forcing the structure instead: taking primes p in a residue class where p+2 is a multiple of a smooth modulus, so that its largest prime factor is controlled.

I'm checking whether forcing p+1 to have a large prime factor q while keeping p+2 smooth could work with a Linnik-type bound, but the residue conditions don't pin down the size of the cofactor t, so P(t) stays uncontrolled. That only works if the exponent L is below 2, which would need strong assumptions I don't have.

I'm now looking at restricting the primes to a residue class or using a least-prime-in-progression minimality argument, since composites in the progression below p have their largest prime factor bounded by a fraction of their size.

I'm checking the 6r+1, 3r+1, 2r+1 version of the pattern: if 3r+1 is prime, then 6r+1 = 2q−1 needs a prime factor above q, which holds when 2q−1 is itself prime. I'm also noting that this was already observed, so I'm looking at whether the more general family n = u·A, with A ≡ 1 mod (u+1)(u+2), offers more room.

I'm restating the problem in terms of n ≡ u mod u(u+1)(u+2), so that n/u, (n+1)/(u+1), and (n+2)/(u+2) can all be prime-shaped factors of a single family. I'm now trying to see whether taking A prime inside that family gives a clean way to control the largest prime factors of the three pieces.

I'm looking at a parametrization where, for a prime p and a divisor v with v(v+1) dividing p−1, the three numbers n = (v−1)p, n+1 and n+2 factor through B = p − (p−1)/v and T = p − 2(p−1)/(v+1), so I can compare their largest prime factors.

I'm writing the candidate primes as p = v(v+1)w + 1 and looking at how the largest prime factors of the resulting B and T would compare.

I'm weighing whether making p−1 carry many divisor pairs (v, v+1) would give enough freedom to control the largest prime factors of the two pieces, since fixing v alone doesn't settle the comparison.

I'm noticing that for odd v, the T-term coincides with B at (v+1)/2, so the family of expressions collapses onto a single function C(x) = p − (p−1)/x evaluated at divisors of p−1, and I'm starting to define that as a general object.

I'm testing whether the divisor pairs of p−1 can be used to get the comparison: for each v with v(v+1) dividing p−1, the three numbers split into pieces whose largest prime factors are governed by a single function of the form C(x) = p − (p−1)/x. I'm considering how the small factors v and v+1 could interfere when v is bounded.

I'm checking whether the coprimality of B and T lets me conclude that P(B) and P(T) can only tie at 1, and whether a size bound on B would rule out the case where B is (v+1)-smooth. Assuming no solutions exist, I'm setting up the conditions for every v with v(v+1) dividing p−1.

I'm now writing the pairwise comparisons for v = 2, 3, 4, 5, 7, each setting the size of g at one rational against another, and I'm thinking of the general odd-v case as the pattern continues.

I'm sorting the chain of values g(2^i/(2^i+1)) into a decreasing sequence, which requires L to be divisible by each (2^i+1)(2^i+2) up to the cutoff. The goal is to turn that monotone chain into a contradiction with the Erdős–Pomerance style bound.

I'm looking for a cycle of comparisons, not just a decreasing chain, since the chain g(1/3) > g(1/2) > g(2/3) > … alone gives no contradiction. A more general identity with extra parameters might close the loop by writing each of the three numbers as a multiple of a factor times a term of the form Lρ + 1.

I'm working out the general form: for a, a+1, a+2 I need a divisor-compatible N so that the three numbers N+a, N+a+1, N+a+2 each line up with the scaled ratios, which reduces to N being divisible by a, a+1 and a+2.

Rewriting the family with N divisible by lcm(1..k), the consecutive integers N+a, N+a+1, N+a+2 pick up the same pattern as before, with the largest prime factor of each term set by the divisors a, a+1, a+2 and the cofactor N/x + 1.

I'm noticing the chain of comparisons is just the ordinary consecutive-integer picture in disguise, so the "double descent" question reduces to the sequence P(N+1), …, P(N+k). I'm also recalling the earlier chain g(1/2) < g(1/3) and checking that it matches that same sequence.

I'm noticing that shifting from n to 2n changes the pattern: if n = (j-1)p, then 2n+2 = 2(n+1), so the scales line up through doubling rather than through consecutive integers.

I'm checking whether the doubling step gives a monotone chain: for a fixed prime p and m < p, P(2^i m p + 1) should keep dropping as i grows, as long as the largest prime factor of 2^i m p stays at p.

I'm noting that if P(2^i m p + 1) drops below p, then under the no-solution assumption the value at the half-size point must be larger, so the sequence descends as the power of 2 grows. To get a contradiction I'd need a prime p and a multiplier M = 2^(i-1)m where P(Mp+1) is smaller than P(2Mp+1) while 2Mp+1 still has all its prime factors below p, and I'm considering whether taking M very large relative to p would make that possible.

I'm going back over the chain of substitutions and noticing it just reduces to the same consecutive-integer picture, so the question becomes whether n, n+1, and n/2+1 can line up with the right largest prime factors. I'm settling on the form n = 2x, which makes the condition P(2x) > P(2x+1) > P(x+1), and I'm considering whether Pell-type or Størmer-style arguments could tie those values together elementarily.

I'm weighing whether the elementary route is realistic at all, since Erdős and Pomerance didn't get there. The better move is to look for a classical theorem strong enough to build the construction on, so I'm comparing Linnik, Chen, and the Baker–Harman–Pintz results to see which one gives a complete proof.

I'm trying to turn Chen's result, that p+2 is a product of at most two primes, into a consecutive-pair setup. The simplest attempt is to combine a multiple of p with a multiple of p+2 that differ by 1, which leads to a linear condition (y − x)p + 2y = 1 on the coefficients.

I'm trying the choice j = -1, which gives x = (p+3)/2 and y = (p+1)/2, so that n = p(p+3)/2 and n+1 = (p+1)(p+2)/2. That works out because p(p+3) + 2 = (p+1)(p+2). I'm now checking the largest prime factors of n and n+1 in terms of p, starting with P(n) = max(p, P((p+3)/2)).

Checking the n+2 term for this choice, (p² + 3p + 4)/2, I can't control its largest prime factor. Dirichlet's theorem on a prime B would help with the linear setup, but if B is only a product of two primes, T could pick up a prime factor between the two. So the construction needs a different way to keep n+2 small.

I'm trying to make the two-prime setup work: choose b and c with c > b so that n+2 stays small, then force n to have a large prime factor by writing n = s·ℓ with s below b. That would need both (n+1)/b and n/s to be prime at once, which is a linear relation between two primes I don't yet have a way to guarantee.

I'm asking whether some known theorem gives two primes in a linear relation with varying coefficients, since Chen's result only yields an almost-prime. Bounded-gap methods like GPY and Maynard look like the nearest fit, but they only bound the coefficients, so I'm checking whether unbounded coefficients could still work by searching over multipliers b for a prime factor of bq − 1 larger than q.

Picking a prime ℓ and setting b to the inverse of q modulo ℓ makes ℓ divide bq − 1, so n = bq − 1 has ℓ as a factor, and since both q and b are below ℓ, n+1 = bq has only small prime factors.

I'm seeing that any two primes q < ℓ give n = sℓ and n+1 = bq with P(n) = ℓ > P(n+1), so the real obstacle is n+2 = sℓ + 2. I'd need it to stay smooth relative to q, and choosing ℓ = q + 2 with b = (ℓ-1)/2 is the twin-prime case I'd have to check.

I'm checking the polynomial case for (q+2)(q-1)/2 and (q²+q+2)/2, where the n+2 term would need to stay smooth. A Chinese-remainder choice with a third modulus M runs into the same problem, since the cofactor t can be as large as ℓq and I have no control over its largest prime factor.

I'm asking whether I can make n+2 smooth by using a power of 2, so I want 2^k ≡ 1 mod q and 2^k ≡ 2 mod ℓ at the same time. That would need a common exponent satisfying both congruences, which I haven't checked yet.

I'm checking whether a power of 2 can make n+2 smooth while also forcing ℓ | n and q | n+1, which needs the two orders to be coprime. But that only gives P(2^{k-1}-1) and P(2^k-1), and I can't guarantee the largest prime of n+1 stays below ℓ.

I'm trying to make sure the smoothness conditions hold for the two consecutive values, since n+1 would need to be ℓ-smooth and n+2 q-smooth, and consecutive smooth numbers like that are hard to guarantee.

I'm looking at whether a pair (y, y+1) with P(y) > P(y+1) can be built from constructions like y = x²−1 or y+1 = x², and then whether y−1 can supply a large prime factor to keep the chain going.

I'm now looking at y−1 as a possible carrier of a large prime factor, writing y = uℓ + 1 with ℓ a prime in a fixed arithmetic progression, so Dirichlet's theorem could supply it.

I'm exploring whether Dirichlet's theorem can supply the large prime: picking a prime p in a suitable residue class modulo M, so that up+1 is divisible by a prime q and up+2 is divisible by a smooth modulus S. Then the cofactor of up+2 is roughly u·q^L·S^(L−1), and I need that to stay below q for the argument to close.

I'm looking at a different route: using Linnik's bound with a prime p ≡ -1 mod q and p < q², which makes P(p+1) = q. The catch is that p+2 would then need a largest prime factor below q, and that isn't guaranteed.

I'm looking at Balog's approach to the same pattern: he takes n = m²−1, m², m²+1 and tries to make the largest prime factors descend, and I'm weighing whether a sieve-based count of such triples could give a positive number of solutions.

I'm recalling Balog's construction for triples n²−1, n², n²+1, where the descending largest prime factors come from choosing m so that m²+1 factors into smooth pieces. I don't remember the exact choice of m, and a plain smooth-factorization trick doesn't obviously control both sides, so I'm considering whether a Bombieri–Vinogradov style argument alone could give a complete proof.

I'm now weighing a counting approach: tallying primes p up to x for which p+1 carries a large prime factor, in the hope that Bombieri–Vinogradov or Brun–Titchmarsh could force a positive proportion of the triples to line up.

I'm weighing whether the two counts N1 and N2 can be compared: by heuristic symmetry they'd be asymptotically equal, so a plain count of primes won't separate the pattern. I'd need some joint information about p+1 and p+2, and the parity of p+1 looks like the one asymmetry I could exploit.

I'm comparing the two counts, N1 and N2, for the shifted pattern: p+1 = 2m with m about x/2, versus p+2 odd near x, so any asymmetry seems to favor the wrong side by only lower-order terms. I can't turn that into a proof. Forcing a real advantage would mean making p+2 divisible by a large smooth modulus S, but Bombieri–Vinogradov doesn't handle individual large moduli.

I'm weighing whether Bombieri–Vinogradov could handle a divisor of p+2 near x^σ by splitting it as s·t, with s in the range where the theorem applies, though that still leaves t too large to control directly.

I'm circling back to Kim's approach, wondering whether a carefully chosen admissible family of forms could yield a pair of simultaneously prime values, which would give the triple directly.

I'm now looking at Kim's generalization: forms like N/a + 1 for a = 1..k, where N is divisible by lcm(1..k). The trouble is that two such forms only line up nicely when their indices are adjacent, and I'm checking how the ratio of the two prime-candidate expressions, with the parameters d and K, might still control which one is larger.

I'm checking whether Kim's forms can be made to line up: for the ratio between two of them to equal (u+1)/u, the pairwise differences would need to divide the elements, which looks like it requires a specially structured set of moduli.

I'm going back to Kim's forms and noting that a set where each pairwise difference divides the elements would let the ratios line up, which is where the d and K parameters come in. Then I'm considering whether a Chen-type result could replace the two-primes requirement, by letting n+1 = bq and n = sℓ with q the large prime.

I'm settling on a setup where the prime ℓ sits in n and the largest prime factor of n+1 comes from a product of two primes. If the second factor is at least the square root of that product, it should be smaller than ℓ, which would give P(n) > P(n+1).

I'm considering whether a non-linear family, such as Richert's results for polynomial values that are almost prime, could force the factorization I need, since linear families don't give that control.

I'm tracing a shape where n+2 is a perfect square m², so its prime factors stay at most m, and n+1 = (m−1)(m+1). If m−1 = 2q with q prime, then the largest prime of n+1 is at least q ≈ m/2, which should beat P(m) whenever m is composite.

I'm checking the last step of the construction: with m = 2q+1 and m²−2 = 4q²+4q−1, the result would hold if that number were a product of at most two primes, since then its largest factor exceeds (m+1)/2. Whether a quadratic like that is a P2 infinitely often isn't a known result, though Richert's work only gives P5 or so for such forms.

I'm checking whether m² − 2 being a product of at most two primes, via Iwaniec's result on quadratics, would force its largest factor above P(m²−1), which is max(P(m−1), P(m+1)). The remaining question is how to guarantee that the neighboring factors m±1 keep their largest primes below m²−2's.

I'm checking the even case for m: if m is even, m+1 could be a prime larger than sqrt(m²−2), so the largest prime of m²−1 might beat the bound I need. Working through it, the second factor q2 of a two-prime m²−2 has to be at least m+1, which settles the comparison in that case.

Now I'm checking the consequence of that: if m² − 2 is a product of at most two primes, the larger factor is already above P(m² − 1), so the real condition left is that P(m) must be smaller than the largest prime of m − 1 or m + 1.

I'm checking whether Iwaniec's theorem still applies if m is restricted to an arithmetic progression. Substituting m = Mt + c keeps the form irreducible with positive leading coefficient, and c odd keeps the constant term odd, so the same result should carry over to t.

I'm checking that Iwaniec's theorem still holds once m is restricted to a progression m = Mt + c with c odd, and I'm now trying to force P(m) below max(P(m−1), P(m+1)) through congruence conditions on m.

I'm looking at whether a quadratic shape like F(t) could work, with the neighboring values n+1 and n+2 factored into linear forms whose sizes I can compare.

I'm checking whether a quadratic family like F(t) could force the needed factorization, with the linear factors of n+1 and n+2 compared by size. The catch is that I'd need both F(t) to be a product of at most two primes and one linear factor to be prime at the same time, and I don't know a result that guarantees that.

I'm considering whether I can use an Erdős–Pomerance-style minimality argument to force P(y) > P(y+1) for a consecutive pair, since polynomial families don't seem to give that control directly.

If the dichotomy fails for a given m, I get a descent pair (m, m+1) instead, so I'm trying a different triple built from N = m(m²−2) = m³−2m, whose largest prime factor is the same as that of m²−2. I'm now looking at how N+1 = (m−1)(m²+m−1) factors.

I'm trying a different setup: a quadratic n = F(t) with n+1 and n+2 both factoring into linear forms, so the sizes of those factors could be compared directly. I'm asking whether there's a parametric family where g − f = 1 with both f and g reducible quadratics.

I'm working through the factorizations: writing n+1 as t(2t+3) and n+2 as (t+1)(2t+1) gives a quadratic n = 2t² + 3t − 1 with discriminant 17, so it's irreducible. More generally, I'm looking for pairs of quadratics that differ by 1 and both split into linear factors, which I can build from families like t² − 1 and t².

I'm considering whether the sieve bound from Iwaniec still gives me enough values of t, since any extra condition I impose on t has to fail for only a negligible share of them. Requiring max(P(L1), P(L2)) to exceed max(P(L3), P(L4)) across four linear forms is the hard part, because I can't control that over a positive proportion of t.

Now I'm weighing a different route: using a prime-driven family where the factor sizes can be compared, but that would need a result about F(p) being almost prime that I don't have. I'm considering a Chen-style linear setup instead, where n+2 is c·T and I split on whether T's largest prime beats the second factor of n+1. If it does, I'd get a usable large prime; if not, I'd need another way to finish the dichotomy.

I'm now looking at whether a Chen-type setup with the second prime factor bounded below could force a descending pattern, though I don't see a clear route yet.

I'm now checking whether the idea of pairing a prime with a product of two primes can be made to work, with n itself as a product of linear forms. The obstacle is that if n+1 is a fixed multiple of a single prime, its largest prime will tend to exceed the second factor of n, so I'd need n+1 to split into pieces of its own.

I'm considering a trick that uses two families of triples at once, so the dichotomy covers both cases, with the m² − 2 setup as the starting point.

I'm testing a cubic setup next: n+1 as m times a quadratic, and n+2 as (m²−1) times a linear factor, which forces the linear factor's constant term to be −1.

I'm working out how the cubic version would look: n+2 as (m−1)(m+1)(am−1) and n+1 as m times a quadratic, which leaves n as a cubic with a quadratic factor in n+1. I'm also returning to the dichotomy case where P(m−1) < P(m) > P(m+1) and m²−2 has a large prime factor, to see whether it gives a usable descent.

I'm now considering two parallel families, one where n+1 carries the factor x and n+2 carries x+1, and a mirrored one with the roles swapped, so the dichotomy would cover both orderings of the prime sizes.

I'm now considering whether a linear setup could close the gap: n as a prime times a constant, n+1 as a multiple of a linear form, and n+2 as a product involving a second prime factor. But if the dichotomy goes the wrong way, I'd need a second family where the roles of the two factors swap, and I don't see a way to make that work with a fixed multiplier.

I'm weighing a sieve-style upper bound now: counting r up to x where one linear form is prime and the other lies in P2 with no small prime factors, to see whether the two cases can be separated.

I'm considering whether the trouble with the triple T and B could be avoided if n+2 were divisible by a large factor, so that the cofactor stays below about sqrt(B). I'm looking at the case where n+2 is a product of two factors y and z, each of size roughly sqrt(n), such as m² or m(m+1).

I'm noting that n = m² − 2 gives n+1 = m² − 1 = (m−1)(m+1) and n+2 = m², so with Iwaniec's result P(n) ≥ m+2 already beats P(n+1). The gap is whether max(P(m−1), P(m+1)) can exceed P(m), so I'm looking for a residue condition on m that pushes P(m) down.

I'm considering a different structure: write m = 2q + 1 with q prime and q ≡ 1 mod 3, so that m is forced to be composite, and then ask whether m² − 2 = 4q² + 4q − 1 can still be shown to have a large prime factor.

I'm checking whether primes q ≡ 1 mod 3 can make P(4q² + 4q − 1) exceed q + 1, which would mean the quadratic's largest prime factor outruns its argument. I'm recalling the known results on large prime factors of quadratic values, such as Hooley's bound for n² + 1 and the work of Deshouillers and Iwaniec, to see whether they reach arguments of the form 4q² + 4q − 1 at prime q.

I'm checking a Chebyshev-style counting argument: summing log F(n) over n ≤ x gives about 2x log x, and the primes up to Cx should contribute less than that, so some F(n) must have a large prime factor. That would give P(F(n)) > n elementarily, without the heavy machinery of Hooley or Deshouillers–Iwaniec.

I'm working out a bound on the primes ρ(p) contributes: I need an upper estimate for the sum of ρ(p) log p / p over small primes, and I'm wondering whether an elementary argument from the same summation identity can supply it without L(1,χ).

I'm now seeing that a Chebyshev-type counting argument could give infinitely many n where the quadratic F(n) has a prime factor larger than n, using only Dirichlet-level tools. Applying that to the triple m²−2, m²−1, m² would put a large prime in the first term while the neighbors stay smaller.

I'm counting how many m ≤ x make P(m² − 2) exceed x + 1, using the Chebyshev-style sum of log(m² − 2) over m. The prime contributions total about x log x, and since each term is at most 2 log x, that forces a lower bound of order x / log x on the count.

I'm now estimating the density of m where the prime factor of m²−2 beats m+1, and noting that the remaining question is whether the neighboring-prime condition holds for more than half of the m's, which would force overlap infinitely often.

I'm now looking at the peaks, where P(m−1) < P(m) > P(m+1), and noting that no two consecutive m can both be peaks, so their density is at most one half. That leaves the two densities sitting right at the borderline, so I need a small extra margin from either the peak side or the Chebyshev count, which I'm going to try to sharpen.

I'm trying to push the Chebyshev-style count a bit further, since it currently gives about half the m up to x a large prime factor, and I need a margin above one half. The idea is that the weights log ℓ on those large primes should be noticeably smaller than the crude bound 2 log x, because the cofactors are not negligible.

I'm looking at whether a sieve upper bound could hold the cofactor-small cases down, but the naive count over small cofactors gives a term of the same order as the whole Chebyshev sum, so it doesn't help by itself. I'm wondering whether an elementary bound on the density of peaks, strictly below one half, would close the gap instead, or whether a different family with better constants would be easier.

I'm checking whether varying the polynomial family or the threshold changes the 1/2 proportion, and it seems not: the weight argument always gives the same half. Trying to push the bound on P(n+1) below m^θ doesn't work either, since nothing forces it. So I'm looking at restricting to a subfamily of m where the non-peak condition has density above one half.

I'm looking at whether a progression like m ≡ c mod M could give the non-peak side a relative density above one half. The open question is whether I can prove that elementarily, since the plain Chebyshev count only gives exactly one half.

I'm weighing whether cubic families like n+2 = m³ might break the 1/2 barrier, since the Chebyshev count for m³ − 2 picks up extra weight from primes above x, about 2x log x in total. I'll check whether that extra room is enough to get a provable density above one half.

I'm now testing whether a cubic family, with n+2 = m³, gets past the one-half barrier, since each m can contribute up to two large prime factors. The remaining step is to show that P(m³−2) beats the largest prime of m²+m+1 often enough.

I'm now setting up a cubic family with a = P(m³−2) and b = P(m²+m+1), comparing their weighted Chebyshev-style sums over large prime factors. The plan is to show the cubic's large primes outweigh the quadratic's, which would give P(m³−2) > P(m²+m+1) for many m, and to keep track of the remaining condition that P(m²+m+1) exceeds m.

I'm testing whether the cubic family n+2 = m³ gets past the one-half barrier. For each m, a prime factor of m³−2 above x should beat the large prime of m²+m+1, but a counting argument alone doesn't yet show that happens for more than half the m's.

I'm weighing a counting bound: if the large-prime weights are split across the m's in S and capped at 3 log x each, I want to see whether the sum can reach x log x with only about half the m's in S, which would show whether a contradiction is possible.

I'm checking whether the cubic family can beat the half-density barrier, and the weighted count shows the bound stays at 2 at best, so it doesn't yield a contradiction. I'm going back to the quadratic triple m²−2, m²−1, m² and the peak argument, or to other quadratic families with a better tradeoff.

I'm considering whether weighting the Chebyshev count by restricting to m in a residue class modulo some k could push the density above one half. The idea is that fixing a known factor of F(m) shrinks the cofactor, so the large prime would have to carry less of the weight, but that also cuts the number of m down to about x/k.

I'm restricting to m in a residue class mod k with k growing as a power of X, so the polynomial becomes k times a quadratic in t. Chebyshev's count then gives a proportion of roughly (1+κ)/(2+κ)-type bound, which I'm checking against the one-half threshold.

I'm now trying to make the Chebyshev count work for a family where m is restricted to a residue class modulo k, with k a power of X. That gives a density above one half, but the large prime would only exceed X, so n+1 and n+2 would also need to be smooth enough for the comparison to hold. I'm checking whether the uniformity in k holds for the smooth-number estimates I'd need.

I'm considering whether, for a fixed k, the gain disappears, so I'd need k to grow as a power of X. Linear forms fail the same way, since the Chebyshev count gives nothing there. I'm also wondering whether I could loosen the requirement from P(m²−2) > x to just beating the neighboring prime factors, which might help the count.

I'm noting that for bad m, every prime factor of m²−2 must stay at or below the larger of the two neighboring peaks, which is the condition I'd need to beat. I'm also considering whether pushing the peak density of P(m−1) < P(m) > P(m+1) below one half could work, since peaks can't be adjacent, so I'd need the alternating pattern to break down in density.

I'm now looking at whether positive density of increasing triples, where P(m) < P(m+1) < P(m+2), could force a positive proportion of consecutive non-peaks and break the alternating peak pattern. The catch is that a "decreasing" pair like P(m−1) > P(m) > P(m+1) is the very thing I'm trying to prove, so that route might be circular.

I'm working out what a peak-density bound below one half would take, and the valley idea looks like the natural route. Two consecutive non-peaks force a monotone triple, so the peak density is tied to how often those triples occur.

I'm noting that the peak density would be tied to the density of monotone triples, since peaks and valleys alternate and the rest are monotone. So proving a peak density below one half comes down to showing monotone triples have positive lower density, which I'm not sure is elementary or even known.

I'm now thinking about restricting m to a polynomial subfamily, such as perfect squares m = s², where the largest prime factor of m might be forced to stay small, so that non-peak behavior occurs more often than the generic count allows.

I'm checking whether P(s⁴−2) can beat P(s²+1) often enough, since that comparison decides whether the quartic family gives the non-peak pattern I need.

I'm checking whether Chebyshev-style counting can say anything about the quartic s⁴−2: primes above s could each contribute a lot, so a bad s might match the contribution of a good one, and the method gives no clear separation.

I'm noting that a quadratic family only gives a clean comparison when the large prime factor exceeds the square root of the value, so the degree-2 case is special. For the triple to hold, n+1 and n+2 would need to split into linear factors, and P(n+1) > P(n+2) would have to hold for more than the Chebyshev fraction of m.

I'm weighing the heuristic odds: about 2/3 for the square case against the needed 1/2, so there's a gap, but the real obstacle is proving it elementarily. I'm considering an argument by contradiction, assuming the pattern fails for all large m and seeing what that forces on the quadratic values.

I'm assuming the pattern fails for all large m, so every m with P(m²−2) > m+1 must be a peak. That makes the set G of such m contain no two consecutive integers, and since it has density at least 1/2, it would have to alternate almost perfectly. That would force the complement, the m where m²−2 is (m+1)-smooth, to have density 1/2 too, and the Chebyshev bound to be nearly tight for almost every m in G.

I'm now asking whether an elementary sieve bound could rule out the near-perfect alternation, since for almost all m in G the cofactor k is only x^{o(1)}. Counting m ≤ x where m²−2 has a small divisor with a prime cofactor would be the key upper bound.

I'm now trying a Chebyshev-style weighted sum over m ≤ x, counting the prime factors of m²−2 that fall between x^ε and x, to see whether the near-perfect alternation hypothesis can be ruled out.

I'm setting up a second-moment argument over primes between x^ε and x^{1/2−ε}, counting how many prime divisors each m² − 2 has in that range, since the variance should stay small enough to show most m have some such divisor.

I'm now estimating a Turán–Kubilius style variance bound for the count of primes in the range (x^ε, x^{0.49}] dividing m²−2, where the mean is about log(0.49/ε) and the variance is of the same size, so the number of m with no such prime is small as ε shrinks. The delicate input is Mertens-type asymptotics for the sum over primes of ρ(p)/p, which would need L(1,χ) ≠ 0 for the quadratic character, a Dirichlet-level fact.

I'm assuming no solutions exist in this family, so the peak set G would have density one half, and I'm now bounding the weight of m ≤ x in G by comparing the sum of log ℓ_m against the upper limit on its size.

I'm bounding the sum of log k_m over G up to x by O(x), which means only o(x) elements of G can have a cofactor k_m larger than x^ε.

I'm checking the elementary argument: if no solutions exist, the set G would have density one half and nearly every m in it would have a cofactor at most x^ε. A second-moment count over primes in (x^ε, x^0.49] then shows that few m avoid such divisors, which would contradict that assumption. I still need to verify the definition of G and the claim that it contains no two consecutive integers.

I'm defining the set G of m where P(m²−2) exceeds m+1, and noting that for those m the pattern holds exactly when m is not a peak. Assuming only finitely many solutions, every large m in G must be a peak, but two consecutive integers can't both be peaks, so G can't contain adjacent values.

I'm bounding the count of m ≤ x for which m²−2 has a prime divisor p in a given range, using the Chebyshev-style sum over primes and the local root counts of m² ≡ 2 mod p^j.

I'm bounding the contribution of primes up to x to the sum of log(m²−2), using that the number of square roots of 2 modulo each odd prime power is at most 2, and summing the resulting terms over p and its higher powers.

I'm bounding the contribution of primes up to x to the sum of log(m²−2), using that F(m) has at most two roots mod each odd prime power. That reduces the sum to x times a sum over primes of ρ(p) log p / p, plus an O(x) error. Since ρ(p) = 1 + (2/p), the Legendre-symbol part should be bounded by a constant via the nonvanishing of L(1,χ) for the character mod 8.

I'm weighing whether a character-free route exists for bounding the sum over primes of ρ(p) log p / p, since the trivial bound ρ ≤ 2 is too weak. I'm considering whether the Mertens-type estimate for primes in residue classes mod 8 could supply the needed sharp bound.

I'm summing the logs of the large prime factors of m²−2 over m ≤ x, which should give roughly x log x, and from that I get a lower bound on how much of that mass sits in a single prime ℓ_m above x. Since m²−2 is below x², each such m has at most one prime factor that large, so the sum of log ℓ_m is still about x log x. Now I need to check whether P(m²−2) > m+1 holds for those m.

I'm now checking that G_x, the m ≤ x with P(m²−2) > x, is contained in G, and that m+1 can't be the large prime factor. Next I'm bounding the weighted sum of log ℓ_m over G_x, using ℓ_m ≤ x²/k_m to turn it into a bound on the sum of log k_m.

I'm bounding the count of m ≤ x for which m²−2 has no prime factor in the range (x^ε, x], which is the upper bound I still need to close the argument.

I'm now setting up a second-moment count over primes in the range between x^ε and x^{1/3} that split in the quadratic field, so that the number of prime divisors each m²−2 has in that range can be bounded on average. The first moment gives a mean of about xμ, and the second moment needs to be controlled so that few m end up with no such divisor.

I'm bounding the number of m up to x where m²−2 has no divisor in the middle range, using a second-moment count over those primes. The variance comes out small, so the count of such m is at most about x/μ plus a lower-order error, and I need μ to exceed 2 with some room to spare, say μ ≥ 3, to get the contradiction.

I'm pinning down the Mertens-type estimate for primes in the residue classes ±1 mod 8, which follows from the sum of log p/p by partial summation. That gives the mean μ as log(1/(3ε)) up to a small error, and with ε = 1/100 it comes out to about 3.5, comfortably above 2.

The estimate gives roughly 0.286x for the m with no such divisor, below the x/2 needed for a contradiction. Even so, the argument still relies on Mertens-type bounds for primes in the progression ±1 mod 8, so I'm asking whether a different polynomial could avoid that character input altogether.

I'm settling on a Dirichlet-style bound for the character sum Σ χ(p) log p / p, which would give the needed log y + O(1) estimate for ρ(p) and make the second-moment step work.

I'm checking the Dirichlet-series step: with L(1,χ) nonzero, the weighted sum of χ(d)Λ(d)/d over d ≤ y should be bounded, and for the character mod 8 the value 1 − 1/3 − 1/5 + 1/7 − ... looks positive, so that nonvanishing should hold.

I'm doubting the argument now, since an elementary proof here would be surprising given that Balog needed sieve methods. Rechecking the logic, I'm working through how P(n), P(n+1), and P(n+2) relate when n = m²−2, where P(n+1) is the larger of P(m−1) and P(m+1).

I'm checking the argument's final step: if m and m+1 both lie in G for large m, each would have to be a peak, which is impossible for adjacent integers. So G can contain only finitely many adjacent pairs, and the count of such m stays controlled.

I'm checking that the bound |G ∩ [1,x]| ≤ x/2 + m0 holds, and that every m in G_x really gives P(m²−2) > m+1 because the large prime ℓ can't equal m+1. Then I'm wondering whether the density of G should really be at least 1/2, since that seems suspiciously strong.

I'm checking whether the density of G should be about log 2 ≈ 0.69, which fits the heuristic that m² − 2 behaves like a random integer for large prime factors. That would be consistent with the bound I'm using, since G_x is at least half of the m up to x.

I'm bounding the sum of log cofactors over G_x, since the lower bound on the large-prime logs and the upper bound on |G_x| together force it to be O(x). That means only a small fraction of those m can have a cofactor above x^ε.

I'm now applying a second-moment bound to the count of m ≤ x whose m²−2 has no prime factor in the middle range, and I'm aiming for an upper bound of the form (x/μ + o(x)) that I can compare against the lower bound I just derived.

I'm now pinning down the constant: I need the sum over primes in that range congruent to ±1 mod 8 to be at least about 1.25, so that the bound on the count comes out below x/2. Choosing ε = 1/100 gives a lower bound of (1/2)log(33.3), which is roughly 1.75, so the margin is comfortable.

I'm now working through the second-moment computation: counting m up to x divisible by pq via CRT, where each pair of distinct primes contributes an error that stays small in total. The first moment of the count of prime divisors in the middle range comes out to about xμ.

I'm expanding the second-moment sum of squared deviations, using the CRT count for pairs of distinct primes, and collecting the main terms into xμ + xμ² with only an O(x^{2/3}) error. Once I subtract the mean terms, the squared deviation comes out to about xμ + O(x^{2/3}), and I'm about to divide that by μ² to bound the count of m with no such divisor.

I'm now checking the Chebyshev-type sum over all primes up to x, splitting off the prime power terms. Primes above x can appear at most once per m and only to the first power, so their total contribution should equal the sum of logs of the large prime factors over the m in G_x.

Now I'm bounding the contribution of the primes p ≤ x with (2/p) = 1, splitting off the p = 2 and higher-power terms and summing the resulting weighted counts.

I'm bounding the sum of log cofactors over the large-prime set by combining Chebyshev's estimate with the Mertens-type bound on primes in the ±1 mod 8 classes, which gives a total of order x log x.

I'm checking the final constant: the sum of log ℓ over the large prime factors is at least x log x minus a linear error. I'm also sanity-checking the result against numerics, since a positive density of such triples seems plausible, unlike Balog's family where the middle term has to be very smooth.

I'm weighing whether a simpler route exists: instead of the second-moment argument, could a sharper Chebyshev-style count break the tie between the density bound and the peak constraint? I'm looking at whether tightening the estimate on m ≤ x near the boundary avoids needing Turán–Kubilius at all.

Still tightening the tie-break: rather than a contradiction argument, I'm considering a direct count where the cofactors of m²−2 are bounded below on average, so that enough of them have a mid-sized factor.

I'm bounding the count of m in G_x with a large prime factor in the middle range, and working out that the lower density of G comes out above one half whenever μ exceeds 2.

Now I'm checking that the density works out: with ε = 1/100 and μ = 3.5, the lower density of the set comes to about 0.501, just above one half. So the peak-free cases must be infinite. I'm also sanity-checking small cases by hand, starting with m = 3 and m = 4, since the claim seems too strong to have gone unnoticed.

I'm running through small cases by hand to sanity-check the claim: m = 4 and m = 6 give decreasing triples, while m = 5, 7, 10 and 11 do not. Even with small m, there are plenty of examples, which fits the suspicion that this family is more common than the Balog-style one.

I'm noting that the family looks quite common, with a rough guess of around 40% of the m values, which is much higher than the 16% overall pattern rate. The plan is to combine a Chebyshev-style bound, a pigeonhole argument on adjacent peaks, and a second-moment estimate. I also want to confirm that using the threshold x instead of m+1 doesn't break the non-adjacency step, and that the pattern holds exactly when the middle value isn't a peak.

I'm checking whether the Mertens-type estimate for primes in the ±1 mod 8 classes is really needed in both directions, and whether a different polynomial choice could make the argument more elementary.

I'm weighing a different choice of polynomial: n+2 = 2m² or n+2 = 3m² either leave n or n+1 irreducible, so only n = m²−2 gives a natural factorization. I'm also considering a general parametrization with discriminant 17, but it loses the adjacency pigeonhole that makes the m² family work, so I'll keep x²−2 and the character mod 8.

I'm asking whether the upper bound on the weighted prime sum, Σ ρ(p) log p / p ≤ log x + O(1), could be obtained without the Mertens-type estimate in the ±1 mod 8 classes, perhaps directly from the size of log|m² − 2| over the range. The standard route goes through L(1,χ) ≠ 0, and I'm checking whether a more elementary substitute exists.

I'm stating the Mertens-type lemma for primes in the classes ±1 mod 8, which sums log p/p to about ½ log y. I'm noting that this is the standard arithmetic-progression version from elementary proofs of Dirichlet's theorem, where each admissible class contributes an equal share of log y over φ(8) = 4.

I'm now checking the count of m with p^j dividing m²−2 for odd primes p with (2/p)=1, which should be at most two residue classes per power by Hensel's lemma. Then I'll work out the bound for the number of such m up to x.

Now I'm bounding the small-prime contribution: the prime 2 adds at most about (x/2)log 2, and each odd prime p ≡ ±1 mod 8 contributes at most a multiple of x·(log p)/p for each power p^j that divides m² − 2.

I'm bounding the small-prime terms as a whole, which comes out to x log x + O(x), and noting that at most one prime factor of m²−2 can exceed x. Next I'm turning the prime-sum estimate for primes ≡ ±1 mod 8 into a bound on μ via partial summation, starting from A(t) = ½ log t + R(t) with |R| bounded.

I'm working out the partial summation for the weighted prime sum over the classes ±1 mod 8, splitting the integral at y1 = x^ε and y2 = x^{1/3}. The boundary terms vanish up to an error of order 1/(ε log x), which leaves μ approaching log(1/(3ε)). Taking ε = 1/100 gives a limiting value of about 3.5, comfortably above 2.

I'm tightening up the final step: I set ε = 1/100 and need μ ≥ 3, which gives a bounded count of the m with a small cofactor against the density of the peak-free set. Combining the upper bound from the small-cofactor set with the lower bound on the peak-free set leaves x/2 − o(x) ≤ x/3 + o(x), a contradiction for large x.

I'm setting up a direct counting argument: I want to show that the good m up to x make up more than half of the range, by bounding the sum of log ℓ_m over those m and comparing it against x log x. For m that have a prime factor between x^ε and x^{1/3}, the cofactor is forced to be smaller than x^{2−ε}, which helps the count.

I'm bounding the count of m ≤ x with f(m) = 0 by about x/3, then combining that with the weighted log-sum to get a lower bound of roughly 0.5005x on the size of G. Next I'm setting up Claim B, splitting the elements of G into peaks and non-peaks, with the non-peaks giving the solutions.

I'm tallying the peaks: no two adjacent, so at most about half the range, which leaves at least roughly 0.0005x good values of m up to x. That gives a positive count of such m, and I'm checking whether the Chebyshev lower bound still holds before trusting the result.

Now I'm questioning whether the Chebyshev-based counting really holds, since Erdős and Pomerance flagged that a simple proof might be overlooked. I'm also wondering why Balog needed a sieve at all if these bounds suffice, so I'm going back through the argument step by step for any gap.

I'm double-checking the elementary argument for the reversed pattern, starting with whether P(m²−1) stays at or below m+1 and whether P(m²−2) can exceed m+1 for the chosen m. Then I'm checking the small-prime counting: the Chebyshev-style bound that primes up to roughly x contribute only about x log x overall, which is the standard fact that would make the whole approach go through.

I'm re-checking the bound on the cofactor: if p ≤ x^{1/3} divides m²−2 and is not the largest prime factor, then the largest prime ℓ_m is at most (m²−2)/p, which is below x^{2−ε}. That lets me split the log-sum over m into those with a small-prime factor and those without, and bound it by (2−ε) log x times the count plus ε log x times the count of m with no such factor.

I'm checking the counting bound once more against the peak argument, and the logic holds: the large-prime cofactor stays below x^{2−ε} whenever a small prime divides m²−2, so the good set has positive density. I'm also testing the pattern on m = 10, 11, and 12, where m = 12 gives 142, 143, 144 with largest prime factors 71, 13, and 3, a valid instance. Now I'm asking what the true density of such m should be, since the estimate seems to leave room for a sharper answer.

I'm now recalling the Erdős problem statement that P(n) > P(n+1) > P(n+2) has infinitely many solutions, which Balog proved only for about √x values up to x. I'm wondering whether Balog's triple matches the m²−1, m², m²+1 pattern I've been using.

I'm running through small values of m to see whether the pattern P(m²−2) > P(m²−1) > P(m²) actually shows up, checking each one by hand. So far m = 4, 6, 8, 9, and 12 work, while m = 2, 3, 5, 7, 10, and 11 fail.

I'm checking the small cases by hand: m = 14, 15, 16, and 18 all give a largest prime of m²−2 above m, with the neighbouring values supplying the larger side of the inequality, while m = 17 is a peak and fails. So far the pattern holds often enough to look like it has positive density, and I'm now checking the Chebyshev main-term estimate that underlies it.

I'm now writing out the argument as a complete proof, with each lemma stated explicitly. The only analytic input I need is a Mertens-type estimate for primes in the classes ±1 mod 8, since 2 is a quadratic residue mod p exactly when p ≡ ±1 mod 8, and I want to see how much of Dirichlet's theorem that actually requires.

I'm working out how to bound the character sum for the mod 8 character, checking its partial sums over one period to see they stay bounded.

I'm working out a lower bound for the character sum L(1,χ) by grouping its terms into blocks of eight, and each block comes out positive by convexity. The first block gives about 0.61, so the whole sum is at least 0.6 and therefore nonzero.

Now I'm expanding the sum for the mod 8 character, splitting off the Chebyshev-type weighted sum over primes, and the remainder term is still being worked out.

I'm tying the Chebyshev bound ψ(y) = O(y) to the character-weighted sum, so that the prime sum over p ≡ ±1 mod 8 comes out to ½ log y + O(1). That leaves Mathlib to check whether it already has the Chebyshev-type bounds I'd need.

I'm now wondering whether the argument can be streamlined further, and I'm checking whether the lower bound on primes in the ±1 mod 8 classes can be avoided, since the upper and lower bounds both rest on the same Mertens-type estimate.

I'm weighing whether a different tie-breaker could replace the Tao–Kanaoka-style variance step, perhaps by exploiting parity. Even m would give a factor of 2 in m²−2 only half the time, which doesn't obviously shrink the peak density, so I'm checking whether a restricted family could make the peak fraction drop below one half.

I'm now checking whether the saving from using log m instead of log x, combined with the O(x) error terms, is tight enough to give a contradiction, which means pinning down the second-order constants in the prime sums.

I'm weighing whether a first-moment bound on the cofactors could replace the second-moment tie-breaker, since it would hold for about half of all m without needing the finer prime-sum constants. The PNT-level precision I'd need for the constant term is out of reach with elementary tools, so the Tao–Kanaoka-style step still looks like the better route.

I'm weighing whether a first-moment bound can settle it, and it can't on its own: the peak set could still carry up to about (1/3)x log x of the log-weight, so I need a second moment to force a contradiction.

I'm considering whether a second family of m could handle the peak case, since first-moment bounds alone can't rule it out. Using three consecutive values doesn't help beyond the 1/2 density bound, so I'm looking for a structured subset where the peak fraction is provably smaller.

I'm weighing a different triple for the case where m is a peak, one that uses a different quadratic at the same m, but I notice it would not line up with the same Chebyshev density sets, so I'm setting that idea aside for now.

I'm now sketching the final argument and deciding how to present it, with the only analytic input being a Mertens-type estimate for primes in the classes ±1 mod 8. I'm also planning to recheck each quantitative step and look for a hidden flaw before I settle on a confidence level.

I'm bounding the sum of log(m²−2) from below by comparing each term with (m−1)², which gives a product of factorials. Using Stirling-style estimates on log((x−1)!), I'm getting a lower bound of roughly 2x log x − 2x up to a constant.

I'm checking the decomposition of the log sum over prime powers dividing m²−2, splitting primes at x, and noting that x^{1/3} ≤ x so the relevant primes stay within range. I'm then counting solutions: each non-peak m ≥ 3 in the good set gives a distinct n = m²−2, and the non-peak count is at least (1/2+δ)x minus the peak bound.

I'm now tightening the constants: with a cutoff ε = 1/100, the bound on the peak count gives a density of roughly 0.5008, which leaves a small positive margin δ. I'm also checking whether choosing a different ε could widen that margin.

I'm testing a few values of ε to see which gives the largest margin, using μ = log(1/(3ε)) and the formula g(ε) = ε(1 − 2/μ)/(2(2 − ε)). At ε = 0.03 that gives about 0.00129, and I'm about to check ε = 0.02 the same way.

I'm working out the constants for the argument, trying a few values of ε to see which gives the largest margin, and settling on ε around 0.02, which leaves a small positive gap. I'm now planning to check the estimate numerically for m up to a large bound, expecting the fraction with P(m²−2) > m+1 to sit near a fixed value.

I'm planning a quick numerical check: the fraction of m with P(m²−2) > m+1 should land near a fixed value, and the peak fraction near 1/3. I'm also verifying that the weighted sum over the good set stays close to x log x, and the Tao–Kanaoka-style count.

I'm bounding the second moment: the diagonal terms give about μx plus a small error, and the off-diagonal pairs contribute a sum over distinct primes that I still need to control.

I'm bounding the second moment by expanding the sum of squared deviations and keeping the error terms from the prime sums, which leaves a correction of order x^{2/3}. That gives an upper bound on the number of m with f(m)=0 of roughly x/μ, plus a lower-order error.

Now I'm checking the counting details: whether m = 1 causes trouble (it doesn't, since m²−2 = −1 has no prime divisors), and that the count of m up to x is handled with integer x. I'm also confirming the quadratic-residue condition, that 2 is a square mod p exactly when p ≡ ±1 mod 8, which is the supplementary-law fact I need. Then I'm considering how to cite the Mertens-type estimate for primes in those classes mod 8 as an external input.

I'm citing Apostol's Theorem 7.3 for the mod-8 Mertens-type estimate, sketching a self-contained argument for that modulus, and using Chebyshev's bound to control the prime sums.

I'm using a truncation to handle the large prime powers: for p^j ≤ x the contribution is bounded by ψ(x) = O(x), and for larger p^j there are at most two residue classes of m ≤ x to count, so the tail stays controlled without needing a separate Chebyshev bound on π(x).

I'm now working out the Chebyshev-style bound on the prime sums, noting that the count of primes up to x contributes an O(x) term. I'm also planning to state a Mertens-type estimate for primes up to y, with a constant error. Then I want to present the result as a theorem with a density δ of integers m ≤ x where the triple pattern holds, which gives at least δ√X values of n up to X.

I'm sanity-checking the density claim against small cases, starting with x = 20. I'm going through m from 2 to 20 and testing which values give P(m²−2) > 20, since that should be roughly in line with the heuristic density near 0.69 and comfortably above the 1/2 bound.

Checking the sample values, 13 of the 20 values of m² − 2 come out above 20, which is about 0.65. I'm also noting the peak count as the other piece to check.

I'm settling on numerical checks to run: counting how often P(m²−2) exceeds m+1 and how often it is a peak, across growing ranges of m.

I'm planning numerical checks next: the density of m with P(m²−2) above m+1 should come out near 0.69, comfortably above 1/2, and the weighted sum of logs should track x log x up to a linear correction. I also expect the peak fraction near 1/3 and the solution fraction somewhere around 40–50%. I'm about to test the Mertens-type sum over primes congruent to ±1 mod 8 and a Topsøe-style count of m whose square-minus-two has no large prime factors.

I'm spot-checking a few of the listed solutions by hand: for n = 79, 223, 254, and 322, the neighbors n+1 and n+2 have smaller largest prime factors than n, which confirms the pattern.

Checking a few listed solutions by hand, the neighbors of n=194, 34, and 62 all have smaller largest prime factors, so those match the pattern. Now I'm setting up the lemmas I need: a Chebyshev bound on primes and the Mertens-type estimate for primes congruent to ±1 mod 8.

Now I'm checking the reverse of the partial-summation step for primes in the ±1 mod 8 classes: the boundary terms from the Mertens-type estimate leave a loss of order 1/log y1, and the integral piece supplies the main term.

I'm checking the partial-summation estimate for primes in the ±1 mod 8 classes, where the Mertens-type error term gives a loss of about 3C₂/log y₁. Next I'm working out the local counts: the congruence m² ≡ 2 has two solutions modulo each prime power p^j with p in that class, none for odd primes outside it, and four combined solutions for a pair of distinct such primes.

I'm laying out the remaining steps: a second-moment bound to show few values of m have no large prime factors, then a lower bound on the count of m in the good set, and finally the peak-counting argument that turns this into the conclusion.

Now I'm bounding the count of m that are peaks: since no two consecutive m can both be peaks, the peak count is at most about half the integers in the range.

I'm now checking why no two consecutive m can both be in the peak set, and how that bounds the count of m in the good set. With roughly half the integers in range ruled out as peaks, the remaining good m should still leave a positive fraction.

I'm now checking the last pieces of the argument: for m in the good set, the largest prime factor of m²−2 exceeds x, which is at least m+1, so it beats the neighboring values. I'm confirming that the peak count can't interfere here, and that the Step 1 sum over primes above x counts only the first power of each prime.

I'm going back over the argument and noting that the square-minus-two family lines up with the √x count I half-remember from the literature. I'm wondering whether the known construction uses exactly this quadratic family, and I'm not sure I recall it correctly.

I'm noting that Balog's paper on triplets with descending largest prime factors might use a sieve to make P(m²+1) small, but I'm not sure of its method, so I won't claim anything about it. The √X count does line up with what I'd expect from this quadratic family, and I want to check that the write-up still needs an explicit treatment of the remaining steps.

Now I'm working out the last pieces: a Mertens-type estimate for the primes congruent to ±1 mod 8 as the lemma, and a possible fallback if that analytic input looks too heavy. I'm also checking what would need to be formalized and whether the relevant Mathlib results are already available, without assuming they are.

I'm sketching an elementary proof for the modulus-8 lemma: Mertens gives the logarithmic sum over primes, and partial summation with the character χ₈ bounds the tail.

Now I'm checking the character sum χ₈ for the Mertens-type lemma: its partial sums stay bounded, so Σ χ(n)/n converges and has a positive limit, since each grouped term in the series is positive.

I'm working through the Fourier-style step for the modulus-8 lemma: I'm using the partial sums of χ₈ to bound the tail and show the logarithmic sum over primes in the ±1 mod 8 classes is of order one. I'm also checking that the positive-term grouping makes the limit strictly positive, and noting that the indicator for those primes is (1 + χ₈(p))/2.

I'm working through the weakest spots of the argument: the bookkeeping in Step 1 around prime powers and the O(x) terms, and the tie-break margin, which is small but sits in the main term. The delicate part is that the tie-break needs the constant μ to be strictly above 2, which rests on the lower bound for primes in the ±1 mod 8 classes. I'm also setting ε = 1/100 and the cutoff at x^{1/3}, and checking that the error term becomes small enough for μ to stay above 3.4 for large x.

I'm bounding the count Z of large values by x/3.4 plus a lower-order term, which is at most x/3 for large x.
