"""Tests hors ligne de fable/lot.py (aucun appel réseau, aucune dépense).

python3 fable/test_lot.py
"""
import argparse
import contextlib
import csv
import io
import pathlib
import sys
import tempfile
import types

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lot  # noqa: E402

TOUR = pathlib.Path(__file__).resolve().parent / "tours" / "tour1.json"
N = types.SimpleNamespace


def bloc_texte(texte):
    return N(type="text", text=texte)


def bloc_reflexion(texte):
    return N(type="thinking", thinking=texte, signature="sig")


def succes(requete, contenu, stop_reason="end_turn", sortie=30000, reflexion=25000):
    usage = N(input_tokens=5000, output_tokens=sortie, output_tokens_details=N(thinking_tokens=reflexion))
    message = N(model=requete["params"]["model"], usage=usage, stop_reason=stop_reason, content=contenu)
    return N(type="succeeded", message=message)


def resultat_normal(requete):
    return succes(requete, [bloc_reflexion("Piste : comparer P(A) et P(B)."), bloc_texte("Réponse.")])


def resultat_comme_tour1(requete):
    """Comme le tour 1 : max_tokens atteint pendant la réflexion, aucun bloc de texte.
    t4 : bloc de réflexion vide (cas display « omitted ») ; t5 : requête en erreur."""
    if requete["custom_id"].startswith("t5"):
        return N(type="errored", error="overloaded_error")
    reflexion = "" if requete["custom_id"].startswith("t4") else "Idée partielle."
    return succes(requete, [bloc_reflexion(reflexion)], stop_reason="max_tokens", sortie=64000, reflexion=64000)


class FauxClient:
    """Imite les méthodes du SDK utilisées par lot.py."""

    def __init__(self, identifiant="msgbatch_test", resultat=resultat_normal):
        self.identifiant, self.resultat, self.envoye = identifiant, resultat, None
        self.messages = N(count_tokens=self.count_tokens,
                          batches=N(create=self.create, retrieve=self.retrieve, results=self.results))

    def count_tokens(self, model, messages):
        return N(input_tokens=5000)

    def create(self, requests):
        self.envoye = requests
        return N(id=self.identifiant)

    def retrieve(self, identifiant):
        return N(id=identifiant, processing_status="ended", request_counts={})

    def results(self, identifiant):
        for r in self.envoye:
            yield N(custom_id=r["custom_id"], result=self.resultat(r))


def args(**kw):
    base = {"tour": str(TOUR), "test": False, "budget": 14.0, "lot": "msgbatch_test"}
    base.update(kw)
    return argparse.Namespace(**base)


def recuperer(client, identifiant):
    """Lance cmd_recuperer et renvoie ce qu'il affiche."""
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        lot.cmd_recuperer(args(lot=identifiant), client=client)
    return sortie.getvalue()


def journal():
    with lot.JOURNAL.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lire(identifiant, angle):
    return (lot.RESULTATS / identifiant / f"{angle}.md").read_text(encoding="utf-8")


def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    lot.LOTS, lot.RESULTATS, lot.JOURNAL = tmp / "lots", tmp / "resultats", tmp / "journal.csv"
    oui = lambda _: "oui"  # noqa: E731

    # 1. Requêtes : 5 angles, Fable, effort high, 128000 jetons (maximum de Fable 5.2),
    #    résumé de réflexion demandé ; identifiants valides.
    resume = {"type": "adaptive", "display": "summarized"}
    reqs = lot.construire_requetes(lot.charger_tour(TOUR), "DOSSIER")
    assert len(reqs) == 5
    assert all(r["params"]["model"] == "claude-fable-5-2" for r in reqs)
    assert all(r["params"]["output_config"] == {"effort": "high"} for r in reqs)
    assert all(r["params"]["max_tokens"] == 128000 for r in reqs)
    assert all(r["params"]["thinking"] == resume for r in reqs)
    import re
    assert all(re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", r["custom_id"]) for r in reqs)

    # 2. Mode test : Sonnet, effort low, 2000 jetons, résumé de réflexion demandé.
    #    Dossier : dossier.md par défaut, ou celui que nomme le tour (tour 2 : 2 angles).
    t = lot.construire_requetes(lot.charger_tour(TOUR), "DOSSIER", test=True)
    assert all(r["params"]["model"] == "claude-sonnet-5-5" and r["params"]["max_tokens"] == 2000 for r in t)
    assert all(r["params"]["thinking"] == resume for r in t)
    assert lot.lire_dossier(lot.charger_tour(TOUR)) == lot.DOSSIER.read_text(encoding="utf-8")
    tour2 = lot.charger_tour(TOUR.parent / "tour2.json")
    assert lot.lire_dossier(tour2) == (TOUR.parent.parent / tour2["dossier"]).read_text(encoding="utf-8")
    r2 = lot.construire_requetes(tour2, lot.lire_dossier(tour2))
    assert len(r2) == 2 and all(r["params"]["max_tokens"] == 128000 for r in r2)
    assert all(re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", r["custom_id"]) for r in r2)

    # 3. Coûts : 5000 jetons d'entrée et 64000 de sortie en lot Fable = 0.02 + 1.28 = 1.30 $ ;
    #    tour 1 à 128000 jetons : 5 × (0.02 + 2.56) = 12.90 $.
    assert abs(lot.cout("claude-fable-5-2", 5000, 64000) - 1.30) < 1e-9
    _, total = lot.tableau_couts(reqs, [5000] * 5)
    assert abs(total - 12.90) < 1e-9

    # 4. Plafond : refus si budget trop bas, y compris le plafond par défaut (10 $) pour le
    #    tour 1 à 128000 jetons ; rien n'est envoyé.
    c = FauxClient()
    for budget in (5.0, 10.0):
        try:
            lot.cmd_lancer(args(budget=budget), client=c, confirmer=oui)
            raise AssertionError("aurait dû refuser")
        except SystemExit:
            assert c.envoye is None

    # 5. Sans « oui », rien n'est envoyé.
    try:
        lot.cmd_lancer(args(), client=c, confirmer=lambda _: "non")
        raise AssertionError("aurait dû annuler")
    except SystemExit:
        assert c.envoye is None

    # 6. Lancement puis récupération : fichiers (réponse puis réflexion marquée non vérifiée),
    #    journal et coût réel.
    assert lot.cmd_lancer(args(), client=c, confirmer=oui) == "msgbatch_test"
    assert len(c.envoye) == 5
    total_reel = lot.cmd_recuperer(args(), client=c)
    assert abs(total_reel - 5 * lot.cout("claude-fable-5-2", 5000, 30000)) < 1e-9
    lignes = journal()
    assert len(lignes) == 5 and lignes[0]["dont_reflexion"] == "25000" and lignes[0]["effort"] == "high"
    texte = lire("msgbatch_test", "t1-tiers-lisse")
    assert "## Réponse\n\nRéponse." in texte
    assert texte.index("Réponse.") < texte.index("## Réflexion") < texte.index("Piste : comparer P(A) et P(B).")
    assert "non vérifié" in texte and lot.SANS_REPONSE not in texte

    # 7. Requêtes sans réponse écrite (comme le tour 1) : signalées dans le fichier et dans la console.
    c7 = FauxClient("msgbatch_sans_reponse", resultat_comme_tour1)
    lot.cmd_lancer(args(), client=c7, confirmer=oui)
    console = recuperer(c7, "msgbatch_sans_reponse")
    t1 = lire("msgbatch_sans_reponse", "t1-tiers-lisse")
    assert t1.index(lot.SANS_REPONSE) < t1.index("## Réponse") and "max_tokens" in t1
    assert t1.index("## Réflexion") < t1.index("Idée partielle.")
    assert "Aucun texte de réflexion renvoyé" in lire("msgbatch_sans_reponse", "t4-entree-minimale")
    t5 = lire("msgbatch_sans_reponse", "t5-sceptique")
    assert lot.SANS_REPONSE in t5 and "errored" in t5
    assert console.count(f"ATTENTION t") == 5 and console.count(lot.SANS_REPONSE) == 5
    assert "5 requête(s) sur 5 sans réponse écrite" in console
    assert lot.MESSAGE_TEST not in console

    # 8. Relance sans doublon (y compris un doublon laissé par une ancienne version),
    #    et message du lot de test.
    with lot.JOURNAL.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=lot.COLONNES).writerow(journal()[0])
    assert len(journal()) == 11
    avant = [l for l in journal() if l["lot"] == "msgbatch_sans_reponse"]
    console = recuperer(c, "msgbatch_test")
    recuperer(c, "msgbatch_test")
    lignes = journal()
    assert len(lignes) == 10 and len({(l["lot"], l["custom_id"]) for l in lignes}) == 10
    assert [l for l in lignes if l["lot"] == "msgbatch_sans_reponse"] == avant
    assert "0 ligne(s) ajoutée(s), 5 remplacée(s)" in console
    c8 = FauxClient("msgbatch_essai")
    lot.cmd_lancer(args(test=True), client=c8, confirmer=oui)
    console = recuperer(c8, "msgbatch_essai")
    assert lot.MESSAGE_TEST in console and "vérifie seulement le circuit" in console
    assert len(journal()) == 15
    print("OK : 8 tests réussis (aucun appel réseau)")


if __name__ == "__main__":
    main()
