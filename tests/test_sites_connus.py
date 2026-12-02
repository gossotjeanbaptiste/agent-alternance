"""Sites d'entreprise déjà fouillés (sites_connus) : gardés quelques jours, rien en mode essai, clé SIRET ou nom + ville."""
import json
from datetime import date, timedelta

import commun
import sites_connus

O = {"entreprise": "Pixelo", "lieu": "12 rue X 69003 Lyon", "siret": "", "site": "https://pixelo.example",
     "email": "", "formulaire": ""}


def test_cle_siret_sinon_nom_et_ville():
    assert sites_connus.cle({**O, "siret": "12345678900011"}) == "12345678900011"
    assert sites_connus.cle(O) == "pixelo|lyon"
    assert sites_connus.cle({"entreprise": ""}) == ""


def test_noter_puis_retrouver():
    assert sites_connus.retrouver(O, 7) is None
    sites_connus.noter(O, 7)
    assert sites_connus.retrouver(O, 7) == {"site": "https://pixelo.example", "email": "", "formulaire": ""}
    assert sites_connus.retrouver({**O, "lieu": "Grenoble"}, 7) is None        # autre établissement


def test_recherche_trop_ancienne_oubliee():
    vieux = (date.today() - timedelta(days=8)).isoformat()
    sites_connus.fichier().write_text(json.dumps({"pixelo|lyon": {"date": vieux, "site": "s"}}), encoding="utf-8")
    assert sites_connus.retrouver(O, 7) is None
    sites_connus.noter({**O, "entreprise": "Autre"}, 7)
    assert "pixelo|lyon" not in sites_connus.lire()                              # nettoyée à l'écriture


def test_zero_jour_ou_mode_essai_rien_garde():
    sites_connus.noter(O, 0)
    assert not sites_connus.fichier().exists()
    commun.ESSAI = True
    sites_connus.noter(O, 7)
    assert not sites_connus.fichier().exists()


def test_fichier_illisible():
    sites_connus.fichier().write_text("pas du json", encoding="utf-8")
    assert sites_connus.lire() == {} and sites_connus.retrouver(O, 7) is None
    sites_connus.noter(O, 7)
    assert sites_connus.retrouver(O, 7) is not None
