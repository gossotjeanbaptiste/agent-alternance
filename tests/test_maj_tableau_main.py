"""Mise à jour interactive du tableau (maj_tableau.main) : chaque cas, avec une messagerie simulée et les réponses
tapées au clavier simulées. Fixe le comportement de l'assistant (aucune vraie messagerie, aucun modèle)."""
import sys
from datetime import date, datetime, timedelta

import pytest

import commun
import maj_tableau
from jours import date_relance
from tableau import MAIL, Suivi, as_date

AUJ = date.today()


def il_y_a(jours):
    return datetime.combine(AUJ - timedelta(days=jours), datetime.min.time()).replace(hour=9)


@pytest.fixture
def lancer(monkeypatch, tableau, messagerie, capsys):
    """Lance maj_tableau.main avec les lignes, la messagerie et les réponses données ; renvoie (lignes, sortie, questions)."""
    monkeypatch.setattr(maj_tableau, "A_SUPPRIMER", [])
    monkeypatch.setattr(maj_tableau, "VOIR", False)
    monkeypatch.setattr(commun, "ESSAI", False)

    def lance(lignes, reponses, ol=None, options=()):
        for l in lignes:
            tableau.add(**l)
        tableau.save()
        monkeypatch.setattr(maj_tableau, "ouvrir", lambda: ol or messagerie())
        monkeypatch.setattr(sys, "argv", ["maj_tableau", *options])
        questions, restantes = [], list(reponses)

        def repondre(question=""):
            questions.append(question)
            assert restantes, f"question inattendue : {question}"
            return restantes.pop(0)
        monkeypatch.setattr("builtins.input", repondre)
        maj_tableau.main()
        assert not restantes, f"réponses non utilisées : {restantes}"
        s = Suivi(tableau.path)
        return ({s.get(r, "Entreprise"): {c: s.get(r, c) for c in s.h} for r in s.rows()},
                capsys.readouterr().out, questions)
    return lance


def ligne(nom, statut, email="", **v):
    return {"Entreprise": nom, "Statut": statut, "Email": email, **v}


def test_tous_les_cas(lancer, messagerie):
    ol = messagerie(envois={"a@a.fr": [(il_y_a(3), "Candidature", None)], "e@e.fr": [(il_y_a(2), "Relance", None)]},
                    brouillons=["c@c.fr"], programmes={"b@b.fr": None, "f@f.fr": datetime(2026, 12, 1, 9, 30)})
    lignes = [
        ligne("Envoye", "Brouillon", "a@a.fr"),
        ligne("Programme", "Brouillon", "b@b.fr"),
        ligne("Attend", "Brouillon", "c@c.fr"),
        ligne("Disparu", "Brouillon", "d@d.fr"),
        ligne("Trouvee", "Brouillon (adresse à trouver)"),
        ligne("Mauvaise", "Brouillon (adresse à trouver)"),
        ligne("Lba", "À postuler (La Bonne Alternance)", Lien="https://labonnealternance.fr/x"),
        ligne("RelanceEnvoyee", "Relance en brouillon", "e@e.fr", **{"Nb relances": 1, "Dernière action": AUJ - timedelta(days=10)}),
        ligne("RelanceProg", "Relance en brouillon", "f@f.fr", **{"Nb relances": 1}),
        ligne("RelanceSupprimee", "Relance en brouillon", "g@g.fr", **{"Nb relances": 1}),
        ligne("ReponseLire", "Réponse à lire", "h@h.fr", **{"Dernière réponse": "Merci, on vous rappelle"}),
        ligne("ReponseRien", "Réponse à lire", "i@i.fr", **{"Nb relances": 0, "Dernière action": AUJ - timedelta(days=3)}),
        ligne("Passee", "Réponse à lire", "j@j.fr"),
        ligne("Refus", "Refus", "k@k.fr"),
    ]
    reponses = ["3",                      # Disparu : abandonné
                "5", "rh@trouvee.fr",     # Trouvee : adresse trouvée, pas encore envoyé
                "1", "pas-une-adresse",   # Mauvaise : adresse invalide
                "2", "", "",              # Lba : postulé, canal par défaut, aujourd'hui
                "2",                      # RelanceSupprimee : à refaire
                "1",                      # ReponseLire : entretien
                "6",                      # ReponseRien : continuer le suivi
                ""]                       # Passee : rien fait
    l, sortie, _ = lancer(lignes, reponses, ol)
    assert l["Envoye"]["Statut"] == MAIL and as_date(l["Envoye"]["Date envoi"]) == AUJ - timedelta(days=3)
    assert as_date(l["Envoye"]["Relance prévue"]) == date_relance(AUJ - timedelta(days=3))
    assert l["Programme"]["Statut"] == "Brouillon" and "⏰ Programme : candidature dans la Boîte d'envoi" in sortie
    assert l["Attend"]["Statut"] == "Brouillon"
    assert l["Disparu"]["Statut"] == "Abandonné"
    assert l["Trouvee"]["Statut"] == "Brouillon" and l["Trouvee"]["Email"] == "rh@trouvee.fr"
    assert l["Mauvaise"]["Statut"] == "Brouillon (adresse à trouver)" and "Adresse invalide, ligne inchangée." in sortie
    assert l["Lba"]["Statut"] == "Candidaté (La Bonne Alternance)" and as_date(l["Lba"]["Date envoi"]) == AUJ
    assert l["Lba"]["Notes"].startswith("Candidature via : La Bonne Alternance.")
    assert "   Lien : https://labonnealternance.fr/x" in sortie
    assert l["RelanceEnvoyee"]["Statut"] == "Relancé" and as_date(l["RelanceEnvoyee"]["Dernière action"]) == AUJ - timedelta(days=2)
    assert as_date(l["RelanceEnvoyee"]["Relance prévue"]) == date_relance(AUJ - timedelta(days=2))
    assert l["RelanceProg"]["Statut"] == "Relance programmée" and "relance programmée pour le 01/12 à 09:30" in sortie
    assert l["RelanceSupprimee"]["Statut"] == MAIL and l["RelanceSupprimee"]["Nb relances"] == 0
    assert l["ReponseLire"]["Statut"] == "Entretien" and l["ReponseLire"]["Relance prévue"] is None
    assert "   Réponse : Merci, on vous rappelle" in sortie
    assert l["ReponseRien"]["Statut"] == MAIL and as_date(l["ReponseRien"]["Relance prévue"]) == date_relance(AUJ)
    assert l["Passee"]["Statut"] == "Réponse à lire" and l["Refus"]["Statut"] == "Refus"
    assert ("📊 2 mise(s) à jour automatique(s), 5 réponse(s) enregistrée(s), 3 brouillon(s) toujours en attente "
            "dans Outlook, 2 passée(s).") in sortie


def test_relance_envoyee_autrement_et_ne_plus_relancer(lancer, cfg):
    lignes = [ligne("Autrement", "Relance en brouillon", "a@a.fr", **{"Nb relances": 1}),
              ligne("Fini", "Relance programmée", "b@b.fr", **{"Nb relances": 2, "Relance prévue": AUJ})]
    l, sortie, questions = lancer(lignes, ["1", "", "3"])     # envoyée (date du jour), puis ne plus relancer
    assert l["Autrement"]["Statut"] == "Relancé" and as_date(l["Autrement"]["Dernière action"]) == AUJ
    assert as_date(l["Autrement"]["Relance prévue"]) == date_relance(AUJ)       # 1 < relances_max
    assert l["Fini"]["Statut"] == "Sans réponse" and l["Fini"]["Relance prévue"] is None
    assert "2 réponse(s) enregistrée(s)" in sortie


def test_ligne_retiree_et_envoyee_par_mail(lancer):
    lignes = [ligne("ARetirer", "Brouillon", "a@a.fr"), ligne("ParMail", "Brouillon (adresse à trouver)")]
    l, sortie, _ = lancer(lignes, ["4", "1", "rh@parmail.fr", "02/01"])
    assert "ARetirer" not in l and "Ligne retirée (à l'enregistrement final)." in sortie
    assert l["ParMail"]["Statut"] == MAIL and l["ParMail"]["Email"] == "rh@parmail.fr"
    attendu = date(AUJ.year, 1, 2)
    attendu = attendu if attendu <= AUJ else date(AUJ.year - 1, 1, 2)
    assert as_date(l["ParMail"]["Date envoi"]) == attendu


def test_mode_voir_ne_modifie_rien(lancer, messagerie):
    ol = messagerie(envois={"a@a.fr": [(il_y_a(3), "Candidature", None)]})
    lignes = [ligne("Envoye", "Brouillon", "a@a.fr"), ligne("Disparu", "Brouillon", "d@d.fr")]
    l, sortie, questions = lancer(lignes, [], ol, options=["--voir"])
    assert questions == []                                      # aucune question en mode --voir
    assert l["Envoye"]["Statut"] == "Brouillon" and l["Disparu"]["Statut"] == "Brouillon"   # fichier inchangé
    assert "(mode --voir : rien n'a été modifié)" in sortie and "✅ Envoye : envoyé le" in sortie
