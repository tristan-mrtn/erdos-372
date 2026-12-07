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
2. ~~Exploration numérique~~ : `scripts/explore_familles.py`, résultats dans `fable/donnees/` (#7). Motif présent pour 16,4 % des n ≤ 2·10^6, 1,6 % dans la famille de Balog, et pour la plupart des K dans les familles p^K − 2.
3. Tentatives Fable en lot : tour 1 (`fable/tours/tour1.json`, 5 angles). Premier lancement à 64 000 jetons : aucune réponse écrite, tout est parti en réflexion (voir `docs/journal.md`). Relance à 128 000 jetons (maximum de Fable 5.2, coût maximal environ 12,90 $), **à lancer par Tristan** (`fable/README.md`). Puis développement de la meilleure piste et critique dans un contexte neuf.
4. Toute idée prometteuse est d'abord testée numériquement, puis rédigée, puis formalisée.

## Piste C : contribution
Si une preuve inconditionnelle existe en Lean : PR vers google-deepmind/formal-conjectures (retirer le `sorry` de `erdos_372`).
