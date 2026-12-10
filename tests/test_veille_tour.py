"""Tour mise en veille ou éteinte quand l'utilisateur quitte LMAgent (src/web/veille_tour/), seulement si elle est
allumée, jamais pour une mise à jour. La tour est simulée (faux module tour) : rien n'est envoyé par SSH."""
import json
import sys
import types

import pytest

import emplacements
import icone_tache
import routines
import veille_tour


@pytest.fixture
def config(monkeypatch, tmp_path):
    """config.json de test : tour utilisée, mise en veille en quittant réglable."""
    f = tmp_path / "config.json"

    def ecrire(**tour):
        f.write_text(json.dumps({"utiliser_tour": True, "tour": tour}), encoding="utf-8")
    monkeypatch.setattr(emplacements, "config_agent", lambda: f)
    ecrire()
    return ecrire


@pytest.fixture
def tour(monkeypatch, config):
    """Faux module tour : joignable, carte libre, session ouverte ; les mises en veille et arrêts demandés sont notés."""
    t = types.SimpleNamespace(joignable=True, occupee=False, veilles=[], arrets=[], lmstudio=True, commandes=[],
                              delais=[], windows={"session": True, "maj": False},
                              T={"lms_tour": r"C:\Users\utilisateur\.lmstudio\bin\lms.exe"})
    t.ssh_ok = lambda timeout=4: t.delais.append(timeout) or t.joignable
    t.ssh_lan_ok = lambda timeout=4: False
    t.etat_windows = lambda timeout=20: t.windows
    t.eteindre = lambda delai=60, log=print: t.arrets.append(delai) or True
    t.gpu_occupe = lambda log=print: t.occupee
    t.lmstudio_ouvert_tour = lambda: t.lmstudio
    t.ps_distant = lambda script, timeout=0: t.commandes.append(script)
    t.veille = lambda log=print: t.veilles.append(1) or True
    monkeypatch.setitem(sys.modules, "tour", t)
    monkeypatch.setattr(routines, "en_cours", lambda: False)
    return t


def test_quitter_ferme_lmstudio_puis_met_la_tour_en_veille(tour):
    dit = []
    assert veille_tour.en_quittant(journal=dit.append) is True and tour.veilles == [1]
    assert len(tour.commandes) == 1 and "server stop" in tour.commandes[0] and "Bionic" in tour.commandes[0]
    assert dit.index("   ✅ LM Studio fermé sur la tour") < dit.index("😴 Mise en veille de la tour...")


def test_lmstudio_deja_ferme(tour):
    tour.lmstudio = False
    assert veille_tour.en_quittant(journal=lambda m: None) is True and tour.commandes == []


def test_journal_lu_par_la_page(tour, client, monkeypatch):
    """/api/arret rend le journal de la fermeture en cours (affiché en direct par la page)."""
    monkeypatch.setattr(veille_tour, "ARRET", {"lignes": [], "fini": False})
    veille_tour.en_quittant()
    d = client.get("/api/arret").get_json()
    assert d["fini"] is False and "😴 Mise en veille de la tour..." in d["lignes"]
    assert d["lignes"][0] == "🔎 La tour est-elle allumée ?"


@pytest.mark.parametrize("cas", ["routine", "injoignable", "occupee", "reglage", "sans_tour"])
def test_tour_laissee_allumee(tour, config, monkeypatch, cas):
    if cas == "routine":
        monkeypatch.setattr(routines, "en_cours", lambda: True)
    elif cas == "injoignable":
        tour.joignable = False
    elif cas == "occupee":
        tour.occupee = True
    elif cas == "reglage":
        config(veille_en_quittant=False)
    else:
        emplacements.config_agent().write_text(json.dumps({"utiliser_tour": False}), encoding="utf-8")
    assert veille_tour.en_quittant(journal=lambda m: None) is False and tour.veilles == []


def test_branche_sans_tour(config, monkeypatch):
    monkeypatch.setitem(sys.modules, "tour", None)             # import tour -> ImportError
    assert veille_tour.en_quittant(journal=lambda m: None) is False


def test_erreur_ssh_sans_planter(tour):
    def coupe():
        raise OSError("connexion refusée")
    tour.ssh_ok = coupe
    assert veille_tour.en_quittant(journal=lambda m: None) is False


@pytest.mark.parametrize("par_l_utilisateur, reponse, veille", [
    (True, "veille", ["veille"]), (True, "eteindre", ["eteindre"]), (True, None, []), (False, "veille", [])])
def test_mise_a_jour_ne_met_pas_en_veille(monkeypatch, par_l_utilisateur, reponse, veille):
    """Fermeture pour une mise à jour automatique (par défaut) : pas de mise en veille ; par l'utilisateur (icône) :
    seulement s'il répond oui à la question."""
    vu, fermes = [], []
    monkeypatch.setattr(veille_tour, "demander", lambda: reponse)
    monkeypatch.setattr(veille_tour, "en_quittant", lambda choix: vu.append(choix))
    monkeypatch.setattr(veille_tour, "ARRET", {"lignes": [], "fini": False})
    monkeypatch.setattr(icone_tache.os, "_exit", fermes.append)
    monkeypatch.setattr("time.sleep", lambda s: None)
    icone_tache.quitter(par_l_utilisateur=par_l_utilisateur)
    assert vu == veille and fermes == [0] and veille_tour.ARRET["fini"] is par_l_utilisateur
    vu.clear()
    icone_tache.quitter()
    assert vu == []


@pytest.mark.parametrize("choix, attendu", [("veille", ["veille"]), ("eteindre", ["eteindre"]), ("", [])])
def test_reponse_de_la_page_sans_fenetre(monkeypatch, choix, attendu):
    """Bouton ⏻ : la page a déjà posé la question, aucune fenêtre Windows."""
    vu = []
    monkeypatch.setattr(veille_tour, "en_quittant", lambda choix: vu.append(choix))
    monkeypatch.setattr(veille_tour, "demander", lambda: pytest.fail("question déjà posée par la page"))
    monkeypatch.setattr(veille_tour, "ARRET", {"lignes": [], "fini": False})
    monkeypatch.setattr(icone_tache.os, "_exit", lambda code: None)
    monkeypatch.setattr("time.sleep", lambda s: None)
    icone_tache.quitter(par_l_utilisateur=True, choix=choix)
    assert vu == attendu




def test_extinction_en_quittant_avec_delai_court(tour):
    dit = []
    assert veille_tour.en_quittant("eteindre", journal=dit.append) is True
    assert tour.arrets == [veille_tour.DELAI_EXTINCTION] == [10] and tour.veilles == []
    assert dit.index("   ✅ LM Studio fermé sur la tour") < dit.index("⏻ Extinction de la tour dans 10 s...")


def test_choix_inconnu_rien(tour):
    assert veille_tour.en_quittant("formater", journal=lambda m: None) is False
    assert tour.arrets == tour.veilles == tour.commandes == []


@pytest.mark.parametrize("clic, attendu", [(6, "veille"), (7, "eteindre"), (2, None)])   # Oui / Non / Annuler
def test_fenetre_windows_trois_choix(tour, monkeypatch, clic, attendu):
    import ctypes
    import importlib
    vrai_demander = importlib.import_module("veille_tour.demander").demander
    vues = []
    faux = types.SimpleNamespace(user32=types.SimpleNamespace(MessageBoxW=lambda *a: vues.append(a) or clic))
    monkeypatch.setattr(ctypes, "windll", faux, raising=False)
    assert vrai_demander() == attendu and len(vues) == 1
    texte = vues[0][1]
    assert texte.startswith("La tour est allumée : que faire ?") and vues[0][2] == "Quitter LMAgent"
    assert "Oui : la mettre en veille" in texte and "Non : l'éteindre" in texte and "environ une minute" in texte
    assert "mise à jour de Windows" not in texte
    assert tour.delais == [veille_tour.DELAI_JOIGNABLE]          # vérification courte : quitter ne traîne pas


def test_fenetre_windows_signale_la_mise_a_jour(tour, monkeypatch):
    import ctypes
    import importlib
    tour.windows = {"session": True, "maj": True}
    vues = []
    monkeypatch.setattr(ctypes, "windll", types.SimpleNamespace(user32=types.SimpleNamespace(
        MessageBoxW=lambda *a: vues.append(a) or 2)), raising=False)
    importlib.import_module("veille_tour.demander").demander()
    assert veille_tour.MAJ_EN_ATTENTE in vues[0][1] and "La veille l'évite." in vues[0][1]


@pytest.mark.parametrize("cas", ["injoignable", "reglage", "sans_tour", "branche_sans_tour"])
def test_pas_de_question(tour, config, monkeypatch, cas):
    """Tour éteinte ou en veille, réglage coupé, tour pas utilisée ou absente : aucune fenêtre, on quitte tout de suite."""
    import ctypes
    import importlib
    if cas == "injoignable":
        tour.joignable = False
    elif cas == "reglage":
        config(veille_en_quittant=False)
    elif cas == "sans_tour":
        emplacements.config_agent().write_text(json.dumps({"utiliser_tour": False}), encoding="utf-8")
    else:
        monkeypatch.setitem(sys.modules, "tour", None)
    monkeypatch.setattr(ctypes, "windll", types.SimpleNamespace(user32=types.SimpleNamespace(
        MessageBoxW=lambda *a: pytest.fail("question posée"))), raising=False)
    assert importlib.import_module("veille_tour.demander").demander() is None
    assert veille_tour.a_proposer() is False


def test_allumee_par_le_reseau_local(tour):
    tour.joignable = False
    tour.ssh_lan_ok = lambda timeout=4: timeout == veille_tour.DELAI_JOIGNABLE
    assert veille_tour.allumee(tour) is True


def test_page_demande_seulement_si_allumee(client, config, tour):
    d = client.get("/api/veille_tour").get_json()
    assert d["proposer"] is True and d["aide"] == veille_tour.AIDE_EXTINCTION and d["maj"] == veille_tour.MAJ_EN_ATTENTE
    tour.joignable = False
    assert client.get("/api/veille_tour").get_json()["proposer"] is False
    tour.joignable = True
    config(veille_en_quittant=False)
    assert client.get("/api/veille_tour").get_json()["proposer"] is False


@pytest.mark.parametrize("windows, attendu", [({"session": True, "maj": True}, True),
                                              ({"session": True, "maj": False}, False), (None, False)])
def test_mise_a_jour_en_attente_lue_par_la_page(client, tour, windows, attendu):
    tour.windows = windows
    assert client.get("/api/veille_tour/maj").get_json() == {"maj": attendu}


def test_questions_dans_une_fenetre_de_l_appli():
    """Bouton ⏻ : « Arrêter l'interface ? » puis « La tour est allumée : que faire ? » (trois boutons) dans une fenêtre
    de LMAgent, jamais dans la fenêtre du navigateur (confirm)."""
    js = (emplacements.RESSOURCES / "web" / "static" / "app.js").read_text(encoding="utf-8")
    quitter = js[js.index("async function quitter()"):js.index("async function copier(")]
    assert "confirm(" not in quitter and quitter.count("await demanderOuiNon(") == 1
    assert 'autre: "⏻ Éteindre"' in quitter and 'non: "Laisser allumée"' in quitter and "/api/veille_tour/maj" in quitter
    assert 'r === "autre" ? "eteindre"' in quitter and 'poster("/api/quitter", { choix })' in quitter
    assert 'o.oui || "Oui"' in js and 'o.non || "Non"' in js and 'reponse = "autre"' in js
