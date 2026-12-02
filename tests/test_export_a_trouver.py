"""Export des candidatures « adresse à trouver » pour une IA (bouton « 🤖 Exporter pour une IA » de la page À postuler)."""
import csv
import io
import json

import pytest

import export_a_trouver
import lettres


@pytest.fixture
def deux_a_trouver(tableau, monkeypatch):
    import postuler
    tableau.add(**{"Entreprise": "Mail Co", "Statut": "Brouillon", "Email": "rh@mailco.fr"})
    tableau.add(**{"Entreprise": "Pixelo", "Statut": "Brouillon (adresse à trouver)", "Poste": "Développeur web",
                   "Lieu": "12 rue X 69003 Lyon", "Lien": "https://labonnealternance.example/pixelo",
                   "Notes": "SIRET 12345678900011 | Site : https://pixelo.example | Activité : Édition de logiciels"})
    tableau.add(**{"Entreprise": "Comptanova", "Statut": "Brouillon (adresse à trouver)"})
    tableau.save()
    monkeypatch.setattr(lettres, "_outlook_ferme", lambda: False)
    monkeypatch.setattr(lettres, "lettres_et_signature", lambda: ({
        "a-trouver@pixelo.invalid": "Madame, Monsieur,\n\nLettre pour Pixelo ```.",
        postuler.SANS_DESTINATAIRE: []}, ""))
    lettres.CACHE["note"] = None


def test_fiches(deux_a_trouver):
    fiches, erreur = export_a_trouver.entreprises()
    assert erreur is None and [f["entreprise"] for f in fiches] == ["Pixelo", "Comptanova"]    # sans « Mail Co »
    p = fiches[0]
    assert p["siret"] == "12345678900011" and p["site"] == "https://pixelo.example"
    assert p["activite"] == "Édition de logiciels" and p["poste"] == "Développeur web"
    assert p["fiche_lba"] == "https://labonnealternance.example/pixelo"
    assert p["lettre"].startswith("Madame, Monsieur,") and isinstance(p["ligne"], int)
    assert fiches[1]["lettre"] == "" and fiches[1]["siret"] == ""


def test_markdown(deux_a_trouver):
    md, mime, nom = export_a_trouver.exporter("md")
    assert mime == "text/markdown" and nom.startswith("adresses_a_trouver_") and nom.endswith(".md")
    assert "N'invente jamais d'adresse" in md and "## Entreprises" in md
    assert "— Pixelo" in md and "- SIRET : 12345678900011" in md and "Lettre pour Pixelo '''." in md
    assert md.count("```text") == 2 and "(lettre introuvable dans la messagerie)" in md
    assert "Mail Co" not in md


def test_json_et_csv(deux_a_trouver):
    d = json.loads(export_a_trouver.exporter("json")[0])
    assert d["consignes"] == export_a_trouver.CONSIGNES and len(d["entreprises"]) == 2
    assert d["entreprises"][0]["email"] == "" and d["entreprises"][0]["entreprise"] == "Pixelo"
    texte = export_a_trouver.exporter("csv")[0]
    assert texte.startswith("﻿")
    lignes = list(csv.DictReader(io.StringIO(texte[1:]), delimiter=";"))
    assert [l["entreprise"] for l in lignes] == ["Pixelo", "Comptanova"] and "email" in lignes[0]
    assert export_a_trouver.exporter("exe")[2].endswith(".md")                      # format inconnu : Markdown


def test_aucune(tableau):
    tableau.save()
    md = export_a_trouver.exporter("md")[0]
    assert "(0, export du" in md and "###" not in md


def test_telechargement(client, deux_a_trouver):
    r = client.get("/api/a_trouver/export?format=csv")
    assert r.status_code == 200 and "attachment" in r.headers["Content-Disposition"]
    assert "Pixelo" in r.get_data(as_text=True)
    h = client.get("/postuler").get_data(as_text=True)
    assert "2 candidature(s) sans adresse" in h and "/api/a_trouver/export?format=md" in h


def test_connexion_exigee(anonyme, deux_a_trouver):
    r = anonyme.get("/api/a_trouver/export")
    assert r.status_code in (302, 401, 403) and "Pixelo" not in r.get_data(as_text=True)
