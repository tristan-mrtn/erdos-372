#!/usr/bin/env python3
"""Requêtes Fable en lot (Message Batches) pour la piste B, avec plafond de dépense.

Sous-commandes :
  estimer   --tour fable/tours/tour1.json [--test]          coût maximal, sans rien envoyer
  lancer    --tour fable/tours/tour1.json [--test] [--budget 10]
  statut    --lot <identifiant>
  recuperer --lot <identifiant>                             réponse et réflexion par requête, journal.csv
                                                            (relançable : aucune ligne en double)

`--test` remplace Fable par Sonnet 5.5 avec effort `low` et 2000 jetons maximum :
quelques centimes, pour vérifier le circuit avant de dépenser du Fable.

Rien n'est envoyé sans confirmation explicite (taper « oui »).
Clé API : variable d'environnement ANTHROPIC_API_KEY (jamais écrite dans le dépôt).
"""
import argparse
import csv
import datetime
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parent
DOSSIER = RACINE / "dossier.md"
JOURNAL = RACINE / "journal.csv"
LOTS = RACINE / "lots"
RESULTATS = RACINE / "resultats"

# Tarifs Message Batches (50 % du tarif standard), en dollars par million de jetons.
# Source : https://platform.claude.com/docs/en/about-claude/pricing (consultée le 7 déc. 2026).
# La réflexion du modèle est facturée comme de la sortie.
TARIFS_LOT = {
    "claude-fable-5-2": (4.00, 20.00),
    "claude-sonnet-5-5": (1.00, 5.00),
}
MODELE = "claude-fable-5-2"
TEST = {"modele": "claude-sonnet-5-5", "effort": "low", "max_tokens": 2000}
COLONNES = ["date", "lot", "custom_id", "modele", "effort", "max_tokens", "jetons_entree",
            "jetons_sortie", "dont_reflexion", "cout_usd", "stop_reason", "statut"]
SANS_REPONSE = "AUCUNE RÉPONSE ÉCRITE"
AVERTISSEMENT_REFLEXION = ("> Résumé de la réflexion du modèle, produit par l'API : ce n'est pas la réflexion "
                           "complète, et rien n'y est vérifié. Ne rien en citer sans l'avoir testé (`scripts/`).")
MESSAGE_TEST = (f"Lot de test ({TEST['modele']}, effort {TEST['effort']}, {TEST['max_tokens']} jetons) : "
                "il vérifie seulement le circuit (envoi, suivi, récupération, fichiers, journal), pas le contenu. "
                f"Avec {TEST['max_tokens']} jetons, une réponse absente ou coupée est normale "
                "et ne dit rien de ce que donnera Fable.")


def construire_requetes(tour, dossier, test=False):
    """Une requête par angle : dossier commun + consigne propre à l'angle."""
    requetes = []
    for angle in tour["angles"]:
        if test:
            modele, effort, max_tokens = TEST["modele"], TEST["effort"], TEST["max_tokens"]
        else:
            modele = MODELE
            effort = angle.get("effort", tour["effort"])
            max_tokens = angle.get("max_tokens", tour["max_tokens"])
        contenu = dossier + "\n\n---\n\n## Your angle for this request\n\n" + angle["consigne"]
        requetes.append({
            "custom_id": angle["id"] + ("-test" if test else ""),
            "params": {
                "model": modele,
                "max_tokens": max_tokens,
                "output_config": {"effort": effort},
                # Sans `display: "summarized"`, Fable 5.2 et Sonnet 5.5 renvoient des blocs de réflexion
                # vides (documentation de l'API consultée le 7 déc. 2026). Facturation identique.
                "thinking": {"type": "adaptive", "display": "summarized"},
                "messages": [{"role": "user", "content": contenu}],
            },
        })
    return requetes


def jetons_entree(client, requete):
    """Jetons d'entrée : comptés par l'API si une clé est disponible, sinon estimés."""
    if client is None:
        texte = requete["params"]["messages"][0]["content"]
        return len(texte) // 3 + 50  # estimation prudente, environ 3 caractères par jeton
    reponse = client.messages.count_tokens(model=requete["params"]["model"],
                                           messages=requete["params"]["messages"])
    return reponse.input_tokens


def cout(modele, entree, sortie):
    prix_entree, prix_sortie = TARIFS_LOT[modele]
    return (entree * prix_entree + sortie * prix_sortie) / 1e6


def tableau_couts(requetes, entrees):
    """Coût maximal de chaque requête (sortie = max_tokens) et total."""
    lignes, total = [], 0.0
    for requete, entree in zip(requetes, entrees):
        p = requete["params"]
        maximum = cout(p["model"], entree, p["max_tokens"])
        total += maximum
        lignes.append(f"  {requete['custom_id']:<32} {p['model']:<18} effort={p['output_config']['effort']:<6} "
                      f"max_tokens={p['max_tokens']:<6} entrée≈{entree:<6} coût max={maximum:.2f} $")
    return lignes, total


def client_api(obligatoire):
    try:
        import anthropic
    except ImportError:
        if obligatoire:
            sys.exit("Installer le SDK : pip install anthropic")
        return None
    try:
        return anthropic.Anthropic()
    except Exception as erreur:  # clé absente
        if obligatoire:
            sys.exit(f"Client API indisponible ({erreur}). Définir ANTHROPIC_API_KEY.")
        return None


def charger_tour(chemin):
    return json.loads(pathlib.Path(chemin).read_text(encoding="utf-8"))


def lire_dossier(tour):
    """Dossier commun du tour : `fable/dossier.md` par défaut, ou le fichier de `fable/` indiqué
    par le champ « dossier » du tour."""
    return (RACINE / tour.get("dossier", DOSSIER.name)).read_text(encoding="utf-8")


def cmd_estimer(args, client=None):
    tour = charger_tour(args.tour)
    requetes = construire_requetes(tour, lire_dossier(tour), args.test)
    entrees = [jetons_entree(client, r) for r in requetes]
    lignes, total = tableau_couts(requetes, entrees)
    print("\n".join(lignes))
    print(f"  TOTAL maximal : {total:.2f} $ (tarif lot ; coût réel en général plus bas)")
    if client is None:
        print("  (jetons d'entrée estimés sans API ; avec une clé, ils sont comptés exactement)")
    return requetes, entrees, total


def cmd_lancer(args, client=None, confirmer=input):
    client = client or client_api(obligatoire=True)
    requetes, entrees, total = cmd_estimer(args, client)
    if total > args.budget:
        sys.exit(f"REFUS : coût maximal {total:.2f} $ > budget {args.budget:.2f} $ (option --budget).")
    if confirmer("Taper « oui » pour lancer ce lot : ").strip() != "oui":
        sys.exit("Annulé, rien n'a été envoyé.")
    lot = client.messages.batches.create(requests=requetes)
    LOTS.mkdir(exist_ok=True)
    meta = {
        "lot": lot.id,
        "date": datetime.datetime.now().isoformat(timespec="seconds"),
        "tour": str(args.tour),
        "test": args.test,
        "cout_max_usd": round(total, 4),
        "requetes": {r["custom_id"]: {"modele": r["params"]["model"],
                                      "effort": r["params"]["output_config"]["effort"],
                                      "max_tokens": r["params"]["max_tokens"],
                                      "jetons_entree_estimes": e}
                     for r, e in zip(requetes, entrees)},
    }
    (LOTS / f"{lot.id}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Lot lancé : {lot.id}  (suivi : python3 fable/lot.py statut --lot {lot.id})")
    return lot.id


def cmd_statut(args, client=None):
    client = client or client_api(obligatoire=True)
    lot = client.messages.batches.retrieve(args.lot)
    print(f"{lot.id} : {lot.processing_status} ; {lot.request_counts}")
    return lot.processing_status


def texte_reponse(message):
    """Texte de la réponse écrite (blocs `text`) ; chaîne vide si le modèle n'a rien écrit."""
    return "\n\n".join(b.text.strip() for b in message.content if b.type == "text" and b.text.strip())


def section_reflexion(message):
    """Réflexion renvoyée par l'API, marquée comme résumé non vérifié.

    Sur Fable 5.2 et Sonnet 5.5, les blocs `thinking` arrivent vides si la requête ne demande pas
    `thinking.display = "summarized"` (documentation de l'API consultée le 7 déc. 2026) : c'est le cas
    des lots lancés avant que `construire_requetes` le demande, dont le tour 1.
    """
    blocs = [b for b in message.content if b.type == "thinking"]
    masques = sum(1 for b in message.content if b.type == "redacted_thinking")
    texte = "\n\n".join((getattr(b, "thinking", "") or "").strip() for b in blocs
                        if (getattr(b, "thinking", "") or "").strip())
    lignes = ["## Réflexion renvoyée par l'API (résumé, non vérifié)", "", AVERTISSEMENT_REFLEXION, ""]
    if texte:
        lignes.append(texte)
    elif blocs:
        lignes.append(f"(Aucun texte de réflexion renvoyé : {len(blocs)} bloc(s) de réflexion vide(s). "
                      "C'est le cas quand la requête ne demande pas `thinking.display = \"summarized\"` ; "
                      "la documentation de l'API n'indique alors aucun moyen de récupérer la réflexion après coup.)")
    else:
        lignes.append("(Aucun bloc de réflexion dans la réponse.)")
    if masques:
        lignes += ["", f"({masques} bloc(s) de réflexion masqué(s) par l'API.)"]
    return "\n".join(lignes) + "\n"


def mettre_a_jour_journal(nouvelles):
    """Écrit les lignes d'un lot dans journal.csv, sans doublon.

    Une requête déjà journalisée (même lot, même custom_id) est remplacée à sa place et ses
    éventuels doublons sont retirés ; les autres lignes sont conservées telles quelles.
    Renvoie (lignes ajoutées, lignes remplacées).
    """
    def cle(ligne):
        return ligne.get("lot", ""), ligne.get("custom_id", "")

    anciennes = []
    if JOURNAL.exists():
        with JOURNAL.open(newline="", encoding="utf-8") as f:
            anciennes = list(csv.DictReader(f))
    neuves = {cle(l): l for l in nouvelles}
    placees, resultat = set(), []
    for ligne in anciennes:
        k = cle(ligne)
        if k not in neuves:
            resultat.append(ligne)
        elif k not in placees:
            resultat.append(neuves[k])
            placees.add(k)
    resultat += [l for k, l in neuves.items() if k not in placees]
    provisoire = JOURNAL.with_name(JOURNAL.name + ".tmp")
    with provisoire.open("w", newline="", encoding="utf-8") as f:
        journal = csv.DictWriter(f, fieldnames=COLONNES, restval="", extrasaction="ignore")
        journal.writeheader()
        journal.writerows(resultat)
    provisoire.replace(JOURNAL)
    return len(neuves) - len(placees), len(placees)


def cmd_recuperer(args, client=None):
    client = client or client_api(obligatoire=True)
    lot = client.messages.batches.retrieve(args.lot)
    if lot.processing_status != "ended":
        sys.exit(f"Lot pas encore terminé ({lot.processing_status}).")
    meta = json.loads((LOTS / f"{args.lot}.json").read_text(encoding="utf-8"))
    dossier_sortie = RESULTATS / args.lot
    dossier_sortie.mkdir(parents=True, exist_ok=True)
    total, lignes, sans_reponse = 0.0, [], []
    for entree in client.messages.batches.results(args.lot):
        ident = entree.custom_id
        info = meta["requetes"].get(ident, {})
        resultat = entree.result
        ligne = {"date": datetime.date.today().isoformat(), "lot": args.lot, "custom_id": ident,
                 "modele": info.get("modele", ""), "effort": info.get("effort", ""),
                 "max_tokens": info.get("max_tokens", ""), "statut": resultat.type}
        if resultat.type == "succeeded":
            message = resultat.message
            u = message.usage
            details = getattr(u, "output_tokens_details", None)
            reflexion = getattr(details, "thinking_tokens", "") if details else ""
            c = cout(message.model, u.input_tokens, u.output_tokens)
            total += c
            ligne.update(jetons_entree=u.input_tokens, jetons_sortie=u.output_tokens,
                         dont_reflexion=reflexion, cout_usd=f"{c:.4f}", stop_reason=message.stop_reason)
            entete = (f"# {ident}\n\n- Lot : `{args.lot}`\n- Modèle : `{message.model}`, "
                      f"effort `{info.get('effort', '?')}`, max_tokens {info.get('max_tokens', '?')}\n"
                      f"- Jetons : entrée {u.input_tokens}, sortie {u.output_tokens} "
                      f"(dont réflexion {reflexion or '?'})\n- Coût : {c:.4f} $\n"
                      f"- Fin : `{message.stop_reason}`\n\n---\n\n")
            reponse = texte_reponse(message)
            avis = ""
            if not reponse:
                sans_reponse.append(ident)
                cause = ("le modèle a atteint max_tokens avant d'écrire sa réponse"
                         if message.stop_reason == "max_tokens"
                         else f"le modèle s'est arrêté (`{message.stop_reason}`) sans écrire de réponse")
                avis = (f"> **{SANS_REPONSE}** : {cause} ({u.output_tokens} jetons de sortie, "
                        f"dont réflexion {reflexion or '?'}). Seule la réflexion ci-dessous est disponible.\n\n")
                print(f"  ATTENTION {ident} : {SANS_REPONSE} ({cause}).")
            elif message.stop_reason == "max_tokens":
                print(f"  ATTENTION {ident} : réponse coupée par max_tokens.")
            corps = (entete + avis + "## Réponse\n\n" + (reponse or "(aucune)") + "\n\n---\n\n"
                     + section_reflexion(message))
        else:
            sans_reponse.append(ident)
            detail = getattr(resultat, "error", None)
            cause = f"la requête n'a pas abouti (`{resultat.type}`)" + (f" : {detail}" if detail else "")
            corps = (f"# {ident}\n\n- Lot : `{args.lot}`\n- Modèle : `{info.get('modele', '?')}`, "
                     f"effort `{info.get('effort', '?')}`, max_tokens {info.get('max_tokens', '?')}\n"
                     f"- Statut : `{resultat.type}`\n\n---\n\n> **{SANS_REPONSE}** : {cause}.\n")
            print(f"  ATTENTION {ident} : {SANS_REPONSE} ({cause}).")
        (dossier_sortie / f"{ident}.md").write_text(corps, encoding="utf-8")
        lignes.append(ligne)
        print(f"  {ident} : {ligne['statut']} {ligne.get('cout_usd', '')}")
    ajoutees, remplacees = mettre_a_jour_journal(lignes)
    print(f"Coût réel du lot : {total:.4f} $ ; résultats dans {dossier_sortie}")
    print(f"journal.csv : {ajoutees} ligne(s) ajoutée(s), {remplacees} remplacée(s) (aucun doublon).")
    if sans_reponse:
        print(f"ATTENTION : {len(sans_reponse)} requête(s) sur {len(lignes)} sans réponse écrite : "
              f"{', '.join(sans_reponse)}. Voir l'en-tête de chaque fichier.")
    if meta.get("test"):
        print(MESSAGE_TEST)
    return total


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = p.add_subparsers(dest="commande", required=True)
    for nom in ["estimer", "lancer"]:
        s = sous.add_parser(nom)
        s.add_argument("--tour", required=True)
        s.add_argument("--test", action="store_true")
        s.add_argument("--budget", type=float, default=10.0)
    for nom in ["statut", "recuperer"]:
        s = sous.add_parser(nom)
        s.add_argument("--lot", required=True)
    args = p.parse_args(argv)
    if args.commande == "estimer":
        cmd_estimer(args, client_api(obligatoire=False))
    elif args.commande == "lancer":
        cmd_lancer(args)
    elif args.commande == "statut":
        cmd_statut(args)
    else:
        cmd_recuperer(args)


if __name__ == "__main__":
    main()
