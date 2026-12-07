"""Tests hors ligne de fable/lot.py (aucun appel réseau, aucune dépense).

python3 fable/test_lot.py
"""
import argparse
import csv
import pathlib
import sys
import tempfile
import types

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lot  # noqa: E402

TOUR = pathlib.Path(__file__).resolve().parent / "tours" / "tour1.json"


class FauxClient:
    """Imite les méthodes du SDK utilisées par lot.py."""

    def __init__(self):
        self.envoye = None
        self.messages = types.SimpleNamespace(count_tokens=self.count_tokens,
                                              batches=types.SimpleNamespace(create=self.create,
                                                                            retrieve=self.retrieve,
                                                                            results=self.results))

    def count_tokens(self, model, messages):
        return types.SimpleNamespace(input_tokens=5000)

    def create(self, requests):
        self.envoye = requests
        return types.SimpleNamespace(id="msgbatch_test")

    def retrieve(self, identifiant):
        return types.SimpleNamespace(id=identifiant, processing_status="ended", request_counts={})

    def results(self, identifiant):
        for r in self.envoye:
            usage = types.SimpleNamespace(input_tokens=5000, output_tokens=30000,
                                          output_tokens_details=types.SimpleNamespace(thinking_tokens=25000))
            message = types.SimpleNamespace(model=r["params"]["model"], usage=usage, stop_reason="end_turn",
                                            content=[types.SimpleNamespace(type="thinking", thinking="..."),
                                                     types.SimpleNamespace(type="text", text="Réponse.")])
            yield types.SimpleNamespace(custom_id=r["custom_id"],
                                        result=types.SimpleNamespace(type="succeeded", message=message))


def args(**kw):
    base = {"tour": str(TOUR), "test": False, "budget": 10.0, "lot": "msgbatch_test"}
    base.update(kw)
    return argparse.Namespace(**base)


def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    lot.LOTS, lot.RESULTATS, lot.JOURNAL = tmp / "lots", tmp / "resultats", tmp / "journal.csv"

    # 1. Requêtes : 5 angles, Fable, effort high, 64000 jetons ; identifiants valides.
    reqs = lot.construire_requetes(lot.charger_tour(TOUR), "DOSSIER")
    assert len(reqs) == 5
    assert all(r["params"]["model"] == "claude-fable-5-2" for r in reqs)
    assert all(r["params"]["output_config"] == {"effort": "high"} for r in reqs)
    assert all(r["params"]["max_tokens"] == 64000 for r in reqs)
    import re
    assert all(re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", r["custom_id"]) for r in reqs)

    # 2. Mode test : Sonnet, effort low, 2000 jetons.
    t = lot.construire_requetes(lot.charger_tour(TOUR), "DOSSIER", test=True)
    assert all(r["params"]["model"] == "claude-sonnet-5-5" and r["params"]["max_tokens"] == 2000 for r in t)

    # 3. Coûts : 5000 jetons d'entrée et 64000 de sortie en lot Fable = 0.02 + 1.28 = 1.30 $.
    assert abs(lot.cout("claude-fable-5-2", 5000, 64000) - 1.30) < 1e-9
    _, total = lot.tableau_couts(reqs, [5000] * 5)
    assert abs(total - 6.50) < 1e-9

    # 4. Plafond : refus si budget trop bas, rien n'est envoyé.
    c = FauxClient()
    try:
        lot.cmd_lancer(args(budget=5.0), client=c, confirmer=lambda _: "oui")
        raise AssertionError("aurait dû refuser")
    except SystemExit:
        assert c.envoye is None

    # 5. Sans « oui », rien n'est envoyé.
    try:
        lot.cmd_lancer(args(), client=c, confirmer=lambda _: "non")
        raise AssertionError("aurait dû annuler")
    except SystemExit:
        assert c.envoye is None

    # 6. Lancement puis récupération : fichiers, journal et coût réel.
    assert lot.cmd_lancer(args(), client=c, confirmer=lambda _: "oui") == "msgbatch_test"
    assert len(c.envoye) == 5
    total_reel = lot.cmd_recuperer(args(), client=c)
    assert abs(total_reel - 5 * lot.cout("claude-fable-5-2", 5000, 30000)) < 1e-9
    lignes = list(csv.DictReader(lot.JOURNAL.open(encoding="utf-8")))
    assert len(lignes) == 5 and lignes[0]["dont_reflexion"] == "25000" and lignes[0]["effort"] == "high"
    assert (lot.RESULTATS / "msgbatch_test" / "t1-tiers-lisse.md").read_text(encoding="utf-8").endswith("Réponse.")
    print("OK : 6 tests réussis (aucun appel réseau)")


if __name__ == "__main__":
    main()
