"""Brouillons « adresse à trouver » réadressés à l'adresse trouvée (src/alternance/readressage/) : choix des
brouillons d'après le tableau, Outlook (modifié sur place), routine Relances, interface juste après l'import.
La partie IMAP est dans tests/test_imap.py. Noms d'entreprise inventés."""
import pytest

import readressage
import suivi
from mails import adresse_a_trouver
from tableau import ADRESSE_A_TROUVER, MAIL

PIXELO, FORGEVAL = adresse_a_trouver("Pixelo"), adresse_a_trouver("Forgeval Dev")


@pytest.fixture
def lignes(tableau):
    tableau.add(Entreprise="Pixelo", Statut="Brouillon", Email="contact@pixelo.fr")
    tableau.add(Entreprise="Forgeval Dev", Statut=ADRESSE_A_TROUVER, Email="rh@forgeval.fr; marc@forgeval.fr")
    tableau.add(Entreprise="Comptanova", Statut=ADRESSE_A_TROUVER)                 # pas encore d'adresse
    tableau.add(Entreprise="Lambert-Morel", Statut=MAIL, Email="rh@lambert-morel.fr")   # déjà envoyée
    tableau.enregistrer_sur()
    return tableau


def test_paires_d_apres_le_tableau(lignes):
    assert readressage.paires(lignes) == [("Pixelo", PIXELO, "contact@pixelo.fr"),
                                          ("Forgeval Dev", FORGEVAL, "rh@forgeval.fr; marc@forgeval.fr")]


def test_readresser_seulement_les_brouillons_encore_a_trouver(lignes, messagerie):
    ol = messagerie(brouillons={PIXELO, FORGEVAL, "rh@forgeval.fr"})   # Forgeval : brouillon déjà réadressé
    faites, erreurs = readressage.readresser(ol, readressage.paires(lignes))
    assert faites == ["Pixelo"] and erreurs == []
    assert ol.readresses == [(PIXELO, "contact@pixelo.fr")]


def test_une_erreur_n_arrete_pas_les_autres(lignes, messagerie):
    ol = messagerie(brouillons={PIXELO, FORGEVAL})
    def readresser(ancienne, nouvelle):
        if ancienne == PIXELO:
            raise RuntimeError("brouillon verrouillé")
        return 1
    ol.readresser_brouillons = readresser
    assert readressage.readresser(ol, readressage.paires(lignes)) == (["Forgeval Dev"], ["Pixelo : brouillon verrouillé"])


def test_routine_relances_et_pas_mails_recus(lignes, messagerie, capsys):
    ol = messagerie(brouillons={PIXELO})
    suivi.mettre_a_jour(lignes, ol, relancer=False)          # « Mails reçus » : lecture seule
    assert not getattr(ol, "readresses", [])
    suivi.mettre_a_jour(lignes, ol)
    assert ol.readresses == [(PIXELO, "contact@pixelo.fr")]
    assert "1 brouillon(s) réadressé(s) à l'adresse trouvée : Pixelo" in capsys.readouterr().out


# --- Outlook (objets COM simulés) ----------------------------------------------------------------------
class Destinataire:
    def __init__(self, adresse):
        self.Address, self.Name = adresse, adresse


class Brouillon:
    def __init__(self, a, categories=""):
        self.To, self.Categories, self.enregistre = a, categories, False
        self.Recipients = Destinataires([Destinataire(a)])

    def Save(self):
        self.enregistre = True


class Destinataires(list):
    def ResolveAll(self):
        pass


def test_outlook_modifie_sur_place(cfg):
    import outlook
    o = outlook.Outlook.__new__(outlook.Outlook)
    b1, b2 = Brouillon(PIXELO, "Adresse à trouver"), Brouillon("autre@boite.fr")
    dossier = type("D", (), {"Items": [b1, b2]})()
    o.ns = type("Ns", (), {"GetDefaultFolder": lambda self, n: dossier})()
    assert o.readresser_brouillons(PIXELO, "rh@pixelo.fr; marc@pixelo.fr") == 1
    assert b1.To == "rh@pixelo.fr; marc@pixelo.fr" and b1.enregistre and b1.Categories == ""
    assert b2.To == "autre@boite.fr" and not b2.enregistre
    assert o.readresser_brouillons("absent@x.invalid", "rh@pixelo.fr") == 0


# --- interface : juste après l'import -------------------------------------------------------------------
def test_interface_readresse_tout_de_suite(lignes, messagerie, monkeypatch):
    import lettres
    import messagerie as mod
    ol = messagerie(brouillons={PIXELO})
    monkeypatch.setattr(lettres, "_outlook_ferme", lambda: False)
    monkeypatch.setattr(mod, "ouvrir", lambda: ol)
    assert "1 brouillon(s) réadressé(s)" in lettres.readresser_brouillons()
    assert ol.readresses == [(PIXELO, "contact@pixelo.fr")]


def test_interface_outlook_ferme_pas_lance(lignes, monkeypatch):
    import lettres
    import messagerie as mod
    monkeypatch.setattr(lettres, "_outlook_ferme", lambda: True)
    monkeypatch.setattr(mod, "ouvrir", lambda: pytest.fail("Outlook ne doit pas être lancé"))
    assert "la routine Relances le fera" in lettres.readresser_brouillons()
