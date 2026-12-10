"""Brouillons de l'Outlook classique gardés en mémoire (outlook.BROUILLONS) : liste lue d'un coup (GetTable),
seuls les brouillons nouveaux ou modifiés sont ouverts. Faux Outlook, aucun logiciel lancé."""
from types import SimpleNamespace

import pytest

import outlook


class FausseTable:
    def __init__(self, lignes):
        self.lignes, self.Columns = list(lignes), SimpleNamespace(RemoveAll=lambda: None, Add=lambda c: None)

    @property
    def EndOfTable(self):
        return not self.lignes

    def GetNextRow(self):
        ligne = self.lignes.pop(0)
        return SimpleNamespace(GetValues=lambda: ligne)


def brouillon(eid, sujet, adresse):
    return SimpleNamespace(EntryID=eid, Subject=sujet, Body=f"Lettre {sujet}",
                           Recipients=[SimpleNamespace(Address=adresse)])


@pytest.fixture
def boite(monkeypatch):
    """Faux Outlook : dossier Brouillons {identifiant: (date, brouillon)} ; compte les brouillons ouverts."""
    monkeypatch.setattr(outlook, "BROUILLONS", {})
    etat = {"dossier": {}, "ouverts": [], "table_ko": False}

    def table():
        if etat["table_ko"]:
            raise RuntimeError("GetTable refusé")
        return FausseTable([(e, d) for e, (d, _) in etat["dossier"].items()])

    def ouvrir(eid):
        etat["ouverts"].append(eid)
        return etat["dossier"][eid][1]

    o = outlook.Outlook.__new__(outlook.Outlook)
    o.ns = SimpleNamespace(GetDefaultFolder=lambda n: SimpleNamespace(
        GetTable=table, Items=[b for _, b in etat["dossier"].values()]), GetItemFromID=ouvrir)
    etat["outlook"] = o
    return etat


def test_seuls_les_nouveaux_et_modifies_sont_ouverts(boite):
    o = boite["outlook"]
    boite["dossier"] = {"A": (1, brouillon("A", "Pixelo", "rh@pixelo.fr")),
                        "B": (1, brouillon("B", "Comptanova", "contact@comptanova.fr"))}
    attendu = [("Pixelo", "Lettre Pixelo", ["rh@pixelo.fr"]), ("Comptanova", "Lettre Comptanova", ["contact@comptanova.fr"])]
    assert o.textes_brouillons() == attendu and boite["ouverts"] == ["A", "B"]
    assert o.textes_brouillons() == attendu and boite["ouverts"] == ["A", "B"]        # rien de rouvert
    boite["dossier"]["B"] = (2, brouillon("B", "Comptanova", "rh@comptanova.fr"))     # réadressé
    boite["dossier"]["C"] = (1, brouillon("C", "Forgeval Dev", "jobs@forgeval.fr"))   # nouveau
    assert o.destinataires_brouillons() == {"rh@pixelo.fr", "rh@comptanova.fr", "jobs@forgeval.fr"}
    assert boite["ouverts"] == ["A", "B", "B", "C"]


def test_brouillon_supprime_sort_du_cache(boite):
    o = boite["outlook"]
    boite["dossier"] = {"A": (1, brouillon("A", "Pixelo", "rh@pixelo.fr")), "B": (1, brouillon("B", "Lambert-Morel", "rh@lm.fr"))}
    o.textes_brouillons()
    del boite["dossier"]["A"]
    assert o.textes_brouillons() == [("Lambert-Morel", "Lettre Lambert-Morel", ["rh@lm.fr"])]
    assert set(outlook.BROUILLONS) == {"B"}


def test_resultat_non_modifiable_par_l_appelant(boite):
    o = boite["outlook"]
    boite["dossier"] = {"A": (1, brouillon("A", "Pixelo", "rh@pixelo.fr"))}
    o.textes_brouillons()[0][2].append("intrus@exemple.fr")
    assert o.textes_brouillons()[0][2] == ["rh@pixelo.fr"]


def test_brouillon_illisible_saute(boite):
    o = boite["outlook"]
    boite["dossier"] = {"A": (1, SimpleNamespace(Subject="x", Body=None, Recipients=None)),
                        "B": (1, brouillon("B", "Pixelo", "rh@pixelo.fr"))}
    assert o.textes_brouillons() == [("Pixelo", "Lettre Pixelo", ["rh@pixelo.fr"])]
    assert "A" not in outlook.BROUILLONS


def test_liste_rapide_illisible_lecture_comme_avant(boite):
    o = boite["outlook"]
    boite["dossier"] = {"A": (1, brouillon("A", "Pixelo", "rh@pixelo.fr"))}
    boite["table_ko"] = True
    assert o.textes_brouillons() == [("Pixelo", "Lettre Pixelo", ["rh@pixelo.fr"])]
    assert o.destinataires_brouillons() == {"rh@pixelo.fr"}
    assert boite["ouverts"] == [] and outlook.BROUILLONS == {}
