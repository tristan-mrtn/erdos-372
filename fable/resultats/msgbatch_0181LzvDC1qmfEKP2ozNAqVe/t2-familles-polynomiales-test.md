# t2-familles-polynomiales-test

- Lot : `msgbatch_0181LzvDC1qmfEKP2ozNAqVe`
- Modèle : `claude-sonnet-5-5`, effort `low`, max_tokens 2000
- Jetons : entrée 2322, sortie 2000 (dont réflexion 1037)
- Coût : 0.0123 $
- Fin : `max_tokens`

---

## 1. Idea

I do not have a complete elementary proof. Below I reduce the problem in the Balog family to one precise lemma, say why the natural Pell/Størmer attempts fail, and give the checks to run.

In Balog's family, n = m²−1, n+1 = m², n+2 = m²+1. The requirement is

 max(P(m−1), P(m+1)) > P(m) > P(m²+1).

The first inequality holds for about half of all m, and for any m with P(m) ≤ √m, say, it is likely. The binding constraint is the second one: m must have a prime factor p larger than every prime factor of m²+1. Since m²+1 ≈ m², it must be p-smooth with p ≤ m.

## 2. Gap, and what I tried

**Structural attempt.** Take m = p·s with p prime and s small, so m²+1 is a number of size about p²s². We need it to be p-smooth. Any value of the form F(m) with F irreducible gives no way to force smoothness.

**Factoring the polynomial.** The Sophie Germain identity gives m = 2t², so m²+1 = 4t⁴+1 = (2t²+2t+1)(2t²−2t+1). Each factor has size about m, which is about t², while P(m) = P(t) ≤ t. So we would need both factors to be t-smooth, which is again a smoothness statement with no control.

**Pell/Størmer attempt.** Størmer's theorem says that for a fixed finite prime set S, there are only finitely many consecutive S-smooth pairs. This works against us. To have P(m²+1) < P(m) with P(m) → ∞, the prime set must grow with m, so Størmer gives nothing. Pell equations make m²+1 = D·y² have a controlled shape. But the prime factors of y are uncontrolled, and the relation of P(y) to P(m) for the Pell solution m is exactly the unknown.

**Exponential families.** For (p^K−2, p^K−1, p^K), the condition is P(p^K−2) > P(p^K−1) > p. With p = 2 the condition is P(2^{K−1}−1) > P(2^K−1) (here n+1 = 2^K−1 up to a shift, as you noted). The cyclotomic pieces Φ_d(2) have size about 2^{φ(d)}. Zsigmondy only gives P(Φ_d(2)) ≥ d+1, so the factors cannot be compared. Choosing K so that 2^K−1 is "smooth" would need P(Φ_K(2)) ≪ K^{O(1)}, which is false, since P(Φ_K(2)) ≡ 1 (mod K) is only forced to be at least K+1. In fact the opposite is expected.

**Precise missing lemma (the real obstruction).** The following would suffice. There are infinitely many pairs of integers (a, b) = (N, N+