"""Assistant de candidature par formulaire (postuler.main) : chaque réponse possible, avec modèle, presse-papiers,
navigateur et réponses tapées au clavier simulés. Fixe le comportement de l'assistant."""
import sys
from datetime import date

import pytest

import postuler
from tableau import C_FORMULAIRE, C_LBA, FORMULAIRE, LBA, Suivi, as_date

AUJ = date.today()


@pytest.fixture
def lancer(monkeypatch, tableau, capsys):
    """Lance postuler.main ; renvoie (lignes, sortie, copies, pages ouvertes, lettres écrites)."""
    copies, pages, ecrites = [], [], []
    monkeypatch.setattr(postuler, "copier", copies.append)
    monkeypatch.setattr("webbrowser.open", pages.append)
    monkeypatch.setattr(postuler, "signature", lambda: "Camille Test\nLinkedIn : https://linkedin.com/in/camille")
    monkeypatch.setattr(postuler, "questions", lambda s, r: s.get(r, "Statut") == LBA)

    def lance(lignes, reponses, lettres=None, options=(), ecrire=None, reponses_de=None):
        for l in lignes:
            tableau.add(**l)
        tableau.save()
        monkeypatch.setattr(postuler, "lettres_des_brouillons", lambda: dict(lettres or {}))

        def ecrire_lettre(s, row):
            ecrites.append(s.get(row, "Entreprise"))
            if ecrire is None:
                raise RuntimeError("modèle injoignable")
            return ecrire
        monkeypatch.setattr(postuler, "ecrire_lettre", ecrire_lettre)
        monkeypatch.setattr(postuler, "reponses_de", reponses_de or (lambda s, row, deja: {}))
        monkeypatch.setattr(sys, "argv", ["postuler", *options])
        restantes = list(reponses)
        monkeypatch.setattr("builtins.input", lambda q="": restantes.pop(0))
        postuler.main()
        assert not restantes, f"réponses non utilisées : {restantes}"
        s = Suivi(tableau.path)
        return ({s.get(r, "Entreprise"): {c: s.get(r, c) for c in s.h} for r in s.rows()},
                capsys.readouterr().out, copies, pages, ecrites)
    return lance


def test_envoyee_voir_recopier_reponse(lancer):
    lignes = [{"Entreprise": "Lba Co", "Statut": LBA, "Lien": "https://lba/1", "Poste": "Dev", "Lieu": "Lyon"}]
    rep = lambda s, row, deja: {"motivations": "Ma motivation", "missions": "Mes missions", "experiences": "Mes expériences"}  # noqa: E731
    l, sortie, copies, pages, _ = lancer(lignes, ["v", "c", "1", "o"], {"https://lba/1": "Lettre LBA"}, reponses_de=rep)
    texte = "Lettre LBA\n\nCamille Test\nLinkedIn : https://linkedin.com/in/camille"
    assert copies == [texte, texte, "Ma motivation"] and pages == ["https://lba/1"]
    assert "━━ 1/1 · Lba Co — Dev (Lyon)" in sortie and "Réponses du formulaire prêtes" in sortie
    assert texte in sortie and "── " in sortie                     # [v] : la lettre et les réponses affichées
    assert l["Lba Co"]["Statut"] == C_LBA and as_date(l["Lba Co"]["Date envoi"]) == AUJ
    assert l["Lba Co"]["Notes"].startswith("Candidature via le formulaire")
    assert "✅ 1 candidature(s) envoyée(s) cette fois-ci." in sortie


def test_abandon_echecs_passee_quitter(lancer):
    lignes = [{"Entreprise": "Form Co", "Statut": FORMULAIRE, "Lien": "https://form/2"},
              {"Entreprise": "Sans Lien", "Statut": FORMULAIRE},
              {"Entreprise": "Abandon Co", "Statut": LBA, "Lien": "https://lba/4"},
              {"Entreprise": "Passe Co", "Statut": LBA, "Lien": "https://lba/5"},
              {"Entreprise": "Quitte Co", "Statut": LBA, "Lien": "https://lba/6"}]

    def rep(s, row, deja):
        raise RuntimeError("modèle injoignable")
    lettres = {"https://lba/4": "Lettre 4", "https://lba/5": "Lettre 5", "https://lba/6": "Lettre 6"}
    l, sortie, copies, pages, ecrites = lancer(lignes, ["a", "p", "q"], lettres, ecrire=None, reponses_de=rep)
    assert ecrites == ["Form Co", "Sans Lien"]                       # pas de lettre : le modèle l'écrit (ici : échec)
    assert sortie.count("❌ Impossible d'écrire la lettre (modèle injoignable) : on passe.") == 2
    # Form Co et Sans Lien passées faute de lettre : la 1re question va à Abandon Co
    assert l["Form Co"]["Statut"] == FORMULAIRE and l["Sans Lien"]["Statut"] == FORMULAIRE
    assert l["Abandon Co"]["Statut"] == "Abandonné"
    assert "⚠️ Réponses du formulaire non écrites (modèle injoignable)." in sortie
    assert l["Passe Co"]["Statut"] == LBA and "Passée (elle reste à faire)." in sortie
    assert l["Quitte Co"]["Statut"] == LBA                       # [q] : on s'arrête là, rien n'est noté
    assert pages == ["https://lba/4", "https://lba/5", "https://lba/6"]
    assert "✅ 0 candidature(s) envoyée(s) cette fois-ci." in sortie


def test_lettre_ecrite_par_le_modele_et_sans_lien(lancer):
    lignes = [{"Entreprise": "Neuve", "Statut": FORMULAIRE}]
    l, sortie, copies, pages, ecrites = lancer(lignes, [""], ecrire="Lettre neuve")
    assert ecrites == ["Neuve"] and copies[0].startswith("Lettre neuve\n\nCamille Test")
    assert "⚠️ Pas de lien dans le tableau pour cette entreprise." in sortie and pages == []
    assert l["Neuve"]["Statut"] == FORMULAIRE and "Passée (elle reste à faire)." in sortie


def test_mode_reponses_et_rien_a_faire(lancer, monkeypatch):
    vues = []
    monkeypatch.setattr(postuler, "ecrire_reponses_manquantes", lambda s, lignes: vues.extend(s.get(r, "Entreprise") for r in lignes))
    lancer([{"Entreprise": "Lba Co", "Statut": LBA, "Lien": "https://lba/1"},
            {"Entreprise": "Form Co", "Statut": FORMULAIRE, "Lien": "https://form/2"}], [], options=["--reponses"])
    assert vues == ["Lba Co"]                                         # seulement celles qui ont des questions


def test_aucune_candidature(lancer):
    _, sortie, *_ = lancer([{"Entreprise": "Fini", "Statut": "Refus"}], [])
    assert "Aucune candidature « À postuler » dans le tableau. 👍" in sortie


def test_note_du_canal(lancer):
    """La note dit par où la candidature est partie : La Bonne Alternance ou le formulaire du site."""
    lignes = [{"Entreprise": "Lba Co", "Statut": LBA, "Lien": "https://lba/1", "Notes": "Activité : édition"},
              {"Entreprise": "Form Co", "Statut": FORMULAIRE, "Lien": "https://form/2"}]
    l, *_ = lancer(lignes, ["o", "o"], {"https://lba/1": "Lettre LBA"}, ecrire="Lettre du site")
    assert l["Lba Co"]["Statut"] == C_LBA and l["Form Co"]["Statut"] == C_FORMULAIRE
    assert l["Lba Co"]["Notes"] == "Candidature via le formulaire La Bonne Alternance. Activité : édition"
    assert l["Form Co"]["Notes"] == "Candidature via le formulaire du site de l'entreprise."
