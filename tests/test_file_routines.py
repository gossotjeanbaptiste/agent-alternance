"""File d'attente des routines (src/web/routines/) : une routine demandée pendant qu'une autre tourne attend son tour
et démarre seule à la fin de la précédente. Aucun vrai processus : routines.lancer et en_cours sont simulés."""
from datetime import date

import pytest

import routines


@pytest.fixture
def lances(monkeypatch):
    """routines.lancer simulé : garde les lancements ; une routine « tourne » tant que occupe["oui"] est vrai."""
    liste, occupe = [], {"oui": False}
    monkeypatch.setattr(routines, "lancer", lambda nom, essai=False, fois=1, depuis=None: liste.append((nom, essai, fois, depuis)))
    monkeypatch.setattr(routines, "en_cours", lambda: occupe["oui"])
    return liste, occupe


def test_mettre_en_file_et_positions(monkeypatch):
    monkeypatch.setattr(routines, "FILE_MAX", 2)
    assert routines.mettre_en_file("recherche") == 1
    assert routines.mettre_en_file("relances", fois=2) == 2
    assert routines.mettre_en_file("mails") == 0                          # pleine
    assert [r["nom"] for r in routines.FILE] == ["recherche", "relances"]


def test_retirer_une_ou_toutes():
    for nom in ("recherche", "relances", "mails"):
        routines.mettre_en_file(nom)
    assert routines.retirer_de_la_file(2) == 1 and [r["nom"] for r in routines.FILE] == ["recherche", "mails"]
    assert routines.retirer_de_la_file(9) == 0
    assert routines.retirer_de_la_file() == 2 and routines.FILE == []


def test_file_affichee_noms_lisibles():
    routines.mettre_en_file("recherche", essai=True, fois=2)
    routines.mettre_en_file("mails", depuis=date(2026, 12, 1))
    assert routines.file_affichee() == [{"position": 1, "nom": "Recherche ×2 (essai)"},
                                        {"position": 2, "nom": "Mails reçus, mails depuis le 01/12"}]


def test_suivante_lancee_seulement_quand_rien_ne_tourne(lances):
    liste, occupe = lances
    routines.mettre_en_file("recherche", fois=3)
    routines.mettre_en_file("relances")
    occupe["oui"] = True
    assert routines.lancer_suivante() is None and liste == []             # la routine en cours n'est pas finie
    occupe["oui"] = False
    assert routines.lancer_suivante() == "recherche"                      # dans l'ordre
    assert liste == [("recherche", False, 3, None)] and [r["nom"] for r in routines.FILE] == ["relances"]
    assert routines.lancer_suivante() == "relances" and routines.lancer_suivante() is None


class TestPage:
    def test_lancer_pendant_une_routine_met_en_file(self, client, lances):
        liste, occupe = lances
        occupe["oui"] = True
        r = client.post("/api/routine/recherche", json={"fois": 2}).get_json()
        assert r["ok"] and r["attente"] == 1 and "file d'attente" in r["message"] and liste == []
        occupe["oui"] = False                    # même finie, une routine déjà en attente passe avant la nouvelle
        r = client.post("/api/routine/relances", json={}).get_json()
        assert r["attente"] == 2 and liste == []

    def test_lancer_sans_rien_en_cours(self, client, lances):
        liste, _ = lances
        assert client.post("/api/routine/relances", json={}).get_json() == {"ok": True}
        assert liste == [("relances", False, 1, None)] and routines.FILE == []

    def test_retirer_par_la_page(self, client):
        routines.mettre_en_file("recherche")
        assert client.post("/api/routine_file/retirer", json={"position": 1}).get_json()["ok"]
        assert routines.FILE == []
        assert client.post("/api/routine_file/retirer", json={"position": 1}).status_code == 409
        assert client.post("/api/routine_file/retirer", json={"position": "x"}).status_code == 400

    def test_annuler_vide_la_file(self, client, monkeypatch):
        monkeypatch.setattr(routines, "annuler", lambda: (True, "Routine annulée."))
        routines.mettre_en_file("recherche")
        routines.mettre_en_file("relances")
        r = client.post("/api/annuler_routine").get_json()
        assert r["ok"] and "2 routine(s) en attente retirée(s)" in r["message"] and routines.FILE == []
