# t5-sceptique

- Lot : `msgbatch_01WVAqFMQ3z7Etdihiz7tfe1`
- Modèle : `claude-fable-5-2`, effort `high`, max_tokens 128000
- Jetons : entrée 2283, sortie 94021 (dont réflexion 89138)
- Coût : 1.8896 $
- Fin : `end_turn`

---

## Réponse

**Verdict.** The skeptical analysis kills the exponential, "mirror Erdős–Pomerance" and prime-anchored routes, but one family survives: n = t² − 2. For it I believe the argument below is a complete elementary proof (Chebyshev's product method plus a pigeonhole on local maxima). I have not run any code; the checks in §5 should be done before trusting it.

One flag first: the triples here are (t² − 2, t² − 1, t²), not the (m² − 1, m², m² + 1) your dossier attributes to Balog. I suspect Balog's actual triples are the former (centred at m² − 1), which would explain your 1.6 % figure, but I cannot verify this from memory. Please check his paper.

## 1. Idea

- Every failed route needs one of three things: an exponential-size lower bound for P, a smoothness event of density below 1/2, or a comparison that is symmetric under a sign change.
- For n = t² − 2 we have n + 1 = (t − 1)(t + 1) and n + 2 = t². The pattern follows from two typical events:
  - (E1) P(t² − 2) > t + 1;
  - (E2) t is not a strict local maximum of P, i.e. max(P(t−1), P(t+1)) > P(t).
- (E2) fails for at most half of all t, trivially, because local maxima are never adjacent.
- (E1) holds for at least half of all t ≤ x by Chebyshev's argument on ∏(t² − 2). A cofactor argument pushes this strictly above x/2, and pigeonhole finishes.

## 2. Proof, or precise gap

### 2A. Why the natural routes fail (quantified)

**Obstruction 1: exponential families (p^K).** Let f(k) = P(2^k − 1). If there were only finitely many solutions, the triples (2(2^(k−1) − 1), 2^k − 1, 2^k) would force f(k−1) < f(k) for all k ≥ k₀. So for all k₀ ≤ j < l,

  P(2^j − 1) < P(2^l − 1) ≤ max over d | l of Φ_d(2) < 2^(φ(l)+2).

- A proof in this family therefore needs, infinitely often, a pair j < l with P(2^j − 1) ≥ 2^(φ(l)+2).
- Since φ(l) ≥ c·l / log log l, this asks for about j / log log j bits. Stewart's bound gives (1 + o(1))·log₂ j bits.
- The only free case is a Mersenne prime 2^j − 1, which gives n = 2^(j+1) − 2.
- No structural argument can work here. Replace the primitive primes of 2^d − 1 by any increasing sequence of primes q_d ≡ 1 (mod d) with q_d ≤ Φ_d(2). All divisibility, congruence, Zsigmondy and size information is respected, and this model has no solution in the family.

**Obstruction 2: mirroring Erdős–Pomerance.** For n + 1 = b^N, n is the product of Φ_d(b) over d | N, and n + 2 is the product over d | 2N with d ∤ N.

- For N = 2^k the n-side is "all old levels" and the (n+2)-side is "one new level". That is why first-exceedance gives the increasing pattern.
- For odd N the two sides are exchanged by b ↦ −b, since Φ_2d(b) = ±Φ_d(−b). First-exceedance then has three outcomes (descending, ascending, valley) and nothing excludes the valley.
- The smallest case N = 3 needs P(m² − m + 1) < P(m) < P(m² + m + 1). This requires a quadratic value of size m² to be m-smooth, which has density about 1 − log 2 ≈ 0.31. Chebyshev-type methods only produce large prime factors, never smooth values.
- The family (m² − 1, m², m² + 1) has the same defect: it needs P(m² + 1) < P(m).

**Obstruction 3: prime anchors.** A descent is free: for primes r < q and c in [1, r) with qc ≡ −1 (mod r), n = qc has P(n) = q > P(n+1), because (n+1)/r < q. The third inequality is a coin flip.

- For fixed r, pigeonhole over n + 1 = ar with a < r needs #{a : P(ar − 1) > r} > #{a : P(ar + 1) > r}.
- These two counts are exchanged by the ±1 symmetry. Heuristically the two required densities are log 2 and 1 − log 2, summing to exactly 1.
- The same happens at every scale a < r^θ: log(1+θ) + ρ(1+θ) = 1.

**Common principle.** A pigeonhole proof needs two events, each provably of density at least 1/2, with a provable surplus. Only one-sided "has a large prime factor" events qualify.

### 2B. The surviving route: n = t² − 2

**Notation.** Let x ≥ 10 be an integer, f(t) = t² − 2, I = {2, …, x}, and G = {t ∈ I : f(t) has a prime factor > x}. Since f(t) < x², for t ∈ G that prime q(t) is unique and simple. Put c(t) = f(t)/q(t) < x. Let s(x) be the number of t in [3, x−1] for which n = t² − 2 satisfies P(n) > P(n+1) > P(n+2).

**L1 (triple).** If t ∈ G, 3 ≤ t ≤ x − 1, and t is not a strict local maximum of P, then n = t² − 2 is a solution.

*Proof.* P(n) ≥ q(t) > x ≥ t + 1 ≥ max(P(t−1), P(t+1)) = P(n+1). Since P(t) ≠ P(t±1) by coprimality, "not a local maximum" gives P(n+1) > P(t) = P(n+2). ∎

**L2 (pigeonhole).** Strict local maxima are never adjacent, so [3, x−1] contains at most (x−2)/2 of them. Hence s(x) ≥ |G| − x/2 − 1.

**L3 (Chebyshev budget).** There is an absolute constant C₁ with Σ over t ∈ G of log q(t) ≥ x·log x − C₁x. Consequently |G| ≥ x/2 − C₁x/(2 log x).

*Proof.*
- Lower bound for the total: log f(t) ≥ 2 log t − 4/t², so Σ over t ∈ I of log f(t) ≥ 2 log(x!) − 7 ≥ 2x log x − 2x − 7.
- Primes p ≤ x contribute Σ_p log p · Σ_k N(p^k), where N(p^k) = #{t ∈ I : p^k | f(t)}.
  - p = 2: f(t) is even iff t is even, and then f(t) ≡ 2 (mod 4). The contribution is at most (x/2 + 1)·log 2.
  - p ≡ ±3 (mod 8): no contribution, since 2 is a non-residue.
  - p ≡ ±1 (mod 8): t² ≡ 2 has exactly 2 roots mod p^k, so N(p^k) ≤ 2(x/p^k + 1), and only k ≤ 2 log x / log p matter.
- Summing, the small-prime part is at most 2x·Σ over p ≤ x, p ≡ ±1 (8) of (log p)/p, plus O(x) + 4π(x)·log x.
- By Mertens in progressions the sum is ½ log x + O(1), and π(x) log x = O(x) by Chebyshev. So the small-prime part is at most x log x + O(x).
- Subtracting gives the first claim. The second follows from log q(t) < 2 log x. ∎

**L4 (cofactors are not bounded).** For every j there is M = M(j) such that for x ≥ M, all but at most x/8 + M of the t ∈ I have f(t) divisible by j distinct primes in [7, M].

*Proof.*
- Σ 1/p diverges over p ≡ ±1 (mod 8). Choose disjoint finite sets 𝒫₁, …, 𝒫_j of such primes with ∏ over p ∈ 𝒫ᵢ of (1 − 2/p) ≤ 1/(8j). Let M be the product of all these primes.
- By CRT, the number of residues t mod M with no p ∈ 𝒫ᵢ dividing f(t) is M·∏ over 𝒫ᵢ of (1 − 2/p) ≤ M/(8j).
- A union bound over i gives at most M/8 bad residues, hence at most x/8 + M bad t in I. ∎

**L5 (strictly more than half).** For x large, |G| ≥ x/2 + x/log x.

*Proof.*
- Upper bound: Σ_G log c(t) = Σ_G log f(t) − Σ_G log q(t) ≤ 2|G|·log x − x log x + C₁x, by L3.
- Lower bound: fix j with j·log 7 ≥ 4(C₁ + 2). For good t ∈ G (in the sense of L4, with x ≥ M), the j primes are ≤ x < q(t), so they divide c(t) and c(t) ≥ 7^j.
- By L3 and L4, Σ_G log c(t) ≥ j·log 7·(|G| − x/8 − M) ≥ j·log 7·x/4 ≥ (C₁ + 2)x for large x.
- Comparing: 2|G|·log x ≥ x log x + 2x. ∎

**Theorem.** For all large x, s(x) ≥ x/log x − 1. In particular P(n) > P(n+1) > P(n+2) for infinitely many n = t² − 2, with at least about √X / log X solutions up to X.

*Proof.* L2 and L5. ∎

The order of constants is: C₁ (absolute), then j, then M, then x₀. There is no circularity, but x₀ is astronomically large in this version.

**Variant (sketch, constants not checked carefully).** Replace L4 by a second-moment bound for g(t) = Σ of log p over p ≤ x^(1/3) dividing f(t). The mean is about log y and the mean square about (3/2)·log² y, with y = x^(1/3). Cauchy–Schwarz gives Σ_G g ≥ (1 − √(3/4) − o(1))·x·log y. This yields |G| ≥ (1/2 + δ)x with δ ≈ 0.02, hence a positive proportion of t and at least c·√X solutions, with a reasonable x₀.

## 3. External results used

1. **Chebyshev's upper bound**: π(x) ≤ C·x / log x.
2. **Elementary Stirling**: log(x!) ≥ x log x − x.
3. **Mertens' theorem in arithmetic progressions** (Apostol, *Introduction to Analytic Number Theory*, Thm 7.3): for gcd(h, k) = 1, the sum of (log p)/p over p ≤ x with p ≡ h (mod k) equals (1/φ(k))·log x + O(1). Used for k = 8, h = ±1. It also gives the divergence of Σ 1/p over these classes. For this modulus it only needs L(1, χ₈) ≠ 0, which is immediate from the series.
4. **Second supplementary law**: 2 is a square mod an odd prime p iff p ≡ ±1 (mod 8).
5. **Square roots mod prime powers**: a unit that is a square mod an odd p has exactly two square roots mod p^k.
6. **Chinese remainder theorem.**
7. Only for §2A: **Stewart (Acta Math. 2013)**, P(2^n − 1) > n·exp(log n / (104 log log n)) for large n. This is quoted from memory and is not used in the proof.

No sieve, no Bombieri–Vinogradov, no Maynard–Tao.

## 4. Weakest step and confidence

- **Weakest step: L3.** The error must be x log x + O(x) with an absolute constant, because L5 has only O(x) of room. This rests on the O(1) in Mertens-in-progressions and on the prime-power bookkeeping (4π(x)·log x = O(x)). I rechecked it and believe it is right, but it is the place to audit.
- **Formalization cost.** Item 3 is likely the main cost. I am not sure a Mertens-in-progressions statement is available in Mathlib.
- **Confidence the argument is correct:** about 85 %.
- **Confidence that it is new relative to Balog:** low. It may be an elementary version of his proof.

## 5. Numerical checks

1. **Family frequency.** For t ≤ 10⁵, test P(t²−2) > max(P(t−1), P(t+1)) > P(t). I expect roughly 45–55 %. By hand for t ≤ 20 the solutions are t = 4, 6, 8, 9, 12, 14, 15, 16, 18, 20, i.e. n = 14, 34, 62, 79, 142, 194, 223, 254, 322, 398.
2. **L5.** Compute |G(x)|/x for x = 10³, …, 10⁶. It must exceed 1/2; the heuristic value is log 2 ≈ 0.693.
3. **L3.** Check that (Σ_G log q(t)) / (x log x) tends to 1, and that Σ over p ≤ x, p ≡ ±1 (8) of (log p)/p minus ½ log x stays bounded. This also estimates C₁.
4. **L4/L5 mechanism.** The average of log c(t) over G should grow like a constant times log x (heuristically about 0.56·log x), not stay bounded.
5. **L2.** The frequency of strict local maxima of P should be about 0.336, matching your data.
6. **Obstruction 3.** For primes r, compare D₋(r) = #{a < r : P(ar−1) > r} with D₊(r) = #{a < r : P(ar+1) > r}. Both should be about 0.69·r with no systematic sign.
7. **Obstruction 2.** For x_k = b^(3^k), record which side first exceeds P(b). All three outcomes should occur with positive frequency.

---

## Réflexion renvoyée par l'API (résumé, non vérifié)

> Résumé de la réflexion du modèle, produit par l'API : ce n'est pas la réflexion complète, et rien n'y est vérifié. Ne rien en citer sans l'avoir testé (`scripts/`).

I'm going to give this a careful, honest skeptical look, and I'm wondering whether there's an elementary proof after all. The idea is to use the pattern where n+1 is a power of a prime, since n factors into a product of terms and n+2 becomes a Fermat-like expression, and I'll check whether the least such exponent fits.

I'm testing the Erdős–Pomerance-style construction where n+1 is a prime power, and noting that the largest prime factors of n and n+1 stay below that prime while n+2 pushes above it, so the ordering holds. Then I'm considering a decreasing version, with a least-exponent or extremal argument, and looking at whether the largest prime factor of 2^k − 1 can keep dropping from one k to the next.

I'm checking whether f(k) = P(2^k − 1) can be shown to drop somewhere, since the gcd facts rule out equal neighbors and force eventual increase. Then I'd need some k < l with f(k) > f(l), and I'm trying to get that from the order of 2 modulo the largest prime factor.

I'm checking the claim that f(k) = P(2^k − 1) must strictly increase from some point on, since equal neighbors are ruled out by coprimality. If so, I'd need some large k and a later l with f(l) below f(k), and I'm considering whether the powers of 2 could supply that.

I'm now trying to bound the largest prime factor of 2^(2^j − 1) − 1, since the Fermat-number factors only reach about 2^(2^(j−1)), and that gap is where a descent would have to come from. Checking that would mean a result about primes of that size, which I don't have.

I'm now trying to bound the largest prime factor of 2^k − 1 under the monotonicity assumption, by choosing some l with φ(l) very small relative to l, so that every earlier value P(2^k − 1) would have to stay below roughly 2^(φ(l)+1).

I'm weighing whether counting the primitive parts of 2^k − 1 over a range of k could force a prime above the bound, since each prime only divides those terms whose index is a multiple of its order of 2.

I'm working through the bound on the primitive parts of 2^k − 1: each prime has a single order, so the primitive factors for different k don't overlap, and a prime q with order k can only divide terms whose index is a multiple of k. I'm also noting the exponent issue, since a prime could appear to a higher power, though any such power still stays below 2^k. Counting the primes ≡ 1 mod k up to the bound gives roughly Y/k candidates per k, and I'm trying to see whether summing the logs over all k can force one prime above the threshold.

I'm checking the claim that the bound on the largest prime factor of 2^k − 1 can't be pushed down by elementary means. Counting prime factors over a range of k gives no contradiction, since the product of candidate primes is far larger than the product of the cyclotomic values. So I'd need known results on that largest prime factor, and the elementary route doesn't close the gap.

I'm considering the Erdős–Pomerance pattern for the opposite ordering: I want n+2 to be smooth while n+1 stays medium and n is large, a mirror of the earlier trick. I'll check whether that shape can be forced.

I'm checking whether the mirror image of the Erdős–Pomerance pattern works: if the increasing case holds for the negated values, reflecting over all integers would turn the increasing pattern into a decreasing one. The main difficulty is that the obvious candidate, with n+2 = p^{2^m}+1 smooth, isn't workable for large m.

I'm looking at whether the asymmetry of the Erdős–Pomerance trick can be reversed: p^{2^m}−1 splits into factors but p^{2^m}+1 does not. For a decreasing pattern I'd want n+1 to be some x where x+1 breaks into smooth pieces and x−1 keeps a large prime, so I'm testing x = p^{3^m}, where p^{3^m}+1 factors into cyclotomic-style pieces.

I'm working out a case split on the exponent: take the least m where either P(p^{3^m} − 1) or P(p^{3^m} + 1) exceeds p, and the answer depends on which side breaks first. So I need to control when the factor Φ_{2·3^j}(p) in the plus side gets a prime above p.

I'm now looking at the symmetry between p and -p: the question becomes which of the two cyclotomic-style values, Φ_{3^j}(p) or Φ_{3^j}(-p), first gets a prime factor above p. For j = 1 that means comparing p²+p+1 against p²−p+1, and I'm checking whether the first can be forced above p while the second stays below it.

I'm generalizing the construction: let n+1 be a cube x³, so n = (x−1)·g(x) and n+2 = (x+1)·g(x−1), with g(t) = t² + t + 1. The ordering then depends on comparing the largest primes of x±1 and of these quadratic values against P(x), which again runs into polynomial-size prime comparisons I can't settle elementarily.

I'm now asking whether the pattern can be forced by a contradiction in the other direction: if the sequence P(n) had no two consecutive descents past some point, that would rule out the descent pattern. To test that, I'd look at the descents at primes, where P(q) = q is followed by P(q+1), and see whether requiring P(q+1) < P(q+2) for all large primes q leads to a contradiction.

I'm now looking for a prime q where P(q+1) exceeds P(q+2), since that would break the no-two-descents pattern. Hitting q+2 as a smooth number with q prime isn't something I can guarantee, and Dirichlet-style arguments give primes without any control over the prime factors of the neighbors, so this route doesn't close either. I'm considering a different construction that might reach the pattern directly.

I'm considering whether Dirichlet's theorem can be used more cleverly, perhaps with quantitative results on primes in arithmetic progressions for a fixed modulus. Writing n as 6r+1 splits n+1 and n+2 into a factor of 2 times 3r+1 and a factor of 3 times 2r+1, so the question becomes whether 6r+1 can be prime while P(3r+1) exceeds P(2r+1).

I'm considering a counting route: if every large prime q had P(q+1) < P(q+2), that would have to hold across all primes, which seems hard to rule out by counting alone.

I'm now thinking the sum of log P(q+1) against log P(q+2) over primes would need Bombieri–Vinogradov-type control, which is beyond elementary methods. I'm considering instead a structural route that avoids primes: if there were no two consecutive descents past some point, each known descent would force the next step to be an ascent. I'd like to build a chain of several such steps to see whether it closes into a contradiction.

I'm working out a structural consequence: if the sequence had no two consecutive descents past some point, every descent would have to be flanked by ascents on both sides. Some integers give a known descent for free, such as a prime n followed by n+1, or an n where n+1 is a small smooth number, so those spots would have to be surrounded by ascents.

I'm now testing whether the descents can be controlled through Størmer-type results: for a y-smooth N, the number N−1 almost always has a large prime factor, so P(N−1) > P(N) holds for all large such N. That would force the neighboring steps to be ascents, which I'd like to check against the rest of the structure.

I'm looking at whether a smooth N can force a descent pattern, i.e. P(N-2) > P(N-1) > P(N), and I'm noting that the Erdős–Pomerance chain x_k = p^{2^k} might give a recursive handle through the identity x_k − 1 = (x_{k-1} − 1)(x_{k-1} + 1).

I'm noticing the recursion from the Erdős–Pomerance chain: the largest prime of x_k − 1 is the larger of the largest primes of x_{k−1} − 1 and x_{k−1} + 1, so it can only stay the same or grow. I want a version where the pattern goes the other way, with the factor near p on one side larger and the other side smaller, so I'm considering n+1 as a general x with P(x) = p instead of a pure prime power.

I'm setting up a chain where each step cubes the base, so the two sides split into new quadratic factors, and I'm tracking how the largest primes of those factors grow. Since both sides only ever increase and start from y−1 and y+1, the question is which side first passes p.

I'm testing a negative version of the chain, since x and -x give the same prime factors, so the pattern could be read off in either order. For each base y > 1, I'd track the first index where the chain's largest-prime value on one side exceeds p and compare it with the first index for the other side.

I'm seeing that the chain x_k = y^{3^k} gives a pattern: if the first index where the left-side largest prime exceeds p comes before the right-side one, the three consecutive integers show a decreasing run. Since y can be any integer, I'd need to show infinitely many y where that ordering holds. Picking k = 0 just restates the original problem, so that doesn't help.

I'm now trying to break the symmetry: if I pick a prime y = q, the two sides of the chain come out with equal odds of pulling ahead, so I'd need some way to force the left side, like making the right-hand factor P(y²−y+1) provably smooth.

I'm trying Pell-equation solutions next: writing n+1 as a multiple of D times a square, with n+2 as a perfect square, so that the factors of consecutive integers are tied to a recurring family of solutions.

I'm checking whether the Lucas-sequence structure helps, since it generalizes the 2^k - 1 family. I'm now looking at the constraint that would follow for n = 2^k - 2, where P(2^{k-1} - 1) < P(2^k - 1) would have to hold for every large k, and I'm wondering whether that monotonicity can be turned into a contradiction.

I'm checking what the no-pattern assumption forces for the family b^k − 2. If no decreasing run occurs there, then P(b^k − 2) has to stay below P(b^k − 1) for all large k, and taking b = 2 would make the sequence of largest primes of 2^k − 1 strictly increasing.

I'm testing whether the eventual monotonicity of P(2^k - 1) can be turned into a contradiction by elementary means. Splitting 2^{2m} - 1 into (2^m - 1)(2^m + 1) forces P(2^m + 1) to exceed everything in the run below 2m, and I'm following where that constraint leads.

I'm reworking the bound from the Lucas-style family: with f(l) = P(2^l − 1), the factorization of 2^{3t}+1 gives a cyclotomic factor that must dominate, so f(6t−1) stays below about 2^{2t}. Combining these bounds over all smaller exponents, I'd need to find some l where the largest prime factor of 2^l − 1 is forced above 2^{εl} to get a contradiction.

I'm checking whether the strict increase of f(l) = P(2^l − 1) can do more work: each value is a prime whose multiplicative order of 2 divides l, so I'm tracking the order d of that prime and how it relates to the next index.

I'm working through why the argument forces every large l to have its largest prime factor of 2^l − 1 be a primitive prime divisor, since any shorter order would let that prime's value appear earlier in the sequence and break the strict increase.

I'm checking whether P(Φ_l(2)) can come out smaller than P(Φ_d(2)) for some proper divisor d of l, and I'm noting that the degree comparison φ(d) ≤ φ(l) doesn't settle the question on its own.

I'm working through the symmetry between the two sides for odd d, where Φ_{2d}(2) equals Φ_d(-2), so the question becomes whether P(2^d - 1) can beat P(2^d + 1) for infinitely many odd d. Taking N = 2^d, that amounts to asking whether P(N-1) > P(N+1), which is exactly the kind of comparison I can't settle elementarily.

I'm seeing that the no-pattern assumption gives a reduction: it would force P(2^m + 1) to exceed P(2^m - 1) for every large m, so a contradiction would follow from infinitely many m where the reverse holds. That is still a coin-flip comparison between exponential-size numbers, and using the same constraint with m = 2j only gives a chain of inequalities, not a contradiction.

I'm noting that the same no-pattern constraint for the base-3 family gives P(3^k − 2) < P(3^k − 1), and that the b = 4 case just reduces to the same statement as b = 2. Other shifts, like n+1 = b^k or n = b^k, turn out to be trivially satisfied, so they add nothing new.

I'm now looking at what happens when n+1 is q times a small factor s, so that n+2 is a prime-smooth number N and n+1 equals N minus one, and I'm checking whether choosing the smooth N can force the ordering of largest primes I'm after.

I'm noting that the standard trick of pushing P(N-2) above P(N-1) by a choice of smooth N runs into the same symmetry, so I'm recalling how Erdős and Pomerance handled the increasing pattern with the p^{2^k} construction, since the analogous decreasing version has no factoring identity to exploit.

I'm trying to find a sequence where each new term's "plus one" factors into the previous terms' "plus one" and "minus one" pieces, so that the minimality of earlier terms caps the prime factors on one side while the chosen term keeps the other side large.

I'm testing a recurrence where x_{k+1} = x_k² − 2, which makes x_{k+1} + 1 factor as (x_k − 1)(x_k + 1). The same step gives x_{k+1} + 2 = x_k², so the prime factors of that new term reduce to those of the previous one.

Checking the triple (m²−2, m²−1, m²) with m = x_k: the largest prime of m²−2 would need to beat the larger of P(m−1) and P(m+1), which in turn must beat P(m).

I'm looking at the recurrence x_{k+1} = x_k² − 2 and how it links the "plus one" and "minus one" factors across steps. The idea is to set up a max-structure so that one inequality forces the next, giving the argument a first-time shape.

I'm now trying to get a decreasing triple out of the same first-time argument, which needs P(x+1) to be composed of older terms while P(x) is the new record. So I'm exploring a chain where N is built from earlier values, with N−1 carrying a larger prime than N.

Now I'm trying a Sylvester-style recurrence, where each new term minus one is built from the earlier terms, so the largest prime of that "minus one" value is drawn from older terms. I'm checking whether this gives the first-time ordering that produces an increasing pattern, as in the Erdős–Pomerance construction.

I'm trying a sequence where each term is built from the previous one, so that the newest term's "plus one" is a product of older values. If the new term's largest prime then beats everything before it, I'd get a descent rather than an ascent, so I'm checking whether such a recurrence can be set up.

I'm looking at a descent built from a new record of the form y_{k+1} + 1 = product of older terms, which gives one strict descent. The harder part is a double descent, where the newest record sits at n, a medium-sized prime sits at n+1, and n+2 is built entirely from older terms, so I'm thinking about how to arrange a two-level record structure for that.

I'm now considering whether a polynomial recurrence x_{k+1} = F(x_k) could produce the double descent, with F(x) + c factoring so that the newest record sits at n, a middle prime at n+1, and n+2 built from older terms.

I'm testing whether a polynomial F with F(x) - 1 as the unknown new piece could give the reverse ordering, since the squaring trick only yields one direction.

I'm now testing whether a negated quadratic like F(x) = -x² could break the pattern, since its "plus one" still factors into the same two pieces, so the old-versus-new split doesn't change.

I'm now looking at whether the same idea could work over other rings, where the factoring might behave differently. I'm also considering linear recurrences like Lucas sequences, where doubling an index splits the term into a product, and Cassini-type identities that relate squares to products of neighbors with a sign of ±1.

I'm noticing that the Fibonacci identities give m² − 1 = F_{n−2}F_{n+2} and m² + 1 = F_{n−1}F_{n+1} when n is even, with m = F_n, so the whole triple (m² − 1, m², m² + 1) splits into Fibonacci factors. I'm checking the odd case next, where the signs swap.

Now I'm checking the Fibonacci version of the same triple, where the factors split by the parity of n. For odd n, the larger prime among the neighboring Fibonacci indices has to beat P(F_n), which should in turn beat the other pair, and I'm weighing how divisibility among Fibonacci indices constrains those prime sizes.

I'm checking the even case next, where n−2, n, and n+2 all share parity, and whether F_n can have a larger prime than its neighbours on both sides.

I'm now checking a second identity, the Cassini-type relation U_n² − U_a² = U_{n+a}U_{n−a} for a Lucas sequence with Q = 1, to see whether it produces three consecutive numbers whose factors are indexed by divisors of each other.

I'm checking the Lucas-sequence version with Q = 1, where U_n² − 1 = U_{n+1}U_{n−1}, and I'm asking whether the "+1" side can also be made to factor. I'm also looking at the V-identity V_n² − D·U_n² = 4Q^n and the relation for Fibonacci numbers with Q = −1, where L_n² − 5F_n² = 4(−1)^n. Next I want to see whether three consecutive integers can be arranged so that all their factors come from a divisibility sequence.

I'm now listing Lucas-type identities that might give three consecutive integers, such as F_{2n} = F_n L_n and the relation L_n² = 5F_n² + 4(−1)^n, and I'm checking whether any of them produce the right factor pattern.

I'm noting that Fibonacci and Lucas identities cover the full window: for m = F_{4k+j}, each of m−1 and m+1 splits into a Fibonacci times a Lucas number, so every triple of consecutive integers has factors drawn from these divisibility sequences. I'm working through the specific case m = 4k+2, where the pair of neighbors is F_{2k}L_{2k+2} and F_{2k+2}L_{2k}.

I'm checking whether the Lucas-type identities for L_{4k} ± 1 can also be written as products of old terms, since that would give another family with the same divisibility structure.

I'm mapping each number in the triple to its primitive-part prime, where the largest prime of F_{2k}L_{2k+2} comes from a divisor of 2k or of 4k+4 that doesn't divide 2k.

I'm now looking at how the cyclotomic factors of the three consecutive numbers are distributed, and noting that the indices 4k, 4k+2 and 4k+4 share no divisibility relations, so the ordering can't be forced that way. I'm considering picking k so that 4k+4 has a large totient, such as when k+1 is prime, to see whether that tilts the top prime in the right direction.

I'm now weighing whether the largest cyclotomic factor of F_{4k+2} can be bounded by a size smaller than P(F_{2k}L_{2k+2}), since a size comparison like that would settle the ordering by itself.

I'm now weighing how big the largest prime factor of 2^m − 1 can be, since the divisor structure of K caps it near 2^{φ(K)}. To beat that for neighbouring exponents, I'd need a lower bound on P(2^m − 1) growing roughly like 2^{m/log log m}, and the best known elementary bound, Schinzel's P ≥ 2m+1, falls far short of that.

I'm bringing in Stewart's 2013 bound, which gives P(2^m − 1) > m·exp(log m / (104 log log m)), and the conditional abc-based bound that would push it to m^{2−ε}. Either way, the lower bound on the largest prime sits at roughly m^{1+o(1)}, well short of the 2^{m/log log m} size needed to beat the cyclotomic upper bound. Next I want to lay out the elementary approaches I'd considered, quantify where each one breaks, and see whether an alternative route offers any real hope.

I'm considering whether a symmetry could force the pattern: if a family of related triples is permuted by some transformation, the ascents and descents might have to balance, so at least one triple of the right shape must appear. I'm also wondering why the two sign patterns come out equally frequent, and whether the reflection n → −n explains that within a finite window.

I'm thinking about whether I can find a family of triples where the three P-values are permuted across all six orders, since that would force at least one descent among them.

I'm now checking whether a symmetry argument could work: if a family of triples realizes all six orderings of three unknown prime-factor values, one of them must be decreasing. I'm also considering a weaker version with two unknowns, where a second triple pairs the same values in swapped positions, so one of the two must descend.

I'm working out a two-unknown version of the symmetry idea: pick large X and Y with smooth multipliers a, b, c, d so that two neighbouring triples swap the roles of X and Y, which would force one of them to descend. The constraints tie X and Y to smooth values s and s', and I'm trying to find smooth numbers that satisfy both equations at once.

I'm now looking at whether the S-unit equations could be solved in a way that keeps the smoothness bound below P(X) and P(Y), so the two triples would have to swap roles and one would descend.

I'm testing whether a two-unknown symmetry could force one of two neighbouring triples to descend. If n = X and n' + 1 = X·X', a nonlinear relation might avoid the degenerate linear case, so I'm weighing that option.

I'm trying a two-triple version of the idea: one triple built from 2^k − 2, 2^k − 1, 2^k, where the descent depends on f(k−1) > f(k), and a second triple arranged so it descends in the opposite case. I'm wondering whether a multiplier on 2^k − 1 and 2^{k−1} − 1 could make the second triple's pattern reverse.

I'm trying a symmetrization idea: if two triples swap the roles of two large unknowns X and Y, one of them must descend. Working it out with the 2^k family, the linear constraints degenerate, so I'm looking at multiplicative factors like 2^{2k−2} − 1 = (2^{k−1} − 1)(2^{k−1} + 1) to see whether nonlinear relations can avoid that.

I'm working toward a cycle argument: if a set of triples each forces a descent exactly when one P-value beats another, and those comparisons form a directed cycle, then assuming no triple descends leads to a contradiction.

I'm noticing that a directed cycle among the comparisons would be enough, since assuming no triple descends would force a contradiction around the loop. In the 2^k family the chain only runs upward, though, because divisibility gives f(k) ≤ f(l) for k dividing l, the wrong direction for closing a cycle. So I'd need some l > k with f(l) < f(k) established independently.

I'm now looking at whether a long-range descent can be forced: the divisibility relations only give f(k) ≤ f(l) for k dividing l, so I'd need a different family to close the cycle. I'm considering the 2^k+1 values and families where n+2 is a small multiple of a power of 2, to see whether they supply the missing edges.

I'm noticing that the same construction works for any odd multiplier c, not just 3: with e_c(k) = P(c·2^k − 1), a no-pattern assumption would force each e_c to increase eventually. That gives a whole family of chains, but none of them yet has a divisibility link running back downward to close a cycle.

I'm now checking whether the pattern holds along the sequence P(c·2^k − 1) for any odd c: under the no-pattern assumption, for large N the values P(2N−1) have to keep increasing, since any descent among them would produce a forbidden triple.

I'm noting that the parity-based relation is just a restatement: for an odd M, a pattern of P((M−1)/2) > P(M) > P((M+1)/2) would be the contradiction I need, which is exactly the same as the original no-pattern claim. So the halving relation alone gives me nothing new. I'm now turning to the cycle idea and looking for some more unusual triples whose inequalities could close a directed loop.

I'm checking whether the chain along the powers of two forces a comparison with 2^k + 1: if the no-pattern assumption holds, then P(2^k + 1) has to exceed P(2^{2k−1} − 1). I'm now looking for another family where 2^k + 1 sits in the middle slot, to see whether that gives a contradiction.

I'm testing whether the family n+1 = c(2^k+1) with n+2 smooth could bound P(n) below g(k), and the natural candidate c = 2^k − 1 just reproduces the earlier 2^{2k} case, so I'm trying a different multiplier.

I'm checking whether the cyclotomic structure helps: for a base b, I'd look at the quantity P(b^k − 1) under the no-pattern assumption, and whether a nearby value like b^k − b could be tied to it the way b^k − 2 is for b = 2.

I'm now trying the Fibonacci version: Lucas-number identities give triples whose members are products of F and L terms, so I can relate H(j) = P(F_j) to the prime factors of Lucas numbers. I'll start writing out the residues of the index m mod 4, beginning with the m = 4k case.

I'm now writing out the Fibonacci-Lucas triples indexed by m mod 4, each built from products of F and L terms, and I'm also noting the Balog-style triples for even and odd n.

I'm setting up the Fibonacci-based triples, and I'm noticing the two parity cases, even and odd n, each give a constraint on H at neighbouring indices. Checking whether a directed cycle can be built from these comparisons, since divisibility only gives the free relations H(a) ≤ H(b) when a divides b.

I'm noting that the Fibonacci values H(n) are distinct for coprime indices, since gcd(F_a, F_b) = F_gcd(a,b) and the prime sets then barely overlap. Next I'm checking the odd case: if H(n) beats both neighbours at distance two, the odd-n triple says it must also beat the ones at distance one, and the even-n triple runs the same test in the other direction.

I'm checking whether the parity structure of the Fibonacci triples gives an immediate contradiction: for even n, H(n) beating its neighbours at distance one would force it past the ones at distance two, and for odd n the reverse, but those are different indices. So I'm looking for a specific n where the two conditions clash, perhaps using divisibility to tie n±2 back to n.

I'm checking whether the constraints on H from the Balog-style Fibonacci triples can be satisfied at all, treating H as any function that respects divisibility monotonicity. I'm trying a strictly increasing H as a test case, where H(n) beats its neighbours on one side but not the other, to see if a consistent assignment exists.

I'm seeing that the increasing model H satisfies all these constraints, since the premises of both the even and odd triples never hold for it. So these Fibonacci families alone can't produce a contradiction, and I'd need some arithmetic input that rules out monotone behaviour.

I'm checking the Fibonacci–Lucas triple at index 4k+2 against the increasing model: writing n as F_{2k}L_{2k+2} puts it near index 4k+4, so P(n) = H(4k+4), with P(n+1) = H(4k+2) and P(n+2) = H(4k) below it. That means the descending pattern actually appears in the monotone model, which would undercut my earlier claim that these families can't give a contradiction. I still need to pin down what P(L_{2k+2}) is, since that's what the argument hinges on.

I'm now sorting out the Fibonacci identity for the 4k+2 case: I want to confirm that F_{4k+2} + 1 factors as F_{2k+2} times L_{2k}, and I'll check it numerically with k = 1 (F_6 = 8, so 8 + 1 = 9).

I'm checking the Fibonacci identity at index 4k+2 for general k, verifying that F_{4k+2} − 1 and F_{4k+2} + 1 factor into products of F and L terms, and then expressing those factors as the values P(n) and P(n+2) in terms of H.

I'm checking the Fibonacci identity at index 4k+2 for the F_{4k+2} triple, and now I'm asking whether a similar triple exists for the 2^k family. If the Fibonacci triples alone can force a cycle, I'd need to first derive monotonicity of H from some of them, and then the 4k+2 triple would produce the descending pattern.

I'm trying to find a base-2 analogue of the Fibonacci identities, using the Lucas sequence with α=2, β=1. Writing 2^m ± 1 in terms of U and V terms looks like it could give the pattern I need.

I'm testing whether the 2^k family has a mirror triple that runs in the opposite index order, since the obvious one (2^k − 2, 2^k − 1, 2^k) has the indices going the wrong way. I'm now looking at the reflected version, (2^k, 2^k+1, 2^k+2), to see whether its factorisation puts the larger index on the leading term.

I'm testing whether the Fibonacci triples can be turned into a contradiction, and I'm now listing the consecutive triples that factor completely into Fibonacci and Lucas terms, starting with the F_m − 1, F_m, F_m + 1 family across the four residues of m mod 4, plus the squared-Fibonacci case.

I'm now looking at the Lucas-side analogue: for the even-index identities, L_{2n} plus or minus 2 splits into a square and a multiple of a square, and I'm checking whether L_{4k} plus or minus 1 gives a similar clean factorisation, testing it on L_4 = 7 and L_8 = 47.

I'm checking the Lucas-side triple at 4k: L_{4k} − 2 = 5F_{2k}², while L_{4k} − 1 factors as L_{6k}/L_{2k}, which brings in a new index of 12k. So these three consecutive values pull in indices 2k, 12k and 8k at once.

I'm now checking the Lucas-side identities at index 4k and 4j+2, splitting L_{2k} ± 1 into products of other Lucas terms where the factorisation allows it.

I'm checking whether the Lucas-side identity L_n² + 5 = L_{n−1}L_{n+1} gives anything useful for the ±1 triples, and it doesn't, since it's not a ±1 relation for odd n. I'll set that aside and move on to testing whether the T1 and T2 families force the pattern I need.

I'm now setting out the notation for the Fibonacci and Lucas values, with the prime-factor maxima H and Λ and the doubling rule for H. Then I'm splitting the first family of triples by m mod 4, starting with the m = 4k case and its three factored terms.

I'm now working through the case split by m mod 4, checking how each of the three consecutive values factors in terms of H and Λ. Under the monotone model, the m = 4k triple comes out increasing, and I'm about to run the same check on the m = 4k+1, 4k+2 and 4k+3 cases.

I'm now comparing the two orientations of the Fibonacci triples: under a monotone-increasing model, the m=4k+1 and m=4k+2 cases come out decreasing, while m=4k and m=4k+3 come out increasing. That suggests the local directions are correlated across the residue classes, which might allow a cycle to form.

I'm now comparing the three consecutive values T1(4k+2) and T1(4k) under the same max-of-prime-factors notation, and I'm shifting the index to k+1 to line up the next family.

I'm now writing out the conditions for when the T1(4k+2) and T1(4k) triples would each show a descending pattern, in terms of the H and Λ maxima at indices near 2k.

I'm now writing out the remaining decreasing-condition checks for the T1(4k+1) and T1(4k+3) triples, and the T2 parity cases, in terms of the maxima x and λ near index 2k, with y_j = H(2j) to collect the six values in one place.

I'm now checking whether the gcds between these Fibonacci and Lucas values stay small, since gcd(F_{2k}, L_{2k+2}) reduces to F_2 or F_4, so they share only a factor of 1 or 3.

I'm now setting up the comparison of the T1(4k+2) triple against its neighbours, checking whether the max-of-prime-factor values A, B and C come out in decreasing order under the monotone model. I'm also starting the matching check for T1(4k+4), with the maxima taken at the nearby indices.

I'm now checking whether an assignment of orders exists that keeps every T1 and T2 triple from decreasing, by setting up the max-of-prime-factor values at the nearby indices as a consistent model.

I'm now checking whether a model exists where the maxima don't follow a monotone pattern, since the pure monotone assumption already forces some of the triples to decrease. The key constraint is that each even-index value is at least its halved-index counterpart, so I'm looking at how the free prime-factor variables for each divisor can be assigned.

I'm now trying a model where the prime-factor maxima depend mainly on the 2-adic valuation of the index, with the odd-part contributions dominating, to see whether that assignment can keep every triple from decreasing.

I'm now working through a concrete model where the prime-factor maxima depend mainly on the power of 2 in each index, with the odd-part contributions sitting within each level. Under that setup, the T1(4k+2) terms all fall into the same top level, so the ordering between them comes down to the small perturbations and I need to check how those break.

I'm testing a model where the prime-factor maxima are driven mainly by the power of 2 in each index, with the odd-part terms sitting within each level. For the T1(4k) triple, the comparison reduces to whether π_{2k+1} exceeds π_{odd(k)} and whether π_{odd(k)} exceeds π_{2k−1}, and since the within-level ordering is increasing, the second inequality fails.

I'm checking the T1(4k+1) and T1(4k+3) triples and the T2 parity cases against the same level model, and each one fails for the same reason: the odd-index value sits above the even-index value it needs to exceed. So the decreasing pattern doesn't survive in this model.

I'm checking whether this model of the prime-factor maxima can be ruled out by elementary means. It would mean, for example, that the primitive part of F_d beats that of L_d for odd d, and I'm now testing the T1(4k+1) triple against that same pattern.

I'm testing whether the model can be refuted elementarily: for 4k+1 chosen highly composite, the algebraic factors of F_{4k+1} could be smaller than the values on the other side of the comparison.

I'm testing whether the model can be ruled out elementarily by choosing 4k+1 with many small odd prime factors, so the algebraic factors of F_{4k+1} get small. The catch is that the prime-factor maxima on the other side would also have to be near F_{2k} in size, which they aren't, so this route doesn't close the gap yet.

Still testing whether a consistent model can avoid every triple, and I'm considering the idea that the right constraints would be the divisibility and size bounds on the primitive parts.

I'm now thinking about the Erdős–Pomerance-style family, where the ordering of the prime-factor maxima is forced by well-ordering, and I'm asking whether a similar forced structure could hold for the decreasing case.

I'm now looking at the Chebyshev-polynomial version of the same idea: T_m(x) ± 1 factor nicely, so T_{2m} − 1 and T_{2m} + 1 split into a square-type piece and a pure square, giving a Pell-style triple.

I'm now expressing the Chebyshev-based triple in Lucas-sequence terms, using U_m for the second-kind polynomials and T_m ≈ V_m/2. I'm defining H(j) as the largest prime factor of U_j, and I'm starting to rewrite the doubling identity for Ũ_{2j} in terms of V.

I'm now reducing the Chebyshev triple to index conditions: for m = 2^k, the decreasing pattern would need the max of primitive parts over divisors of m to exceed the one at 2^{k+2}, which in turn exceeds the one at 2^{k+1}.

I'm checking whether the s_j sequence for powers of 2 can be forced into a decreasing pattern, and I find that the condition max(s_0..s_k) > s_{k+2} > s_{k+1} is avoided by any increasing sequence, so nothing is forced. I'm then considering whether twisted Pell-type variants with a D factor might give a different structure.

I'm now looking at whether the odd-index Chebyshev case gives a different factorization: for odd m, T_m(x) − 1 and T_m(x) + 1 each split as a linear factor times a square, so the triple would be built from (x−1), x, and (x+1) times squares.

I'm now reading the Lehmer-sequence version of the odd-index Chebyshev case, where the factors of T_m ± 1 split into pieces indexed by divisors of m, with the n+2 side picking up the doubled indices.

I'm now reading the next part as a nested construction, where a Chebyshev polynomial of a Chebyshev polynomial gives a combined triple indexed by the power of 2 and the odd part together.

I'm reasoning that the Erdős–Pomerance-style forcing only seems to produce the increasing direction. For the decreasing pattern, the old product would have to sit in the n+2 slot while a fixed prime stays in n+1, which would require the exponents of the form p^{e_k} to grow by odd ratios so that each new term is divisible by the previous one.

I'm checking how the cofactor p^{2e} − p^e + 1 behaves here: it's a new primitive part at level 6e, not one of the old factors. In level terms, p^N − 1 collects the divisors of N, while p^N + 1 collects the levels dividing 2N that don't divide N, so the decreasing condition becomes a comparison between the max over divisors of N and p.

I'm working out which N would make the comparison go the right way: I need every level d dividing 2N with the same 2-adic valuation as 2N to have a small primitive part below p, while some divisor of N has one above p. For odd N, that means checking the values P(Φ_d(−p)) for d dividing N, and I'm trying N = 3 as a first candidate, where P(p²−p+1) has to stay below p while P(p²+p+1) exceeds it.

I'm now checking whether the pair P(m²−m+1) < P(m) < P(m²+m+1) can be forced by a chain argument across consecutive values of m, and I'm asking whether supposing the pattern fails for every m leads to a contradiction.

I'm asking whether there could be infinitely many primes p where p² − p + 1 has all prime factors below p while p² + p + 1 has one above it. I'm thinking about choosing two factors q and r of size around p so that p² − p + 1 is covered by smooth pieces.

I'm now working out how to pick primes p in a residue class modulo a product Q of small primes ≡ 1 mod 3, so that p² − p + 1 is fully covered by Q and stays smooth, with Linnik-type bounds needed to guarantee such p exist.

I'm now looking at whether a prime can be found among the roots of x² − x + 1 modulo Q that falls in the range above the largest prime factor of Q, since that would make the smooth-part condition automatic. The roots come in pairs, and I'm noting that composite m might also work if its largest prime factor beats the factors of m² − m + 1.

I'm settling on the view that there's no simple elementary proof here: the Erdős–Pomerance-style structure only forces the increasing direction, and the decreasing case needs a prime-factor size bound that I can't get from the algebra alone. Balog's sieve-based result is the known route, so my plan is to lay out why the natural shortcuts fail and which lemma would be the most promising to pursue.

Now I'm checking a lemma about the powers of two: if only finitely many decreasing triples existed, then past some bound the largest prime factor of 2^(k−1) − 1 would control 2^k − 2, and I'm looking at how that comparison plays out for the next values of k.

Now I'm working through the consequences of the assumption that only finitely many decreasing triples exist, focusing on powers of two: if the pattern fails beyond some bound, the largest prime factor of 2^k − 1 has to increase strictly with k, and that forces P(2^m + 1) to beat P(2^(2m−1) − 1).

Now I'm checking the bound that follows from the power-of-two chain: for large odd j, the largest prime factor of 2^j − 1 has to stay below about 2^((j+1)/2). I'm also noting that the largest prime factor of 2^l − 1 is at most the largest cyclotomic value Φ_d(2) over the divisors d of l, which gives a concrete comparison to work with.

I'm working out how the cyclotomic value Φ_d(2) relates to 2^φ(d), using the product over divisors written with Möbius exponents, and looking at whether a clean upper bound of the form 2^{φ(d)+1} holds.

I'm bounding the cyclotomic values at 2 by 2^(φ(d)+2), which reduces the question to whether the largest prime factor of 2^j − 1 can stay at least 2 for infinitely many l with j < l.

Now I'm checking whether a long-range descent in the sequence P(2^j − 1) would force a monotonicity failure somewhere between j and l. If f(j) > f(l) for some j < l, there has to be a k in that range where the pattern occurs. So the goal becomes finding one such j for a suitably chosen l with small φ(l)/l, with the bound 2^{φ(l)+2} as the target.

I'm checking the Mersenne-prime case: if 2^j − 1 is prime, then taking l = j+1 (even, so φ(l) is at most half of l) keeps P(2^{j+1} − 1) well under 2^j − 1. That gives a descent at n = 2^{j+1} − 2, which would be a decreasing triple.

I'm checking the Mersenne-style route: for every large j, P(2^j − 1) would need to exceed something like 2^{εj}, and I'm asking whether that lower bound is known unconditionally, which I don't think it is.

I'm checking how small φ(l) can be compared with the bound I need: for a descent between j and l, P(2^j − 1) would have to exceed about 2^{φ(l)}, and φ(l) is at least roughly l divided by log log l. So taking l much larger than j doesn't obviously help, since the gap only widens.

I'm now weighing a Aurifeuillian route as an alternative upper bound: for moduli l in certain residue classes, Φ_l(2) factors into two pieces of roughly half the size, which would shrink the largest prime factor I'd need to control.

I'm now setting up a no-go argument: any approach that only relies on the factorization of n, n+1, n+2 into primitive parts, coprimality, size bounds, and Zsigmondy-style primitive divisors should fail, because an abstract assignment of primes to each cyclotomic index that increases with the index would satisfy all of those constraints.

I'm now testing whether an increasing assignment of primes to the indices d is even consistent with the constraints: each prime q_d would need to be congruent to 1 mod d and at most Φ_d(2), which is roughly 2^{φ(d)}. Since the smallest such primes grow only polynomially in d, the size bound looks easy to satisfy, so the algebra alone doesn't rule out this model.

I'm now checking whether the same kind of argument works for the Erdős–Pomerance chain: when n+1 is a power of a base b, n and n+2 split into cyclotomic-type factors, and the pattern holds exactly when the largest prime among the factors of n beats the largest prime of b. That reduces the question to the same model-based obstacle.

I'm checking the bijection between the two level sets: for odd d, d ↦ 2d keeps φ the same, and Φ_{2d}(b) equals Φ_d(−b). That symmetry means there's no built-in ordering that would let an argument single out the decreasing direction.

I'm checking whether the sign-symmetry argument can settle the question: the same reasoning applied to −b would yield the opposite pattern at |b|^N, but that only conflicts if both use the same N, so the choice of exponent would have to depend on the base. I'm setting up the odd-N chain with the quantities k_a and k_b from before to see whether that dependence breaks the symmetry.

I'm now framing a lemma about the first index k where either x_k − 1 or x_k + 1 beats P(b), which splits cases into a decreasing pattern, an increasing one, or a valley. I'm planning to gather data across bases to see how often each case occurs, especially whether the valley case can be ruled out, and I'm starting to check the small prime case p, looking at the comparison between P(p² + p + 1) and p.

Now I'm estimating how often the decreasing pattern shows up for prime bases: about 21% of primes p would give it at the cubic level, via p³ − 1, p³, p³ + 1. That looks testable numerically, but a proof would still need infinitely many primes p with P(p² − p + 1) < p.

I'm weighing the remaining options for a route to the result, and the most promising one seems to be a Dirichlet-style parametrization where n is prime and the factorizations of n+1 and n+2 are arranged so that P(n+1) > P(n+2) is forced by construction. That would mean making n+2 smooth or structured while n+1 keeps a large prime factor. The other candidates, like a long-range descent in the Mersenne or Lucas sequence, would need a lower bound on the largest prime factor that I don't have.

I'm looking at a route where n+2 is chosen to be smooth, so that n+1 = s − 1 carries a known large prime factor, and then I need n = s − 2 to have a larger prime factor than that. With s = 2^a·c, this reduces n to 2 times a number of the form 2^{a−1}c − 1, so the question becomes whether that number can be prime.

I'm narrowing the route down to a specific parametrization: take q prime and set n = 2q, so the neighbours are 2q+1 and 2(q+1). The pattern then needs 2q+1 to be composite with its largest prime factor exceeding P(q+1), and I'm considering whether choosing q in a suitable residue class could force that comparison.

I'm checking whether a Dirichlet-style choice of prime q in an arithmetic progression could force P(2q+1) > P(q+1), but the progression gives no size control over the factors of q+1. The Linnik-type bound is too weak and is not elementary, so I still can't pin down the comparison I need.

I'm now trying a parametrization where q is a prime of the form c·x^k − 2, so that q+2 is a product of x-powers and c. The trouble is that P(q+2) depends on the largest prime of c, and P(q+1) = P(c·x^k − 1) is uncontrolled, so Dirichlet alone doesn't give the ordering I need.

I'm reconsidering the constraints: even if q is forced into a residue class mod M below M², the bound on P(q+2) stays below M, but P(q+1) = P(cM − 1) has no control. The idea would need n+1 to carry a known large prime factor r, and n+2 a smaller one r', so that q is tied to both by congruences q ≡ −1 mod r and q ≡ −2 mod r' with q < r·r'.

I'm trying to pin down a prime x by congruences: x ≡ −1 mod r and x ≡ −2 mod r', with r' < r both prime, so that x + 1 = r·a and x + 2 = r'·b with a, b small enough that the largest prime factor of x+1 is r. The open question is whether P(b) stays below r, since that would make the ordering P(n+1) > P(n+2) hold.

I'm working out the condition for the pattern: with x ≡ −1 mod r and x ≡ −2 mod r', the factor r divides x+1 and r' divides x+2, so the pattern at x holds exactly when x has a prime factor larger than r.

I'm testing a construction where a prime r divides n+1 and an integer M coprime to r divides n+2, with n+2 = M·b and b kept below r. That keeps the largest prime of n+2 under r while n+1 keeps r, so the ordering P(n+1) > P(n+2) comes from the choice of parameters rather than from any size control on the factors.

I'm now testing whether a prime r and a multiplier a below r can make P(ar+1) fall under r while P(ar−1) stays above it. The catch is that ar−1 can be prime itself and so have a large factor, which means I need the n+2 side to be smooth, so I'm looking at how to build that in directly.

I'm picking a large prime q and setting n = q·c with c below a prime r, then choosing c so that n+1 is divisible by r. That makes P(n) = q and P(n+1) at most q, so the first comparison holds by construction, and the open part is the n+2 side.

I'm fixing a prime q and a prime r below it, and choosing c so that qc + 1 is divisible by r. That makes P(qc) = q and bounds P(qc + 1) below q, so the first descent holds automatically. The open question is the next step, comparing P(qc + 1) with P(qc + 2), which under the assumption forces P(qc + 2) to exceed r for every such pair.

I'm now trying three primes q > r > s, with n = qc chosen so that n+1 is divisible by r and n+2 by s. By the Chinese remainder theorem c is fixed modulo rs, which puts n at most qrs. The open question is how the largest prime factors of c, a and b compare, since that decides whether P(n) > P(n+1) > P(n+2) can hold.

I'm noticing the two-prime setup gives a clean ordering only when the sizes are tightly bounded, and a third prime breaks that budget. So I'm now looking at letting n+1 = r·a with r larger than a, which makes r the largest prime there, with n = q·c for a larger prime q, and I'll have to control the factors of n+2 separately.

I'm noting that the structure n = uA, (u+1)B, (u+2)T from Kim's construction would work, but it needs A and B both prime or at least uncontrolled factors, so it doesn't settle the ordering by size alone. That leaves me asking what the smallest piece of information is that would force P(n) > r by size alone.

I'm noticing that with two primes q > r, I can always solve for the multipliers c and a so that qc + 1 = ra, since c and a can be chosen small enough to keep the ordering automatic. That means the only real constraint left is the third condition, that n+2 stays smooth with respect to r.

I'm now checking whether the smoothness condition on qc+2 can hold, since it has to stay below P(n+1), which is the larger of r and the largest prime of a. For large q relative to r, I'm weighing how likely qc+2 is to avoid primes that big, and whether that heuristic is enough to settle it.

I'm noticing that if I pick two primes q > r, the ordering P(n) > P(n+1) can be forced by choosing the multiplier c so that qc + 1 is divisible by r. That leaves only the question of whether qc + 2 stays smooth enough, and I'm now trying to choose q and r so that this holds too.

I'm looking at whether choosing two primes q > r, with n = qc, could fix the ordering, so that the remaining condition is that n+2 is smooth, which would mean picking a smooth S and factoring S−1 and S−2 for suitable primes.

I'm now looking at the set of n where a prime q divides n and a prime r divides n+1 with n/q < r < q, since that forces P(n) > P(n+1) by size alone. The remaining question is whether n+2 can be kept to small prime factors, and I'm wondering if Dirichlet's theorem alone can supply that.

I'm now trying a Dirichlet-style choice: fixing a small multiplier c and letting the prime q vary so that n+1 picks up a prime factor r and n+2 is forced to have a fixed smooth factor M. That would give P(n) = q as the largest prime, but I still have to check that the factors of n+1 stay below q.

I'm trying to fix the smallest prime r and a multiplier M below r, then asking whether the unique residue x in [1, rM] with x ≡ −1 mod r and x ≡ −2 mod M can be prime. If it is, the cofactors come out small enough that the ordering holds automatically, which makes the whole question about a single specific number.

I'm now trying to pin down, for a fixed prime r, the residues a that make r·a + 1 divisible by a chosen M, since each such a gives a concrete candidate for n whose largest prime might exceed r.

I'm now counting, for a fixed prime r, how many values a below r make ra − 1 have a prime factor larger than r, by pairing each such prime q with the unique multiplier c that makes qc ≡ −1 mod r and checking whether qc stays below r².

I'm now counting primes in arithmetic progressions for each residue class c, weighing whether the bound r²/c is large enough to guarantee one. Summing over all classes gives the total prime count, but since the cutoff changes with c, I'd need to split c into dyadic ranges and handle each separately.

I'm estimating how the count of a values with a large prime factor in ra−1 depends on the dyadic split of c, and whether the equidistribution needed for those residue classes is out of reach with elementary tools. I'd only need one a satisfying both conditions, and I expect roughly a log 2 fraction to qualify, though that isn't guaranteed.

I'm checking whether the pigeonhole count can work, since the two counts for ra−1 and ra+1 are nearly symmetric and so the difference decides everything. For each prime r I'm tracking how many a below r make ra−1 have a large prime factor, to compare against the matching count for ra+1.

I'm comparing the two counts, D₋(r) for a·r−1 and D₊(r) for a·r+1, since whichever is larger decides whether the ordering can be forced in one direction. Pigeonhole alone doesn't settle it, though, because the joint count of a values satisfying both conditions would only be around 0.21·r under an independence heuristic. I'm also considering varying the window so that a runs up to r^θ, which would give probabilities log(1+θ) and 1 − log(1+θ) for the two sides.

I'm checking whether the symmetry between the two counts can be broken by an algebraic choice, such as taking n+2 to be a perfect square t². Then n+2 has a largest prime factor at most t, and the condition becomes that n = t²−2 must have a prime factor larger than t+1.

I'm now checking whether the prime-based condition can be met by taking t+1 to be prime, which would force the ordering, leaving only the question of whether t²−2 has a large enough prime factor. I'm also considering the alternative where t−1 is prime, which leads to a slightly different bound that depends on whether r+2 is prime.

I'm now reducing the problem to finding infinitely many primes r where r² + 2r − 1 has a prime factor larger than r + 2, since then n = (r+1)² − 2 would give the ordering I need. I'm also checking the mirrored version with r² − 2r − 1 and a factor above r.

I'm now checking whether the largest prime factor of r² − 2r − 1 can exceed r for infinitely many primes r, since that would settle the construction. Without the restriction to primes, this is a question about a quadratic's prime factors at the size of r squared, which is the part I'm still working through.

I'm now looking at whether the largest prime factor of t² − 2 exceeds t for infinitely many t using Chebyshev-style counting, which is elementary in the unrestricted case. Restricting t to primes would need prime counts in arithmetic progressions up to large moduli, and I'm wondering whether Brun–Titchmarsh-type sieve bounds or Hooley's methods could supply that.

I'm checking whether primality is needed at all: if I drop it and set n+2 = t², the pattern holds whenever P(t²−2) > t+1 and P(t) isn't a strict local peak at t. That splits the problem into a largest-prime-factor bound for t²−2 and a condition on the neighbours of t.

I'm now checking whether the Chebyshev-style count works here: the product of t²−2 over t up to x should have a logarithm near 2x log x, and the small primes dividing these values should account for roughly x log x of that total, which would force some values to carry large prime factors.

I'm working out the remaining count: the primes up to x supply only about x log x of the total 2x log x, so the rest has to come from primes above x. Since each t gives f(t) < (t+1)², at most one prime factor can exceed t+1, which is the bound I need to exploit.

I'm checking that the count of t ≤ x with a prime factor above t+1 comes out to roughly half, which is enough to guarantee condition (i) for many values. Next I need to handle the set of t where P(t) is a strict local maximum, since that's the case where condition (ii) fails.

I'm noting that local maxima of P can't sit next to each other, so their density is at most 1/2, which matches the roughly 1/2 lower bound I have for the largest-prime-factor condition. Both bounds are borderline, so I'd need a small improvement on one side to force a t that satisfies both.

I'm checking whether the local maxima of P can be shown to occur at density below 1/2 by tracking the ascent-descent pattern, since a clear gap there would let the pigeonhole argument close.

I'm checking whether there's a positive-density set of t where P(t), P(t+1), P(t+2) form a monotone run, since that would push the local-maxima density below 1/2 and let the pigeonhole argument close. I'm looking for some elementary residue-class structure, maybe mod 4, that forces such a pattern.

I'm working out what a positive density of adjacent non-maxima would give me: if t and t+1 both fail to be local maxima, the local-maxima set LM loses at least one element from each such pair, which would push its density below 1/2. So I need to show that a positive-density set of t has both t and t+1 not local maxima, and I'm setting up the case split on the ascent and descent directions of P at those points.

I'm working out the two remaining cases: either P is rising across three consecutive values or falling across three, and I need those monotone triples to show up with positive density. If they do, the local maxima can't fill half the integers, which is the gap the pigeonhole argument needs.

I'm now looking at whether the joint behaviour of P(n), P(n+1) and P(n+2) can be controlled with density, since a positive density of increasing triples would break the pairing bound. The plan is to use the elementary count of m with a large prime factor, P(m) > √m, which has density log 2 by Mertens-type sums, and extend it to consecutive values.

I'm now trying to count n ≤ x with p | n, q | n+1, and r | n+2 for primes in a range where the product pqr stays below x^(1−ε), so the count is clean up to a small error. The difficulty is that n = p·c may leave a cofactor with primes larger than p, so I still need to control which prime is largest.

I'm now pushing the same idea the other way: the Brun-sieve fix for the cofactor issue would need to control n/p having a larger prime factor, and the union bound over those larger factors overshoots once the error terms add up. Alternatively, I'm considering whether the Chebyshev-style bound for t² − 2 can be sharpened past the 1/2 threshold.

I'm now working out how the large-prime contribution separates from the small-prime part: for each t, log f(t) splits into log of the cofactor below x plus log of the large prime, and the small primes alone account for about x log x in total.

I'm checking the bookkeeping on the large-prime split: the cofactors c(t) for the t with a big prime factor have to carry a nontrivial share of the x log x total, and if I can show that share is at least δ·x log x, the count of t without a large prime drops below x/2.

I'm checking whether the count of t with large prime factors can be forced above the threshold, by bounding how many t have a cofactor c below x^ε dividing t²−2. The naive count of such pairs comes out to about εx log x, which is more than x, so it doesn't settle anything unless I account for how many small divisors each t carries.

I'm weighing whether the cofactor bound can be made to work without a sieve, since counting how many t have a small cofactor c with f(t)/c prime is exactly the kind of upper-bound sieve estimate I'd rather avoid. I'm considering instead a lower bound on the total log of the small-prime parts across all t, which would force the cofactors to carry enough weight to push the large-prime count below one half.

I'm now considering whether the y-smooth part of f(t) for a small fixed bound y is spread evenly enough across t to stop the mass from collecting on one half of the values.

I'm now considering a lower bound on the cofactor contribution: since each cofactor is at least its small-prime part, the sum over the large-prime set is bounded below by the sum of those small parts. That small part is roughly periodic in t, so it can be tiny on a set of positive density, about c/log y, which is the obstacle I need to get past.

I'm weighing whether the lower half of the s_y distribution carries enough mass to give a positive multiple of x log y, and I'm trying to pick a y large enough that this gain actually matters against the x log x total.

I'm weighing a second-moment route instead: a Turán–Kubilius-style variance bound on the additive function over small primes dividing f(t), which could show its values concentrate and so rule out the adversarial set G.

I'm estimating the variance of the additive function over small primes, which comes out to about (log y)²/2, so its standard deviation is the same order as its mean and it doesn't concentrate. Still, a Cauchy–Schwarz or Paley–Zygmund style bound should give a positive proportion of t where the sum is large, and that's what I need for the set G.

I'm working out the bound on the sum over the set G: subtracting the contribution from the complement and applying Cauchy–Schwarz gives a positive lower bound, since the ratio of variance to mean is small enough that the square root term stays below one. That would mean the sum over G is at least a fixed fraction of xμ, with μ on the order of log y.

I'm running the second-moment estimate over the small-prime sums: bounding the cross terms gives a positive lower bound on the cofactor contribution over the set G, which pushes the density of G above one half by a small margin.

I'm now checking the constraint on the second-moment bound: if the y-range is pushed up toward x^{1/2}, the error from pairs is still acceptable, and with the density γ of G I'd need the G-contribution to beat the shortfall in the budget.

I'm reading the second-moment bound as giving a density of more than one half for the t with a large prime factor, which would leave some non-local-maximum t in that set. The remaining gap is checking that this count is enough to force a t with P(t²−2) above t+1.

I'm now checking the final step: if a bigger-than-x prime factor is forced for more than half the t's, a non-local-maximum t exists in that set, and for it P(t²−2) > P(t²−1) > P(t²) = P(t), which would give a decreasing triple. I want to recheck that each inequality in that chain is actually justified before trusting it.

I'm comparing this to Balog's construction, where the middle term is the square and the triple is (m²−1, m², m²+1). Here the square sits at the end, so the triple would be (t²−2, t²−1, t²), and the real question is whether P(t²−2) can beat max(P(t−1), P(t+1)) while P(t) stays smaller than both.

I'm now sanity-checking the heuristic: the proportion of t where P(t²−2) beats t+1 looks like about log 2, and the proportion where t is not a local maximum of P is 2/3, so their overlap should be sizeable. Testing small cases by hand, t=2 gives the triple (2, 3, 4), which fails, and t=3 gives (7, 8, 9), which also fails.

Checking small cases by hand now: t=4 gives (14, 15, 16), where P(14)=7 beats P(15)=5 and P(16)=2, so that one works. t=5 fails because 5 is a local maximum of P. t=6 and t=8 work, t=7 fails, and t=9 works too. t=10 fails because 98 is 2·7², which is smooth, so P(98)=7 falls below 11. t=11 fails as well, since 11 beats its neighbours.

I'm checking the small cases against the family (t²−2, t²−1, t²): t=12 gives (142, 143, 144), where P(142)=71 beats 13 and 3, so that works too. The family has plenty of solutions. The open question is whether more than half of the t's satisfy P(t²−2) > t+1, and I'm wondering whether that's already known as an elementary result.

I'm checking whether the count of t for which P(t²−2) exceeds x can be pinned down with elementary sums over primes p > x, using the roots of the quadratic congruence modulo each prime. That sort of equidistribution is known for this range, but it's the part I'd want to verify before relying on it.

I'm weighing whether the second-moment bound actually holds up, since that's the piece that would push the density past one half. I'm also considering whether a different family, with a linear n, might give the "P(n) large" condition more slack so I don't need the delicate argument at all.

I'm checking the other candidate shapes for the triple: n+2 = 2t² and n+2 = t(t+1) both push the smoothness requirement the wrong way, so they're out. The remaining option I'm weighing is n = t²−2, which keeps n+1 = (t−1)(t+1) and so fixes the neighbours in the helpful direction.

I'm now checking the small cases against the family (t²−2, t²−1, t²) and looking at whether the idea of covering half of t with a density argument can be made rigorous. Before going further I want to pin down the exact density claim I need for the count of t with P(t²−2) large.

I'm looking at a counting claim: the local maxima of P in [1, x] number at most about x/2, so if the family already covers more than half of the t's, some non-local-maximum t must land in the set. To make that work I'd need an elementary way to push the density of non-local-maxima above one half, or else a sharper bound on the density of good t's.

I'm now checking whether the local-maximum bound can be turned into a density gap: if the good set G had density near one half and the non-local-maxima also had density near one half, they would have to coincide almost exactly, which would force the local maxima to form long alternating runs with only o(x) phase changes. That structure seems incompatible with the way G is defined through the size of P(t²−2), so I want to see whether that incompatibility can be made precise.

I'm checking whether G keeps density at least one half inside each residue class modulo a fixed m, by applying Chebyshev's bound within each progression. If that holds, G overlaps the non-local-maxima in every class, which would close the gap in the argument.

I'm now asking whether there's an elementary way to rule out density exactly one half for the local maxima, by finding a positive-density set of t where both t and t+1 are not local maxima. The idea is to look at the values of P near t, since t is not a local maximum whenever a neighbour has a larger largest prime factor, and I'm checking whether some structured family like t divisible by a high power of 2 gives that with positive density.

I'm splitting the integers into those where P(t) exceeds √x and those where it doesn't, using Mertens-type sums to get the densities, roughly log 2 and 1 − log 2. Any t with P(t) below √x that has a neighbour above it can't be a local maximum, so the real question is how many t with both neighbours in the low set can exist.

I'm considering whether the joint count of consecutive pairs in S can be handled elementarily, and deciding it probably can't without something like Brun's method. So instead I'll try inequalities using only the marginal densities. Since local maxima can't be adjacent, I'm checking what happens if they fill half the integers: they would have to alternate, and then the points of S^c that are local maxima would be forced into a rigid pattern that clashes with the densities I already have.

I'm checking the local-maximum structure against the set S of t with P(t) above √x, which has density about log 2. Any t in LM ∩ S^c forces t−1, t, t+1 all into S^c, and if LM alternated at density 1/2, the elements of S outside LM would have their neighbours in LM, so they would still land in S.

I'm checking whether the pairs where t lies in S but t+1 does not can be counted with a positive lower bound, since that would break the pattern where local maxima alternate. Splitting t = pm with p prime above √x doesn't pin down whether pm+1 falls in S, so I'm looking for a way to count those pairs without knowing each neighbour individually.

I'm now checking whether the pairs where t lies in S but t+1 does not can be counted with a positive lower bound, though the direct counting looks like it would need Brun-style methods. I'm also revisiting the second-moment route, re-deriving the bound carefully, since the whole argument depends on it.

I'm now setting up the counting bound: I'd need the total log-budget over all t up to x, split across prime powers that divide t² − 2, and then estimating how many of those values carry a large prime factor.

I'm working through the error terms in the prime-power sum, bounding each prime's contribution by about 2 log p and showing the total is O(x) via Chebyshev, so the budget identity for the log-weights over G comes out to x log x + O(x).

I'm now checking a route that uses the local-maximum condition directly: every t in G would be a local max, so G has no two adjacent members and at most about x/2 of them. Since the budget forces G to be roughly half the integers, I'll try to squeeze a contradiction out of the extra requirement that P(t) beats both neighbours.

I'm working out what the budget identity implies for G: since it has about x/2 elements, the log-weights c(t) on those elements must be x^{o(1)} for most t, so I'm bounding the sum of log c(t) over G from above.

I'm treating the leftover average of log c(t) over G as bounded, which would make most values of t² − 2 nearly prime, and that's absurd. Small primes rule this out: 2 divides t² − 2 whenever t is even, and 7, 17 and 23 each divide it for specific residues of t, so the small-prime part c(t) is forced to be large on a positive proportion of t.

I'm now working out how small primes force the cost: for a fixed finite set of primes, the share of t with no small prime factor in t²−2 shrinks toward zero, so most elements of G must carry a sizable cofactor. Then I'd need the density of t with a small cofactor to stay under a threshold, so the bound on the logs over G goes through.

I'm checking whether the small-prime part of f(t) = t² − 2 stays bounded for most t, by looking at how the density of t with a small y-smooth part behaves as y grows.

I'm checking whether the density of integers t with f(t) having no small prime factors goes to zero, which would let the constant argument work. That leans on the divergence of the sum of 1/p over primes p ≡ ±1 mod 8, and I'm wondering whether that can be shown elementarily.

I'm settling on what the minimal toolkit needs: a Mertens-type estimate for the weighted sum over primes, with weight 1 + (2/p), which amounts to Σ χ(p) log p / p = O(1) for the character mod 8. I think that bound has a standard elementary proof, since L(1, χ) is nonzero for this explicit character.

I'm checking the character's L-value: the alternating-style partial sums stay positive, so L(1,χ) is comfortably above 0.6. With that nonvanishing, the weighted Mertens-type sum Σ χ(n)Λ(n)/n comes out bounded, by the usual textbook argument for Dirichlet characters.

I'm weighing whether Mertens-type estimates for the character mod 8 can be avoided by working with the structure of Z[√2] directly, though the simplest route still looks like a weighted prime sum with that character.

I'm checking whether the bound on small primes' contribution only needs the upper side, which would mean bounding the character sum from above rather than fully pinning it down. I'm also going back to re-verify the claim that the local-maximum set G can hold at most about half the integers, since the rest of the argument rests on it.

I'm checking the case analysis on the triple n = t²−2, n+1 = (t−1)(t+1), n+2 = t², which reduces the first condition to t not being a local maximum. I'm now looking at the second condition, P(t²−2) > max(P(t−1), P(t+1)), to see whether it can be forced.

I'm weighing the bound against Balog's 2001 triplet paper, which considered m²−1, m², m²+1, and wondering why t²−2 wasn't used there. Chebyshev gives density at least 1/2 for P(t²−2) > t+1, and the hard part is getting a strict improvement over that.

I'm weighing whether Balog's choice of m²−1, m², m²+1 was deliberate, since the smooth-value density for m²+1 (around 1 − log 2) is small. I'm wondering if the dossier's description of his construction is correct.

I'm rechecking the dossier's description of Balog's 2001 result, which says his solutions are of the form (m²−1, m², m²+1) and that there are at least c·√x of them up to x. I'm wondering whether that framing is accurate, since the pattern I'd expect from that family is P(m²−1) > P(m) > P(m²+1), and I'm not yet sure it matches what the paper actually does.

I'm now recalling Balog's 2001 paper, which seems to have used a family like m²−2, m²−1, m², and I'm wondering whether that's what the abstract and review actually describe.

I'm now doubting the dossier's description of Balog's family, since the triple I've been testing, (t²−2, t²−1, t²), may be the one he actually used with a different indexing. I can't confirm that from memory, so I'll check his paper before relying on it.

I'm now checking the density argument that the local-maximum set G can't cover more than about half the integers, and I'm setting up the proof for t²−2. I'm working with f(t) = t² − 2 on a range up to x, and I want to show that for large x there's a t in the range giving the decreasing triple, which gives infinitely many solutions.

I'm now aiming for a counting argument: showing that a positive fraction of t up to x gives a decreasing triple, or at least one large t does. The set G of t where f(t) = t² − 2 has a prime factor above x is the object to control. Each such t has a unique large prime q(t) appearing to the first power, with the cofactor below x, and I'm setting up a budget lemma on the sum of log q(t) over G.

I'm now bounding the total log-budget: the logs of t²−2 summed over t ≤ x come to about 2x log x, and that has to be split between the large prime factors in G and the contributions from small primes, where each prime p counts via how many t give p^k | t²−2.

I'm bounding the prime-power contributions: the prime 2 only divides f(t) to the first power, and for odd primes p the number of t hitting p^k is at most about ρ(p) times x/p^k, so the total weight from small primes stays under a fixed multiple of x and leaves room in the log-budget for the large prime factors.

Now I'm bounding the sum over primes: the odd-prime contributions come to about x times a sum of ρ(p)·log p/p, which splits into the ordinary Mertens sum plus a character-weighted piece that stays bounded. That gives a total of roughly x·log x plus an O(x) error.

I'm now tallying the budget lemma: summing log q(t) over the set G gives at least x log x minus a constant times x, since the total log-budget is about 2x log x and the small-prime contributions take roughly x log x plus O(x). Next I'm setting up Lemma 2, which says that if t is in G and not a strict local maximum of P, then n = t²−2 gives P(n) > P(n+1) > P(n+2), with P(n) at least q(t) and P(n+1) bounded by the larger neighbour.

I'm setting up the cofactor bound now: I want to show that the product of the cofactors over G stays small enough to conflict with the log-budget, which would force a contradiction.

Now I'm bounding the total log-weight of the cofactors, since each c(t) picks up every prime-power part of f(t) that isn't the large prime q(t). Combining that with the earlier budget estimate gives an upper bound on this sum that grows only like x plus a small multiple of log x. Next I'll use this to get a lower bound on |G| that I can set against the density of local maxima.

I'm now setting up the lower bound on the cofactor logs: I'll fix a finite set of primes 𝒫 (the odd primes like 7, 17, 23 that are ±1 mod 8) and define g(t) as the sum of their logs dividing f(t), which is at most log c(t). Since g is periodic, I want to bound its sum over G from below, by subtracting the contribution from the complement of G from the full sum over all t ≤ x.

I'm now pinning down the lower bound on the cofactor logs: the periodic function g over a fixed set of primes, summed over a set G of at least about half the integers, has to beat the budget constant C1. That would force a contradiction unless there are many solutions.

I'm checking whether the lower half of the distribution of g, with each prime p contributing with probability 2/p, has a mean that grows without bound as the prime set grows. If it does, the cofactor budget forces many solutions, though only on the order of x/log x of them. A second-moment argument at larger scale might improve that to a positive proportion, but I don't need it for infinitely many solutions.

I'm working out a lower bound on the sum of the prime logs, using the sum of 2/p over primes congruent to ±1 mod 8, and checking that this sum diverges, so the lower-half mean can be made arbitrarily large.

I'm now estimating how large the prime set has to be: since the sum of 2/p over primes congruent to ±1 mod 8 grows like log log, reaching the needed threshold K may require a very large set of primes.

I'm weighing whether to tighten the argument by using all primes up to a fixed parameter y instead of a specific finite set, since the needed set may be too large to write down explicitly. I'm also considering a second-moment approach with y = x^η, which would yield a cleaner positive proportion of solutions but needs variance estimates, and a simpler first-moment weighting that might avoid the lower-half mean entirely.

Instead of chasing a lower bound over an arbitrary finite prime set, I'm considering restricting to a residue class t ≡ t0 mod D, where D divides f(t0) and is large enough that D | c(t) for every such t. Inside that progression I'd rerun the budget argument, since the log-budget there is roughly (x/D)(2 log x) and the large-prime cofactors pick up a fixed factor D each time.

Now I'm bounding the contributions from primes dividing D, where every t in the progression is already divisible by p, and the solutions mod higher powers of p are constrained by the residue t0 mod p^v.

I'm now handling the progression t ≡ t0 mod D: for each prime p dividing D, the square-root condition pins down exactly one class mod p^k that lies over t0, so the density inside the progression drops to p^(−(k−v)). That makes the small-prime total roughly (x/D)·(log x + log D) plus an O(x) error from the boundary terms.

I'm now adjusting the bound for the progression: the error term of order x doesn't shrink with D, so it only stays negligible while log x is much larger than D.

I'm realizing that restricting to a single progression mod D loses the constraint that solutions can't be adjacent, since elements of the progression are already spaced D apart. So the budget bound only gives |G_D| ≥ about x/(2D), which is too weak to produce a contradiction. I'm now considering whether a union of periodic weights over many residue classes could recover the adjacency constraint.

I'm now looking at pairs of consecutive integers, t and t+1, both restricted to a progression t ≡ t0 mod DD', where D divides f(t0) and D' divides f(t0+1). Since at most one element of each pair can be a local maximum, the restricted set of solutions can contain at most about x/(DD') + s elements.

I'm restricting the count to two adjacent progressions, t ≡ t0 or t0+1 mod DD', and computing the logs of f(t) over that set. The small-prime contributions give a main term of order (x/DD') log x, but the error terms from prime powers don't shrink with DD', so they need separate handling.

I'm now bounding the weighted sum over the two adjacent progressions: the main term from the small primes is about (2x/DD') log x, minus a correction of order (x/DD') log(DD') and an error of order x that is negligible for large x. Comparing that against an upper bound that uses the fact that each element of the restricted set has a cofactor of size at least DD'-related factors, I'm setting up the count of local maxima in the set.

I'm finding that restricting to a progression where every element is divisible by D doesn't help: the extra log D from the small primes cancels the gain, so the inequality gives no contradiction. Forcing a fixed divisor on all the terms raises the budget by about as much as it raises the per-term bound.

I'm checking whether weighting the two residue classes differently gets around the problem. The small-prime budget per element stays about the same, so the gain I want from the G elements doesn't show up and the bound still gives no contradiction.

I'm checking the per-pair budget now: with two adjacent progressions, the budget is about 2 log x plus log D plus log D', while the element in B uses 2 log x and the element in G uses at least log min(D, D'). That still fits within the budget, so this doesn't yield a contradiction. The real obstacle seems to be that G's elements have only O(1) average cofactor, yet the periodic small-prime structure pushes their cofactors up.

I'm checking whether the budget argument has a similar gap: if the small-prime spending on the non-local-maximum set is accounted for as a whole, I need to see whether the sum over all t, minus the sum over the local-maximum set, still leaves a usable bound.

I'm now checking whether the budget bound still gives a contradiction: the lower bound on the log-sum over the non-local-maximum set, compared with an upper bound that depends on how many cofactors are forced to be large, so I'm tracking the density of the set where the cofactor sum stays bounded below.

I'm checking that the bound on the G-side cofactor sum holds: the constant from Lemma 1 doesn't depend on the choice of prime set, and K can be made large enough to beat it, so the periodic weights work across all t and nothing breaks. I'm now turning to the pair-progression version, where I had started conditioning on the progression.

I'm checking why the general budget argument holds while the progression-restricted one doesn't: the adversary can't keep G free of large cofactors, because the periodic weights already cover about three quarters of all t.

I'm checking whether the budget argument is actually consistent with reality: the density of G should come out near 0.69 of all integers, with its average cofactor about 0.56 log x, and that seems to fit. If so, the count of such t is on the order of x/log x, which would give roughly √X/log X values of n. That looks suspiciously strong, so I'm going to scrutinize it before trusting it.

I'm re-checking the ingredients of Lemma 1, starting with Chebyshev's classical bound on the prime-power contributions to the product of t²+1. That bound gives a main term of x log x, so the primes above x account for the bulk and at least half the values of t have one. Local maxima can't be adjacent, which is the other piece I'm relying on. I still need to confirm the step that lower-bounds the log-sum over the non-local-maximum set by the small-prime contributions.

I'm confirming that the log of each cofactor is at least the sum of the logs of the chosen small primes dividing it, since those primes are below x and so must divide c(t). Next I'm bounding how often the small-prime weight g(t) stays below a threshold K, by counting over full residue periods, and I'm looking for a prime set that keeps that probability at most 1/4.

I'm applying Chebyshev's inequality to the sum of independent Bernoulli variables to get a probability bound, and choosing the prime set so its mean is large enough to meet the threshold K.

I'm working through the constants now: making the prime set large enough that the mean is at least 16 means taking y astronomically large, and x would have to be far bigger still. That's fine existentially but leaves the constants ineffective. Using log-p weights with Mertens' estimates might help, though the variance ratio seems to keep the Chebyshev bound from getting under the 1/4 level.

I'm bounding the gap between the two sums: the G-side sum is at least the total minus what B takes, and Cauchy–Schwarz gives a loss of about 0.134 times the mean, so I need log y to exceed roughly 7.5 times C1 to keep the contradiction alive.

I'm now estimating the sums over the small primes, treating the count of t with a given prime divisor as roughly x times its density, with errors of size about the prime bound y. I want the first moment of g to come out as roughly x log y, and the second moment built from the cross terms over pairs of primes.

I'm working through the size of the gain from the small-prime weights: with y around x^{1/3}, the bound gives a positive proportion of t, not just a weak count. Next I'm double-checking the Cauchy–Schwarz step that bounds the sum over the non-local-maximum set.

I'm bounding the sum over the complement of G by Cauchy–Schwarz, which gives xμ minus a square-root term in the second moment of g. The complement has size about x/2, so the loss is controlled, and I'm estimating the second moment as μ² plus a variance term that is at most about ½ log² y.

I'm working out the bound on the sum over the G set: Cauchy–Schwarz gives about 0.134·x·log y, and choosing y = x^{1/3} turns that into a lower bound on the cofactor sum. Rearranging against the upper bound, that gives s ≥ 0.022x, so roughly 0.02x values of t up to x should give decreasing triples.

Now I'm weighing whether Lemma 3 is needed at all, since a pigeonhole argument on triples of consecutive values, or a different structure for n+2, might push the local-maximum density below one half with less work than the cofactor estimate.

I'm considering whether a cubic-style structure could push the density above one half directly, but the threshold only needs the simpler comparison. I'm noting that if a value is a local maximum, its neighbours can't be, so any set of good values that avoids local maxima has to sit against that constraint.

I'm noting that if two consecutive values both sit in the set G, at least one of them can't be a local maximum, so it's enough to show G contains such a pair. That needs roughly x/2 + 1 members of G, and the bound I have is only about x/2 minus a lower-order term. I'm also considering a quartic product F(t) = f(t)f(t+1) and whether Chebyshev's argument applied to it would settle the consecutive-pair question directly.

I'm checking whether simply shifting the threshold to a fraction of x could help, since the current criterion only needs t ≤ x to push P(f(t)) above t + 1. Restricting to t well below the threshold would let the large-prime condition hold with slack, though I'd lose the range of t near x.

I'm testing whether a threshold that depends on t can work: counting t up to x that have a prime factor above t+1, and tallying the log-weight of primes at most t+1. That total comes to roughly x log x minus a linear term, which leaves only an O(x) margin, so the argument is not yet conclusive once the other O(x) terms are accounted for.

I'm checking whether the O(x) constants from the divisor sums and the Stirling term can be compared precisely enough to push the count of good values of t above x/2, since the log-weighted totals differ only by linear terms.

I'm considering whether a simpler first-moment argument could replace the second-moment computation, since a Markov-style bound on Σ g over a half-density set might avoid the variance estimates entirely.

I'm now checking whether weighting with truncated values, or with plain indicator functions, could bound the sum over the complement set, since a first-moment bound alone won't control how much weight lands there.

I'm now trying to bound how many t have a y-smooth part of f(t) below some threshold K, since that count has to be small for the lower bound on the good values to go through. The plan is a second-moment argument on W(t), the number of small primes dividing f(t), with Chebyshev doing the work.

I'm settling on the size of the bad set: by Chebyshev, only about 4x/μ values of t have few small prime divisors, where μ grows like log log x. On the remaining good values, the cofactor has at least μ/2 distinct primes, so its log is large enough to push the total weight past the bound and force the contradiction.

I'm now weighing whether the simpler divergence route works: fix a finite set of odd primes with (2/p)=1, so the count W(t) of those primes dividing t²−2 can be handled exactly on residues modulo their product, with no error terms beyond a boundary effect.

I'm now looking at a periodic version of the argument: fix a finite set of odd primes and count how many residues have at least one prime dividing t²−2, to guarantee enough prime factors on most values of t. Splitting the primes into groups, I can make the chance that some group contributes nothing small, so with probability at least 7/8 the count of prime divisors stays high.

I'm now checking whether the sum of 1/p over primes in the residue classes ±1 mod 8 diverges, since that would make the union-bound step work. I'm considering whether the Chebyshev identity on Σ log f(t) could supply that lower bound, or whether it only gives the upper bound I'd already used in Lemma 1.

I'm checking whether the prime-sum bound over primes congruent to ±1 mod 8 gives both the Lemma 1 estimate and the divergence I need, and I'm leaning toward using Mertens' theorem for those progressions rather than the cruder comparison.

I'm now checking the remaining constants: Stirling for log x!, Chebyshev's bound on π(x), and Mertens' estimates, plus a character sum over primes mod 8 that I'd need to show is bounded. I'm also wondering whether the structure of t² − 2 can be changed so that this character sum isn't needed.

I'm checking whether the bound on the number of square roots modulo a prime power holds: for an odd prime p, t² ≡ 2 mod p^k has at most two solutions, so in any interval of length L the count of t with p^k dividing t²−2 is at most 2(L/p^k + 1).

I'm checking the prime-power bookkeeping in Lemma 1: any prime above x divides f(t) at most once, since its square exceeds f(t). Then I'm bounding the sum of log f(t) from below by 2x log x minus a linear term, using log(1 − 2/t²) ≥ −4/t² and Stirling's estimate for log x!.

I'm bounding the small-prime contribution to the sum S: the prime 2 adds at most about (x/2) log 2, and each odd prime that is a square residue mod 8 contributes a geometric series of square-root counts, giving roughly 2x times a sum of log p over (p−1), plus a lower-order term of size log x per prime.

I'm checking the sum over primes congruent to ±1 mod 8, which comes out to x log x plus an O(x) error, so the lower bound on the log-weight of the good values is about x log x minus the same order. Then I'm setting up the main argument: if s counts the solutions in [3, x−1], every good value outside the solution set must fall in the small set LM, so the good count is at most s plus roughly x/2 plus a constant.

I'm checking the inequality that follows from the Chebyshev-style sum: the log-weight over the good values is bounded above by the solution count plus a linear term, which I'll set against a lower bound built from disjoint prime groups whose Euler products vanish.

I'm now checking the bad-residue count: by CRT, the residues mod M where no prime in each group divides f(t) total at most M/8, so at most x/8 + M bad values of t up to x. On the remaining good values each has at least j prime factors from the groups, so c(t) ≥ 7^j, and I'm writing the resulting lower bound on Σ log c in terms of |G|, x/8 and M.

I'm now checking that the count of solutions has to be positive: the lower bound from the disjoint prime groups, combined with the upper bound on the log-weight, gives s ≥ x/(2 log x) for large x, so there are infinitely many such t.

I'm checking why not being a local maximum is so easy to satisfy: the largest prime factor of n+1 is the larger of its two neighbours' values, so a local maximum is rare, about a third of the time. Our family, P(t²−2) beating both neighbours, should then hold for a much larger share of t than the 1.6% the dossier reports for Balog's family.

I'm checking the claim that Balog's family is different from this construction, by recalling the triplet result on descending largest prime factors. If I recall its abstract correctly, it gives roughly √x solutions up to x, so I want to compare that count against what this family produces.

I'm now recalling the Balog triplet result more carefully: I think his family is centered on m²−1, so the triple is m²−2, m²−1, m², and the argument would need m²−2 to have a large prime factor for a good share of m.

I'm about to turn my sketch into a clear structure, with a note that this may be Balog's family and the dossier's description might contain a slip, and I'm aiming to flag the weakest steps honestly.

Now I'm setting up the verification of the main argument, starting with the basic local facts about consecutive values of t and how the largest prime factors of t²−2 relate to its neighbours.

I'm now defining the set G of values where f(t) has a prime factor above x, and noting that such a prime is unique and appears only once, so the cofactor c(t) stays below x. For any t in G that isn't a local maximum, the largest prime factor of n+1 exceeds x, which is larger than t+1, so the neighbouring value has to carry that prime.

I'm now setting up the Chebyshev-style budget: the sum of log values over all the t in range splits into contributions from each prime power dividing f(t), plus the large-prime part over G. I still need to bound the sum over primes congruent to ±1 mod 8, which is where the remaining constant gets fixed.

I'm checking the standard Mertens-type estimate for primes in arithmetic progressions, which gives a log x / φ(8) = ½ log x term for the residue classes ±1 mod 8, with only an O(1) error.

Now I'm checking the bound on the size of G, using log q(t) ≤ log f(t) < 2 log x to turn the count into a lower bound. Next I'm confirming that the disjoint prime groups exist, since the product of (1 − 2/p) over primes ≡ ±1 mod 8 goes to zero. Then I'm moving to the CRT count for how many residues have t² ≡ 2 mod p.

I'm verifying the counting step: the residues mod M that avoid every prime in the groups number M·Π(p−2)/p, which bounds the bad values of t by about x/8 plus M/8. Then for the good values in G, each has at least j distinct prime factors from the groups, so the cofactor satisfies c(t) ≥ 7^j, and I'm starting to write the lower bound on the sum of log c over G.

I'm bounding the sum of log c over the good values, using the count of G and the earlier estimate for the log of f. That gives a upper bound of about (2s + 2) log x plus a constant.

Now I'm checking the lower bound against the upper one: for large x the sum of log c over the good values is squeezed between a term of order x and (2s+2) log x plus a linear error. That forces s to be at least about x/(2 log x) minus one, so there are infinitely many such t. I'm going to sanity-check the counting at a small value, x = 12, before trusting the constants.

I'm working through the small check at x = 12: the primes above 12 dividing each t² − 2 give the set G of seven values, and I want to confirm that the local-maximum cases cannot make up more than about half of the range. The step where a good value's largest prime exceeds t+1 holds, and the adjacency argument for local maxima seems straightforward.

I'm checking whether the "G ⊆ LM ∪ Sol" step holds, and it does: any t in G that isn't a local maximum must have a decreasing triple, so that part is fine. I'm also weighing whether a result saying more than half of the t's qualify is plausible, since it's a modest claim that fits the known literature. I'm noting that the argument may be close to Balog's, and that I can't run code myself, so I'll suggest some numerical checks the reader could run.

I'm now checking the numerical claims I'd suggest the reader verify: the share of t in the family that works should be near 45–50%, and the local-maximum frequency near one third. I'll also test a few more small cases by hand, starting with t = 13, 14 and 15. For t = 14 the neighbouring values give a largest prime of 97, which exceeds 14 and so supports the argument.

I'm checking t = 16 through 20 by hand, factoring each of t²−2, t²−1 and t² to find the largest prime in each. Cases 16, 18 and 20 satisfy the decreasing pattern, while 17 and 19 do not, so the solution list up to 20 comes to ten values.

I'm now turning to the obstructions that make the exponential-family approach hard, and I'm quantifying them, starting with the requirement that P(2^j − 1) be large enough relative to the exponent, which is known to grow only slightly faster than j.

I'm now looking at the obstructions that block the exponential-family approach, starting with the fact that P(2^k−1) would need to keep growing fast enough for the pattern to hold, and that has no known proof. Next I'm considering the mirror version of the Erdős–Pomerance chain under sign flipping, where the first exceedance splits into three outcomes and a valley seems unavoidable. That would require primes where a quadratic's largest prime factor falls in a narrow window, which is another density problem.

I'm weighing two competing constraints here, and the key is finding a family where both required events are typical rather than rare. Then I'm checking whether the one-sided events on the t²−2 family have density above one half, since that's what would make a pigeonhole argument go through.

Now I'm weighing the remaining obstructions against each other: the exponential-family routes need prime factors of 2^k−1 to grow faster than is known, and the mirror construction forces a valley that can't be avoided. The one route that still looks viable is the (t²−2, t²−1, t²) family, where both required events are typical rather than atypical, so I'll lay out the lemmas cleanly and then check for errors in the constant-tracking, especially the bound on the number of bad residues.

I'm now checking the bounds on prime powers: for each prime p ≡ ±1 mod 8, the count of exponents k with p^k ≤ x² is at most about 2 log x / log p, and summing over primes with Chebyshev's estimate keeps the total within a constant times x. The geometric tail gives 2x/(p−1), and the sum of log p over p(p−1) converges, so that part holds. The prime 2 contributes only its first power, and primes ≡ ±3 mod 8 never divide t²−2.

I'm checking the size bound on the sum of log values, confirming each term is below the square of x, and then verifying that the lower and upper estimates squeeze together to give the infinitude of such t. Everything in this last stretch holds up.

Next I'm considering how to handle the Lean formalization: the argument needs a Mertens-type bound on primes in residue classes mod 8, and I'm not certain Mathlib already has that, so I'd expect that to be the main cost of formalizing it.

I'm now turning to the input I'd need for the proof: a bound on primes ≡ ±1 mod 8 weighted by log p/p, the divergence of their reciprocal sum, a Chebyshev-type bound on π(x), and the estimate log x! ≥ x log x − x. I'm wondering whether the first of these can be derived elementarily from the arithmetic of Q(√2), perhaps by counting norms via the divisor sum of the quadratic character.

I'm now trying to get the needed upper bound on the log-weighted reciprocal sum over primes that are ±1 mod 8, and I'm considering whether a counting argument on numbers of the form a² − 2b² could supply it without invoking Mertens-type results in residue classes.

I'm now checking whether the key constant in the prime-counting bound really has to be exactly one half. If I only had a slightly weaker bound, with a factor of (1+ε) on the log-weighted reciprocal sum over primes ≡ ±1 mod 8, the counting would loosen and the lower estimate would stop holding for a fixed ε, so I'd need a second-moment argument at a smaller scale to rescue it.

I'm now listing the external results the argument leans on: Mertens' first theorem, the arithmetic-progression version of Mertens (Apostol 7.3) for the primes ≡ ±1 mod 8, Chebyshev's upper bound, the quadratic character of 2, the square-root count mod prime powers, and the elementary Stirling-type bound on log x!. I'm also double-checking the exact statement of Apostol's theorem, since the constant in the progression sum matters for the argument.

I'm checking the citation for Apostol's Theorem 7.3, the Mertens-type sum over primes in a residue class, since the constant in that sum matters for the argument. I'm fairly confident of the statement, though I can't run numerical checks here, and I haven't confirmed whether the result is new relative to the Balog-style family.

I'm settling the order of the constants: the absolute constants from the Mertens and Chebyshev bounds get fixed first, then the cutoff, then the prime set, then the threshold x₀, so nothing is circular. I'm also checking that the threshold for G only uses x and that t ≥ 3 keeps t−1 ≥ 2. The last thing I'm noting is a compact way to state the result: if G contains two consecutive integers, one of them gives a solution.

I'm tightening the argument into a clean bound: from the inequality on the log-sum over the set G, I get |G| at least x/2 + x/log x for large x. That gives a surplus s of at least x/log x − 1, which tends to infinity, so there are infinitely many valid t.

I'm restating the conclusion as a cleaner proposition: for large x, at least x/2 + x/log x values of t in range should have a large enough largest prime factor. I'm now redoing the counting from that inequality, bounding the logarithmic sum below by the choice of the constant j and above by the count of terms, which should force the number of good t past x/2 + x/log x.

I'm now checking the bookkeeping for the bound on the number of non-adjacent local maxima, and the count comes out to |G| ≤ s + x/2 + 1, which gives a surplus of at least x/log x − 1. I also want a quick numerical sanity check of the ratio |G(x)|/x across a range of x, expecting it to sit near 0.69, well above one half.

I'm now checking the second-moment variant: I'm bounding the weighted sum over small primes, with the prime-power terms and the pairwise terms for each pair of primes.

I'm now working through the second-moment estimate: the cross terms give about (3/2)·log²y after summing over primes up to y, with the error absorbed. Applying Cauchy–Schwarz to the sum of g over the complement of G, I get a lower bound of roughly x·log y·(1 − √¾) on the weighted sum over G, which is where the constant 0.133 comes from. Feeding that back into the log-sum inequality should bound |G| from below by a little more than x/2 again.

I'm settling on how to present the second-moment variant: a positive proportion of about 2% of the values of t should be solutions, and I'd call it a sketch since I haven't checked the constants carefully. I also want to flag that this may belong to Balog's family of constructions, and I can't confirm the argument is new, so the paper is worth checking. Finally, the dossier's 1.6% figure for the (m²−1, m², m²+1) pattern doesn't match the roughly 45% I'd expect for (m²−2, m²−1, m²), so the numerics need rerunning.

Now I'm estimating how often t²−2 beats its neighbours. Checking the small-case data, about 53% of values qualify, and the independence heuristic points to something around 45–50%, which is far above the 1.6% figure in the dossier.

I'm framing the next piece of the argument: the approaches that fail all need either an exponentially large lower bound on the largest prime factor, a smoothness event that's too rare, or a comparison that a sign symmetry kills. The family n = t²−2 sidesteps those, because two typical conditions can be checked, one of which Chebyshev handles for at least half the values.

Now I'm working through the first obstruction, the exponential families of the form 2^k − 1. If the solutions were finite, the largest-prime-factor function along these values would have to keep increasing, which forces the largest prime factor of 2^j − 1 to be compared against the cyclotomic values at larger l. That comparison would require the largest prime factor of 2^j − 1 to be at least about 2^{φ(l)}, which needs roughly j/log log j bits, and Stewart's result pins down the size of that prime factor too tightly for this to hold.

I'm double-checking the bound Φ_d(2) < 2^{φ(d)+2} by expanding the cyclotomic product over the divisors of d, since that inequality is what the size comparison rests on.

Now I'm checking the Mersenne case, where j is an odd prime and 2^j − 1 is prime.

I'm checking the Obstruction 2 logic now: the mirror version of the Erdős–Pomerance construction, where for odd N the two sides swap under b ↦ −b, so the first exceedance could land in a "valley" case rather than ascending or descending. I'm working through the smallest case N = 3, which requires comparing P(m²−m+1) against the neighbouring values.

I'm now pinning down the third obstruction: prime anchors, where for primes r < q there's a family of n = qc that always makes the largest prime factor of n exceed that of n+1, so descents come for free.

I'm checking the pigeonhole count over the residues a for a fixed prime r: both counts of a with P(ar±1) > r come out near (log 2)·r, so the two events have equal density and counting alone can't separate them. I also confirm that P(n+1) < q for n = qc, since n+1 = r·a with a < q.

I'm working out the weak spots in the write-up now: the proof sections still need filling in, and the Stewart citation needs a check before I rely on it.

Now I'm drafting the write-up's proof sections: I'll fix the notation with x and f(t) = t² − 2, and define the set G of values whose largest prime factor exceeds x, and then state the lemmas that feed into the bound.

Now I'm setting out the three lemmas for the second-moment argument: a local-maxima count bounding the number of strict local maxima by about x/2, a Chebyshev budget on the sum of log prime factors over the set G, and a cofactor estimate that I still need to finish stating.

Now I'm checking the lower bound on the number of good values: the cofactors get at least 7^j each, and with the Chebyshev budget from before, that pushes the count of solutions just past half of x.

Now I'm checking the final lower bound: the Chebyshev budget and the cofactor count together push the number of good values slightly past half of x. I'm also listing the hand-verified examples and the numerical checks I still want to run on the family t²−2.

I'm now setting up the numerical checks: confirming the Chebyshev budget ratio tends to 1 and estimating the constant C1, checking that the average log cofactor is around 0.56 log x, and measuring the local-maximum frequency against the expected 0.336. I also want to compare the two pigeonhole densities for the obstruction tests and tally the three first-exceedance outcomes for the b^{3^k} family, including N=3.
