"""Fonctions d'Outlook qui ne demandent pas le logiciel (outlook.py) et assistant de candidature (postuler.py)."""
from types import SimpleNamespace

import pytest

import commun
import outlook
import postuler
import reponses


# --- outlook.texte_mail ------------------------------------------------------------------------------
class TestTexteMail:
    def test_signature_coupee(self):
        corps = "Madame, Monsieur,\r\n\r\n" + "Texte. " * 50 + "\r\nCordialement,\r\nCamille Test\r\nÉtudiante\r\n06…"
        t = outlook.texte_mail(SimpleNamespace(Body=corps))
        assert t.endswith("Cordialement,") and "Étudiante" not in t and "\r" not in t

    def test_nom_cite_au_debut_non_coupe(self):
        corps = "Camille Test\nvous écrit.\n" + "x" * 50
        assert "vous écrit" in outlook.texte_mail(SimpleNamespace(Body=corps))   # avant 200 caractères : gardé

    def test_lignes_vides_reduites_et_longueur(self):
        t = outlook.texte_mail(SimpleNamespace(Body="a\n\n\n\n\nb" + "c" * 5000), maxi=100)
        assert "a\n\nb" in t and len(t) == 100

    def test_sans_debut_de_signature(self, cfg):
        cfg["debut_signature"] = ""
        assert outlook.texte_mail(SimpleNamespace(Body="Corps\nCamille Test\nÉtudiante")) == \
            "Corps\nCamille Test\nÉtudiante"

    def test_mail_illisible(self):
        class Casse:
            @property
            def Body(self):
                raise OSError("COM")
        assert outlook.texte_mail(Casse()) == ""
        assert outlook.texte_mail(None) == ""


class TestAdresseOutlook:
    def test_adresse_smtp(self):
        assert outlook.Outlook._addr(SimpleNamespace(Address="Jean@Exemple.FR")) == "jean@exemple.fr"

    def test_utilisateur_exchange(self):
        ex = SimpleNamespace(PrimarySmtpAddress="Rh@Boite.fr")
        r = SimpleNamespace(Address="/o=ExchangeLabs/cn=x", AddressEntry=SimpleNamespace(GetExchangeUser=lambda: ex))
        assert outlook.Outlook._addr(r) == "rh@boite.fr"

    def test_destinataire_non_resolu(self):
        r = SimpleNamespace(Address="", AddressEntry=SimpleNamespace(GetExchangeUser=lambda: None),
                            Name="'contact@boite.fr'")
        assert outlook.Outlook._addr(r) == "contact@boite.fr"

    def test_rien_d_exploitable(self):
        assert outlook.Outlook._addr(SimpleNamespace(Address="", Name="Jean Dupont",
                                                     AddressEntry=SimpleNamespace(GetExchangeUser=lambda: None))) == ""
        assert outlook.Outlook._addr(object()) == ""


def test_mes_adresses_outlook():
    o = object.__new__(outlook.Outlook)
    o.ns = SimpleNamespace(Accounts=[SimpleNamespace(SmtpAddress="Moi@Ecole.fr"), SimpleNamespace(SmtpAddress="")],
                           CurrentUser=SimpleNamespace(Address="moi@gmail.com"))
    assert o.mes_adresses() == {"moi@ecole.fr", "moi@gmail.com"}
    o.ns = SimpleNamespace()   # comptes illisibles : rien, sans erreur
    assert o.mes_adresses() == set()


def test_chemins_outlook_reglables(cfg):
    assert [p.name for p in outlook._chemins_outlook()] == ["OUTLOOK.EXE", "OUTLOOK.EXE"]
    cfg["outlook"] = {"chemins_exe": [r"D:\Office\OUTLOOK.EXE"]}
    assert [str(p) for p in outlook._chemins_outlook()] == [r"D:\Office\OUTLOOK.EXE"]


def test_msg_corps_lu_a_la_demande():
    lus = []

    class Ns:
        def GetItemFromID(self, i):
            lus.append(i)
            return SimpleNamespace(Body="x" * 5000)
    m = outlook.Msg(Ns(), id="ID1", sujet="s")
    assert lus == []
    assert len(m["corps"]) == 4000 and lus == ["ID1"]
    m["corps"]
    assert lus == ["ID1"]                       # gardé en mémoire
    with pytest.raises(KeyError):
        m["autre"]


# --- postuler.py --------------------------------------------------------------------------------------
class TestPostuler:
    def test_signature_texte(self):
        assert postuler.signature().splitlines() == ["Camille Test", "Étudiante", "+33 6 00 00 00 00",
                                                     "camille@exemple.fr", "LinkedIn : https://linkedin.com/in/camille"]

    def test_signature_vide(self, cfg):
        cfg["signature_formulaire"] = {}
        assert postuler.signature() == ""

    @pytest.mark.parametrize("corps, attendu", [
        ("Lien pour postuler : https://x\n\nMadame,\n\nLettre.\n\nCordialement,\nCamille\nÉtudiante",
         "Madame,\n\nLettre.\n\nCordialement,"),
        ("Bonjour,\r\n\r\n\r\n\r\nTexte", "Bonjour,\n\nTexte"),
        ("Sans formule de fin", "Sans formule de fin"),
    ])
    def test_nettoyer(self, corps, attendu):
        assert postuler.nettoyer(corps) == attendu

    def test_nettoyer_en_gardant_la_signature(self):
        corps = "Madame,\n\nCordialement,\nCamille Test"
        assert postuler.nettoyer(corps, garder_signature=True) == corps

    def test_lettres_des_brouillons_et_du_fichier(self, monkeypatch, messagerie):
        textes = [("[À postuler sur La Bonne Alternance] Candidature",
                   "Lien pour postuler : https://lba/1\n\nLettre LBA.\n\nCordialement,\nsig", []),
                  ("Candidature développeur", "Madame,\n\nMail.\n\nCordialement,\nCamille", ["RH@Boite.fr"]),
                  ("[À postuler] sans lien", "Pas de lien ici", []),
                  ("Candidature chez Sans Adresse", "Madame,\n\nSans adresse.\n\nCordialement,\nCamille", [])]
        import messagerie as mod
        monkeypatch.setattr(mod, "ouvrir", lambda: messagerie(textes=textes))
        reponses.enregistrer_lettre("https://site/contact", "Lettre du fichier.\n\nCordialement,\nsig")
        l = postuler.lettres_des_brouillons()
        assert l["https://lba/1"] == "Lettre LBA.\n\nCordialement,"
        assert l["rh@boite.fr"].endswith("Camille")              # brouillon de mail : signature gardée
        assert l["https://site/contact"] == "Lettre du fichier.\n\nCordialement,"
        # brouillon « adresse à trouver » (sans destinataire) : gardé à part avec son objet
        assert l[postuler.SANS_DESTINATAIRE] == [("Candidature chez Sans Adresse",
                                                  "Madame,\n\nSans adresse.\n\nCordialement,\nCamille")]
        assert len(l) == 4

    def test_lettres_sans_ouvrir_la_messagerie(self, monkeypatch):
        import messagerie as mod
        monkeypatch.setattr(mod, "ouvrir", lambda: pytest.fail("la messagerie ne doit pas être ouverte"))
        reponses.enregistrer_lettre("https://x", "L")
        assert postuler.lettres_des_brouillons(lire_messagerie=False) == {"https://x": "L"}

    def test_messagerie_indisponible(self, monkeypatch):
        import messagerie as mod

        def panne():
            raise OSError("Outlook ne répond pas")
        monkeypatch.setattr(mod, "ouvrir", panne)
        assert postuler.lettres_des_brouillons() == {}

    def test_reponses_de_deja_ecrites(self, tableau, monkeypatch):
        monkeypatch.setattr(postuler, "preparer_modele", lambda: pytest.fail("pas de modèle nécessaire"))
        tableau.add(**{"Entreprise": "E", "Lien": "https://lba/e"})
        deja = {"https://lba/e": {"motivations": "M"}}
        assert postuler.reponses_de(tableau, next(tableau.rows()), deja) == {"motivations": "M"}

    def test_reponses_de_a_ecrire(self, tableau, monkeypatch):
        monkeypatch.setattr(postuler, "preparer_modele", lambda: None)
        monkeypatch.setattr(reponses, "rediger_reponses", lambda o: {"motivations": "Nouveau " + o["entreprise"]})
        tableau.add(**{"Entreprise": "E", "Lien": "https://lba/e"})
        deja = {"https://lba/e": {"lettre": "seulement la lettre"}}
        r = postuler.reponses_de(tableau, next(tableau.rows()), deja)
        assert r == {"lettre": "seulement la lettre", "motivations": "Nouveau E"}
        assert reponses.lire()["https://lba/e"]["motivations"] == "Nouveau E"

    def test_reponses_pour_tout_formulaire_lba(self, tableau, monkeypatch):
        """postuler.py --reponses : offre ou candidature spontanée La Bonne Alternance, pas le formulaire du site."""
        from tableau import FORMULAIRE, LBA
        demandes = []
        monkeypatch.setattr(postuler, "preparer_modele", lambda: None)
        monkeypatch.setattr(reponses, "rediger_reponses", lambda o: demandes.append(o["entreprise"]) or {"motivations": "M"})
        tableau.add(**{"Entreprise": "Offre", "Statut": LBA, "Poste": "Développeur web", "Lien": "https://lba/o"})
        tableau.add(**{"Entreprise": "Spontanée", "Statut": LBA, "Poste": "Candidature spontanée", "Lien": "https://lba/s"})
        tableau.add(**{"Entreprise": "Site", "Statut": FORMULAIRE, "Poste": "Développeur web", "Lien": "https://site/c"})
        retenues = [r for r in tableau.rows() if postuler.questions(tableau, r)]
        assert [tableau.get(r, "Entreprise") for r in retenues] == ["Offre", "Spontanée"]
        postuler.ecrire_reponses_manquantes(tableau, retenues)
        assert demandes == ["Offre", "Spontanée"]

    def test_ecrire_reponses_manquantes(self, tableau, monkeypatch, capsys):
        monkeypatch.setattr(postuler, "preparer_modele", lambda: None)
        monkeypatch.setattr(reponses, "rediger_reponses", lambda o: {"motivations": "M"})
        reponses.enregistrer("https://lba/a", {"motivations": "déjà"})
        tableau.add(**{"Entreprise": "A", "Lien": "https://lba/a"})
        tableau.add(**{"Entreprise": "B", "Lien": "https://lba/b"})
        postuler.ecrire_reponses_manquantes(tableau, list(tableau.rows()))
        out = capsys.readouterr().out
        assert "1 entreprise(s) sans réponses" in out and "B" in out
        assert reponses.lire()["https://lba/a"]["motivations"] == "déjà"



# --- outlook.categories_modifiees (catégorie « Adresse à trouver ») -----------------------------------
class TestCategories:
    def test_ajout(self):
        assert outlook.categories_modifiees("", "Adresse à trouver", True) == "Adresse à trouver"
        assert outlook.categories_modifiees("Perso", "Adresse à trouver", True, ";") == "Perso; Adresse à trouver"

    def test_retrait_garde_les_autres(self):
        assert outlook.categories_modifiees("Perso; Adresse à trouver", "Adresse à trouver", False) == "Perso"
        assert outlook.categories_modifiees("Adresse à trouver, Perso", "Adresse à trouver", False, ",") == "Perso"

    def test_rien_a_changer(self):
        assert outlook.categories_modifiees("Adresse à trouver", "Adresse à trouver", True) is None
        assert outlook.categories_modifiees(None, "Adresse à trouver", False) is None


# --- outlook.Outlook.brouillon : une seule signature dans une relance ------------------------------------
class FauxMail:
    def __init__(self, html=""):
        self.HTMLBody, self.To, self.Subject, self.Categories, self.enregistre = html, "", "", "", False
        self.Recipients = SimpleNamespace(ResolveAll=lambda: None)
        self.Attachments = SimpleNamespace(Add=lambda p: None)

    def Save(self):
        self.enregistre = True


@pytest.mark.parametrize("auto", [True, False])
def test_relance_sans_deuxieme_signature(cfg, auto):
    """Forward() de l'Outlook classique contient déjà la signature automatique (« _MailAutoSig ») : celle de
    LMAgent n'est pas ajoutée en plus ; sans elle (Outlook sans signature par défaut), elle l'est."""
    cfg["ajouter_signature"], cfg["signature_formulaire"] = True, {"nom": "Camille Test"}
    sig_auto = '<a name="_MailAutoSig"></a><b>Camille Test</b>' if auto else ""
    transfert = FauxMail(f"<html><body>{sig_auto}<p>De : moi</p><p>Mail d'origine</p></body></html>")
    o = outlook.Outlook.__new__(outlook.Outlook)
    o.brouillon("rh@pixelo.fr", "Relance : Candidature", "<p>Je me permets de vous relancer.</p>",
                base=SimpleNamespace(Forward=lambda: transfert))
    assert transfert.enregistre and transfert.HTMLBody.count("Camille Test") == 1
    assert transfert.HTMLBody.index("relancer") < transfert.HTMLBody.index("Mail d'origine")


def test_heure_programmee_gardee_en_heure_locale():
    """Outlook donne l'heure programmée en heure locale, étiquetée UTC par pywin32 (comme SentOn) : 09:30 tapé dans
    Outlook doit rester 09:30, pas 10:30 après une conversion de fuseau."""
    from datetime import datetime, timezone
    item = SimpleNamespace(DeferredDeliveryTime=datetime(2026, 12, 10, 9, 30, tzinfo=timezone.utc),
                           Recipients=[SimpleNamespace(Address="rh@pixelo.fr")])
    o = outlook.Outlook.__new__(outlook.Outlook)
    o.ns = SimpleNamespace(GetDefaultFolder=lambda n: SimpleNamespace(Items=[item]))
    assert o._destinataires(16) == {"rh@pixelo.fr": datetime(2026, 12, 10, 9, 30)}


def test_chrome_pilote_sans_origine_autorisee(monkeypatch, tmp_path):
    """Chrome piloté : pas de --remote-allow-origins (une page web, qui envoie un en-tête Origin, serait acceptée)."""
    import subprocess
    from chrome import session
    lance = []
    monkeypatch.setattr(subprocess, "Popen", lambda args, **k: lance.append(args))
    monkeypatch.setattr(session, "_chrome_pret", lambda: True)
    session._lancer(exe=tmp_path / "chrome.exe")
    assert lance and not any(a.startswith("--remote-allow-origins") for a in lance[0])
