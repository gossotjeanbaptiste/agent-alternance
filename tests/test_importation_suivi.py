"""Import d'un tableau de suivi tenu ailleurs (src/alternance/importation_suivi/) : formats, colonnes reconnues,
statuts et dates traduits, rien de perdu (Notes), doublons écartés, fichier d'origine copié tel quel et tableau
actuel sauvegardé. Noms d'entreprise inventés."""
import csv
import io
import json
import shutil
import zipfile
from datetime import date, datetime

import openpyxl
import pytest

import donnees
import importation_suivi as imp
from tableau import C_AUTRE, C_LBA, C_LINKEDIN, FORMULAIRE, MAIL, Suivi, as_date


@pytest.fixture
def imports(tableau):
    """Dossier « imports » des données de test, vidé avant chaque test ; le tableau de suivi est vide."""
    d = donnees.chemin(imp.DOSSIER)
    shutil.rmtree(d, ignore_errors=True)
    yield d
    shutil.rmtree(d, ignore_errors=True)


def xlsx(lignes, titre="Feuil1"):
    wb = openpyxl.Workbook()
    wb.active.title = titre
    for l in lignes:
        wb.active.append(l)
    b = io.BytesIO()
    wb.save(b)
    return b.getvalue()


def ods(lignes):
    T = 'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"'
    X = 'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"'
    O = 'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0"'
    rangs = "".join("<table:table-row>" + "".join(f"<table:table-cell><text:p>{c}</text:p></table:table-cell>" for c in l)
                    + '<table:table-cell table:number-columns-repeated="1000"/></table:table-row>' for l in lignes)
    xml = f'<office:document-content {O} {T} {X}><office:body><office:spreadsheet><table:table>{rangs}' \
          '</table:table></office:spreadsheet></office:body></office:document-content>'
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("mimetype", "application/vnd.oasis.opendocument.spreadsheet")
        z.writestr("content.xml", xml)
    return b.getvalue()


def lignes_du_tableau(tableau):
    s = Suivi(tableau.path)
    return {s.get(r, "Entreprise"): {c: s.get(r, c) for c in s.h} for r in s.rows()}


def test_excel_titre_au_dessus_synonymes_statuts_dates_et_notes(imports, tableau):
    contenu = xlsx([["Mes candidatures 2026"], [],
                    ["Société", "Intitulé du poste", "Ville", "État", "Date de candidature", "Mail", "Salaire", "Commentaires"],
                    ["Forgeval Dev", "Développeur", "Lyon", "Envoyé par mail", datetime(2026, 11, 3), "rh@forgeval.fr", "1200", "Rappeler"],
                    ["Comptanova", "Alternant", "Grenoble", "Refusé", "12/11/2026", "", "", ""],
                    ["Pixelo", "", "", "On verra", "début novembre", "", "", ""],
                    [None, "Sans nom", "Lyon", "", "", "", "", ""]])
    ok, message = imp.importer("suivi perso.xlsx", contenu)
    assert ok and message.startswith("3 candidature(s) ajoutée(s), 0 déjà dans le tableau, 1 ligne(s) sans nom")
    l = lignes_du_tableau(tableau)
    assert l["Forgeval Dev"]["Statut"] == MAIL and as_date(l["Forgeval Dev"]["Date envoi"]) == date(2026, 11, 3)
    assert l["Forgeval Dev"]["Poste"] == "Développeur" and l["Forgeval Dev"]["Email"] == "rh@forgeval.fr"
    assert l["Forgeval Dev"]["Notes"] == "Rappeler | Statut d'origine : Envoyé par mail | Salaire : 1200"
    assert l["Comptanova"]["Statut"] == "Refus" and as_date(l["Comptanova"]["Date envoi"]) == date(2026, 11, 12)
    assert l["Pixelo"]["Statut"] == C_AUTRE                                  # statut inconnu : gardé dans Notes
    assert l["Pixelo"]["Notes"] == "Statut d'origine : On verra | Date envoi : début novembre"
    assert l["Pixelo"]["Source"] == "Import d'un tableau" and as_date(l["Pixelo"]["Date ajout"]) == date.today()


def test_original_copie_tel_quel_et_tableau_sauvegarde(imports, tableau):
    tableau.add(Entreprise="Lambert-Morel", Statut="Refus")
    tableau.save()
    avant = tableau.path.read_bytes()
    contenu = "Entreprise;Ville\nBrio;Lyon\n".encode("cp1252")
    ok, message = imp.importer("export.csv", contenu)
    copies = sorted(p.name for p in imports.iterdir())
    original = next(p for p in imports.iterdir() if p.name.endswith("_export.csv"))
    sauvegarde = next(p for p in imports.iterdir() if "tableau_avant_import" in p.name)
    assert ok and len(copies) == 2 and original.read_bytes() == contenu and sauvegarde.read_bytes() == avant
    assert original.name in message and sauvegarde.name in message
    assert set(lignes_du_tableau(tableau)) == {"Lambert-Morel", "Brio"}           # ajoutée à l'existant


def test_doublons_du_tableau_et_du_fichier(imports, tableau):
    tableau.add(Entreprise="Forgeval Dev", Lieu="69003 Lyon", Statut="Refus")
    tableau.save()
    contenu = xlsx([["Entreprise", "Lieu"], ["FORGEVAL DEV", "Lyon"], ["Comptanova", "Grenoble"],
                    ["Comptanova", "Grenoble"], ["Forgeval Dev", "Grenoble"]])
    ok, message = imp.importer("t.xlsx", contenu)
    assert ok and message.startswith("2 candidature(s) ajoutée(s), 2 déjà dans le tableau")
    assert len(list(Suivi(tableau.path).rows())) == 3                       # autre ville = autre établissement


@pytest.mark.parametrize("nom, fabriquer", [
    ("t.ods", lambda l: ods(l)),
    ("t.csv", lambda l: "\n".join(";".join(x) for x in l).encode("utf-8-sig")),
    ("t.txt", lambda l: "\n".join("\t".join(x) for x in l).encode("cp1252")),
    ("t.json", lambda l: json.dumps([dict(zip(l[0], x)) for x in l[1:]], ensure_ascii=False).encode()),
    ("sans_extension", lambda l: xlsx(l, "Candidatures")),
])
def test_formats(imports, tableau, nom, fabriquer):
    ok, message = imp.importer(nom, fabriquer([["Company", "Téléphone", "Statut"], ["Société Générale Démo", "0612345678", "Entretien"]]))
    l = lignes_du_tableau(tableau)
    assert ok, message
    assert l["Société Générale Démo"]["Statut"] == "Entretien" and l["Société Générale Démo"]["Téléphone"] == "0612345678"


def test_csv_virgules_guillemets(imports, tableau):
    b = io.StringIO()
    csv.writer(b).writerows([["Entreprise", "Notes"], ["Pixelo", "Vu au salon, très bien"]])
    assert imp.importer("t.csv", b.getvalue().encode())[0]
    assert lignes_du_tableau(tableau)["Pixelo"]["Notes"] == "Vu au salon, très bien"


@pytest.mark.parametrize("contenu, attendu", [
    (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\0" * 50, "ancien format Excel (.xls)"),
    (b"", "le fichier est vide"),
    (b"Nom;Ville\nBrio;Lyon\n", "colonne des entreprises introuvable"),
    (b"[1, 2]", "pas de liste de candidatures"),
    (b"Entreprise\n\n", "Aucune candidature trouvée"),
])
def test_fichiers_refuses_mais_gardes(imports, tableau, contenu, attendu):
    ok, message = imp.importer("x.csv", contenu)
    assert not ok and attendu in message and "Fichier gardé tel quel" in message
    assert not tableau.path.exists()                                          # le tableau n'est pas touché
    assert [p.read_bytes() for p in imports.iterdir()] == [contenu]


@pytest.mark.parametrize("texte, source, attendu", [
    ("Candidaté (LinkedIn)", "", (C_LINKEDIN, True)), ("candidaté (linkedin)", "", (C_LINKEDIN, True)),
    ("", "", (C_AUTRE, True)), ("Postulé", "La Bonne Alternance", (C_LBA, False)),
    ("Envoyée", "Indeed", (C_AUTRE, False)), ("À postuler", "", (FORMULAIRE, False)),
    ("Non retenu", "", ("Refus", False)), ("Pas de réponse", "", ("Sans réponse", False)),
    ("relancé le 3", "", ("Relancé", False)), ("Embauché !", "", ("Accepté", False)),
])
def test_statuts(texte, source, attendu):
    assert imp.statut_lmagent(texte, source) == attendu


def test_page_suivi_et_api(client, imports, tableau):
    assert "Importer un tableau de suivi" in client.get("/suivi").get_data(as_text=True)
    assert "Tu suis déjà tes candidatures dans un tableau" in client.get("/assistant").get_data(as_text=True)
    envoi = {"fichier": (io.BytesIO(xlsx([["Entreprise"], ["Brio"]])), "suivi.xlsx")}
    r = client.post("/api/suivi/importer", data=envoi, content_type="multipart/form-data")
    assert r.status_code == 200 and r.get_json()["ok"] and "Brio" in lignes_du_tableau(tableau)
    r = client.post("/api/suivi/importer", data={}, content_type="multipart/form-data")
    assert r.status_code == 400 and "Choisis le fichier" in r.get_json()["message"]
    r = client.post("/api/suivi/importer", jeton=False, data={"fichier": (io.BytesIO(b"Entreprise\nX\n"), "a.csv")},
                    content_type="multipart/form-data")
    assert r.status_code == 403


def test_api_refusee_pendant_une_routine(client, imports, tableau, monkeypatch):
    import routines
    monkeypatch.setattr(routines, "en_cours", lambda: True)
    r = client.post("/api/suivi/importer", data={"fichier": (io.BytesIO(b"Entreprise\nX\n"), "a.csv")},
                    content_type="multipart/form-data")
    assert r.status_code == 409
    assert not imports.exists() or not list(imports.iterdir())                # rien copié, rien lu
