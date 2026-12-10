"""Page Tour (src/web/tour_web/, branche main) : bouton « Éteindre » (protections, LM Studio fermé avant, arrêt
annulable) et voyant « Session Windows ouverte ». Tour simulée : rien n'est envoyé par SSH, rien n'est éteint."""
import types

import pytest

pytest.importorskip("tour")         # branche local-simple : pas de tour
import routines  # noqa: E402
import tour_web  # noqa: E402


@pytest.fixture
def tour(monkeypatch):
    t = types.SimpleNamespace(occupee=False, lmstudio=True, commandes=[], arrets=[], annules=[], joignable=True,
                              windows={"session": True, "maj": False}, T={"lms_tour": "lms"})
    t.gpu_occupe = lambda log=print: t.occupee
    t.lmstudio_ouvert_tour = lambda: t.lmstudio
    t.ps_distant = lambda script, timeout=0: t.commandes.append(script)
    t.eteindre = lambda delai=60, log=print: t.arrets.append(delai) or True
    t.annuler = lambda log=print: t.annules.append(1) or True
    t.lmstudio_ok = lambda: False
    t.ssh_ok = t.ssh_lan_ok = lambda timeout=4: t.joignable
    t.etat_windows = lambda timeout=20: t.windows
    monkeypatch.setattr(tour_web, "tour", t)
    monkeypatch.setattr(tour_web, "ETAT", {"action": None, "messages": [], "arret": None})
    monkeypatch.setattr(routines, "en_cours", lambda: False)
    return t


def test_eteindre_ferme_lmstudio_puis_arret_annulable(tour):
    assert tour_web._eteindre(log=lambda m: None) is True
    assert "server stop" in tour.commandes[0] and tour.arrets == [tour_web.DELAI_ARRET] == [60]
    assert tour_web.ETAT["arret"]
    tour_web._executer("annuler_arret")
    assert tour.annules == [1] and tour_web.ETAT["arret"] is None


@pytest.mark.parametrize("cas", ["routine", "occupee"])
def test_eteindre_refuse(tour, monkeypatch, cas):
    if cas == "routine":
        monkeypatch.setattr(routines, "en_cours", lambda: True)
    else:
        tour.occupee = True
    dit = []
    assert tour_web._eteindre(log=dit.append) is False
    assert tour.arrets == [] and tour.commandes == [] and "laissée allumée" in dit[-1]


def test_actions_de_la_page():
    assert "eteindre" in tour_web.ACTIONS and "annuler_arret" in tour_web.ACTIONS


@pytest.mark.parametrize("joignable, windows, session, maj", [
    (True, {"session": False, "maj": True}, False, True), (True, {"session": True, "maj": False}, True, False),
    (False, {"session": True, "maj": True}, None, False)])     # tour éteinte : rien demandé, voyant inconnu
def test_etat_session_et_mise_a_jour(tour, monkeypatch, joignable, windows, session, maj):
    tour.joignable, tour.windows = joignable, windows
    monkeypatch.setattr("subprocess.run", lambda *a, **k: types.SimpleNamespace(returncode=1, stdout=""))
    e = tour_web.etat()
    assert e["session"] is session and e["maj"] is maj
