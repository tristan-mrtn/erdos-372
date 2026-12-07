#!/usr/bin/env bash
# Affiche les axiomes des théorèmes déclarés terminés (lean/Verif.lean) et échoue si l'un
# d'eux dépend de `sorryAx` ou d'un axiome autre que propext, Classical.choice, Quot.sound.
# À lancer depuis le dossier lean/.
set -euo pipefail
sortie=$(lake env lean Verif.lean 2>&1)
echo "$sortie"
if echo "$sortie" | grep -q "sorryAx"; then
  echo "ÉCHEC : un théorème déclaré terminé utilise sorry." >&2
  exit 1
fi
# Chaque ligne « depends on axioms: [...] » ne doit contenir que les trois axiomes standard.
autres=$(echo "$sortie" | grep "depends on axioms" | sed 's/.*\[\(.*\)\].*/\1/' | tr ',' '\n' \
  | sed 's/ //g' | grep -v -E '^(propext|Classical.choice|Quot.sound)$' || true)
if [ -n "$autres" ]; then
  echo "ÉCHEC : axiomes non standard : $autres" >&2
  exit 1
fi
echo "OK : axiomes standard uniquement."
