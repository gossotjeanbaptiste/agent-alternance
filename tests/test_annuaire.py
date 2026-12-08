"""Entreprises proches d'après l'Annuaire des entreprises (src/alternance/annuaire/). Les API sont simulées."""
import pytest

import annuaire
import sources

LYON = {"nom": "Lyon", "lat": 45.764, "lon": 4.8357}
GRENOBLE = {"nom": "Grenoble", "lat": 45.1885, "lon": 5.7245}


def etab(siret, lat=45.77, lon=4.84, **k):
    return {"siret": siret, "latitude": str(lat), "longitude": str(lon), "adresse": "1 rue X 69003 LYON",
            "etat_administratif": "A", **k}


def entreprise(nom, *etabs, naf="62.01Z"):
    return {"nom_raison_sociale": nom, "nom_complet": nom, "activite_principale": naf,
            "matching_etablissements": list(etabs)}


@pytest.fixture
def reglages_annuaire(cfg):
    cfg["annuaire"] = {"actif": True, "points": [LYON], "rayon_km": 60, "effectif_min": 1}
    return cfg["annuaire"]


class TestOutils:
    def test_tranches(self):
        assert annuaire.tranches(0) == [] and annuaire.tranches(None) == []
        assert annuaire.tranches(1) == list(annuaire.TRANCHES)
        assert annuaire.tranches(4)[0] == "02"          # 3 à 5 salariés : peut en compter 4
        assert annuaire.tranches(10)[0] == "11"
        assert annuaire.tranches(20000) == ["53"]

    def test_autour_couvre_le_disque(self):
        pts = annuaire.autour(LYON, 60)
        assert len(pts) == 33 and pts[0] == (LYON["lat"], LYON["lon"])
        loin = [sources._distance_km(LYON, {"lat": a, "lon": b}) for a, b in pts[17:]]
        assert all(58 < d < 62 for d in loin)

    def test_points_et_ville_de_reference(self, cfg, reglages_annuaire):
        reglages_annuaire["points"] = [{"nom": "Sans coordonnées"}, {"lat": "45.1", "lon": "5.7"}]
        assert annuaire.points() == [{"nom": "point de départ", "lat": 45.1, "lon": 5.7}]
        reglages_annuaire["points"] = []
        cfg["la_bonne_alternance"]["centre"] = GRENOBLE
        assert annuaire.points() == [GRENOBLE]

    def test_departements(self, monkeypatch):
        def faux(url, p):
            if p["lat"] > 45.9:
                raise OSError("coupure")                  # erreur : ce point ne donne rien
            return [{"codeDepartement": "69" if p["lon"] < 5.2 else "38"}] if p["lat"] > 45.3 else []
        monkeypatch.setattr(annuaire, "lire_json", faux)
        assert annuaire.departements([LYON], 60) == ["38", "69"]

    def test_resultats_page_apres_page(self, monkeypatch):
        demandes = []
        monkeypatch.setattr(annuaire, "PAUSE_S", 0)
        monkeypatch.setattr(annuaire, "lire_json", lambda url, p: demandes.append(p) or
                            {"total_pages": 3, "results": [{"page": p["page"]}]})
        assert [r["page"] for r in annuaire.resultats(["69"], ["62.01Z", "58.29C"], ["01", "02"])] == [1, 2, 3]
        assert demandes[0]["departement"] == "69" and demandes[0]["activite_principale"] == "62.01Z,58.29C"
        assert demandes[0]["tranche_effectif_salarie"] == "01,02" and demandes[0]["etat_administratif"] == "A"
        demandes.clear()
        list(annuaire.resultats(["69"], ["62.01Z"], []))
        assert "tranche_effectif_salarie" not in demandes[0]

    def test_proches(self):
        res = entreprise("Pixelo", etab("1"), etab("2", lat=GRENOBLE["lat"], lon=GRENOBLE["lon"]),
                         etab("3", etat_administratif="F"), etab("4", lat="[NON-DIFFUSIBLE]"))
        p = annuaire.proches(res, [LYON, {"nom": "Vienne", "lat": 45.525, "lon": 4.874}], 60)
        assert [(e["siret"], nom) for e, d, nom in p] == [("1", "Lyon")]
        assert p[0][1] < 2

    def test_nom_et_candidat(self):
        res = entreprise("COMPTANOVA SAS", naf="58.29C")
        assert annuaire.nom_entreprise(res, etab("1")) == "Comptanova Sas"
        assert annuaire.nom_entreprise(res, etab("1", liste_enseignes=["Pixelo"])) == "Pixelo"
        assert annuaire.nom_entreprise(res, etab("1", nom_commercial="Brio")) == "Brio"
        o = annuaire.candidat(res, etab("12345678900011"), 12.4, "Lyon")
        assert o["entreprise"] == "Comptanova Sas" and o["siret"] == "12345678900011" and o["lien"] == ""
        assert o["activite"] == "Édition de logiciels applicatifs" and o["infos"] == "Activité : Édition de logiciels applicatifs"
        assert o["source"] == "Annuaire des entreprises (Lyon, 12 km)" and o["lba_postulable"] is False
        assert o["poste"] == "Candidature spontanée" and o["lieu"] == "1 rue X 69003 LYON"


class TestDepuisAnnuaire:
    def test_inactif(self, reglages_annuaire, monkeypatch):
        reglages_annuaire["actif"] = False
        monkeypatch.setattr(annuaire, "departements", lambda *a: pytest.fail("aucune requête"))
        assert list(annuaire.depuis_annuaire()) == []

    def test_sans_point_en_france(self, reglages_annuaire, monkeypatch, capsys):
        monkeypatch.setattr(annuaire, "departements", lambda *a: [])
        assert list(annuaire.depuis_annuaire()) == []
        assert "aucun point de départ en France" in capsys.readouterr().out

    def test_plus_proches_d_abord_sans_doublon(self, reglages_annuaire, monkeypatch, capsys):
        monkeypatch.setattr(annuaire, "departements", lambda pts, km: ["69"])
        vus = {}
        def faux_resultats(depts, naf, tr):
            vus.update(naf=naf, tr=tr)
            yield entreprise("Loin", etab("1", lat=45.5, lon=4.6))
            yield entreprise("Pres", etab("2"))
            yield entreprise("Pres", etab("2"))          # même établissement deux fois
            yield entreprise("Trop Loin", etab("3", lat=GRENOBLE["lat"], lon=GRENOBLE["lon"]))
            raise OSError("coupure")                      # ce qui est déjà trouvé est gardé
        monkeypatch.setattr(annuaire, "resultats", faux_resultats)
        noms = [o["entreprise"] for o in annuaire.depuis_annuaire()]
        assert noms == ["Pres", "Loin"]
        assert vus["tr"] == annuaire.tranches(1) and "62.01Z" in vus["naf"]
        sortie = capsys.readouterr().out
        assert "coupure" in sortie and "2 établissement(s) à moins de 60 km (départements 69)" in sortie

    def test_departements_choisis_sans_limite(self, reglages_annuaire, monkeypatch, capsys):
        reglages_annuaire["departements"] = ["69", " 38 ", ""]
        monkeypatch.setattr(annuaire, "departements", lambda *a: pytest.fail("pas de recherche autour des points"))
        vus = {}
        def faux_resultats(depts, naf, tr):
            vus["depts"] = depts
            yield entreprise("Loin", etab("3", lat=GRENOBLE["lat"], lon=GRENOBLE["lon"]))
            yield entreprise("Pres", etab("2"))
        monkeypatch.setattr(annuaire, "resultats", faux_resultats)
        assert [o["entreprise"] for o in annuaire.depuis_annuaire()] == ["Pres", "Loin"]   # plus de limite
        assert vus["depts"] == ["38", "69"]
        assert "2 établissement(s) dans les départements 38, 69" in capsys.readouterr().out

    def test_proches_sans_limite_ni_point(self):
        res = entreprise("Pixelo", etab("1", lat=GRENOBLE["lat"], lon=GRENOBLE["lon"]))
        assert len(annuaire.proches(res, [LYON], None)) == 1
        assert [(d, p) for _, d, p in annuaire.proches(res, [], None)] == [(0, "")]
