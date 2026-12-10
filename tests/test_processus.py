"""Programmes qui tournent (src/processus/) : liste de Windows simulée, secours tasklist, et les quatre endroits
qui s'en servent. Aucun vrai processus n'est lu."""
import subprocess
from types import SimpleNamespace

import pytest

import avancement
import outlook
import processus
from agent import lmstudio, npu

LISTE = [(4, "System"), (1234, "OUTLOOK.EXE"), (2222, "python.exe"), (3333, "Bionic.exe"), (4321, "ovms.exe")]


@pytest.fixture
def windows(monkeypatch):
    """Lecture par Windows simulée ; tasklist ne doit pas être lancé."""
    monkeypatch.setattr(processus, "liste", lambda: list(LISTE))
    monkeypatch.setattr(processus, "liste_tasklist", lambda: pytest.fail("tasklist lancé pour rien"))


def test_tourne_et_nom_du_pid(windows):
    assert processus.tourne("outlook.exe") and processus.tourne("OUTLOOK.EXE")
    assert not processus.tourne("notepad.exe")
    assert processus.nom_du_pid(2222) == "python.exe" and processus.nom_du_pid("2222") == "python.exe"
    assert processus.nom_du_pid(9999) is None and processus.nom_du_pid("abc") is None


def test_secours_tasklist(monkeypatch):
    def illisible():
        raise OSError("liste des processus illisible")
    sortie = '"System","4","Services","0","144 Ko"\n"OUTLOOK.EXE","1234","Console","1","250 000 Ko"\nInfo : rien\n'
    vu = []
    monkeypatch.setattr(processus, "liste", illisible)
    monkeypatch.setattr(processus.subprocess, "run", lambda args, **k: vu.append(args) or SimpleNamespace(stdout=sortie))
    assert processus.programmes() == [(4, "System"), (1234, "OUTLOOK.EXE")]
    assert processus.tourne("outlook.exe") and processus.nom_du_pid(4) == "System"
    assert vu[0] == ["tasklist", "/NH", "/FO", "CSV"]


def test_erreur_d_arguments_ctypes_passe_au_secours(monkeypatch):
    import ctypes
    def mauvais_argument():
        raise ctypes.ArgumentError("argument 2: wrong type")
    monkeypatch.setattr(processus, "liste", mauvais_argument)
    monkeypatch.setattr(processus.subprocess, "run", lambda args, **k: SimpleNamespace(stdout='"ovms.exe","4321","Console","1","1 Ko"'))
    assert processus.nom_du_pid(4321) == "ovms.exe"


def test_rien_de_lisible(monkeypatch):
    def illisible(*a, **k):
        raise OSError("refusé")
    def trop_long(*a, **k):
        raise subprocess.TimeoutExpired("tasklist", 10)
    monkeypatch.setattr(processus, "liste", illisible)
    monkeypatch.setattr(processus.subprocess, "run", trop_long)
    assert processus.programmes() == [] and not processus.tourne("OUTLOOK.EXE") and processus.nom_du_pid(4) is None


def test_lecture_par_windows_vraie():
    """La vraie lecture renvoie au moins ce processus-ci (lecture seule de la liste de Windows)."""
    import os
    assert any(p == os.getpid() for p, _ in processus.liste())


def test_les_quatre_endroits(windows, monkeypatch):
    assert outlook._outlook_lance() and lmstudio._lmstudio_local_ouvert()
    assert avancement.processus_actif(2222) and not avancement.processus_actif(1234)   # Outlook ne fait pas une routine
    assert not avancement.processus_actif(9999)
    monkeypatch.setattr(processus, "liste", lambda: [(4, "System")])
    assert not outlook._outlook_lance() and not lmstudio._lmstudio_local_ouvert()


def test_npu_arrete_seulement_ovms(windows, monkeypatch):
    tues = []
    monkeypatch.setattr(npu.subprocess, "run", lambda args, **k: tues.append(args))
    npu._fichier_pid().parent.mkdir(parents=True, exist_ok=True)
    npu._fichier_pid().write_text("1234", encoding="ascii")        # numéro repris par Outlook : on n'y touche pas
    assert npu.arreter() is False and tues == []
    npu._fichier_pid().write_text("4321", encoding="ascii")
    assert npu.arreter() is True and tues == [["taskkill", "/PID", "4321", "/F"]]
