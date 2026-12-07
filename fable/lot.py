#!/usr/bin/env python3
"""Requêtes Fable en lot (Message Batches) pour la piste B, avec plafond de dépense.

Sous-commandes :
  estimer   --tour fable/tours/tour1.json [--test]          coût maximal, sans rien envoyer
  lancer    --tour fable/tours/tour1.json [--test] [--budget 10]
  statut    --lot <identifiant>
  recuperer --lot <identifiant>                             réponses + journal.csv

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


def cmd_estimer(args, client=None):
    requetes = construire_requetes(charger_tour(args.tour), DOSSIER.read_text(encoding="utf-8"), args.test)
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


def cmd_recuperer(args, client=None):
    client = client or client_api(obligatoire=True)
    lot = client.messages.batches.retrieve(args.lot)
    if lot.processing_status != "ended":
        sys.exit(f"Lot pas encore terminé ({lot.processing_status}).")
    meta = json.loads((LOTS / f"{args.lot}.json").read_text(encoding="utf-8"))
    dossier_sortie = RESULTATS / args.lot
    dossier_sortie.mkdir(parents=True, exist_ok=True)
    nouveau = not JOURNAL.exists()
    total = 0.0
    with JOURNAL.open("a", newline="", encoding="utf-8") as f:
        journal = csv.DictWriter(f, fieldnames=COLONNES)
        if nouveau:
            journal.writeheader()
        for entree in client.messages.batches.results(args.lot):
            info = meta["requetes"].get(entree.custom_id, {})
            ligne = {"date": datetime.date.today().isoformat(), "lot": args.lot,
                     "custom_id": entree.custom_id, "modele": info.get("modele", ""),
                     "effort": info.get("effort", ""), "max_tokens": info.get("max_tokens", ""),
                     "statut": entree.result.type}
            if entree.result.type == "succeeded":
                message = entree.result.message
                u = message.usage
                details = getattr(u, "output_tokens_details", None)
                reflexion = getattr(details, "thinking_tokens", "") if details else ""
                c = cout(message.model, u.input_tokens, u.output_tokens)
                total += c
                ligne.update(jetons_entree=u.input_tokens, jetons_sortie=u.output_tokens,
                             dont_reflexion=reflexion, cout_usd=f"{c:.4f}", stop_reason=message.stop_reason)
                texte = "\n\n".join(b.text for b in message.content if b.type == "text")
                entete = (f"# {entree.custom_id}\n\n- Lot : `{args.lot}`\n- Modèle : `{message.model}`, "
                          f"effort `{info.get('effort', '?')}`, max_tokens {info.get('max_tokens', '?')}\n"
                          f"- Jetons : entrée {u.input_tokens}, sortie {u.output_tokens} "
                          f"(dont réflexion {reflexion or '?'})\n- Coût : {c:.4f} $\n"
                          f"- Fin : `{message.stop_reason}`\n\n---\n\n")
                (dossier_sortie / f"{entree.custom_id}.md").write_text(entete + texte, encoding="utf-8")
                if message.stop_reason == "max_tokens":
                    print(f"  ATTENTION {entree.custom_id} : réponse coupée par max_tokens.")
            journal.writerow(ligne)
            print(f"  {entree.custom_id} : {ligne['statut']} {ligne.get('cout_usd', '')}")
    print(f"Coût réel du lot : {total:.4f} $ ; réponses dans {dossier_sortie}")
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
