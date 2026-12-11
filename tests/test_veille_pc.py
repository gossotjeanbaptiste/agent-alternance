"""PC mis en veille pendant une routine : anti-veille."""
import eveil
import lmagent


def test_anti_veille_pose_puis_leve(monkeypatch):
    appels = []
    monkeypatch.setattr(eveil, "empecher_veille", lambda actif=True: appels.append(actif) or True)
    import reglages
    monkeypatch.setattr(reglages, "valeur", lambda cle: True)
    lmagent._garder_eveille(True)
    lmagent._garder_eveille(False)
    assert appels == [True, False]
    monkeypatch.setattr(reglages, "valeur", lambda cle: False)
    lmagent._garder_eveille(True)
    assert appels == [True, False]


def test_empecher_veille_appel_windows(monkeypatch):
    vu = []

    class Fonction:
        def __call__(self, drapeaux):
            vu.append(drapeaux)
            return 1
    import ctypes
    monkeypatch.setattr(ctypes, "WinDLL", lambda nom: type("K", (), {"SetThreadExecutionState": Fonction()})(),
                        raising=False)
    assert eveil.empecher_veille(True) and eveil.empecher_veille(False)
    assert vu == [eveil.CONTINU | eveil.SYSTEME, eveil.CONTINU]
