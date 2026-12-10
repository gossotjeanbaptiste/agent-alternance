"""Messages de diagnostic du démarrage de LM Studio sur la tour (src/tour/, branche main).
Aucune connexion à la tour : SSH (ps_distant) et l'état du serveur sont simulés."""
import subprocess
import types

import pytest

tour = pytest.importorskip("tour")      # branche local-simple : pas de tour

CLIXML = ('#< CLIXML\r\n<Objs Version="1.1.0.1" xmlns="http://schemas.microsoft.com/powershell/2004/04">'
          '<Obj S="progress" RefId="0"><TN RefId="0"><T>System.Management.Automation.PSCustomObject</T></TN></Obj>'
          '</Objs>')


def resultat(stdout="", stderr="", code=0):
    return subprocess.CompletedProcess([], code, stdout=stdout, stderr=stderr)


class TestErreurPowershell:
    def test_progression_seule_n_est_pas_une_erreur(self):
        """Le bruit « #< CLIXML » (barre de progression) n'est plus montré comme une erreur."""
        assert "CLIXML" not in tour.erreur_powershell(resultat(stderr=CLIXML, code=1))
        assert "code 1" in tour.erreur_powershell(resultat(stderr=CLIXML, code=1))

    def test_vraie_erreur_extraite(self):
        err = CLIXML.replace("</Objs>", '<S S="Error">Accès refusé._x000D__x000A_</S></Objs>')
        assert tour.erreur_powershell(resultat(stderr=err, code=1)) == "Accès refusé."

    def test_sans_reponse(self):
        assert "pas de réponse SSH" in tour.erreur_powershell(None)


@pytest.mark.parametrize("sortie, attendu", [
    (None, "ne répond plus en SSH"),
    ("SESSION=\nLMS=True\nBIONIC=False\nTACHE=0", "aucune session Windows"),
    ("SESSION=TOUR\\moi\nLMS=False\nBIONIC=False\nTACHE=0", "lms.exe introuvable"),
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=True\nTACHE=0", "serveur ne répond pas sur le port"),
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=False\nTACHE=2147942402", "a échoué (code 2147942402)"),
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=False\nTACHE=267009", "ne s'est pas lancé"),
    # le cas réel : mise à jour de LM Studio interrompue, l'installeur attend dans lm-studio-updater\pending
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=False\nTACHE=1\nAPPLI=False\n"
     "EN_ATTENTE=C:\\Users\\moi\\AppData\\Local\\lm-studio-updater\\pending\\Bionic-1.2.1-win32-x64.exe",
     "n'est plus installée sur la tour (mise à jour interrompue ?) : lance l'installeur resté sur la tour"),
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=False\nTACHE=1\nAPPLI=False\nEN_ATTENTE=", "réinstalle LM Studio"),
    ("SESSION=TOUR\\moi\nLMS=True\nBIONIC=False\nTACHE=1\nAPPLI=True\nEN_ATTENTE=", "a échoué (code 1)"),
])
def test_lire_diagnostic(sortie, attendu):
    assert attendu in tour.lire_diagnostic(sortie)


class TestOuvrirLmstudio:
    @pytest.fixture
    def tour_simulee(self, monkeypatch):
        vu = {"scripts": []}
        monkeypatch.setattr(tour.time, "sleep", lambda s: None)
        monkeypatch.setattr(tour, "lmstudio_ok", lambda: vu.get("pret", False))

        def ps(script, timeout=90):
            vu["scripts"].append(script)
            if "SESSION=" in script:                              # diagnostic
                return resultat("SESSION=\nLMS=True\nBIONIC=False\nTACHE=0")
            return resultat("TACHE_LANCEE\r\n", CLIXML)
        monkeypatch.setattr(tour, "ps_distant", ps)
        return vu

    def test_tache_recreee_a_chaque_fois(self, tour_simulee):
        tour_simulee["pret"] = True
        assert tour.ouvrir_lmstudio_tour(log=lambda m: None)
        script = tour_simulee["scripts"][0]
        assert "-Force" in script and "Get-ScheduledTask -TaskName" not in script     # plus de « si absente seulement »
        assert "$ProgressPreference = 'SilentlyContinue'" in script and str(tour.T["port_serveur"]) in script

    def test_echec_avec_diagnostic(self, tour_simulee):
        messages = []
        assert not tour.ouvrir_lmstudio_tour(log=messages.append)
        assert "aucune session Windows n'est ouverte" in messages[-1] and "CLIXML" not in messages[-1]

    def test_script_non_lance(self, monkeypatch):
        monkeypatch.setattr(tour, "ps_distant", lambda script, timeout=90: None)
        messages = []
        assert not tour.ouvrir_lmstudio_tour(log=messages.append)
        assert "pas de réponse SSH" in messages[-1]


@pytest.mark.parametrize("sortie, attendu", [
    (None, None), ("", None),
    ("SESSION=TOUR\\moi\nMAJ=False", {"session": True, "maj": False}),
    ("SESSION=TOUR\\moi\r\nMAJ=True\r\n", {"session": True, "maj": True}),       # mise à jour qui attend l'arrêt
    ("SESSION=\nMAJ=False", {"session": False, "maj": False}),                    # personne de connecté
])
def test_lire_etat_windows(sortie, attendu):
    assert tour.lire_etat_windows(sortie) == attendu


def test_etat_windows_lecture_seule(monkeypatch):
    vu = []
    monkeypatch.setattr(tour, "ps_distant", lambda script, timeout=90: vu.append(script) or resultat("SESSION=\nMAJ=True"))
    assert tour.etat_windows() == {"session": False, "maj": True}
    assert "RebootRequired" in vu[0] and "RebootPending" in vu[0] and "Win32_ComputerSystem" in vu[0]
    assert not any(m in vu[0] for m in ("Set-", "Remove-", "New-", "Restart", "shutdown"))


class TestSessionAvantLmstudio:
    """LM Studio ne s'ouvre que dans une session Windows : sans elle, le dire tout de suite au lieu d'attendre l'échec."""
    @pytest.fixture
    def tour_fermee(self, monkeypatch):
        vu = {"ouvert": [], "windows": {"session": False, "maj": False}}
        monkeypatch.setattr(tour, "_cible_ssh", lambda: "utilisateur@nom-de-la-tour")
        monkeypatch.setattr(tour, "lmstudio_ouvert_tour", lambda: False)
        monkeypatch.setattr(tour, "etat_windows", lambda timeout=20: vu["windows"])
        monkeypatch.setattr(tour, "ouvrir_lmstudio_tour", lambda log: vu["ouvert"].append(1) or True)
        return vu

    def test_sans_session_rien_n_est_lance(self, tour_fermee):
        messages = []
        assert tour.demarrer_serveur(log=messages.append) is False and tour_fermee["ouvert"] == []
        assert "aucune session Windows n'est ouverte" in messages[-1] and "mise à jour de Windows" in messages[-1]

    @pytest.mark.parametrize("windows", [{"session": True, "maj": False}, None])     # ouverte, ou pas de réponse
    def test_avec_session_ou_inconnue_on_essaie(self, tour_fermee, windows):
        tour_fermee["windows"] = windows
        assert tour.demarrer_serveur(log=lambda m: None) is True and tour_fermee["ouvert"] == [1]


@pytest.mark.parametrize("octets, attendu", [
    ("Un arrêt du système a déjà été programmé.(1190)".encode("utf-8"), "Un arrêt du système a déjà été programmé.(1190)"),
    # cas réel : shutdown.exe écrit dans la page de code de la console (cp850), lu en UTF-8 il donnait « arr�t »
    ("Un arrêt du système a déjà été programmé.(1190)".encode("cp850"), "Un arrêt du système a déjà été programmé.(1190)"),
    (b"", ""), (None, ""), ("déjà du texte", "déjà du texte")])
def test_sortie_de_la_tour_lisible(octets, attendu):
    assert tour.connexion._decoder(octets) == attendu


def test_commandes_powershell_en_utf8(monkeypatch):
    vu = []
    sortie = "Un arrêt du système a déjà été programmé.(1190)".encode("cp850")
    monkeypatch.setattr(tour, "_cible_ssh", lambda: "utilisateur@nom-de-la-tour")
    monkeypatch.setattr(subprocess, "run", lambda args, **k: vu.append((args, k)) or subprocess.CompletedProcess(
        args, 1, stdout=b"", stderr=sortie))
    r = tour.ssh("shutdown /s /t 10")
    assert r.stderr == "Un arrêt du système a déjà été programmé.(1190)"
    assert tour.connexion.UTF8 in vu[0][0][-1] and "text" not in vu[0][1]


def test_arret_deja_programme_n_est_pas_un_echec(monkeypatch):
    """Arrêt demandé alors qu'un autre est déjà programmé (bouton Éteindre puis Quitter) : pas un échec."""
    dit = []
    monkeypatch.setattr(tour, "ssh", lambda c, timeout=20: resultat(stderr="Un arrêt du système a déjà été programmé.(1190)", code=1))
    assert tour.eteindre(delai=10, log=dit.append) is True
    assert dit == ["   ✅ Un arrêt de la tour est déjà programmé"]
