# Plan

## Track A: conditional proof (removed)
Proof of `erdos_372` from a hypothesis derived from Maynard's theorem on linear forms, following Kim (2020): done in #3 to #6, then removed in cleanup PR 1 (#25), once the unconditional proof was complete. The removed files remain at commit `d20e247`; see the section "Removed material" of `docs/usage-ia.md`.

## Piste B : preuve élémentaire (ambitieux)
1. ~~Dossier~~ (#7).
2. ~~Exploration numérique~~ (#7). Motif présent pour 16,4 % des n ≤ 2·10^6, 1,6 % dans la famille (m² − 1, m², m² + 1) (attribuée à tort à Balog jusqu'à #11 ; sa famille est n = m² − 2), et pour la plupart des K dans les familles p^K − 2.
3. ~~Tour 1 Fable~~ (#10) : 4 réponses sur 5, qui proposent la même preuve élémentaire dans la famille de Balog n = x² − 2 (Tchebychev, Mertens mod 8, pics de P non voisins). Affirmations exactes vérifiées numériquement jusqu'à 10⁶ (`scripts/verifie_m2_moins_2.py`, #11).
4. **Reste :** faire relire la preuve par un humain ; lire Balog (2001) pour savoir si elle est déjà connue sans crible.
5. Formalisation Lean (objectif : `erdos_372` sans hypothèse, donc la piste C, et la fiche JSP-000307 du prix Justin Sun, qui n'a pas de preuve Lean) :
   - ~~étape 1 (#12) : cœur combinatoire et réduction `HypDensite ⇒ erdos_372` (`lean/Erdos372/PisteB.lean`)~~ : fait ;
   - étape 2 : Mertens pour les premiers ≡ ±1 (mod 8), majoration seulement, en sommes finies (absent de Mathlib) : ~~2a premier théorème de Mertens (#14)~~ fait ; ~~2b sommes de χ₈, sommation par parties, L(N) ≥ 1/3 (#17)~~ fait ; ~~2c Σ χ₈(d) Λ(d)/d bornée, puis Σ_{d ≤ N} (1 + χ₈(d)) Λ(d)/d ≤ log N + C (`lean/Erdos372/MertensMod8.lean`, #18)~~ fait, CI verte au premier essai ;
   - étape 3 : `HypDensite`, selon les lemmes de la critique du tour 2 (section 4), en cinq PR :
     - ~~3a, `Racines.lean` (lemme 1, #19)~~ fait, CI verte au premier essai : 4 ∤ x² − 2 ; tout premier impair qui divise x² − 2 est ≡ ±1 (mod 8) ; racines en deux classes ±x₀ modulo p^j, donc N_X(d) ≤ 2(⌊X/d⌋ + 1) pour toute puissance de premier d ; majoration locale Λ(d) N_X(d) ≤ (1 + χ₈(d)) Λ(d) (X/d + 1) ; au plus q − 2 non-racines modulo q ≡ ±1 (mod 8) ;
     - ~~3b, `Crible.lean` (lemme 10, #20)~~ fait, CI verte au premier essai : #{x ∈ [3, X] : aucun q ∈ S ne divise x² − 2} ≤ (⌊X/Q⌋ + 1) ∏(q − 2) ≤ X ∏(1 − 2/q) + Q, avec Q = ∏ q (lemme chinois), et ∏(1 − 2/q) ≤ exp(−2 Σ 1/q) ;
     - ~~3c, `Tchebychev.lean` (lemmes 2, 8, 9, #21)~~ fait, CI verte au deuxième essai : partie lisse sm(x) = Σ Λ(d) sur les d ∣ x² − 2 avec d ≤ X + 1 ou d non premier ; Σ_x sm(x) = Σ_d Λ(d) N_X(d) ≤ X log X + C X (lemme 6 de #18 pour d ≤ X + 1, ψ(X²) − θ(X²) ≤ C X de Mathlib au-delà) ; Σ_x log(x² − 2) ≥ 2X log X − 3X ; d'où (★) : X log X − C X + Σ_{x ∈ A} sm(x) ≤ 2 log X · |A| ;
     - ~~3d, `Blocs.lean` (à la place de la dichotomie du lemme 11, #22)~~ fait, CI verte au premier essai : Σ_{d ≤ N} Λ(d)/d ≥ log N − 1 ; Σ 1/q ≥ 1/8 sur les q ≡ ±1 (mod 8) de ]N, N²] pour N assez grand (les puissances non premières y coûtent au plus 2(ψ − θ)(N²)/N ≤ 2C) ; par récurrence, un ensemble fini S de tels q > K avec Σ 1/q ≥ T ;
     - ~~3e, `Densite.lean` (#23)~~ fait, CI verte au premier essai : assemblage (|A| ≤ X/2 contredit (★) quand S a Σ 1/q ≥ 1 et log q > D pour tout q ∈ S), `HypDensite`, puis `erdos_372` sans hypothèse, contrôlé par `#print axioms` dans `lean/Verify.lean`.
6. Toute idée prometteuse est d'abord testée numériquement, puis rédigée, puis formalisée.
7. Cleanup (decided on 8 December 2026, after the complete proof), in four PRs specified in `CLAUDE.md`: ~~PR 1, removal of Track A and of the Fable material (#25)~~ done; ~~PR 2, no warnings (#26)~~ done; ~~PR 3, Lean code in English (#27)~~ done; PR 4, scripts, CI and documentation in English.

## Piste C : contribution
Si une preuve inconditionnelle existe en Lean : PR vers google-deepmind/formal-conjectures (retirer le `sorry` de `erdos_372`).
