# Plan

## Track A: conditional proof (removed)
Proof of `erdos_372` from a hypothesis derived from Maynard's theorem on linear forms, following Kim (2020): done in #3 to #6, then removed in cleanup PR 1 (#25), once the unconditional proof was complete. The removed files remain at commit `d20e247`; see the section "Removed material" of `docs/ai-usage.md`.

## Track B: elementary proof (ambitious)
1. ~~Dossier~~ (#7).
2. ~~Numerical exploration~~ (#7). Pattern present for 16.4% of the n ≤ 2·10^6, 1.6% in the family (m² − 1, m², m² + 1) (wrongly attributed to Balog until #11; his family is n = m² − 2), and for most K in the families p^K − 2.
3. ~~Fable round 1~~ (#10): 4 answers out of 5, which propose the same elementary proof in Balog's family n = x² − 2 (Chebyshev, Mertens mod 8, peaks of P never adjacent). Exact claims checked numerically up to 10⁶ (`scripts/check_x2_minus_2.py`, #11).
4. **Remaining:** have the proof reviewed by a human; read Balog (2001) to know whether it is already known without a sieve.
5. Lean formalization (goal: `erdos_372` without hypothesis, hence Track C, and the entry JSP-000307 of the Justin Sun prize, which has no Lean proof):
   - ~~step 1 (#12): combinatorial core and reduction `DensityHypothesis ⇒ erdos_372` (`lean/Erdos372/Reduction.lean`)~~: done;
   - step 2: Mertens for the primes ≡ ±1 (mod 8), upper bound only, with finite sums (not in Mathlib): ~~2a Mertens' first theorem (#14)~~ done; ~~2b sums of χ₈, summation by parts, L(N) ≥ 1/3 (#17)~~ done; ~~2c Σ χ₈(d) Λ(d)/d bounded, then Σ_{d ≤ N} (1 + χ₈(d)) Λ(d)/d ≤ log N + C (`lean/Erdos372/MertensMod8.lean`, #18)~~ done, CI green at the first try;
   - step 3: `DensityHypothesis`, following the lemmas of the round 2 critique (section 4), in five PRs:
     - ~~3a, `Roots.lean` (lemma 1, #19)~~ done, CI green at the first try: 4 ∤ x² − 2; every odd prime that divides x² − 2 is ≡ ±1 (mod 8); roots in two classes ±x₀ modulo p^j, hence N_X(d) ≤ 2(⌊X/d⌋ + 1) for every prime power d; local bound Λ(d) N_X(d) ≤ (1 + χ₈(d)) Λ(d) (X/d + 1); at most q − 2 non-roots modulo q ≡ ±1 (mod 8);
     - ~~3b, `Sieve.lean` (lemma 10, #20)~~ done, CI green at the first try: #{x ∈ [3, X] : no q ∈ S divides x² − 2} ≤ (⌊X/Q⌋ + 1) ∏(q − 2) ≤ X ∏(1 − 2/q) + Q, with Q = ∏ q (Chinese remainder theorem), and ∏(1 − 2/q) ≤ exp(−2 Σ 1/q);
     - ~~3c, `ChebyshevStep.lean` (lemmas 2, 8, 9, #21)~~ done, CI green at the second try: smooth part sm(x) = Σ Λ(d) over the d ∣ x² − 2 with d ≤ X + 1 or d not prime; Σ_x sm(x) = Σ_d Λ(d) N_X(d) ≤ X log X + C X (lemma 6 of #18 for d ≤ X + 1, ψ(X²) − θ(X²) ≤ C X from Mathlib beyond); Σ_x log(x² − 2) ≥ 2X log X − 3X; hence (★): X log X − C X + Σ_{x ∈ A} sm(x) ≤ 2 log X · |A|;
     - ~~3d, `Blocks.lean` (instead of the dichotomy of lemma 11, #22)~~ done, CI green at the first try: Σ_{d ≤ N} Λ(d)/d ≥ log N − 1; Σ 1/q ≥ 1/8 over the q ≡ ±1 (mod 8) of ]N, N²] for N large enough (the prime powers that are not prime cost at most 2(ψ − θ)(N²)/N ≤ 2C there); by induction, a finite set S of such q > K with Σ 1/q ≥ T;
     - ~~3e, `Density.lean` (#23)~~ done, CI green at the first try: assembly (|A| ≤ X/2 contradicts (★) when S has Σ 1/q ≥ 1 and log q > D for every q ∈ S), `DensityHypothesis`, then `erdos_372` without hypothesis, checked by `#print axioms` in `lean/Verify.lean`.
6. Every promising idea is first tested numerically, then written down, then formalized.
7. Cleanup (decided on 8 December 2026, after the complete proof), in four PRs specified in `CLAUDE.md`: ~~PR 1, removal of Track A and of the Fable material (#25)~~ done; ~~PR 2, no warnings (#26)~~ done; ~~PR 3, Lean code in English (#27)~~ done; ~~PR 4, scripts, CI and documentation in English (#28)~~ done.

## Track C: contribution
If an unconditional Lean proof exists: a PR to google-deepmind/formal-conjectures (removing the `sorry` of `erdos_372`).
