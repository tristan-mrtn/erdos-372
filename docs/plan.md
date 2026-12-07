# Plan

## Piste A : preuve conditionnelle (objectif sûr)
Hypothèse nommée, cas particulier du théorème de Maynard (Polymath8b, k = 50) :

> Pour toute suite d'entiers 0 < a_1 < … < a_50, il existe une infinité de r tels qu'au moins deux des a_i·r + 1 sont premiers.

1. Définitions et lemmes de base sur `Nat.maxPrimeFac` (borne P(m) ≤ m, P(c·p) = p si p premier et c < p…).
2. ~~Lemme 6 en Lean (construction par récurrence, propriété de divisibilité).~~ Fait (#3).
3. Lemme 8 en Lean (identités, inégalités pour r grand).
4. Assemblage : hypothèse ⇒ `erdos_372`.
5. Contrôle : `#print axioms`, relecture humaine de l'hypothèse (doit être exactement un énoncé prouvé dans la littérature).

## Piste B : preuve élémentaire (ambitieux)
1. Dossier : énoncé, constructions connues (Erdős-Pomerance pour le motif croissant, Balog n = m² − 2, Kim), ce qui échoue et pourquoi.
2. Exploration numérique : familles explicites (puissances, polynômes cyclotomiques, n = m² − 2…) et fréquence du motif.
3. Tentatives Fable en batch (5 angles), puis critique dans un contexte neuf.
4. Toute idée prometteuse est d'abord testée numériquement, puis rédigée, puis formalisée.

## Piste C : contribution
Si une preuve inconditionnelle existe en Lean : PR vers google-deepmind/formal-conjectures (retirer le `sorry` de `erdos_372`).
