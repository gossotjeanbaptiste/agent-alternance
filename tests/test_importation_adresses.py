"""Import des adresses trouvées par une IA (src/alternance/importation_adresses/) : CSV de l'export, tableau
Markdown rendu par un chat, vérification de chaque ligne (numéro, entreprise, statut, adresse), statut « Brouillon »
ou « Candidaté (mail) », page notée, fichier d'origine copié et tableau sauvegardé. Noms d'entreprise inventés."""
import shutil
from datetime import date

import pytest

import donnees
import importation_adresses as imp
import importation_suivi
from tableau import ADRESSE_A_TROUVER, MAIL, Suivi


@pytest.fixture
def suivi(tableau):
    """Tableau de test : lignes 2 à 5 (Pixelo et Forgeval Dev sans adresse, Comptanova déjà candidatée, Pixelo bis
    sans adresse dans une autre ville) ; dossier « imports » vidé."""
    d = donnees.chemin(importation_suivi.DOSSIER)
    shutil.rmtree(d, ignore_errors=True)
    tableau.add(Entreprise="Pixelo", Lieu="Lyon", Statut=ADRESSE_A_TROUVER, Notes="SIRET 12345678900011")
    tableau.add(Entreprise="Forgeval Dev", Lieu="Grenoble", Statut=ADRESSE_A_TROUVER)
    tableau.add(Entreprise="Comptanova", Lieu="Lyon", Statut=MAIL, Email="rh@comptanova.fr")
    tableau.add(Entreprise="Lambert-Morel", Lieu="Villeurbanne", Statut=ADRESSE_A_TROUVER)
    tableau.enregistrer_sur()
    yield tableau
    shutil.rmtree(d, ignore_errors=True)


def lignes(tableau):
    s = Suivi(tableau.path)
    return {s.get(r, "Entreprise"): {c: s.get(r, c) for c in s.h} for r in s.rows()}


def test_csv_de_l_export_avec_email_rempli(suivi):
    contenu = ("﻿ligne;entreprise;poste;adresse;siret;activite;site;fiche_lba;lettre;email\n"
               "2;Pixelo;;Lyon;12345678900011;;;;;contact@pixelo.fr\n"
               "3;Forgeval Dev;;Grenoble;;;;;;\n").encode("utf-8")
    ok, message = imp.importer("adresses.csv", contenu)
    assert ok, message
    t = lignes(suivi)
    assert t["Pixelo"]["Email"] == "contact@pixelo.fr" and t["Pixelo"]["Statut"] == "Brouillon"
    assert t["Pixelo"]["Notes"].startswith("SIRET 12345678900011 | Adresse trouvée")
    assert t["Forgeval Dev"]["Statut"] == ADRESSE_A_TROUVER and not t["Forgeval Dev"]["Email"]
    assert "1 adresse(s) notée(s)" in message
    fichiers = sorted(p.name for p in donnees.chemin(importation_suivi.DOSSIER).iterdir())
    assert any(n.endswith("_adresses.csv") for n in fichiers) and any("tableau_avant_import" in n for n in fichiers)


def test_tableau_markdown_d_un_chat_envoye_oui_et_page(suivi):
    texte = """Voici le tableau :

| Ligne | Entreprise | Email trouvé | Page où il figure | Envoyé |
|---|---|---|---|---|
| 2 | **Pixelo** | [contact@pixelo.fr](mailto:contact@pixelo.fr) | https://pixelo.fr/mentions-legales | non |
| 3 | Forgeval Dev | rh@forgeval.fr | [site](https://forgeval.fr/contact) | Oui ✅ |
| 5 | Lambert-Morel |  |  | non |

Bonne chance !"""
    ok, message = imp.importer("reponse.md", texte.encode("utf-8"))
    assert ok, message
    t = lignes(suivi)
    assert t["Pixelo"]["Email"] == "contact@pixelo.fr" and t["Pixelo"]["Statut"] == "Brouillon"
    assert "https://pixelo.fr/mentions-legales" in t["Pixelo"]["Notes"]
    f = t["Forgeval Dev"]
    assert f["Statut"] == MAIL and f["Email"] == "rh@forgeval.fr" and "https://forgeval.fr/contact" in f["Notes"]
    assert f["Date envoi"] is not None and f["Relance prévue"] is not None
    assert t["Lambert-Morel"]["Statut"] == ADRESSE_A_TROUVER
    assert "2 adresse(s) notée(s), dont 1 marquée(s) envoyée(s)" in message


def test_lignes_refusees_et_rien_ecrit_sans_adresse_retenue(suivi):
    avant = suivi.path.read_bytes()
    contenu = ("ligne;entreprise;email\n"
               "3;Pixelo;contact@pixelo.fr\n"          # la ligne 3 est Forgeval Dev
               "4;Comptanova;contact@comptanova.fr\n"  # plus « adresse à trouver »
               "9;Inconnue;a@b.fr\n"                   # absente
               "2;Pixelo;pas une adresse@\n").encode()  # adresse invalide
    ok, message = imp.importer("adresses.csv", contenu)
    assert not ok and "Tableau inchangé" in message and "4 ligne(s) laissée(s) de côté" in message
    assert "la ligne est « Forgeval Dev »" in message and "statut : Candidaté (mail)" in message
    assert "ligne absente" in message and "adresse invalide" in message
    assert suivi.path.read_bytes() == avant


def test_sans_numero_de_ligne_par_le_nom_sans_accents_ni_majuscules(suivi):
    ok, message = imp.importer("adresses.csv", "Société;Mail\nLAMBERT MOREL;rh@lambert-morel.fr\n".encode())
    assert ok, message
    assert lignes(suivi)["Lambert-Morel"]["Email"] == "rh@lambert-morel.fr"
    ok, message = imp.importer("adresses.csv", "Société;Mail\nPixelo;a@pixelo.fr\nComptanova;a@comptanova.fr\n".encode())
    assert ok and "aucune candidature(s) « adresse à trouver » de ce nom" in message   # Comptanova : déjà candidatée


def test_nom_avec_sa_forme_juridique_accepte(suivi):
    """L'IA écrit souvent la forme juridique : « Pixelo SAS » pour la ligne « Pixelo » (comparé comme les doublons)."""
    ok, message = imp.importer("adresses.csv", "ligne;entreprise;email\n2;Pixelo SAS;contact@pixelo.fr\n".encode())
    assert ok, message
    assert lignes(suivi)["Pixelo"]["Email"] == "contact@pixelo.fr"


def test_fichier_sans_colonnes_reconnues(suivi):
    ok, message = imp.importer("x.csv", b"nom;contact\nPixelo;a@b.fr\n")
    assert not ok and "colonnes introuvables" in message


def test_lecture_markdown_et_envoye():
    assert imp._lignes_markdown("| a | b |\n|:--|--:|\n| `x` | [t](https://u.fr) |\n\n| c |") == \
        [["a", "b"], ["x", "https://u.fr"]]
    assert imp._lignes_markdown("| [rh@x.fr](mailto:rh@x.fr) | [écrire](mailto:a@y.fr) |") == [["rh@x.fr", "a@y.fr"]]
    assert imp._envoye("Oui ✅") and imp._envoye("x") and not imp._envoye("non") and not imp._envoye("")


def test_route_import_adresses(client, suivi, monkeypatch):
    import io
    import lettres
    monkeypatch.setattr(lettres, "readresser_brouillons", lambda: " 1 brouillon(s) réadressé(s).")
    r = client.post("/api/a_trouver/importer", data={"fichier": (io.BytesIO(b"ligne;email\n2;contact@pixelo.fr\n"),
                                                                 "a.csv")}, content_type="multipart/form-data")
    assert r.status_code == 200 and r.get_json()["ok"]
    assert r.get_json()["message"].endswith("1 brouillon(s) réadressé(s).")   # réadressage juste après l'import
    assert lignes(suivi)["Pixelo"]["Statut"] == "Brouillon"


def test_fichier_d_adresses_envoye_a_l_import_du_suivi(client, suivi, monkeypatch):
    """Retour de l'export envoyé par erreur à « Importer un tableau de suivi » : adresses notées quand même."""
    import io
    import lettres
    monkeypatch.setattr(lettres, "readresser_brouillons", lambda: "")
    contenu = "ligne;entreprise;adresse;email;page_email\n2;Pixelo;Lyon;contact@pixelo.fr;https://pixelo.fr/contact\n"
    r = client.post("/api/suivi/importer", data={"fichier": (io.BytesIO(contenu.encode()), "a.csv")},
                    content_type="multipart/form-data")
    assert r.status_code == 200 and "adresses trouvées reconnu" in r.get_json()["message"]
    t = lignes(suivi)
    assert t["Pixelo"]["Email"] == "contact@pixelo.fr" and t["Pixelo"]["Statut"] == "Brouillon"
    assert t["Pixelo"]["Notes"].endswith("https://pixelo.fr/contact") and len(t) == 4


def test_un_vrai_tableau_de_suivi_n_est_pas_un_fichier_d_adresses():
    assert imp.est_fichier_adresses("a.csv", b"ligne;email\n2;a@b.fr\n")
    assert not imp.est_fichier_adresses("a.csv", "N°;Entreprise;Email;Statut\n1;Pixelo;a@b.fr;Envoyé\n".encode())
    assert not imp.est_fichier_adresses("a.csv", b"Entreprise;Ville\nPixelo;Lyon\n")


def test_carte_brouillon_dont_l_adresse_a_ete_trouvee_apres_coup(cfg):
    """Page À postuler : la lettre vient du brouillon encore adressé à « (adresse à trouver) »."""
    import lettres
    from mails import adresse_a_trouver
    l = {"Entreprise": "Pixelo", "Statut": "Brouillon", "Email": "contact@pixelo.fr", "Lieu": "Lyon"}
    lettres._completer_candidature(l, {adresse_a_trouver("Pixelo"): "Madame, Monsieur…"}, "", {})
    assert l["_lettre"] == "Madame, Monsieur…" and l["_destinataire_a_mettre"]
    assert l["_a_trouver_adresse"] == adresse_a_trouver("Pixelo")
    l = {"Entreprise": "Pixelo", "Statut": "Brouillon", "Email": "contact@pixelo.fr", "Lieu": "Lyon"}
    lettres._completer_candidature(l, {"contact@pixelo.fr": "Lettre"}, "", {})
    assert l["_lettre"] == "Lettre" and "_destinataire_a_mettre" not in l
