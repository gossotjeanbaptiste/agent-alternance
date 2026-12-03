"""Emplacements des fichiers personnels (emplacements.py), chemin du tableau (commun.py)
et option « utiliser une tour » (agent/, tour_web.py). Aucune connexion à la tour n'est testée."""
import importlib
import sys
from pathlib import Path

import pytest

import agent
import commun
import emplacements


def recharger(monkeypatch, **env):
    """Recharge emplacements (paquet : ses fonctions lisent emplacements.BASE…) avec un environnement donné ; ses
    valeurs d'origine sont remises à la fin du test (les autres tests n'en voient rien)."""
    for k in ("LMAGENT_DOSSIER", "APPDATA"):
        monkeypatch.delenv(k, raising=False)
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    for nom in ("SOURCE", "INSTALLEE", "RESSOURCES", "BASE", "DEPUIS_LE_CODE", "ANCIENS"):
        monkeypatch.setattr(emplacements, nom, getattr(emplacements, nom))      # noté : remis après le test
    return importlib.reload(emplacements)


class TestEmplacements:
    def test_depuis_le_code(self, monkeypatch):
        m = recharger(monkeypatch)
        assert m.DEPUIS_LE_CODE and m.BASE == m.SOURCE / "perso"
        assert m.config_agent() == m.SOURCE / "perso" / "config.json"
        assert m.donnees() == m.SOURCE / "alternance" / "donnees"           # à côté de leurs modèles d'exemple
        assert m.dossier("logs") == m.SOURCE / "perso" / "logs"

    def test_charger_le_module_ne_deplace_rien(self, monkeypatch):
        """Le rangement dans perso/ ne se fait qu'au démarrage de l'appli, jamais au chargement du module
        (un test qui recharge emplacements.py avait déplacé de vrais fichiers)."""
        appels = []
        monkeypatch.setattr("shutil.move", lambda *a: appels.append(a))
        recharger(monkeypatch)
        assert appels == []

    def test_version_installee_dans_appdata(self, monkeypatch, tmp_path):
        monkeypatch.setattr(sys, "frozen", True, raising=False)
        m = recharger(monkeypatch, APPDATA=str(tmp_path))
        assert m.INSTALLEE and not m.DEPUIS_LE_CODE
        assert m.BASE == tmp_path / "LMAgent"
        assert m.config_agent() == tmp_path / "LMAgent" / "config.json"
        assert m.donnees() == tmp_path / "LMAgent" / "donnees"
        assert m.dossier("linkedin") == tmp_path / "LMAgent" / "linkedin"

    def test_dossier_force(self, monkeypatch, tmp_path):
        m = recharger(monkeypatch, LMAGENT_DOSSIER=str(tmp_path))
        assert m.BASE == tmp_path and not m.DEPUIS_LE_CODE and m.donnees() == tmp_path / "donnees"

    def test_modeles_fournis_avec_l_appli(self):
        assert (emplacements.modeles() / "config_alternance.example.json").exists()
        assert (emplacements.modeles() / "interdits.example.md").exists()

    def test_les_tests_sont_isoles(self):
        assert not emplacements.DEPUIS_LE_CODE
        assert emplacements.BASE != emplacements.SOURCE
        assert agent.LOGS.parent != emplacements.SOURCE


class TestCheminTableau:
    def test_vide_dossier_de_donnees(self, cfg):
        cfg["tableau_suivi"] = ""
        assert commun.chemin_tableau() == commun.donnees.chemin("suivi_alternance.xlsx")
        cfg.pop("tableau_suivi")
        assert commun.chemin_tableau().name == "suivi_alternance.xlsx"

    def test_chemin_indique(self, cfg, tmp_path):
        cfg["tableau_suivi"] = str(tmp_path / "mon_suivi.xlsx")
        assert commun.chemin_tableau() == tmp_path / "mon_suivi.xlsx"
        cfg["tableau_suivi"] = "~/x.xlsx"
        assert commun.chemin_tableau() == Path.home() / "x.xlsx"

    def test_pieces_jointes(self, cfg, tmp_path, monkeypatch, capsys):
        """Seuls les fichiers qui existent sont joints ; un chemin cassé est cherché dans pieces_jointes/,
        un fichier introuvable est signalé (une fois)."""
        monkeypatch.setattr(commun, "_PJ_SIGNALEES", set())
        cfg["pieces_jointes"] = None
        assert commun.pieces_jointes() == []
        cv = tmp_path / "cv.pdf"
        cv.write_bytes(b"%PDF")
        dossier = emplacements.dossier("pieces_jointes")
        dossier.mkdir(parents=True, exist_ok=True)
        (dossier / "calendrier.pdf").write_bytes(b"%PDF")
        try:
            cfg["pieces_jointes"] = [str(cv), r"D:\autre_pc\calendrier.pdf", "introuvable.pdf"]
            assert commun.pieces_jointes() == [str(cv), str(dossier / "calendrier.pdf")]
            assert "introuvable.pdf" in capsys.readouterr().out
            commun.pieces_jointes()
            assert "introuvable.pdf" not in capsys.readouterr().out          # signalé une seule fois
        finally:
            (dossier / "calendrier.pdf").unlink()

    def test_config_d_exemple_sans_chemin_en_dur(self):
        import json
        ex = json.loads((emplacements.modeles() / "config_alternance.example.json").read_text(encoding="utf-8"))
        assert ex["tableau_suivi"] == "" and ex["pieces_jointes"] == []


class TestRangerRacine:
    """Lancé depuis le code : les fichiers personnels de la racine du projet vont dans perso/."""

    def test_deplace_les_anciens_fichiers(self, tmp_path):
        racine, perso = tmp_path / "projet", tmp_path / "projet" / "perso"
        (racine / "logs").mkdir(parents=True)
        (racine / "logs" / "2026-11-16.log").write_text("journal", encoding="utf-8")
        (racine / "config.json").write_text("{}", encoding="utf-8")
        (racine / "pieces_jointes").mkdir()
        (racine / "pieces_jointes" / "cv.pdf").write_bytes(b"%PDF")
        (racine / "lmagent.py").write_text("# code", encoding="utf-8")
        messages = []
        assert emplacements.ranger_racine(racine, perso, journal=messages.append) == ["config.json", "logs", "pieces_jointes"]
        assert (perso / "logs" / "2026-11-16.log").read_text(encoding="utf-8") == "journal"
        assert (perso / "pieces_jointes" / "cv.pdf").exists() and (perso / "config.json").exists()
        assert not (racine / "logs").exists() and (racine / "lmagent.py").exists()      # le code ne bouge pas
        assert "perso" in messages[0]
        assert emplacements.ranger_racine(racine, perso, journal=messages.append) == []  # rien de plus la 2e fois

    def test_n_ecrase_jamais(self, tmp_path):
        racine, perso = tmp_path / "projet", tmp_path / "projet" / "perso"
        (racine / "linkedin").mkdir(parents=True)
        (racine / "linkedin" / "Connections.csv").write_text("ancien", encoding="utf-8")
        (perso / "linkedin").mkdir(parents=True)
        (perso / "linkedin" / "Connections.csv").write_text("récent", encoding="utf-8")
        messages = []
        assert emplacements.ranger_racine(racine, perso, journal=messages.append) == []
        assert (perso / "linkedin" / "Connections.csv").read_text(encoding="utf-8") == "récent"
        assert (racine / "linkedin" / "Connections.csv").read_text(encoding="utf-8") == "ancien"
        assert "linkedin" in messages[0]

    def test_depuis_le_code_dossier_perso(self, monkeypatch):
        monkeypatch.delenv("LMAGENT_DOSSIER", raising=False)
        monkeypatch.setattr(emplacements, "INSTALLEE", False)
        base, depuis_le_code = emplacements._base()
        assert depuis_le_code and base == emplacements.SOURCE / "perso"
        assert (emplacements.SOURCE / "lmagent.py").exists()                        # SOURCE = racine du projet


class TestUtiliserTour:
    @pytest.mark.parametrize("config, attendu", [
        ({"utiliser_tour": True}, True),
        ({"utiliser_tour": False, "serveurs": [{"nom": "tour", "url": "http://t:1236/v1"}]}, False),
        ({"serveurs": [{"nom": "tour", "url": "http://t:1236/v1"}, {"nom": "ce PC", "url": "local"}]}, True),
        ({"serveurs": [{"nom": "ce PC", "url": "local"}]}, False),
        ({}, False),
    ])
    def test_reglage_ou_deduction(self, config, attendu):
        assert agent.utiliser_tour(config) is attendu

    def test_sans_tour_seul_ce_pc_est_essaye(self, monkeypatch):
        """ensure_server n'essaie ni de réveiller ni de joindre la tour quand elle n'est pas utilisée."""
        if not (Path(emplacements.SOURCE) / "src" / "tour" / "__init__.py").exists():
            pytest.skip("branche sans tour : ensure_server n'utilise que ce PC")
        monkeypatch.setitem(agent.CONFIG, "utiliser_tour", False)
        monkeypatch.setitem(agent.CONFIG, "serveurs", [{"nom": "tour", "url": "http://t:1236/v1", "reveil": True},
                                                       {"nom": "ce PC", "url": "local"}])
        monkeypatch.delenv("LMSTUDIO_URL", raising=False)
        essais = []
        monkeypatch.setattr(agent, "_reachable", lambda url: essais.append(url) or False)
        monkeypatch.setattr(agent, "niveaux_locaux", lambda: [("carte_integree", "ce PC (carte graphique du processeur)")])
        monkeypatch.setattr(agent, "demarrer_local", lambda niveau: "http://localhost:1234/v1")
        agent.ensure_server()
        assert essais == [] and agent.SERVEUR == "ce PC (carte graphique du processeur)"

    def test_page_tour_cachee_sans_tour(self, monkeypatch, client):
        monkeypatch.setitem(agent.CONFIG, "utiliser_tour", False)
        assert client.get("/tour").status_code == 404
        assert 'href="/tour"' not in client.get("/").get_data(as_text=True)
        assert client.get("/api/tour").status_code == 404

    def test_page_tour_affichee_avec_tour(self, monkeypatch, client):
        import tour_web
        if tour_web.tour is None:
            pytest.skip("branche sans tour")
        monkeypatch.setitem(agent.CONFIG, "utiliser_tour", True)
        assert 'href="/tour"' in client.get("/").get_data(as_text=True)

    def test_tour_py_sans_config(self, monkeypatch, tmp_path):
        """Les réglages de la tour se chargent même sans config.json (installation neuve)."""
        chemin = Path(emplacements.SOURCE) / "src" / "tour" / "config.py"
        if not chemin.exists():
            pytest.skip("branche sans tour")
        monkeypatch.setattr(emplacements, "config_agent", lambda: tmp_path / "absent.json")
        spec = importlib.util.spec_from_file_location("tour_config_test", chemin)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        assert m.T["port_serveur"] == 1235


def test_ecrire_d_un_coup_ne_laisse_jamais_un_fichier_a_moitie_ecrit(tmp_path, monkeypatch):
    """Réglages, compte de l'interface… : une écriture qui échoue en route laisse l'ancien fichier intact."""
    import os
    f = tmp_path / "config.json"
    emplacements.ecrire_d_un_coup(f, '{"a": 1}')
    assert f.read_text(encoding="utf-8") == '{"a": 1}'

    def coupure(*a):
        raise OSError("coupure en plein enregistrement")
    monkeypatch.setattr(os, "replace", coupure)
    with pytest.raises(OSError):
        emplacements.ecrire_d_un_coup(f, '{"a": 2, "tronq')
    assert f.read_text(encoding="utf-8") == '{"a": 1}' and [p.name for p in tmp_path.iterdir()] == ["config.json"]
