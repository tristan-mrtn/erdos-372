# Plan

## Piste A : preuve conditionnelle (objectif sûr)
Hypothèse nommée `HypMaynard`, conséquence du théorème de Maynard sur les formes linéaires :

> Il existe k tel que, pour tous entiers 0 < a_1 < … < a_k, une infinité de r rendent premières au moins deux des formes a_i·r + 1.

(Version initiale : k = 50, d'après Polymath8b cité par Kim. Remplacée dans #4 par « il existe k », hypothèse plus faible, donc théorème plus fort.)

1. ~~Lemmes de base sur `Nat.maxPrimeFac`~~ : fournis par formal-conjectures (`maxPrimeFac_mul`, `maxPrimeFac_le`).
2. ~~Lemme 6 en Lean (construction par récurrence, propriété de divisibilité).~~ Fait (#3).
3. ~~Lemme 8 en Lean (identités, inégalités pour r grand).~~ Fait (#4).
4. ~~Assemblage : hypothèse ⇒ `erdos_372`.~~ Fait (#4) : `erdos_372_of_maynard`, et `erdos_372_of_maynard_enonce_officiel` vérifie que l'énoncé est exactement celui de formal-conjectures.
5. Contrôle : `#print axioms` fait (axiomes standard uniquement). Source de l'hypothèse identifiée : Maynard (2016), théorème 3.1, qui autorise des pentes différentes (#5). **Reste : faire valider par un humain compétent l'étape Bombieri-Vinogradov de la déduction** (voir `docs/etat-de-l-art.md`).

## Piste B : preuve élémentaire (ambitieux)
1. ~~Dossier~~ : `fable/dossier.md` (#7).
2. ~~Exploration numérique~~ : `scripts/explore_familles.py`, résultats dans `fable/donnees/` (#7). Motif présent pour 16,4 % des n ≤ 2·10^6, 1,6 % dans la famille (m² − 1, m², m² + 1) (attribuée à tort à Balog jusqu'à #11 ; sa famille est n = m² − 2), et pour la plupart des K dans les familles p^K − 2.
3. ~~Tour 1 Fable~~ (#10) : 4 réponses sur 5, qui proposent la même preuve élémentaire dans la famille de Balog n = x² − 2 (Tchebychev, Mertens mod 8, pics de P non voisins). Affirmations exactes vérifiées numériquement jusqu'à 10⁶ (`scripts/verifie_m2_moins_2.py`, #11).
4. **Reste :** faire relire la preuve par un humain ; lire Balog (2001) pour savoir si elle est déjà connue sans crible.
5. Formalisation Lean (objectif : `erdos_372` sans hypothèse, donc la piste C, et la fiche JSP-000307 du prix Justin Sun, qui n'a pas de preuve Lean) :
   - ~~étape 1 (#12) : cœur combinatoire et réduction `HypDensite ⇒ erdos_372` (`lean/Erdos372/PisteB.lean`)~~ : fait ;
   - étape 2 : Mertens pour les premiers ≡ ±1 (mod 8), majoration seulement, en sommes finies (absent de Mathlib) : ~~2a premier théorème de Mertens (#14)~~ fait ; ~~2b sommes de χ₈, sommation par parties, L(N) ≥ 1/3 (#17)~~ fait ; ~~2c Σ χ₈(d) Λ(d)/d bornée, puis Σ_{d ≤ N} (1 + χ₈(d)) Λ(d)/d ≤ log N + C (`lean/Erdos372/MertensMod8.lean`, #18)~~ fait, CI verte au premier essai ;
   - étape 3 : `HypDensite`, selon les lemmes de la critique du tour 2 (`fable/resultats/msgbatch_01LyWkzVyEsgo9hcqHDtyc4r/t2-critique.md`, section 4), en cinq PR :
     - ~~3a, `Racines.lean` (lemme 1, #19)~~ fait, CI verte au premier essai : 4 ∤ x² − 2 ; tout premier impair qui divise x² − 2 est ≡ ±1 (mod 8) ; racines en deux classes ±x₀ modulo p^j, donc N_X(d) ≤ 2(⌊X/d⌋ + 1) pour toute puissance de premier d ; majoration locale Λ(d) N_X(d) ≤ (1 + χ₈(d)) Λ(d) (X/d + 1) ; au plus q − 2 non-racines modulo q ≡ ±1 (mod 8) ;
     - ~~3b, `Crible.lean` (lemme 10, #20)~~ fait, CI verte au premier essai : #{x ∈ [3, X] : aucun q ∈ S ne divise x² − 2} ≤ (⌊X/Q⌋ + 1) ∏(q − 2) ≤ X ∏(1 − 2/q) + Q, avec Q = ∏ q (lemme chinois), et ∏(1 − 2/q) ≤ exp(−2 Σ 1/q) ;
     - ~~3c, `Tchebychev.lean` (lemmes 2, 8, 9, #21)~~ fait, CI verte au deuxième essai : partie lisse sm(x) = Σ Λ(d) sur les d ∣ x² − 2 avec d ≤ X + 1 ou d non premier ; Σ_x sm(x) = Σ_d Λ(d) N_X(d) ≤ X log X + C X (lemme 6 de #18 pour d ≤ X + 1, ψ(X²) − θ(X²) ≤ C X de Mathlib au-delà) ; Σ_x log(x² − 2) ≥ 2X log X − 3X ; d'où (★) : X log X − C X + Σ_{x ∈ A} sm(x) ≤ 2 log X · |A| ;
     - ~~3d, `Blocs.lean` (à la place de la dichotomie du lemme 11, #22)~~ fait, CI verte au premier essai : Σ_{d ≤ N} Λ(d)/d ≥ log N − 1 ; Σ 1/q ≥ 1/8 sur les q ≡ ±1 (mod 8) de ]N, N²] pour N assez grand (les puissances non premières y coûtent au plus 2(ψ − θ)(N²)/N ≤ 2C) ; par récurrence, un ensemble fini S de tels q > K avec Σ 1/q ≥ T ;
     - ~~3e, `Densite.lean` (#23)~~ fait, CI verte au premier essai : assemblage (|A| ≤ X/2 contredit (★) quand S a Σ 1/q ≥ 1 et log q > D pour tout q ∈ S), `HypDensite`, puis `erdos_372` sans hypothèse, contrôlé par `#print axioms` dans `lean/Verif.lean`.
6. Toute idée prometteuse est d'abord testée numériquement, puis rédigée, puis formalisée.
7. Cleanup (decided on 8 December 2026, after the complete proof): remove Track A and `fable/`, translate the repository into English, remove every warning; four PRs specified in `CLAUDE.md`.

## Piste C : contribution
Si une preuve inconditionnelle existe en Lean : PR vers google-deepmind/formal-conjectures (retirer le `sorry` de `erdos_372`).
