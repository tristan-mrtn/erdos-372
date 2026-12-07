# t2-plan-lean

- Lot : `msgbatch_01LyWkzVyEsgo9hcqHDtyc4r`
- Modèle : `claude-fable-5-2`, effort `high`, max_tokens 128000
- Jetons : entrée 11595, sortie 84381 (dont réflexion 66308)
- Coût : 1.7340 $
- Fin : `end_turn`

---

## Réponse

# Lean 4 formalization plan for `HypDensite` (Erdős #372)

**Bottom line.** I recommend Write-up A, restructured so that every local count is an upper bound proved by an injection. I rechecked A and B by hand and found no error in either; nothing below has been compiled. The analytic core is a fully finite proof of Mertens for primes ≡ ±1 (mod 8), with no infinite series and no integrals. Estimated total: 1,800–2,300 lines.

## 0. Findings from re-checking the write-ups

- **Write-up A is correct.** Three simplifications make it cheaper in Lean:
  - The fact that ℓ_x is a single prime is never needed. It suffices to split log(x²−2) = sm + (rest), with rest ≥ 0, rest = 0 off A, and log(x²−2) ≤ 2 log X.
  - Step 4 does not need the preliminary bound |A| ≥ X/3. A one-line contradiction from 2|A| ≤ X works (§2).
  - Only upper bounds on counts are needed. So CRT is used only as injectivity of r ↦ (r mod q, r mod Q); no existence and no Hensel.
- **Write-up B is correct**, with one mismatch against `HypDensite`: its threshold is ℓ > x, not > x + 1. This costs at most 2 values of m and is harmless.
- **Mathlib's Dirichlet theorem does not replace (E2).** `not_summable_residueClass_prime_div` gives divergence of Σ log p/p, which does not imply divergence of Σ 1/p. Step 3 needs the two-sided Mertens estimate, and Step 1 needs its upper half.

## 1. Choice of variant

Variant A (fixed finite sieve by periodicity), for these reasons:

1. **Upper bounds only.** A needs "at most 2 classes mod p^j" and "at most ∏(q−2) residues mod ∏q". B needs two-sided counts (N(p) = 2x/p + O(1) and pair counts) plus variance algebra with x-dependent prime sets.
2. **Weaker analytic input.** A needs the Mertens upper bound and "every block (N, N²] carries Σ_{p∈Q} 1/p ≥ 1/8". B needs μ > 2 with explicit error control. Neither needs Abel summation with integrals if blocks are used.
3. **Constants.** A's constants are existential and never interact. B's margin (0.0008) forces explicit ε-management.

I looked for a cheaper tie-break and found none. Using x instead of X in log p_x ≤ 2 log x gains only O(X) and would need explicit Mertens constants. Lowering the peak density below ½ needs smooth-number estimates.

## 2. The proof in the form to be formalized

Notation: I = Icc 3 X, f(x) = x² − 2 in ℕ (truncated subtraction, harmless for x ≥ 2), Q = {p : p % 8 ∈ {1, 7}}, P_N = primes ≤ N.

- sm X x := Σ_{p ∈ P_{X+1}} v_p(f x)·log p.
- A X := {x ∈ I : X + 1 < maxPrimeFac (f x)}.

Steps:

- **(a)** For x ≥ 2: 0 ≤ sm ≤ log f(x) ≤ 2 log X (the last for x ≤ X). If x ∉ A then sm = log f(x). If q ≤ X+1 is prime and q ∣ f(x) then sm ≥ log q.
- **(b)** Σ_{x∈I} log f(x) ≥ 2X log X − 3X. Use x² − 2 ≥ x²/2 and log X! ≥ X log X − X.
- **(c)** ∃ C₁, Σ_{x∈I} sm X x ≤ X log X + C₁X.
- **(★)** With C₂ = max(C₁+3, 0): X log X − C₂X + Σ_{x∈A} sm ≤ 2 log X·|A|. Proof: Σ_I (log f − sm) = Σ_A (log f − sm) ≤ Σ_A (2 log X − sm).
- **(d) Sieve.** For a finite set S of primes in Q: #{x ∈ I : ∀ q∈S, q ∤ f(x)} ≤ X·∏(1−2/q) + ∏q.
- **(e)** For every K, T there is a finite S ⊂ Q of primes > K with Σ_{q∈S} 1/q ≥ T.
- **(f) Assembly.** Put D = 3C₂+3 and K = ⌈e^D⌉₊. Take S from (e) with T = 2, so ∏(1−2/q) ≤ e^{−4} ≤ 1/12. Take X ≥ max(3, sup S, 12∏q, e^{D/2}). The exceptional set B of (d) has |B| ≤ X/6. Every x ∈ A∖B has sm ≥ log q ≥ D. So Σ_A sm ≥ D(|A| − X/6). If 2|A| ≤ X, then (2 log X − D)|A| ≤ (2 log X − D)X/2, and (★) gives DX/3 ≤ C₂X, i.e. (C₂+1)X ≤ C₂X. Contradiction, so X < 2|A|.

**Step (c) in detail.** Let J_p = Nat.log p (X²), and N(m) = #{x∈I : m ∣ f(x)}. Then Σ_x v_p(f x) = Σ_{j∈Icc 1 J_p} N(p^j).

- p = 2: 4 ∤ x² − 2, so v₂ ≤ 1 and the contribution is ≤ X log 2.
- p odd, p ∉ Q: v_p = 0.
- p ∈ Q: N(p^j) ≤ 2X/p^j + 2. So the contribution is ≤ 2X log p/(p−1) + 2J_p log p.
- Bound for the "+2" terms: J_p log p ≤ 2 log X always, and J_p ≤ 3 if p·p > X. Hence 2J_p log p ≤ 6 log p + 4 log X·[p·p ≤ X].
- Summing: 2X(½ log(X+1) + C) + 6θ(X+1) + 4√X log X ≤ X log X + C₁X. No bound on π(X) is needed.

## 3. Lemmas in dependency order

Common preamble (not compiled):

```lean
namespace Erdos372
open Finset

def primesLE (N : ℕ) : Finset ℕ := (Ioc 0 N).filter Nat.Prime
def InQ (p : ℕ) : Prop := p % 8 = 1 ∨ p % 8 = 7
instance : DecidablePred InQ := fun _ => by unfold InQ; infer_instance
noncomputable def chi (n : ℕ) : ℝ := ((ZMod.χ₈ (n : ZMod 8) : ℤ) : ℝ)
noncomputable def L (M : ℕ) : ℝ := ∑ m ∈ Icc 1 M, chi m / m
noncomputable def sm (X x : ℕ) : ℝ :=
  ∑ p ∈ primesLE (X + 1), ((x ^ 2 - 2).factorization p : ℝ) * Real.log p
def A (X : ℕ) : Finset ℕ :=
  (Icc 3 X).filter (fun x => X + 1 < Nat.maxPrimeFac (x ^ 2 - 2))
```

Declarations marked **[?]** are ones I believe exist but whose exact name or signature I am not sure of.

### File 1: `Counting.lean` (pure ℕ/ℤ)

```lean
lemma card_le_of_pairwise_modEq {m X : ℕ} (hm : 0 < m) (T : Finset ℕ)
    (hX : ∀ x ∈ T, x ≤ X) (h : ∀ x ∈ T, ∀ y ∈ T, x ≡ y [MOD m]) :
    T.card ≤ X / m + 1

lemma modEq_or_dvd_add {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {j x y : ℕ}
    (hx : 2 ≤ x) (hy : 2 ≤ y) (hxd : p ^ j ∣ x ^ 2 - 2) (hyd : p ^ j ∣ y ^ 2 - 2) :
    x ≡ y [MOD p ^ j] ∨ p ^ j ∣ x + y

lemma card_dvd_le {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (j X : ℕ) :
    ((Icc 3 X).filter (fun x => p ^ j ∣ x ^ 2 - 2)).card ≤ 2 * (X / p ^ j + 1)

lemma not_four_dvd {x : ℕ} (hx : 2 ≤ x) : ¬ 4 ∣ x ^ 2 - 2

lemma inQ_of_dvd {p x : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hx : 2 ≤ x)
    (h : p ∣ x ^ 2 - 2) : InQ p
```

Sketches:

- `card_le_of_pairwise_modEq`, `modEq_or_dvd_add`: code in §5.
- `card_dvd_le`: if the filter T is empty, done. Otherwise pick x₀ ∈ T. Then T ⊆ T.filter (· ≡ x₀ [MOD p^j]) ∪ T.filter (p^j ∣ · + x₀) by `modEq_or_dvd_add`. Both parts are pairwise congruent; for the second, p^j ∣ x+x₀ and p^j ∣ y+x₀ give x ≡ y via `Nat.modEq_iff_dvd` and `dvd_sub`. Finish with `Finset.card_union_le` and the first lemma.
- `not_four_dvd`: `have : x^2 % 4 = 0 ∨ x^2 % 4 = 1` by cases on x % 4 with `Nat.pow_mod`, then `omega`.
- `inQ_of_dvd`: `haveI := Fact.mk hp`. Cast to `ZMod p` using `ZMod.natCast_eq_zero_iff` **[?]** (older name `ZMod.natCast_zmod_eq_zero_iff_dvd`) and `Nat.cast_sub`. This gives `IsSquare (2 : ZMod p)`; conclude with `(ZMod.exists_sq_eq_two_iff hp2).mp`.

### File 2: `Fact.lean` (logs and factorizations)

```lean
lemma factorization_eq_card {p n J : ℕ} (hp : p.Prime) (hn : n ≠ 0)
    (hJ : n < p ^ (J + 1)) :
    n.factorization p = ((Icc 1 J).filter (fun j => p ^ j ∣ n)).card

lemma log_eq_sum {n : ℕ} (hn : n ≠ 0) {P : Finset ℕ} (hP : n.primeFactors ⊆ P) :
    Real.log n = ∑ p ∈ P, (n.factorization p : ℝ) * Real.log p

lemma sum_le_log {n : ℕ} (hn : n ≠ 0) (P : Finset ℕ) :
    ∑ p ∈ P, (n.factorization p : ℝ) * Real.log p ≤ Real.log n
```

Sketches:

- `factorization_eq_card`: `hp.pow_dvd_iff_le_factorization hn` turns the filter into `Icc 1 v`. v ≤ J because p^v ∣ n (`Nat.ordProj_dvd`), `Nat.le_of_dvd`, and `Nat.pow_lt_pow_iff_right`. Then `Nat.card_Icc`.
- `log_eq_sum`: `Real.log_nat_eq_sum_factorization` **[?]**. Fallback: `Nat.factorization_prod_pow_eq_self`, `Real.log_prod`, `Real.log_pow`. Then `Nat.support_factorization` and `Finset.sum_subset`.
- `sum_le_log`: apply `log_eq_sum` to P ∪ n.primeFactors and `Finset.sum_le_sum_of_subset_of_nonneg`. This works for any finset P, since factorization vanishes at non-primes.

### File 3: `Elem.lean` (elementary real estimates)

```lean
lemma sum_log_div_le_two (N : ℕ) :
    ∑ n ∈ Icc 2 N, Real.log n / ((n : ℝ) * (n - 1)) ≤ 2
lemma sum_primes_log_div_le_two (N : ℕ) :
    ∑ p ∈ primesLE N, Real.log p / ((p : ℝ) * (p - 1)) ≤ 2
lemma geom_le {p : ℝ} (hp : 2 ≤ p) (J : ℕ) :
    ∑ j ∈ Icc 1 J, 1 / p ^ j ≤ 1 / (p - 1)
lemma geom_le' {p : ℝ} (hp : 2 ≤ p) (J : ℕ) :
    ∑ j ∈ Icc 2 J, 1 / p ^ j ≤ 1 / (p * (p - 1))
lemma theta_le (N : ℕ) : ∑ p ∈ primesLE N, Real.log p ≤ Real.log 4 * N
lemma log_factorial_ge (N : ℕ) (hN : 1 ≤ N) :
    N * Real.log N - N ≤ Real.log (N.factorial)
lemma log_factorial_le (N : ℕ) : Real.log (N.factorial) ≤ N * Real.log N
```

Sketches:

- `sum_log_div_le_two`: prove by induction (for N ≥ 1) the stronger statement Σ ≤ 2 − (log N + 2)/N. The step is, for n ≥ 2, (log(n−1)+2)/(n−1) − (log n+2)/n ≥ log n/(n(n−1)). This is equivalent to n·log(n/(n−1)) ≤ 2, which follows from `Real.log_le_sub_one_of_pos`.
- `sum_primes_log_div_le_two`: `Finset.sum_le_sum_of_subset_of_nonneg`, since primesLE N ⊆ Icc 2 N.
- `geom_le`, `geom_le'`: induction on J with the strengthened claim Σ_{j=1}^J p^{−j} = (1 − p^{−J})/(p−1).
- `theta_le`: `Chebyshev.theta_le_log4_mul_x` at x = N, after unfolding `Chebyshev.theta` and `Nat.floor_natCast`. **[?]**: I believe θ is defined as a sum over `Ioc 0 ⌊x⌋₊` filtered by `Nat.Prime`; `primesLE` is chosen to match, so adjust it if the definition differs.
- `log_factorial_ge`: `Stirling.le_log_factorial_stirling`, dropping the two nonnegative terms.
- `log_factorial_le`: `Nat.factorial_le_pow` **[?]** and `Real.log_pow`.

### File 4: `Mertens.lean`

Statements and proofs are in §4.

### File 5: `Sieve.lean`

```lean
lemma card_nonroots_le {q : ℕ} (hq : q.Prime) (hQ : InQ q) :
    ((range q).filter (fun a => ¬ a ^ 2 ≡ 2 [MOD q])).card ≤ q - 2

def goodRes (S : Finset ℕ) : Finset ℕ :=
  (range (∏ q ∈ S, q)).filter (fun r => ∀ q ∈ S, ¬ r ^ 2 ≡ 2 [MOD q])

lemma card_goodRes_le (S : Finset ℕ) (hS : ∀ q ∈ S, q.Prime ∧ InQ q) :
    (goodRes S).card ≤ ∏ q ∈ S, (q - 2)

lemma card_sieve_le (S : Finset ℕ) (hS : ∀ q ∈ S, q.Prime ∧ InQ q) (X : ℕ) :
    ((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card
      ≤ (X / ∏ q ∈ S, q + 1) * ∏ q ∈ S, (q - 2)

theorem sieve_upper (S : Finset ℕ) (hS : ∀ q ∈ S, q.Prime ∧ InQ q) (X : ℕ) :
    (((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card : ℝ)
      ≤ X * ∏ q ∈ S, (1 - 2 / (q : ℝ)) + ∏ q ∈ S, (q : ℝ)

lemma prod_le_exp (S : Finset ℕ) (hS : ∀ q ∈ S, 2 ≤ q) :
    ∏ q ∈ S, (1 - 2 / (q : ℝ)) ≤ Real.exp (-2 * ∑ q ∈ S, 1 / (q : ℝ))
```

Sketches:

- `card_nonroots_le`: with `Fact q.Prime`, InQ q implies q ≠ 2. `(ZMod.exists_sq_eq_two_iff _).mpr` gives r with 2 = r·r. Then r ≠ −r: otherwise 2r = 0, so r = 0 (2 is a unit), so 2 = 0. So `r.val` and `(-r).val` are two distinct elements of range q satisfying a² ≡ 2. Transfer with `ZMod.natCast_zmod_val` and `ZMod.natCast_eq_natCast_iff` **[?]** (older `ZMod.eq_iff_modEq_nat`). Conclude with `Finset.filter_card_add_filter_neg_card_eq_card` and `Finset.card_pair`.
- `card_goodRes_le`: `Finset.induction_on`. For `insert q S`, use `Finset.prod_insert` and the map r ↦ (r % q, r % Q) into `(nonroots q) ×ˢ goodRes S`.
  - Membership: `Nat.mod_modEq`, `Nat.ModEq.pow`, and `Nat.ModEq.of_dvd` with `Finset.dvd_prod_of_mem`.
  - Injectivity: `Nat.Coprime.prod_right` with `Nat.coprime_primes`, then `Nat.modEq_and_modEq_iff_modEq_mul` **[?]** and `Nat.ModEq.eq_of_lt_of_lt`.
  - Then `Finset.card_le_card_of_injOn`, `Finset.card_product`, `Nat.mul_le_mul`.
- `card_sieve_le`: inject x ↦ (x / Q, x % Q) into `range (X/Q+1) ×ˢ goodRes S`. For x ≥ 2, `Nat.modEq_iff_dvd'` converts q ∣ x²−2 to 2 ≡ x² [MOD q]. Q > 0 by `Finset.prod_pos`.
- `sieve_upper`: cast. Use (X/Q : ℕ) ≤ X/Q (`Nat.cast_div_le`), ∏(q−2) = Q·∏(1−2/q) in ℝ (`Finset.prod_mul_distrib`, q ≥ 7), and ∏(q−2) ≤ ∏q.
- `prod_le_exp`: `Finset.prod_le_prod` with `Real.add_one_le_exp (-2/q)`, then `Real.exp_sum`. Nonnegativity of each factor needs q ≥ 2.

### File 6: `Densite.lean`

```lean
lemma sm_nonneg (X x : ℕ) : 0 ≤ sm X x
lemma sm_le_log {X x : ℕ} (hx : 2 ≤ x) : sm X x ≤ Real.log ((x ^ 2 - 2 : ℕ) : ℝ)
lemma sm_eq_log {X x : ℕ} (hx : 2 ≤ x)
    (h : ¬ X + 1 < Nat.maxPrimeFac (x ^ 2 - 2)) :
    sm X x = Real.log ((x ^ 2 - 2 : ℕ) : ℝ)
lemma log_le_sm {X x q : ℕ} (hx : 2 ≤ x) (hq : q.Prime) (hqX : q ≤ X + 1)
    (hd : q ∣ x ^ 2 - 2) : Real.log q ≤ sm X x
lemma sum_log_ge (X : ℕ) (hX : 3 ≤ X) :
    2 * X * Real.log X - 3 * X ≤ ∑ x ∈ Icc 3 X, Real.log ((x ^ 2 - 2 : ℕ) : ℝ)
theorem sum_sm_le : ∃ C : ℝ, ∀ X : ℕ, 3 ≤ X →
    ∑ x ∈ Icc 3 X, sm X x ≤ X * Real.log X + C * X
theorem star : ∃ C : ℝ, 0 ≤ C ∧ ∀ X : ℕ, 3 ≤ X →
    X * Real.log X - C * X + ∑ x ∈ A X, sm X x ≤ 2 * Real.log X * (A X).card
theorem hypDensite : HypDensite
```

Sketches:

- `sm_le_log`: `sum_le_log`.
- `sm_eq_log`: `log_eq_sum` with P = primesLE (X+1). The inclusion `primeFactors ⊆ P` is the only place `maxPrimeFac` is used: p ∣ n and n ≠ 0 give p ≤ maxPrimeFac n. This should be `Nat.le_maxPrimeFac` **[?]**; I have not seen its signature.
- `log_le_sm`: `Finset.single_le_sum` and 1 ≤ v_q (`Nat.Prime.factorization_pos_of_dvd`).
- `sum_log_ge`: termwise log(x²−2) ≥ 2 log x − log 2. Then Σ_{Icc 3 X} log x = log X! − log 2 via `Finset.prod_Icc_id_eq_factorial` and `Real.log_prod`; then `log_factorial_ge` and log 2 ≤ 1.
- `sum_sm_le`: follows §2 step (c).
  - `Finset.sum_comm`, `Finset.mul_sum`.
  - `factorization_eq_card` with J = Nat.log p (X²), using `Nat.lt_pow_succ_log_self` and f(x) ≤ X².
  - `Finset.card_filter` and `sum_comm` give Σ_j N(p^j).
  - Case split p = 2 / ¬InQ p / InQ p, using `not_four_dvd`, `inQ_of_dvd` with `Nat.factorization_eq_zero_of_not_dvd`, and `card_dvd_le` with `geom_le`.
  - J_p·log p ≤ 2 log X from `Nat.pow_log_le_self`. J_p ≤ 3 when X < p·p from `Nat.log_lt_of_lt_pow`.
  - #{p : p·p ≤ X} ≤ `Nat.sqrt X` ≤ √X, and log X ≤ 2√X.
  - Finish with `sum_log_div_pred_Q` (§4), `theta_le`, and log(X+1) ≤ log X + 1.
- `star`: `Finset.sum_filter` plus the zero terms from `sm_eq_log`, then termwise log f ≤ 2 log X.
- `hypDensite`: obtain C from `star` and S from `exists_sieve_set ⌈exp D⌉₊ 2`. For N given, take X = max of N and the thresholds of §2(f). Then apply `sieve_upper`, `prod_le_exp`, `Finset.le_card_sdiff`, and `final_arith` (§5). For e⁻⁴ ≤ 1/12, use e ≥ 2 from `Real.add_one_le_exp 1`.

## 4. Mertens for primes ≡ ±1 (mod 8), in finite form

**Starting points in Mathlib:**

- `Nat.factorization_factorial` (Legendre).
- `Stirling.le_log_factorial_stirling`.
- `Chebyshev.theta_le_log4_mul_x`.
- `ZMod.χ₈` with `map_mul`, and `ZMod.χ₈_nat_eq_if_mod_eight` **[?]**.
- `Real.log_div_self_antitoneOn` **[?]**.
- `Finset.sum_Ioc_succ_top`.

Not used: L-functions, `tsum`, the integral form of Abel summation, von Mangoldt, ψ. L(1,χ) ≠ 0 is replaced by the finite bound L(N) ≥ 1/3.

```lean
theorem mertens_first (N : ℕ) (hN : 1 ≤ N) :
    |∑ p ∈ primesLE N, Real.log p / p - Real.log N| ≤ 3

lemma abel_ineq (c a : ℕ → ℝ) (M : ℕ) (B : ℝ)
    (hB : ∀ k, |∑ n ∈ Ioc M k, c n| ≤ B)
    (hmono : ∀ n, M < n → a (n + 1) ≤ a n) (hpos : ∀ n, M < n → 0 ≤ a n) (N : ℕ) :
    |∑ n ∈ Ioc M N, c n * a n| ≤ B * a (M + 1)

lemma chi_mul (m n : ℕ) : chi (m * n) = chi m * chi n
lemma chi_pow (m j : ℕ) : chi (m ^ j) = chi m ^ j
lemma abs_chi_le_one (n : ℕ) : |chi n| ≤ 1
lemma chi_prime {p : ℕ} (hp : p.Prime) :
    (if InQ p then (1 : ℝ) else 0) = (1 + chi p) / 2 - (if p = 2 then 1 / 2 else 0)
lemma abs_sum_chi_le (M k : ℕ) : |∑ n ∈ Ioc M k, chi n| ≤ 2
lemma abs_L_sub_le {M N : ℕ} (h : M ≤ N) : |L N - L M| ≤ 2 / ((M : ℝ) + 1)
lemma abs_L_le (M : ℕ) : |L M| ≤ 2
lemma L_ge (N : ℕ) (hN : 1 ≤ N) : (1 : ℝ) / 3 ≤ L N
lemma abs_T_le (N : ℕ) : |∑ n ∈ Icc 1 N, chi n * (Real.log n / n)| ≤ 2

lemma sum_multiples (F : ℕ → ℝ) {d : ℕ} (hd : 0 < d) (N : ℕ) :
    ∑ n ∈ (Icc 1 N).filter (fun n => d ∣ n), F n = ∑ m ∈ Icc 1 (N / d), F (d * m)

lemma log_eq_double_sum {n N : ℕ} (hn : 1 ≤ n) (hnN : n ≤ N) :
    Real.log n = ∑ p ∈ primesLE N, ∑ j ∈ Icc 1 (Nat.log 2 N),
      if p ^ j ∣ n then Real.log p else 0

theorem mertens_chi : ∃ C : ℝ, ∀ N : ℕ, 1 ≤ N →
    |∑ p ∈ primesLE N, chi p * Real.log p / p| ≤ C
theorem mertens_Q : ∃ C : ℝ, ∀ N : ℕ, 1 ≤ N →
    |∑ p ∈ (primesLE N).filter InQ, Real.log p / p - Real.log N / 2| ≤ C
theorem sum_log_div_pred_Q : ∃ C : ℝ, ∀ N : ℕ, 1 ≤ N →
    ∑ p ∈ (primesLE N).filter InQ, Real.log p / ((p : ℝ) - 1) ≤ Real.log N / 2 + C
theorem block : ∃ K₁ : ℕ, ∀ N : ℕ, K₁ ≤ N →
    (1 : ℝ) / 8 ≤ ∑ p ∈ ((Ioc N (N ^ 2)).filter Nat.Prime).filter InQ, 1 / (p : ℝ)
theorem exists_sieve_set (K : ℕ) (T : ℝ) : ∃ S : Finset ℕ,
    (∀ q ∈ S, q.Prime ∧ InQ q ∧ K < q) ∧ T ≤ ∑ q ∈ S, 1 / (q : ℝ)
```

### 4.1 `mertens_first`

1. **Factor log N!.** By `log_eq_sum` with n = N! and P = primesLE N: log N! = Σ_{p∈P_N} v_p(N!)·log p. The inclusion uses `Nat.Prime.dvd_factorial` (p ∣ N! ↔ p ≤ N).
2. **Legendre.** With b = Nat.log p N + 2, `Nat.factorization_factorial` gives v_p(N!) = Σ_{i∈Ico 1 b} N / p^i (ℕ division).
   - Upper: cast termwise with `Nat.cast_div_le`, then `geom_le`: v_p(N!) ≤ N/(p−1) = N/p + N/(p(p−1)).
   - Lower: keep only i = 1 (`Finset.single_le_sum`): v_p(N!) ≥ ⌊N/p⌋ > N/p − 1, from `Nat.lt_div_mul_add` **[?]** (a < a / b * b + b).
3. **Upper bound.** N·Σ log p/p − θ(N) ≤ log N! ≤ N log N. With `theta_le`: Σ log p/p ≤ log N + log 4 ≤ log N + 2.
4. **Lower bound.** N log N − N ≤ log N! ≤ N·Σ log p/p + N·Σ log p/(p(p−1)) ≤ N·Σ log p/p + 2N. So Σ log p/p ≥ log N − 3.

### 4.2 `abel_ineq`

Write C_n = Σ_{i∈Ioc M n} c i. By induction on k (`Finset.sum_Ioc_succ_top`, `ring`):

- Σ_{n∈Ioc M (M+k)} c n·a n = C_{M+k}·a(M+k+1) + Σ_{n∈Ioc M (M+k)} C_n·(a n − a(n+1)).
- Σ_{n∈Ioc M (M+k)} (a n − a(n+1)) = a(M+1) − a(M+k+1).

Then `Finset.abs_sum_le_sum_abs`, `abs_mul`, |C_n| ≤ B and a n − a(n+1) ≥ 0 give |…| ≤ B·a(M+k+1) + B·(a(M+1) − a(M+k+1)) = B·a(M+1). For N ≤ M the sum is empty, and 0 ≤ B comes from `hB M`.

### 4.3 Character facts

- `chi_mul`, `chi_pow`: `Nat.cast_mul`, `map_mul`, `map_pow`, `Int.cast_mul`.
- `abs_chi_le_one`: `∀ a : ZMod 8, |ZMod.χ₈ a| ≤ 1` by `decide`.
- `chi_prime`: `ZMod.χ₈_nat_eq_if_mod_eight` with p % 2 ≠ 0 for odd p; p = 2 separately.
- `abs_sum_chi_le`: first prove `∀ k, ∑ n ∈ range k, χ₈ n = t (k % 8)` in ℤ, with table t = ![0,0,1,1,0,0,−1,−1]. Induction on k: `Finset.sum_range_succ`, and the step reduces to a statement about r = k % 8 < 8 (`interval_cases` + `decide`), using that χ₈(k) depends on k % 8 (`ZMod.natCast_mod`). Then Ioc M k is a difference of two prefixes, each of absolute value ≤ 1.
- `abs_L_sub_le`: L N − L M = Σ_{Ioc M N} chi n·(1/n) (split Icc 1 N = Icc 1 M ∪ Ioc M N). Apply `abel_ineq` with a n = 1/n, B = 2.
- `abs_L_le`: the same with M = 0.
- `L_ge`: for N < 8, `interval_cases N` and `norm_num` (values 1, 1, 2/3, 2/3, 7/15, 7/15, 64/105). For N ≥ 8, L 8 = 64/105 and |L N − L 8| ≤ 2/9, so L N ≥ 366/945 > 1/3.
- `abs_T_le`: the terms n = 1, 2 vanish (log 1 = 0, chi 2 = 0). On Ioc 2 N use `abel_ineq` with a n = log n/n, antitone for n ≥ 3 by `Real.log_div_self_antitoneOn` and e < 3 (`Real.exp_one_lt_d9`). Bound: 2·(log 3)/3 ≤ 2.

### 4.4 `mertens_chi`, every manipulation

Let T = Σ_{n∈Icc 1 N} chi n·log n/n, J = Nat.log 2 N, P = primesLE N.

1. **Insert the log identity.** `log_eq_double_sum` comes from `log_eq_sum` and `factorization_eq_card`, with hJ from n ≤ N < 2^{J+1} ≤ p^{J+1}; the indicator sum is `Finset.sum_boole`.
   T = Σ_n (chi n/n)·Σ_{p∈P} Σ_{j∈Icc 1 J} [p^j ∣ n]·log p.
2. **Swap.** `Finset.mul_sum`, then `Finset.sum_comm` twice, then `Finset.sum_filter`:
   T = Σ_{p∈P} Σ_{j∈Icc 1 J} log p·Σ_{n∈Icc 1 N, p^j∣n} chi n/n.
3. **Reindex n = p^j·m.** `sum_multiples` is proved with `Finset.sum_nbij'` using (· / d) and (d * ·), with `Nat.mul_div_cancel'`, `Nat.mul_div_cancel_left`, `Nat.div_le_div_right`, `Nat.mul_div_le`. With `chi_mul`, `chi_pow`:
   inner sum = (chi p)^j / p^j · L(N / p^j).
4. **Split j = 1 from j ≥ 2.** Icc 1 J = {1} ∪ Icc 2 J (J ≥ 1 because P ≠ ∅ forces N ≥ 2):
   T = Σ_p (chi p·log p/p)·L(N/p) + R₂,
   with |R₂| ≤ Σ_p log p·Σ_{j∈Icc 2 J} p^{−j}·2 ≤ 2·Σ_p log p/(p(p−1)) ≤ 4. This uses `abs_L_le`, `abs_chi_le_one`, `geom_le'`, `sum_primes_log_div_le_two`.
5. **Replace L(N/p) by L(N).**
   Σ_p (chi p·log p/p)·L(N/p) = L(N)·S − E, where S = Σ_p chi p·log p/p and E = Σ_p (chi p·log p/p)·(L N − L(N/p)).
   By `abs_L_sub_le`, |L N − L(N/p)| ≤ 2/(⌊N/p⌋+1) ≤ 2p/N, since N < p·(N/p + 1) (`Nat.lt_mul_div_succ` **[?]**). Hence |E| ≤ (2/N)·Σ_p log p ≤ 2 log 4 ≤ 3.
6. **Conclude.** L(N)·S = T − R₂ + E, so |L N|·|S| ≤ 2 + 4 + 3 = 9. With `L_ge`, |S| ≤ 27.

### 4.5 `mertens_Q` and consequences

- `mertens_Q`: `Finset.sum_filter` and `chi_prime` give
  Σ_{p∈P, InQ p} log p/p = ½·Σ_P log p/p + ½·Σ_P chi p·log p/p − [2 ≤ N]·(log 2)/4.
  So C = 3/2 + 27/2 + 1 works.
- `sum_log_div_pred_Q`: log p/(p−1) = log p/p + log p/(p(p−1)); add `sum_primes_log_div_le_two` restricted to the filter.
- `block`: let C be from `mertens_Q` and K₁ = max(2, ⌈e^{8C}⌉₊). For N ≥ K₁:
  - primesLE(N²) = primesLE(N) ∪ primes in Ioc N (N²), disjoint (`Finset.Ioc_union_Ioc_eq_Ioc`, `Finset.filter_union`, `Finset.sum_union`).
  - So Σ_{block} log p/p ≥ (½ log N² − C) − (½ log N + C) = ½ log N − 2C.
  - Each term log p/p ≤ log(N²)·(1/p). Hence Σ_{block} 1/p ≥ (½ log N − 2C)/(2 log N) = ¼ − C/log N ≥ 1/8.
- `exists_sieve_set`: let K₀ = max(K, K₁, 2). Prove by induction on m that the Q-primes in Ioc K₀ (K₀^(2^m)) have Σ 1/p ≥ m/8. Step: Ioc K₀ (K₀^(2^(m+1))) = Ioc K₀ (K₀^(2^m)) ∪ Ioc (K₀^(2^m)) ((K₀^(2^m))^2), by `pow_succ`, `pow_mul`; apply `block` at N = K₀^(2^m) ≥ K₁. Take m = ⌈8T⌉₊.

## 5. Lean code (none of it compiled)

```lean
-- NOT COMPILED
lemma card_le_of_pairwise_modEq {m X : ℕ} (hm : 0 < m) (T : Finset ℕ)
    (hX : ∀ x ∈ T, x ≤ X) (h : ∀ x ∈ T, ∀ y ∈ T, x ≡ y [MOD m]) :
    T.card ≤ X / m + 1 := by
  have hinj : Set.InjOn (fun x : ℕ => x / m) (T : Set ℕ) := by
    intro x hx y hy hxy
    have h1 : x % m = y % m := h x hx y hy
    have h2 : x / m = y / m := hxy
    calc x = m * (x / m) + x % m := (Nat.div_add_mod x m).symm
      _ = m * (y / m) + y % m := by rw [h1, h2]
      _ = y := Nat.div_add_mod y m
  have hmaps : ∀ x ∈ T, x / m ∈ Finset.range (X / m + 1) := fun x hx =>
    Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (hX x hx)))
  simpa using Finset.card_le_card_of_injOn (fun x => x / m) hmaps hinj
```

```lean
-- NOT COMPILED
lemma modEq_or_dvd_add {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {j x y : ℕ}
    (hx : 2 ≤ x) (hy : 2 ≤ y) (hxd : p ^ j ∣ x ^ 2 - 2) (hyd : p ^ j ∣ y ^ 2 - 2) :
    x ≡ y [MOD p ^ j] ∨ p ^ j ∣ x + y := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · left; simp [Nat.modEq_one]
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hx2 : 2 ≤ x ^ 2 := by nlinarith
  have hy2 : 2 ≤ y ^ 2 := by nlinarith
  have hxZ : ((p : ℤ) ^ j) ∣ (x : ℤ) ^ 2 - 2 := by
    have := Int.natCast_dvd_natCast.mpr hxd
    rwa [Nat.cast_pow, Nat.cast_sub hx2, Nat.cast_pow, Nat.cast_ofNat] at this
  have hyZ : ((p : ℤ) ^ j) ∣ (y : ℤ) ^ 2 - 2 := by
    have := Int.natCast_dvd_natCast.mpr hyd
    rwa [Nat.cast_pow, Nat.cast_sub hy2, Nat.cast_pow, Nat.cast_ofNat] at this
  have hprod : ((p : ℤ) ^ j) ∣ ((y : ℤ) - x) * ((x : ℤ) + y) := by
    have h := dvd_sub hyZ hxZ
    have e : ((y : ℤ) ^ 2 - 2) - ((x : ℤ) ^ 2 - 2) = ((y : ℤ) - x) * (x + y) := by ring
    rwa [e] at h
  by_cases hadd : (p : ℤ) ∣ (x : ℤ) + y
  · by_cases hsub : (p : ℤ) ∣ (y : ℤ) - x
    · exfalso
      have h2y : (p : ℤ) ∣ ((2 * y : ℕ) : ℤ) := by
        have h := dvd_add hadd hsub
        have e : ((x : ℤ) + y) + ((y : ℤ) - x) = ((2 * y : ℕ) : ℤ) := by push_cast; ring
        rwa [e] at h
      have h2y' : p ∣ 2 * y := Int.natCast_dvd_natCast.mp h2y
      have hpy2 : p ∣ y ^ 2 - 2 := (dvd_pow_self p hj.ne').trans hyd
      rcases (Nat.Prime.dvd_mul hp).mp h2y' with h | h
      · exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h)
      · have h3 : p ∣ y ^ 2 := dvd_pow h two_ne_zero
        have h4 : p ∣ y ^ 2 - (y ^ 2 - 2) := Nat.dvd_sub h3 hpy2  -- arg form [?]
        have h5 : y ^ 2 - (y ^ 2 - 2) = 2 := by omega
        rw [h5] at h4
        exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h4)
    · right
      have h := hpZ.pow_dvd_of_dvd_mul_left j hsub hprod
      exact_mod_cast h
  · left
    have h := hpZ.pow_dvd_of_dvd_mul_right j hadd hprod
    exact Nat.modEq_iff_dvd.mpr (by exact_mod_cast h)
```

Notes on this block: `Prime.pow_dvd_of_dvd_mul_left/right` **[?]**; I recall `(hp : Prime p) (n : ℕ) (h : ¬p ∣ a) (h' : p ^ n ∣ a * b) : p ^ n ∣ b` and the symmetric version. `Nat.dvd_sub` has changed its argument list across versions.

```lean
-- NOT COMPILED: the two identities behind abel_ineq
lemma abel_identity (c a : ℕ → ℝ) (M k : ℕ) :
    ∑ n ∈ Finset.Ioc M (M + k), c n * a n
      = (∑ n ∈ Finset.Ioc M (M + k), c n) * a (M + k + 1)
        + ∑ n ∈ Finset.Ioc M (M + k),
            (∑ i ∈ Finset.Ioc M n, c i) * (a n - a (n + 1)) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : M ≤ M + k := Nat.le_add_right M k
    rw [← add_assoc]
    simp only [Finset.sum_Ioc_succ_top h]
    rw [ih]; ring

lemma telescope (a : ℕ → ℝ) (M k : ℕ) :
    ∑ n ∈ Finset.Ioc M (M + k), (a n - a (n + 1)) = a (M + 1) - a (M + k + 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← add_assoc, Finset.sum_Ioc_succ_top (Nat.le_add_right M k), ih]; ring
```

```lean
-- NOT COMPILED: the only real arithmetic of the final assembly
lemma final_arith {X a s C D lX : ℝ} (hX : 0 < X) (hD : D = 3 * C + 3)
    (hl : D ≤ 2 * lX)
    (hstar : X * lX - C * X + s ≤ 2 * lX * a)
    (hs : D * (a - X / 6) ≤ s) : X < 2 * a := by
  by_contra hcon
  have h2 : a ≤ X / 2 := by linarith [not_lt.mp hcon]
  have h1 : (2 * lX - D) * a ≤ (2 * lX - D) * (X / 2) :=
    mul_le_mul_of_nonneg_left h2 (by linarith)
  subst hD
  nlinarith [h1, hstar, hs, hX]
```

(The conclusion is linear in the monomials X·lX, C·X, C·a, lX·a, so `linarith` after `ring_nf at *` should also work.)

```lean
-- NOT COMPILED: top-level skeleton
theorem hypDensite : HypDensite := by
  obtain ⟨C, hC0, hstar⟩ := star
  set D : ℝ := 3 * C + 3 with hD
  obtain ⟨S, hS, hT⟩ := exists_sieve_set ⌈Real.exp D⌉₊ 2
  intro N
  -- thresholds: 3, N, S.sup id, 12 * ∏ q ∈ S, q, ⌈exp (D/2)⌉₊
  refine ⟨max (max N 3) (max (S.sup id) (max (12 * ∏ q ∈ S, q) ⌈Real.exp (D / 2)⌉₊)),
    le_trans (le_max_left _ _) (le_max_left _ _), ?_⟩
  -- 1. `sieve_upper` + `prod_le_exp` + hT : the exceptional set has card ≤ X/6
  -- 2. x ∈ A X \ exceptional ⇒ D ≤ sm X x   (`log_le_sm`, q > ⌈exp D⌉₊, q ≤ X+1)
  -- 3. hence D * ((A X).card - X/6) ≤ ∑ x ∈ A X, sm X x  (`Finset.le_card_sdiff`, `sm_nonneg`)
  -- 4. `final_arith` with lX = log X, then `exact_mod_cast`
  sorry
```

## 6. Size estimates and risks

| Part | Content | Lines (est.) |
|---|---|---|
| `Counting.lean` | 5 lemmas | 150–200 |
| `Fact.lean` | 3 lemmas | 100–150 |
| `Elem.lean` | convergent sum, geometric, θ, factorial | 150–200 |
| `Mertens.lean` §4.1 | `mertens_first` | 150–200 |
| `Mertens.lean` §4.2–4.3 | Abel, chi, L | 250–300 |
| `Mertens.lean` §4.4 | `mertens_chi` | 250–350 |
| `Mertens.lean` §4.5 | Q, block, sieve set | 200–250 |
| `Sieve.lean` | 5 lemmas | 200–250 |
| `Densite.lean` | sm lemmas, `sum_sm_le`, star, final | 400–500 |
| **Total** | | **≈ 1,800–2,300** |

**Risks, in decreasing order:**

1. **`sum_sm_le` (≈ 250 lines).** No mathematical risk. The cost is three-way case analysis under a double sum, ℕ→ℝ casts of ℕ-division, and the `Nat.log p (X^2)` bookkeeping. Mitigation: first prove a per-prime lemma `∑ x ∈ Icc 3 X, v_p(f x) * log p ≤ g X p` with g an explicit if-then-else, then sum.
2. **`mertens_chi` steps 2–4.** Sum swaps with dependent filters. Mitigation: keep `if p ^ j ∣ n then … else 0` (no filters) until after `sum_comm`, and convert with `Finset.sum_filter` only at step 3.
3. **API drift.** All items marked [?], plus the defining unfolding of `Chebyshev.theta`. Each has a short fallback proof.
4. **`maxPrimeFac`.** Only one fact is needed (prime p ∣ n, n ≠ 0 ⇒ p ≤ maxPrimeFac n). If `Nat.le_maxPrimeFac` has a different shape, this is the single adaptation point, inside `sm_eq_log`.
5. **Truncated subtraction x ^ 2 - 2.** Always carry `2 ≤ x`. Convert to ℤ or `ZMod` once per lemma (`Nat.cast_sub`), and to `Nat.ModEq` in the sieve (`Nat.modEq_iff_dvd'`).
6. **`decide` on `ZMod.χ₈`.** If `abs_chi_le_one` or the prefix-sum table does not reduce, define chi by `if`-on-`n % 8`, prove multiplicativity by `Nat.mul_mod` and `decide` on 64 cases, and drop `ZMod.χ₈`.
7. **Constants.** All are existential except 3 (Mertens I), 2 (convergent sum), 1/3 (L), 1/8 (block). I checked these four by hand; if one is off, only its local consumer changes.

**Suggested order of work:** `Counting` → `Sieve` (independent of analysis; validates the injection approach early) → `Elem` → `mertens_first` → Abel/chi/L → `mertens_chi` → `Densite`. The statement `exists_sieve_set` can be assumed as a hypothesis while `Densite.lean` is developed in parallel.

---

## Réflexion renvoyée par l'API (résumé, non vérifié)

> Résumé de la réflexion du modèle, produit par l'API : ce n'est pas la réflexion complète, et rien n'y est vérifié. Ne rien en citer sans l'avoir testé (`scripts/`).

I'm going to start by checking the math in Write-up A, beginning with the bound on the sum of log s_x over the set I, which I need to see whether it holds with the stated constants.

I'm checking the bound on the prime-power counts: for primes p ≡ ±1 mod 8 the residue-class count gives a term of 2X log p/(p−1) plus 4 log X, and summing over p ≤ X+1 needs the upper half of Mertens' estimate to bound the first part by X log X. I'm also verifying the lower bound on the sum of log f(x), which follows from f(x) ≥ (x−1)² and gives roughly 2X log X − 2X, and then starting on the (★) comparison.

I'm now checking the bound on the count of x with small s_x, which needs the divergence of the sum of 1/q over primes q ≡ ±1 mod 8 to get the ε-estimate.

I'm checking whether the divergence of the sum of 1/p over primes p ≡ ±1 mod 8 follows from the Mertens-type lower bound on the log p/p sums in dyadic blocks, since Mathlib's residue-class result only gives divergence for log p/p.

I'm checking the final constants: with K = exp(4C₂+8) and ε = 1/12, at least X/4 elements of A have s_x > K, which pushes Σ log s_x past C₂X+2X and gives |A| ≥ X/2 + X/log X. I'm also noting that Write-up A needs two Mertens-type estimates, one upper bound for Step 1 and one two-sided for the divergence in Step 3, and I'm wondering whether there's a cheaper way to get strictly more than half.

I'm now looking at whether the threshold can be handled differently: using each x's actual size, so that log p_x is bounded by log(x²−2) minus log s_x, rather than by the uniform 2 log X.

I'm checking whether the bound on the sum of log p_x over A can be pushed to the needed constant: the upper bound on |A| forces the average of log x over the top half, and the numerics suggest the constant term is comfortably below that threshold.

I'm weighing whether the gap could be closed by a different route: the true constant looks favorable, but making it explicit in the Mertens estimate for progressions would be too hard to formalize. So I'm looking for a second way to gain a main-term improvement, or at least a log-level one, by showing that the sum of log s_x over A is large for most elements.

I'm weighing a different way to handle the gap: instead of a deterministic count, I could use a second-moment or Turán-style argument over a finite set of primes q ≡ ±1 mod 8, which would avoid the CRT counting. That's cleaner to state but still needs careful bookkeeping in Lean.

I'm weighing a first-moment route for Step 3 that avoids the CRT counting, by starting from the exact identity that splits the log-sum of f over I into the s_x part and the p_x part.

I'm now writing the lower bound on Σ_{x∈A} log s_x by subtracting the contribution of the x outside A from the full sum over I, and bounding each excluded term by 2 log X. That gives a bound of about 2 log X · |A| − X log X − O(X) on the sum over A.

I'm weighing an alternative to the CRT count: the classical trick that for a prime p > X+1 dividing f(x), the same p also divides f(p−x), so the pairing could give extra structure without needing the residue-class bookkeeping.

I'm considering a first-moment bound for the s_x > K step: counting how many x have some prime factor in (K, z] via the sum of 2/q. That sum can be large, though, so a first moment alone doesn't settle it.

I'm looking at a different tie-break now: instead of counting the x with zero prime factors in the range, I'd look at the peaks side and try to show that peaks have density below one half, using pairs of consecutive non-peaks.

I'm weighing whether peaks can be shown to have density below one half by finding positive-proportion pairs of adjacent non-peaks, perhaps among even-odd pairs where neither value is unusually smooth.

I'm considering whether a different tie-break on the Chebyshev side could work, where the requirement is only that P(x²−2) exceed x+1 rather than the full threshold, since the stated target is HypDensite but a simpler variant may suffice.

I'm considering whether a gain could come from the fact that the large prime p_x is smaller than x² for x away from the top of the range, since that would shave the uniform 2 log X bound.

I'm checking whether the sum of log p_x over A can be bounded more tightly by using each x's actual size, since p_x is at most x², and working out the resulting O(X) gain. It comes to only a linear-order improvement that depends on explicit constants, so that route doesn't close the gap.

I'm now looking for a cheaper way to show that s_x is usually large on A, since that would avoid the full CRT machinery. The condition to rule out is that f(x)/s is prime for many x with small s, and any such argument seems to need a sieve by small primes anyway.

I'm weighing how to count the residues directly: a CRT argument over the primes q with two roots of t² ≡ 2 gives the density of admissible x, and the counting itself could be done in Lean via `ZMod.chineseRemainder` by induction on the prime set.

I'm weighing a way to count the admissible residues directly, using the Chinese remainder theorem over a finite set of primes with two square roots of 2, and then counting integers in an interval by residue class in Lean. I'm also considering an inductive sieve over a set of primes instead, which avoids the CRT but needs a weaker bound.

I'm working out how to make the sieve bound concrete: for an arithmetic progression with difference coprime to the primes in S, I'd count the t with no prime in S dividing f(a+dt), and I'd need two-sided estimates so the induction over S goes through.

I'm now considering a second-moment (Turán-style) argument over a fixed finite set of primes, which would require counting x that are divisible by two such primes at once, and I'm checking whether that count can be done by reducing to an arithmetic progression.

I'm now weighing a second-moment, Turán-style argument for the upper bound, which needs the sums of f and f² over the range to be controlled. I'm also comparing that with the approach in write-up B, which relies on a two-sided Mertens estimate over a growing set of primes to make the mean large enough.

I'm weighing whether a second-moment argument or a CRT counting argument is easier to formalize in Lean, since the Turán-style route would need pair counts over a fixed finite set of primes.

I'm noting that the periodicity of the predicate "no q in S divides x²−2" with period Q = ∏S gives the count over one period, and that the count over [1,X] is then at most (X/Q + 1) times that. I'm checking whether Mathlib's periodic-count lemma for intervals can be applied directly to this.

Now I'm working out how the count of residues for the full set of primes splits into a product over the individual primes, using the Chinese remainder theorem to combine the counts for each prime.

I'm working out the CRT count for the residues: showing that the count of z in ZMod q with z² ≠ 2 is at most q − 2 only needs two distinct square roots of 2, r and −r, which I can get directly since q is an odd prime.

I'm now thinking about working directly in the product ring, using a map from x to its residues modulo each prime in the finite set S, with the CRT for pairwise coprime moduli. I believe Mathlib's `ZMod.prodEquivPi` gives that isomorphism, though I still need to confirm the exact statement.

I'm checking whether the Turán route would work with a fixed set of primes, where I'd need a lower bound on the count of x divisible by each prime and an upper bound on the pair counts, which hinges on there being at most two roots modulo each prime and four modulo each pair.

I'm comparing the Turán-style second-moment route with the CRT product route, and I'm leaning toward the product because it gives the bound directly. I'd still need ∏(1−2/q) ≤ exp(−Σ2/q), which follows from `Real.add_one_le_exp`.

I'm checking whether a much simpler sieve could work: if I only need the fraction of admissible x to drop below one half, I could take every prime in a large range above some fixed bound K, since the product of (1 − 2/q) over those primes would then be small enough.

I'm now thinking about whether a Chebyshev-style count restricted to an arithmetic progression could give the lower bound I need, since a weighted sum over the primes in S would only work if A were evenly spread across residue classes, which I haven't shown yet.

I'm testing whether a per-residue-class Chebyshev count could work, but the error from the small primes would be O(X), the same order as the main term, so that route doesn't close.

I'm checking the sieve step: if x is in A and s_x is at most K, then no prime q between K and z can divide f(x), since q can't divide s_x and can't equal p_x. That means x has to avoid a root of t² ≡ 2 modulo each such q, so I can restructure the Lean proof to state that avoidance directly rather than decomposing s_x and p_x.

I'm now reformulating the argument so it's easier to express in Lean: writing f(x) = x² − 2 as a product of prime powers, so that log f(x) becomes a sum over its prime factors weighted by their exponents.

I'm weighing a von Mangoldt route: since the sum of Λ over the divisors of n gives log n, I could write the sum of log f(x) over the interval as a double sum over divisors and count how often each divisor d divides f(x).

I'm splitting the divisors of f(x) by whether they are small or large relative to X+1, since a prime power of a small prime can still exceed X+1.

I'm now splitting the divisors of f(x) into those at most X+1 and those above it, since a prime power of a small prime can still exceed X+1 and break the argument that large factors must be primes. That would mean a term like p² dividing f(x) could contribute even when x has no prime factor above X+1, so I'd need to bound those prime-power contributions separately.

I'm setting up the split of log f(x) over its prime factors, separating primes at or below X+1 from those above it. Prime powers p^j with j ≥ 2 and p^j > X+1 still need their own bound, so I'll handle those separately.

I'm splitting log f(x) into a small part over primes at most X+1 and a large part over primes above X+1, defining each as a sum of exponent times log p. I'm noting that if x is outside A, no prime factor exceeds X+1, so the large part is zero, and I'm checking how the maximal prime factor's bound gives that.

I'm now writing the bound on the large part: since the small and large pieces add up to log f(x) ≤ 2 log X, the large part is at most 2 log X minus the small part, and summing over the set A gives a lower bound in terms of X log X and a constant times X.

I'm now setting up the bound on the small part: the sum of log p over small primes with their multiplicities in f(x), where each exponent can be counted as the number of prime powers dividing f(x).

I'm weighing whether to split the divisors of f(x) by their smallest prime factor relative to X+1, so that the small and large parts of log f(x) are defined directly through the von Mangoldt sum.

I'm now bounding the small part by swapping the sums, so each divisor d is counted against how many x in the interval it divides, using that d can be at most X² since f(x) ≤ X².

I'm weighing a divisor-based sum over prime powers against a factorization-based split, and I'm leaning toward the factorization version, where the small part is a sum over all primes up to X+1 weighted by their multiplicities in f(x).

I'm now writing the bound on the small part by summing the exponents of each prime p up to X+1 over the interval, expressing each exponent as a count of the powers of p dividing f(x), with the cutoff J chosen as a fixed logarithm of X².

I'm now working out the bound on the prime-power counts, where each exponent v_p(n) can be written as a sum of indicators that p^j divides n, with j running up to a cutoff J chosen so that p^J stays below X².

I'm checking how the Lean lemma for bounding the valuation of f(x) by counting the powers p^j that divide it would go, since that depends on the right Mathlib bound relating the factorization to the log.

I'm checking how to bound the count of x with p^j dividing x² − 2, since the bound N(p^j) ≤ 2(X/p^j + 1) only helps if those counts vanish for primes p ≡ ±3 mod 8. Without that vanishing, summing over all primes would give about 2X log X, which is too large.

I'm working out how to count the x with m dividing x² − 2, by showing the solutions fall into a couple of residue classes, so the count is bounded by a constant times X/m plus a constant.

I'm working out how to count the x with p^j dividing x² − 2: any two solutions are congruent to ±each other mod p^j, so the set lies in at most two residue classes, and each class contributes at most X/m + 1 values, with a Mathlib counting lemma to finish it.

I'm working out the count of x up to X+1 that satisfy a congruence modulo r, using the Mathlib lemma that counts solutions over a range.

I'm working out a counting bound: a set of naturals in the range up to X that are pairwise congruent mod m has at most about X/m + 1 elements, and I could prove that directly by mapping each element to x / m.

I'm settling on a self-contained counting lemma: any set of naturals up to X that are pairwise congruent mod m has at most X/m + 1 elements, proved by mapping each element to x / m. For the ± case I'll split the solutions into two classes, one congruent to x₀ and one congruent to −x₀ mod m, and apply the lemma to each.

I'm now working out the key lemma: for an odd prime p and naturals x, y with p^j dividing both x²−2 and y²−2, the difference x−y or the sum x+y must be divisible by p^j, since p cannot divide both factors.

I'm now recalling the Mathlib lemmas for pulling a prime power out of a product, namely `Prime.pow_dvd_of_dvd_mul_left` and its right-hand version, which should let me transfer divisibility to one factor. I'm also noting the Mertens-type bound I still need for primes that are ±1 mod 8, which I'll come back to in the next step.

I'm bounding the sum of log p/(p−1) over primes ≡ ±1 mod 8, splitting it into the log p/p part plus a remainder term log p/(p(p−1)). That remainder needs to be bounded by a constant, and I'm looking for a telescoping estimate that makes the partial sums converge.

I'm working out whether the bound on the log term for primes ≡ ±1 mod 8 can be made to converge, so I'm checking a comparison of log n/(n(n−1)) against a telescoping sequence in √n. Using log n ≤ 2√n − 2 from the log-minus-one inequality, I'm confirming the pieces line up for n ≥ 2.

I'm weighing a different route: instead of bounding each prime separately, I'd sum over all prime powers d ≤ X² with the von Mangoldt weight, so the Mertens-type estimate would be on Λ(d)/d restricted to residues ±1 mod 8.

I'm now looking at whether the sum of log p/(p(p−1)) over the primes can be bounded by a constant, which would mean either working with the von Mangoldt weights on prime powers or proving one convergent estimate directly.

I'm considering a cruder route for the higher prime powers, bounding the sum over j ≥ 2 of N(p^j) directly, which would give 2X/(p(p−1)). That still leaves a convergent sum of log p/(p(p−1)) over primes to bound, so I'm weighing whether a summability argument or a Λ-based Mertens estimate is the cleaner way to get there.

I'm comparing the sum of log p/(p(p−1)) over primes against the sum over prime powers weighted by Λ(d)/d, since the Mertens-type bound for Λ already covers the higher powers.

I'm working out the upper bound on the prime-power sum, where I'd restrict to residue classes with a character χ so that the sum over d with χ(d)=1 is roughly half of log y, and then use that to bound the primes p in the relevant set up to X+1.

I'm seeing that the sum over primes up to X+1 picks up a factor of two too much if I use the half-log bound over all prime powers up to X². So I need to split off the prime powers whose values land between X+1 and X², since each of those contributes only a small amount.

I'm weighing whether a Chebyshev-based estimate on the prime powers would avoid the convergent series, but it looks more complicated to formalize, so I'll keep the bounded-partial-sums lemma for Σ log n/(n(n−1)) and look for a telescoping bound on each term.

I'm testing a different upper bound for the log term, using h(n) = (log n + 2)/n as a telescoping function so that the sum over n stays bounded.

I'm checking that the telescoping bound holds, since h(n−1) − h(n) dominates log n/(n(n−1)) for n ≥ 2, which would make the partial sums at most 2.

I'm finishing the bound for the convergent sum, then moving on to the lower Mertens estimate for primes ≡ ±1 mod 8 so I can pick the sieving set.

I'm checking whether Mathlib's `not_summable_residueClass_prime_div` can stand in for the plain Σ1/p divergence over primes ≡ 1 mod 8, since I need the reciprocal sum to diverge to pick the sieving set.

I'm checking whether the log p/p divergence over primes in a residue class is enough to drive the sieve product down, since Mathlib gives that divergence rather than the plain 1/p version I was after. I'm considering whether the weighted sum Σ_{x∈A} log s_x can be bounded below directly using the log-weighted divergence instead.

I'm checking whether the sieve product can be kept small using only the log-weighted sums over the chosen primes. The idea is to count how much weight the primes in S contribute, since that total can be driven up even without knowing the plain 1/q sum diverges.

I'm weighing whether the lower Mertens bound for primes ≡ ±1 mod 8 is actually needed, since the variance approach doesn't concentrate well for log-weighted sums over a sieving set.

I'm checking whether the Mertens upper bound on primes in the residue class, together with the divergence of the log-weighted sum, forces the plain sum of 1/p to diverge too. It doesn't follow logically, since a sparse set of primes could keep the log-weighted partial sums under ½ log y while its reciprocal sum still converges.

I'm checking the lower Mertens-type bound for the primes in the residue class Q, since the upper bound alone won't force the reciprocal sum to diverge. I'm working toward writing the sum over Q as half of the full prime sum plus half of the character-weighted sum, minus the small correction from p = 2.

I'm checking whether Mathlib's Dirichlet machinery can give the bounded character-weighted sum over primes more cheaply, since the elementary route needs L(1,χ) to be nonzero for the character mod 8. I'm looking at whether `DirichletCharacter.LFunction_apply_one_ne_zero` covers the specific character I need.

I'm now working out an elementary proof of the character-weighted Mertens estimate, defining χ on residues mod 8 and checking whether Mathlib's existing `ZMod.χ₈` can replace my own definition.

I'm settling on χ₈ from Mathlib, since its multiplicativity comes for free, and I'm planning to state the Mertens-type estimates for natural N so the sums stay finite over Icc 1 N.

I'm working through the Mertens-type estimate for Λ: rewriting the sum over divisors as Σ Λ(d)⌊N/d⌋, then bracketing it by N·Σ Λ(d)/d minus ψ(N) on one side and N·Σ Λ(d)/d on the other. Combined with the log N! asymptotics and the bound on ψ(N), this gives a two-sided estimate for Σ Λ(d)/d of roughly log N up to a constant.

I'm now checking whether Mathlib already has the identity that rewrites the sum of Λ(d) weighted by ⌊N/d⌋ as log N!, since that would save me proving it. I'm setting up the double sum over divisors that I'd need if it doesn't.

I'm checking whether Mathlib already has the identity that sums Λ over divisors weighted by N/d, with a lemma like `sum_Ioc_mul_zeta_eq_sum` that would avoid proving the divisor rearrangement myself.

I'm checking whether Mathlib already has the identity that sums over the divisor pairs weighted by N/n, so I don't have to prove the rearrangement myself. If it doesn't, I'd fall back to a direct argument with `Finset.sum_comm'` and the counting lemma for multiples. Then I'll turn to the prime-power terms, where the difference between the sums over primes and over all prime powers is what I need to control.

I'm now checking whether the prime-power terms can be handled in Λ form directly, so I don't have to separately control the sum over non-prime prime powers.

I'm now summing the Λ-weighted counts over prime powers d up to X², restricted to those whose smallest prime factor is at most X+1 and lies in the residue class Q, since only those can divide f(x) with 2 a square mod d.

I'm bounding the prime-power terms with a count of Λ-weighted divisors up to X², but the plain Λ-form is awkward here because ψ(X²) is far too large. The cleaner route is to compare the sum over prime powers with at most X+1 as a prime to π(X+1)·2 log X.

I'm working out how to get the bound on the number of primes up to N, since I need π(N)·log N to be at most a constant times N. Mathlib's θ bound can be combined with a split at √N to get that, though I'm not yet sure whether Mathlib already has a direct lemma for it.

I'm now bounding the prime-power terms differently: for primes p^j above X, each residue class has at most one element in the range, so the count is at most 2, and for p^j up to X the count is at most 4X/p^j.

I'm splitting the prime-power error terms by exponent: for j=1 the extra 2 per prime sums to something controlled by the Chebyshev θ bound, so no prime-counting estimate is needed there. For higher exponents j≥2 I still have to count how many primes p ≤ X+1 admit p^j ≤ X², which is the part I'm checking now.

I'm now recognising that the j=2 prime powers also contribute a 2θ(X) term, and that for higher exponents the total error across all j comes to something like 2[θ(X+1) + ψ(X²) − θ(X²)].

I'm now weighing a bound on ψ(X²) − θ(X²), since the crude psi-minus-theta estimate gives 4X log X, which is too large. The true size is around √y, so I'd need to derive an O(√y) bound from θ(√y) and the cube-root pieces, or use a π-type estimate instead.

I'm splitting the primes by whether p is above or below √X. For p above √X, the exponent count J_p is at most 3, so that part is bounded by a multiple of θ(X+1). For p at most √X, each term is at most 2 log X, and there are at most √X such primes, which leaves a total of order √X log X.

Now I'm bounding the pointwise sum by splitting each prime's contribution: at most 3 log p when p² exceeds X, and 2 log X otherwise, which leads to a total controlled by θ(X+1) plus a count of small primes.

I'm checking the Λ-form route for the prime-power terms, and I'm weighing whether a counting bound on primes with p² ≤ X, combined with the Chebyshev θ bound, can keep the error to O(X) without needing a separate estimate on π.

I'm now weighing which Mertens-type estimate will be easiest to prove and then to apply: the plain Λ-sum bound, or a character-twisted version for the residue class Q.

I'm checking how to bound the Λ-to-primes conversion: the difference between the sums over all prime powers and over primes alone comes down to non-prime prime powers d ≤ N, which I need to control in Lean, so I'm working out how to split d into the prime-power case and the rest.

I'm now looking at how to control the sum over non-prime prime powers d = p^k with k ≥ 2 in Λ(d)/d, and checking whether Mathlib's Chebyshev file already gives a lemma that handles this.

I'm switching to an approach that skips the prime-power conversion: running Legendre's formula directly on primes, so that log N! is written as a sum over primes of v_p(N!) log p. Since v_p(N!) lies between N/p − 1 and N/(p−1), that gives a two-sided bound on Σ log p/p in terms of log N!.

I'm checking the Legendre-formula route for the bounds: the factorization of N! at each prime gives a two-sided estimate on the sum of log p over p, which I can pin against log N! from above and below. I'm also looking at whether Mathlib's lemma bounding the exponent of p in N! by N/(p−1) can be used directly for that upper side.

I'm checking how the v_p(N!) bounds apply: the factorization formula gives a lower bound via the first term of the sum, and Legendre's digit-sum identity may give the upper bound directly, though I'm not sure of the exact lemma names in Mathlib. Next I'll turn to the χ-weighted sum, where I'm starting to look at how the Shapiro argument handles it.

I'm now writing the sum over n up to N of χ(n) log n / n as a sum over primes p, grouping by the prime powers p^j that divide n, so that the log weights come from the prime factorization rather than from Λ.

Now I'm writing the prime-power sum as a weighted sum over primes with a character twist, and comparing it to the Λ-form, which I find cleaner because it lets me swap the order of summation over divisors.

I'm checking a lemma in Mathlib that swaps a sum over n with a divisor sum, with the weights taken from a Dirichlet convolution, so that the sum over n up to N becomes a sum over d and m with d times m at most N.

I'm weighing whether the applications can stay in Λ-form, which would avoid converting between Λ-weighted and prime-weighted sums.

I'm now considering whether to prove both Mertens-type estimates directly in prime form, with the weights given by the valuations v_p, so that the χ-weighted sum over primes can be written with the twisted values χ(p^j) and the partial sums L(⌊N/p^j⌋).

I'm now splitting the sum into the j=1 terms, which carry the character weight χ(p) log p / p times a partial sum L(N/p), and the j≥2 terms. For those higher-power terms I bound the absolute value by a sum of log p/(p(p−1)), which stays bounded, since |L(M)| ≤ 1. I'll reindex each inner sum over multiples of p^j by writing n as p^j m, so no separate bijection onto prime powers is needed.

I'm now thinking about how to check that sums over multiples of a divisor can be reindexed, which should be a short proof using a bijection between the two index sets. Then I'll turn to writing the identity for log n as a sum over primes and powers that divide n.

I'm setting up a single core identity that writes log n as a double sum over primes p up to N and exponents j, with the weight log p included only when p^j divides n.

I'm settling on a single core identity that writes log n as a sum over primes p up to N and exponents j, with each log p term kept only when p^j divides n. That one identity can serve the Mertens bound, the character-weighted version, and the split for Step 1, where the small-prime part is capped at p ≤ X+1 and the remainder is the large part.

I'm defining the bound on the small-prime part: if every prime factor of f(x) is at most X+1, then the sum over primes p ≤ X+1 recovers log f(x) exactly. I'm setting up a general core lemma for any nonzero n, any finite prime set containing its prime factors, and a large enough exponent bound, with the inequality case for sets that miss some factors.

Now I'm comparing the Mertens estimate via Legendre's formula directly with the route through the core identity, since both give Σ log n as Σ over primes of log p times the count of multiples of p^j. Mathlib's Legendre lemma would skip the reindexing step, so I'm leaning toward using it. I still need to set up the properties of the partial sums L(M) = Σ χ(m)/m for the character-weighted argument.

I'm checking the lower bound on the partial sums L(M) = Σ χ(m)/m, which I've computed for small M: it's 1 at M=1 and 2, drops to 7/15 at M=5, then rises again toward about 0.623, so the minimum looks like 7/15 over M ≥ 1.

I'm checking that each block sum of the alternating series stays positive, then looking at the partial sums within each block, which I can bound from below by the running total after the earlier full blocks.

I'm checking the tail bound: writing L(N/d) as L∞ minus a tail term, with that tail bounded by 1/(M+1), which is how the Shapiro argument controls the χ-weighted sum.

I'm working out how to bound the χ-weighted sum: the tail of L(⌊N/d⌋) contributes O(ψ(N)/N), which leaves the main term L∞ times the character sum. I still need to show the left-hand side is bounded, which I think follows from an alternating-series argument since log n / n is decreasing for n ≥ 3.

I'm bounding the tail of the partial sums, using the fact that L(N) minus L(⌊N/d⌋) is at most 1/(⌊N/d⌋+1) to control the error term from replacing the infinite sum with the finite one.

I'm now bounding the partial sums of χ over any block, which stay within a small constant because they differ from the partial sums from 1 by at most 2. With that, the Abel-type estimate for decreasing positive weights gives the tail control I need, so no infinite series is required.

I'm working out the Abel-type inequality I need in Lean: if the weights are antitone and nonnegative and the partial sums of the coefficients stay bounded, the weighted sum is bounded by that constant times the first weight. I'll check whether Mathlib's summation-by-parts lemma gives it directly.

I'm weighing whether a finite Abel-type inequality can stand in for the infinite Dirichlet test, since Mathlib seems to have only the limit version. Proving the finite version by induction looks like roughly forty lines, while a summation-by-parts argument with partial sums of the weights might be cleaner.

I'm checking the summation-by-parts identity for the finite Abel bound, and I'm thinking about using Mathlib's `Finset.sum_range_by_parts` with the shifted sequence and the partial sums of the coefficients. Next is the bound on the LHS, where I want monotonicity of log x / x for x ≥ 3 so the alternating-type argument goes through.

I'm bounding the sum over log n / n from 3 to N, which comes to at most about 0.73, so the left-hand side stays within 1. Then I'm checking a lower bound on L(N) by comparing it to L(8) = 64/105, using an Abel-style tail estimate of 2/9.

Checking the partial sums of χ again: with a better constant, starting from 9, the block sums bound L(N) against L(8) more tightly, though a constant of 2 is enough to get L(N) ≥ 1/3. I'll finish the small cases for N < 8 with `interval_cases N`.

I'm now working out a bound on the partial sums of the character χ mod 8, where the sum over n up to k should stay within a small constant, and I'm considering proving it by induction on k with a periodicity argument.

I'm working out the values of the character χ mod 8 and its partial sums up to 8, which stay in {−1, 0, 1}. I'm planning to prove the bound by induction on k, either with a case split on k mod 8 or by defining χ directly as a function with an if-then-else.

Now I'm working out how to prove the partial sums of the character mod 8 stay bounded, by checking a finite table of residues and using induction on k.

I'm checking the Mathlib lemma for the mod-8 character, which should give the if-then-else form on ℕ and make periodicity automatic through the reduction mod 8.

I'm checking the Q-indicator for odd primes, where the count of primes with p ≡ ±1 mod 8 is (1 + χ₈(p))/2. I'm defining the Mertens-style sums M1, Mχ and MQ, with a correction of log 2 / 4 for p = 2.

I'm now setting up two consequences of the Mertens-style estimate for the set Q: a bound on the sum of log p/(p−1) over Q up to N, and a claim that for any K and T there's a finite set of primes in Q above K whose reciprocals sum to at least T, which I plan to prove from the two-sided bound on MQ.

I'm working out the lower bound on the sum of log p/p over primes in Q between N₁ and N₂, taking N₂ = N₁² so the block gives a reciprocal sum of at least about 1/8 once log N₂ is large enough.

I'm setting up the block argument: starting from K₀ and squaring the endpoint each step, each block (N₁, N₁²] should contribute at least 1/8 to the reciprocal sum over primes in Q, so m blocks give m/8, which I plan to prove by induction on m. I'm also considering whether a single-shot bound could avoid the blocks, though the blocks look simpler.

I'm now weighing whether a first-moment argument with log weights could avoid the tighter requirement, using the inequality 2 log X |A| ≥ X log X − C₂X + Σ small(x) and checking whether the small terms can be bounded from below.

I'm now asking whether a cheaper way than covering the primes with CRT exists for Step 3, since the argument only needs a product over a set of primes rather than the full sieve.

I'm now looking at whether the variance approach, with a fixed finite set of primes, can avoid the full CRT step, by bounding the joint counts for pairs of primes through the congruence classes they force.

I'm checking how the variance argument ties the pairwise congruence classes together, and I'm now working through the sums of g and g² over the set of primes.

I'm setting up the Lean version of the sieve step: for a finite set S of primes, I want to count integers avoiding all the residue classes that the polynomial forces, and I'm thinking about whether the CRT-based product over S is simpler than the pairwise variance argument.

I'm defining the bad predicate as "no prime q in S divides x² − 2," and I'm checking whether to write it with ZMod casts or with congruences mod q, since for x ≥ 2 the natural-number subtraction is harmless.

I'm now setting up the counting step: for a finite set of primes S, I want the number of residues mod the product Q that avoid x² ≡ 2 mod every q in S, and I'm planning to show it equals the product of (q − 2) by induction on S, using the Chinese remainder bijection between residues mod qQ and pairs mod q and mod Q.

I'm showing that the count of residues avoiding the bad square classes is at most (q−2) times the count for the smaller set, using only injectivity of the map r ↦ (r mod q, r mod Q) and the fact that at least two residues mod q are excluded.

I'm now setting up the count of integers below Q·k that avoid the bad residues, planning to bound it by k times the count of good residues mod Q, either through periodicity or by an injection x ↦ (x / Q, x % Q), and then I'd rather do the whole thing with a single induction on the set of primes.

I'm setting the count over the integers below X to a bound of (X/Q + 1) times the product of (q − 2), using an injection x ↦ (x/Q, x%Q) into the product of a range and the good residues. Then I'm converting that into a real bound by comparing the product of (q − 2) against X times the product of (1 − 2/q), which needs ∏(1 − 2/q) to be at most ε/2 once Σ 1/q is large enough.

I'm now restating the whole proof with explicit quantifiers, setting up the interval I and the filtered set A, and defining the small-part sum over primes up to X+1.

I'm bounding x² − 2 from below by (x − 1)² for x ≥ 2, which reduces the sum to 2 log((X−1)!) and I'll estimate that factorial with a Stirling-type lower bound, then compare (X−1) log(X−1) with X log X.

I'm bounding the sum of log(x²−2) from below by using x²−2 ≥ (x−1)² for x ≥ 2, which reduces it to a factorial I can estimate with Stirling. I'm also considering the simpler route of x²−2 ≥ x²/2 for x ≥ 2, which gives a sum of 2 log X! minus a linear term in log 2.

I'm bounding the sum of log X! from below using the Stirling-type estimate n log n − n, which gives a lower bound of 2X log X − 3X on the sum of log(x²−2). Next I'm setting up the decomposition lemma: for each x in the interval, the small-prime part is at most log(x²−2) and at most 2 log X, with equality when the largest prime factor of x²−2 is at most X+1.

I'm now pulling together the sum bounds for the interval, noting that the small-part sum is at most X log X plus a constant times X, so the count of terms with a large prime factor is controlled. Next I'm stating the sieve lemma for odd primes where 2 is a square, and a lemma that any small prime dividing x²−2 contributes at least log q to the small-part sum.

I'm now fixing the constants for Step 4: a threshold K above which each prime q makes the product of (1 − 2/q) small enough, and a bound X large enough to control the set of x that no prime in S divides.

Now I'm working through the inequality with D = 4C₂+8, checking the case where the count of terms a = |A| is at most X/2.

I'm now fixing D as 3C₂ + 3 and checking that the contradiction still holds with these smaller constants, since the argument only needs the count of large-prime terms to stay above half of X.

I'm fixing D as 3C₂ + 3 and checking the contradiction: if the count of terms a were at most X/2, the bound would force C₂ ≥ D/3 = C₂ + 1, which is impossible. So I need a set of primes large enough that the product of (1 − 2/q) drops below 1/12, which takes a sum of reciprocals around 5/4.

I'm now working through the bookkeeping for the sum over primes: I want to rewrite the sum of log p weighted by the valuations v_p(x²−2) across the interval, and bound each prime's exponent by Nat.log p (X²), so that the total fits within 2 log X.

I'm checking the prime-two case next: since x² − 2 is never divisible by 4, its 2-adic valuation is at most 1, so the 2-part contributes at most X log 2 over the interval.

I'm bounding the contribution of the primes in Q: each one adds about 2X log p/(p−1) from the residue counts, plus a small term from the exponent, and I still need to control the sum of those terms over p ≤ X+1.

I'm working through the bound on the prime-power counts, where the residue-class estimate for each odd prime p gives roughly 2X/p^j plus a constant, so I'll need a bound on that count for a fixed modulus m = p^j. I'm about to state that counting bound as a real inequality, drawing on the lemma about pairwise-congruent residues.

I'm now bounding the number of integers in an arithmetic progression that are pairwise congruent modulo m by X/m + 1, and I'm checking that sum over 1/p^j stays below 1/(p−1) by induction on J.

I'm now bounding the Legendre factorization of N! at a prime p, using the sum of N over p^i for i from 1 up to a cutoff, with the upper end by N/(p−1) and the lower end by N/p − 1.

I'm now writing a general lemma that relates the log of a nonzero n to a sum over a finite set P of primes containing n's prime factors, using the factorization.

I'm now checking a general lemma that ties log n to the sum over its prime factorization, which should give the inequality form by restricting the sum to the primes in a chosen finset.

I'm working out the notation for the proof now: χ as the mod-8 character, the partial sum L up to M, and the prime set and exponent bound J for the prime-power coordinates. Next I'm setting up the weighted sum T(N) over n in the interval, which I'll break into the pieces indexed by n.

I'm setting the decomposition of log n over the primes up to N, with each prime power p^j dividing n contributing log p. From there I'm rewriting the weighted sum T(N) by swapping the sums, so each prime power's contribution becomes χ(d)/d times a partial sum L(N/d). Then I'm collecting those pieces into T(N) as a sum over primes and exponents.

I'm splitting the weighted sum over primes and exponents into a main term, with the first power of each prime, plus a remainder from higher powers. I'm bounding that remainder using the geometric sum over p^j and the bound |L| ≤ 1 on the partial sums, so the whole remainder comes out at most 2.

I'm now bounding the Abel summation tail by showing that the partial sums L(M) stay bounded, which lets me control the difference between L(N) and L(N/p) for each prime.

I'm working through the bounds for the weighted sum over primes: each prime-power term reduces to a main part plus a remainder, and I'm checking that the remainder and the Abel tail both stay bounded by fixed constants. Then I'm tracking the constants so the final estimate for the character sum comes out at most 24.

I'm settling on explicit constants for the Q-sum, with the Mertens pieces giving roughly 3 and 12 plus a small log 2 correction, so the total comes to about 15. I'm weighing whether to state it as an explicit value or leave it as an existential constant to avoid arithmetic slips, and I'm estimating the resulting C₁ and C₂ from there.

I'm now stating an Abel-summation lemma for finite sums, where the partial sums of the weights are bounded and the terms are antitone, so I can control the weighted sum of log n over n.

I'm settling the Abel-summation lemma's hypotheses: I need M < N so the sum isn't empty, and nonnegativity of a at M+1 so the bound holds, which I can get by requiring B ≥ 0 from the partial-sum bound at k = M.

I'm now setting up an Abel-summation lemma in the form I need: the partial sums of the weights are bounded, and the terms a(n) are antitone and nonnegative beyond M. I'm weighing whether to state the hypotheses globally over n > M so the bound holds without a separate emptiness case.

I'm checking the Abel-style identity for the weighted sum, confirming the base case and the induction step, and then bounding the right-hand side using the bounds on the partial sums and the telescoping of the differences.

I'm checking the sign bound on the character-weighted Abel sum, noting that for n ≥ 3 the terms log n / n decrease and stay nonnegative. I still need to confirm that the mod-8 character is bounded by 1 in absolute value, which I plan to check directly over ZMod 8.

Writing the indicator identity and the mod-8 link for the odd-prime case...

Now I'm stating the counting bound for the residue-class count, which is a lemma about how many integers in an interval satisfy the square-minus-two divisibility condition mod p^j.

I'm now setting up the counting bound for the number of x in the range with p^j dividing x²−2, splitting the solutions into two residue classes mod p^j, one from x ≡ x₀ and one from p^j ∣ x + x₀.

I'm checking the case split on whether p divides x+y: if p doesn't divide it, the prime-power condition forces x ≡ y mod p^j. If p does divide both and x+y, then p divides 2x, and I'm working out what that gives for x.

I'm now setting up a lemma that bounds the size of a finite set of naturals all congruent to each other mod m, by mapping each element to its quotient by m and using injectivity.

I'm writing up the Lean helper lemmas now, starting with a bound on a finite set whose elements are pairwise congruent mod m.

I'm planning how to lay out the answer: a verdict and audit of the write-ups up front, then the chosen variant as a restructured proof, then the lemmas in dependency order with their Mathlib names, and finally the size estimates and risks.

I'm checking the last constants in Write-up A: the residue-class count bounded by X/Q + 1 times the product of (q−2), which stays within ε·X once X is large enough. I'm also confirming the step that leaves at least X/4 elements with s_x above K, and the Mertens-based bound on Σ 2X log p/(p−1), which relies on the convergence of Σ log p/(p(p−1)). The numerics for (Σ log s_x − X log X)/X sitting near −2.09 look consistent with the argument.

I'm checking Write-up B's second step, where the lower bound on μ comes from summing 2/p over the primes in the range, which works out to roughly log(100/3) ≈ 3.5. I'm then using Chebyshev's inequality to bound Z by x/μ plus a lower-order term.

I'm checking Write-up B's lower bound on the count of integers with small largest prime factor, which comes out to about half of x once I use the bound on μ. The remaining concern is the threshold step, where the argument moves from ℓ > x to a bound on the prime factors, and I still need to see whether that step is airtight.

I'm checking the discrepancy in Write-up B's set, since a prime ℓ equal to x+1 can divide m²−2 for a few small m, which means the set is off from the one HypDensite requires by at most two elements. That costs nothing in the estimate, and I'll note that the pairwise-prime count is O(x^{2/3}), which is negligible.

I'm checking whether Write-up B's argument holds with the μ > 2 threshold, which needs many blocks of primes to push the sum of 2/p past 2, so I'm weighing whether the block argument is cheaper to formalize than Write-up A's route.

I'm weighing the two write-ups on how much counting each one needs: Write-up B requires two-sided counts and variance bookkeeping, whereas Write-up A only needs upper bounds on local counts, which is the stronger reason to prefer A. The sieve step in A still depends on having at least two roots mod each prime q, and I need to confirm that before relying on it.

I'm checking that the root existence for a prime q follows from the reverse direction of the square-root criterion when q is 1 or 7 mod 8. Next I'm confirming that the sieve set's bad elements lie in the complement, so any x outside the bad set has a prime q dividing its value and thus a positive log contribution above log K. Finally I'm setting up the last inequality, with a = |A| and b bounded by X/6, to combine these bounds.

I'm working through the size bound on the sieve set now: the sum of the log terms over A minus the bad set is at least D times the count of elements outside the bad set, which I can bound below by a minus X/6. I'm setting up the combined inequality that relates a to X log X and the constant C₂, and I'll check the case where 2 log X is at least D.

Now I'm working out the existence of the prime set S, with each prime above K and satisfying the mod-8 condition, since that's what the sieve step needs.

I'm checking the constant: with T = 2 the product bound becomes exp(−4), and I need exp(4) to be at least 12, which I can get from exp(1) being greater than 2.

I'm weighing two ways to bound the product over the sieve primes: the inequality 1 − u ≤ exp(−u) combined with exp of a sum, or a simpler rational bound through 1/(1+u). Either should clear the threshold of 1/12, so I'm leaning toward the exponential route.

I'm now bounding the sum of 1/p over the primes in a block (N₁, N₂] by comparing the Mertens-type estimate for the weighted sum of log p/p against its expected growth, which gives a lower bound that is roughly half the log ratio of the endpoints, minus a constant.

I'm checking the block argument: for large N₁, the sum of 1/p over primes in Q between N₁ and N₁² comes to at least 1/8, since the Mertens-type bound gives a quarter minus a term that vanishes once log N₁ is large. Stacking enough such blocks, starting just above K and with the primes restricted to the allowed residue classes, should give the required total reciprocal sum T, which is the set S I need for the sieve.

I'm working out the block lemma for the prime sets, checking that the sum of 1/p over primes in (K₀, K₀^(2^(m+1))] splits into two disjoint ranges, each contributing at least 1/8, so the total reaches m/8.

I'm settling on how to define the primes-up-to-N set in Lean, checking whether Mathlib's Chebyshev theta uses the same filter over the range starting at 1 so the definitions line up.

Next I'm sketching the Lean lemma names for the counting file, including a bound on cardinalities under pairwise congruence and a condition on when the square of x minus two is divisible by a prime.

I'm now laying out the planned Lean file structure, covering the prime-factor and logarithm lemmas, the Abel summation and character files, and the sieve and density files. I'm starting to sketch the Mertens-type statement for the prime sums.

Checking the constants on Mertens' first estimate, I'm bounding the sum of log p/p from below using the valuation of N! and from above using θ(N), which should give the two-sided bound within 3.

I'm checking the two bounds on the factorial and the convergent sum, which together give the upper half of Mertens' estimate with the constant 3. Now I'm running through the telescoping inequality for h(n) = (log n + 2)/n to confirm the sum over the primes stays under 2.

I'm checking the telescoping step for h(n) = (log n + 2)/n, bounding n·log(n/(n−1)) by 2 so each term stays under log n/(n(n−1)). Summing from 2 to N then gives a total at most h(1) − h(N), which is at most 2, and I'm setting up the induction statement that carries the −h(N) term along.

Now I'm working out the Mertens-type bound for the character-weighted sum, checking how the Lean statement should be phrased and which constant it needs.

I'm bounding the remainder terms now: the Abel-summed part T is at most 2, and the higher prime-power tail R₂ is controlled by a sum over primes of log p times the geometric tail of 1/p^j.

I'm bounding the remainder terms: the sum of log p/(p(p−1)) is at most 4, and the error from replacing L(N/p) with L(N) is at most 2θ(N)/N, which is at most about 3. Together that gives a total of 9, so with L(N) at least 1/3 the character-weighted mean is bounded by a constant. I'll state it as an existence of C in Lean, and I'm checking the Abel-summation bound |L(N) − L(M)| ≤ 2/(M+1) first.

I'm checking that the lower bound on L(N) holds for N ≥ 8, using the values at 8 and the small Abel-summation error, which gives roughly 0.387, comfortably above 1/3.

I'm checking the small-prime bound on the character sums: the prefix sums of χ₈ stay within {−1, 0, 1}, so any block sum is at most 2 in absolute value, and an empty block gives 0. Next I'm combining the Mertens-type estimates for the plain and character-weighted prime sums into a bound on the sum restricted to the residue classes in Q, with an error of about 3/2 plus 27.

I'm stating the Lean theorem for the character-weighted mean over the residue-class primes, with a constant C that works for every N of at least 1, and I'm writing out its filter and the log N over 2 target.

Proving the pigeonhole-style bound on the cardinality of T by mapping each element to its quotient by m and showing that map is injective on T.

Still writing the cardinality proof...

Still working through the injectivity argument, checking that the Nat.ModEq hypothesis unfolds to equal remainders so the quotient map is injective on the set.

Still writing the Lean lemma...

Still writing the Lean proof of the modular lemma...

Still writing the divisibility step...

Still writing the divisibility case in the Lean proof...

Still working through the divisibility lemma, checking how the prime-power step applies in both directions.

Still writing the divisibility proof...

I'm laying out the plan for the write-up: a short opening section, a list of lemma statements with sketches, the Mertens-type detail, and a few full Lean proofs, keeping the whole thing within the length cap.

Still writing the sieve bound in Lean...

Still writing the sieve bound in Lean...

Still writing the sieve lemma's injection...

Still working through the counting bound, checking that the residue classes not hit by squares of 2 leave at least two spots per prime.

Still writing the proof that the two square roots of 2 mod q give distinct residues...

Still writing the Lean sieve lemma...

Still writing the Lean lemma statements for the sieve file...

Still writing the Lean statements for the sum bounds...

Still checking the inequality for the sum of logs, comparing log(x²−2) against 2 log x minus log 2 and bounding the total through Stirling's estimate.

Still working through the sum of the log terms, comparing each one against 2 log x minus log 2 and checking whether a lower bound over the range can be set up cleanly.

Still writing the Lean statements for the final theorem...

Still writing the Mertens-type bounds in Lean...

Still writing the list of lemma statements for the Mertens-type bounds...

Still listing the remaining Mertens-type and character-sum lemmas with their exact statements...

Still listing the remaining Mertens-type and character-sum lemmas with their exact statements...

Still writing the Lean lemma for the factorization count...

Still working through the Lean proof of the factorization count, checking the upper bound on the exponent against p^(J+1) and how the same lemma gets reused with J = Nat.log 2 N...

Still writing the pointwise bound on the prime contributions...

Still working through the sum bounds, checking the 2X·log X term against the Mertens-type estimate for primes in the residue classes.

Still listing the remaining Lean lemma budgets for the Mertens, character-sum, and sieve sections...

Still writing the Lean proof of the X6 identity, checking how the sum over n in Icc 1 N splits into the prime-power pieces.

Still writing the Lean proof of the character-sum identity, expanding the sum over n into prime-power pieces.

Still writing the Lean bijection for the divisibility reindexing, with the two maps and their inverse identities.

Next I'm checking how the Mathlib factorization-of-factorial lemma is stated so I can use it for the Legendre bounds.

Still writing the Legendre bounds, checking the lower bound N/p − 1 for the floor division and the upper bound as a geometric sum over the powers of p...

Still writing the Abel summation lemma in Lean...

Still writing the Abel summation proof, splitting the sum by the telescoping identity over the indices from M+1 up to N.

Still writing the Abel summation induction step...

Still writing the Abel summation identity in Lean...

Still working out the Abel summation identity, checking how the inner partial sums of c rearrange once the outer sum is split by the top-index step.

Still writing the Abel summation identity, rearranging the partial sums through a telescoping step.

Still writing the telescoping bound for the Abel summation in Lean...

Still writing the Lean lemma for the final arithmetic step...

Still writing the Lean proof of the final arithmetic step...

Still checking the linear combination: the Abel bound and the hypotheses together should force X ≤ 0, so I'm trying linarith after substituting D.

Still checking that linarith can close the final step, treating the nonlinear monomials as atoms after the substitution.

Still checking whether linarith can handle the nonlinear terms in the final step, since it may need the products expanded first.

Still checking that linarith can close the final step, since the Abel-summation bound and the hypotheses should combine into X ≤ 0 once the nonlinear monomials are treated as atoms.

Still checking the p=2 term: I need to show that 4 doesn't divide x²−2, since that caps the power of 2 at one.

Still writing the Lean lemma that rules out odd primes outside the set, using the factorization-zero fact.

Still checking the p=2 bound and the counting argument for the prime-power sieve.

Still checking the Lean bounds for the Legendre-style prime-power counts, confirming the floor-division estimate and the log bounds on the exponents.

Still writing the Lean bounds for the square-root step, noting that the count of primes up to √X is at most √X and that log X times √X stays below 2X.

Still writing the Lean file layout and the preamble definitions for the sieve argument...

Still writing the Lean definitions for the sieve: the prime list, the residue-class predicate, and the weighted sum of prime-power factorizations.

Still writing the Lean counting lemma for primes p ≠ 2, bounding the number of x in the range whose p^j divides x²−2 by a constant times X over p^j.

Still writing the Lean factorization lemma, relating the log of a nonzero natural number to a sum over a finite set of primes that contains its prime factors.

Still checking the factorization bound: I'm stating it for any finite set of primes P, with the sum over P never exceeding log n, since the prime factors of n can be added to P and all the extra terms are nonnegative.

Still writing the Lean lemmas for the analysis file: the geometric-sum bounds over the prime powers, and the theta-type estimate on the sum of log p over primes up to N.

Still laying out the Lean lemmas for the sieve section: the bound on non-residues modulo each prime in the set, the count of good residues, and the upper sieve estimate.

Still laying out the Mertens-type estimates in Lean: the first-order sum over primes of log p / p near log N, and the character-weighted version bounded by a constant.

Still writing the Lean statements for the Mertens-type estimates, including the weighted sum over the residue-class primes.

Still working through the sieve set and the Mertens-type sums over the residue-class primes, checking the indicator identity for primes in the class.

Still working through the Mertens-type sums over the residue-class primes, now checking how the indicator for membership in the class splits into the character term and the p = 2 correction.

I'm getting the plan settled: I'll go with a modified version of the A-variant, and I'm noting that none of this has been compiled yet. I'm also flagging two mathematical observations to check before writing the Lean code.
