"""Routine dont la messagerie plante ou coupe : pause, reprise, ou arrêt avec un message clair (messagerie simulée)."""
import pytest

import avancement
import commun
import messagerie


class Fausse:
    """Messagerie simulée : `panne` = nombre d'appels qui échouent encore ; en_vie() faux pendant la panne."""
    voit_programmes = True

    def __init__(self, etat):
        self.etat = etat
        etat["ouvertures"] += 1
        if etat.get("refus"):
            raise SystemExit("❌ Connexion refusée par le serveur")

    def en_vie(self):
        return self.etat["vivante"]

    def envois(self, jours=120):
        if not self.etat["vivante"]:
            raise OSError("connexion coupée")
        return {"a@pixelo.fr": []}

    def brouillon(self, a, sujet, corps, pieces=(), base=None):
        self.etat["deposes"].append((a, base))
        if self.etat.pop("coupe_apres_depot", False):
            self.etat["vivante"] = False
            raise OSError("coupure juste après le dépôt")

    def destinataires_brouillons(self):
        return {a for a, _ in self.etat["deposes"]}

    def bug(self):
        raise KeyError("bug du code")


@pytest.fixture
def etat(monkeypatch):
    e = {"ouvertures": 0, "vivante": True, "deposes": [], "revient_apres": None}
    dormes, journal = [], []
    monkeypatch.setattr(messagerie.time, "sleep", lambda s: _attendre(e, dormes, s))
    monkeypatch.setattr(messagerie, "ESSAIS_REPRISE", 4)
    monkeypatch.setattr(commun, "say", lambda t: journal.append(t))
    monkeypatch.setattr(commun, "etape", lambda *a, **k: None)
    monkeypatch.setattr(messagerie, "type_messagerie", lambda: "imap")
    e["dormes"], e["journal"] = dormes, journal
    return e


def _attendre(e, dormes, s):
    dormes.append(s)
    if e["revient_apres"] is not None and len(dormes) >= e["revient_apres"]:
        e["vivante"] = True


def _ouvrir(etat):
    return messagerie.MessagerieSurveillee(lambda: Fausse(etat))


def test_tout_va_bien_rien_ne_change(etat):
    ol = _ouvrir(etat)
    assert ol.envois() == {"a@pixelo.fr": []} and ol.voit_programmes is True
    assert etat["ouvertures"] == 1 and etat["dormes"] == []


def test_pause_puis_reprise_quand_la_messagerie_revient(etat):
    ol = _ouvrir(etat)
    etat["vivante"], etat["revient_apres"] = False, 2
    assert ol.envois() == {"a@pixelo.fr": []}
    assert len(etat["dormes"]) == 2 and etat["ouvertures"] == 3     # rouverte à chaque essai
    assert any("pause" in t for t in etat["journal"]) and any("reprend" in t for t in etat["journal"])


def test_arret_avec_message_clair_si_elle_ne_revient_pas(etat):
    ol = _ouvrir(etat)
    etat["vivante"] = False
    with pytest.raises(SystemExit) as e:
        ol.envois()
    assert e.value.code == avancement.CODE_MESSAGERIE
    assert len(etat["dormes"]) == 4
    assert any("Problème de messagerie détecté" in t and "Internet" in t for t in etat["journal"])


def test_erreur_du_code_messagerie_en_vie_pas_de_pause(etat):
    ol = _ouvrir(etat)
    with pytest.raises(KeyError):
        ol.bug()
    assert etat["dormes"] == []


def test_mot_de_passe_refuse_a_la_reconnexion_arret_immediat(etat):
    ol = _ouvrir(etat)
    etat["vivante"], etat["refus"] = False, True
    with pytest.raises(SystemExit) as e:
        ol.envois()
    assert e.value.code == avancement.CODE_MESSAGERIE and len(etat["dormes"]) == 1
    assert any("Connexion refusée" in t for t in etat["journal"])


def test_brouillon_deja_depose_avant_la_coupure_pas_en_double(etat):
    ol = _ouvrir(etat)
    etat["coupe_apres_depot"], etat["revient_apres"] = True, 1
    ol.brouillon("contact@pixelo.fr", "Candidature", "<p>lettre</p>")
    assert [a for a, _ in etat["deposes"]] == ["contact@pixelo.fr"]


def test_mail_d_origine_d_une_relance_retrouve_apres_la_reprise(etat, monkeypatch):
    class Item:
        EntryID = "ID-42"
    frais = object()

    class Ns:
        def GetItemFromID(self, eid):
            return frais if eid == "ID-42" else None
    monkeypatch.setattr(Fausse, "ns", Ns(), raising=False)
    ol = _ouvrir(etat)
    etat["vivante"], etat["revient_apres"] = False, 1
    original = Fausse.brouillon

    def brouillon(self, a, sujet, corps, pieces=(), base=None):
        if base is not frais:
            self.etat["vivante"] = False
            raise OSError("objet COM mort")
        return original(self, a, sujet, corps, pieces, base)
    monkeypatch.setattr(Fausse, "brouillon", brouillon)
    ol.brouillon("rh@comptanova.fr", "Relance", "<p>relance</p>", base=Item())
    assert etat["deposes"] == [("rh@comptanova.fr", frais)]


def test_garde_fou_coupe_pendant_la_pause(etat, monkeypatch):
    class Garde:
        annule = False

        def cancel(self):
            Garde.annule = True
    monkeypatch.setattr(commun, "GARDE", Garde())
    ol = _ouvrir(etat)
    etat["vivante"], etat["revient_apres"] = False, 1
    ol.envois()
    assert Garde.annule


def test_cause_outlook_ferme_ou_bloque(monkeypatch):
    monkeypatch.setattr(messagerie, "type_messagerie", lambda: "outlook")
    monkeypatch.setattr(messagerie.processus, "tourne", lambda nom: False)
    assert "s'est fermé" in messagerie.cause_du_probleme(OSError("RPC"))
    monkeypatch.setattr(messagerie.processus, "tourne", lambda nom: True)
    assert "ne répond pas" in messagerie.cause_du_probleme(OSError("RPC"))


def test_cause_imap_sans_internet(monkeypatch):
    monkeypatch.setattr(messagerie, "type_messagerie", lambda: "imap")
    import imap.connexion
    e = imap.connexion.Injoignable("❌ Pas d'accès à imap.gmail.com ([Errno 11001] getaddrinfo failed)")
    assert "Internet" in messagerie.cause_du_probleme(e) and e.passager
