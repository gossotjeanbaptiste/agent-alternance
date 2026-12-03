"""Mises à jour automatiques (src/mise_a_jour/) : GitHub et téléchargements simulés, rien n'est installé."""
import hashlib
import io
import json

import pytest

import emplacements
import mise_a_jour


@pytest.mark.parametrize("v, attendu", [
    ("v1.2.3", (1, 2, 3)), ("1.10.0", (1, 10, 0)), ("v2", (2,)), (" v0.9.1-beta ", (0, 9, 1)),
    ("n'importe quoi", (0,)), (None, (0,)),
])
def test_numero(v, attendu):
    assert mise_a_jour.numero(v) == attendu


@pytest.mark.parametrize("distante, locale, attendu", [
    ("v1.0.1", "1.0.0", True), ("v1.10.0", "1.9.9", True), ("v2.0", "1.99.99", True),
    ("v1.0.0", "1.0.0", False), ("v0.9.0", "1.0.0", False), ("pas une version", "1.0.0", False),
])
def test_plus_recente(distante, locale, attendu):
    assert mise_a_jour.plus_recente(distante, locale) is attendu


@pytest.mark.parametrize("texte, attendu", [
    ("a" * 64 + "  LMAgent-1.0.1.msi\n", "a" * 64),
    ("ABCDEF" + "0" * 58, "abcdef" + "0" * 58),
    ("pas d'empreinte", None), ("", None),
])
def test_empreinte_attendue(texte, attendu):
    assert mise_a_jour.empreinte_attendue(texte) == attendu


# --- GitHub simulé ---------------------------------------------------------------------------------------
MSI = b"contenu du faux installeur"


@pytest.fixture
def github(monkeypatch):
    etat = {"tag": "v9.9.9", "msi": MSI, "sha": hashlib.sha256(MSI).hexdigest() + "  LMAgent-9.9.9.msi",
            "assets": ["LMAgent-9.9.9.msi", "LMAgent-9.9.9.msi.sha256"], "demandes": []}

    class R(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def urlopen(req, timeout=None):
        url = req.full_url if hasattr(req, "full_url") else req
        etat["demandes"].append(url)
        if url.startswith("https://api.github.com/"):
            return R(json.dumps({"tag_name": etat["tag"], "assets": [
                {"name": n, "browser_download_url": f"https://github.com/telecharger/{n}"} for n in etat["assets"]]}).encode())
        if url.endswith(".sha256"):
            return R(etat["sha"].encode())
        if url.endswith(".msi"):
            return R(etat["msi"])
        raise AssertionError(url)
    monkeypatch.setattr(mise_a_jour.urllib.request, "urlopen", urlopen)
    return etat


@pytest.fixture
def installee(monkeypatch):
    monkeypatch.setattr(emplacements, "INSTALLEE", True)
    lances = []
    monkeypatch.setattr(mise_a_jour, "lancer_installation", lambda msi: lances.append(msi))
    return lances


def test_derniere_version(github):
    info = mise_a_jour.derniere_version("moi/depot")
    assert info["version"] == "v9.9.9" and info["nom"] == "LMAgent-9.9.9.msi"
    assert info["msi"].endswith(".msi") and info["sha256"].endswith(".sha256")
    assert github["demandes"][0] == "https://api.github.com/repos/moi/depot/releases/latest"


def test_version_sans_installeur(github):
    github["assets"] = ["sources.zip"]
    assert mise_a_jour.derniere_version("moi/depot") is None


def test_version_sans_empreinte(github):
    github["assets"] = ["LMAgent-9.9.9.msi"]
    assert mise_a_jour.derniere_version("moi/depot") is None


def test_preparer_empreinte_correcte(github, tmp_path):
    msi = mise_a_jour.preparer(mise_a_jour.derniere_version("x/y"), tmp_path)
    assert msi.read_bytes() == MSI


def test_preparer_empreinte_falsifiee(github, tmp_path):
    github["msi"] = b"installeur modifie par un pirate"
    with pytest.raises(ValueError, match="empreinte"):
        mise_a_jour.preparer(mise_a_jour.derniere_version("x/y"), tmp_path)
    assert list(tmp_path.iterdir()) == []                     # fichier douteux supprimé


def test_preparer_empreinte_illisible(github, tmp_path):
    github["sha"] = "rien"
    with pytest.raises(ValueError, match="illisible"):
        mise_a_jour.preparer(mise_a_jour.derniere_version("x/y"), tmp_path)


class TestVerifier:
    def test_depuis_le_code_jamais(self, github, monkeypatch):
        monkeypatch.setattr(emplacements, "INSTALLEE", False)
        lancee, msg = mise_a_jour.verifier()
        assert not lancee and "git" in msg and github["demandes"] == []

    def test_nouvelle_version_installee(self, github, installee):
        lancee, msg = mise_a_jour.verifier(journal=lambda m: None)
        assert lancee and "9.9.9" in msg
        assert len(installee) == 1 and installee[0].read_bytes() == MSI

    def test_deja_a_jour(self, github, installee):
        github["tag"] = "v0.0.1"
        lancee, msg = mise_a_jour.verifier()
        assert not lancee and "à jour" in msg and installee == []

    def test_sans_appliquer(self, github, installee):
        lancee, msg = mise_a_jour.verifier(appliquer=False)
        assert not lancee and "disponible" in msg and installee == []

    def test_installeur_falsifie_rien_n_est_installe(self, github, installee):
        github["msi"] = b"pirate"
        lancee, msg = mise_a_jour.verifier()
        assert not lancee and "abandonnée" in msg and installee == []

    def test_sans_reseau(self, installee):
        lancee, msg = mise_a_jour.verifier()            # réseau bloqué par les tests
        assert not lancee and "impossible" in msg


class TestReglages:
    def ecrire(self, d):
        emplacements.config_agent().write_text(json.dumps(d), encoding="utf-8")

    def test_par_defaut(self):
        self.ecrire({})
        assert mise_a_jour.reglages() == (True, mise_a_jour.DEPOT_DEFAUT)

    def test_desactive_et_autre_depot(self):
        self.ecrire({"mises_a_jour_auto": False, "mises_a_jour_depot": "autre/depot"})
        assert mise_a_jour.reglages() == (False, "autre/depot")

    def test_au_demarrage_desactive(self, github, installee):
        self.ecrire({"mises_a_jour_auto": False})
        assert mise_a_jour.au_demarrage(journal=lambda m: None) is False
        assert github["demandes"] == [] and installee == []

    def test_au_demarrage_active(self, github, installee):
        self.ecrire({"mises_a_jour_auto": True})
        assert mise_a_jour.au_demarrage(journal=lambda m: None) is True

    def test_au_demarrage_depuis_le_code(self, github, monkeypatch):
        monkeypatch.setattr(emplacements, "INSTALLEE", False)
        assert mise_a_jour.au_demarrage(journal=lambda m: None) is False


def test_bouton_verifier_maintenant(client, monkeypatch):
    monkeypatch.setattr(emplacements, "INSTALLEE", False)
    r = client.post("/api/mise_a_jour", json={}).get_json()
    assert r["ok"] and not r["redemarrage"] and "git" in r["message"]
    h = client.get("/parametres").get_data(as_text=True)
    assert 'id="pli-version"' in h and "version" in h


def test_numero_de_version_visible_sans_ouvrir_la_section(client):
    import version
    h = client.get("/parametres").get_data(as_text=True)
    assert f'<span id="version-courante">v{version.__version__}</span>' in h
    entete = h.split('id="pli-version"')[1].split("</h3>")[0]
    assert f"v{version.__version__}" in entete


def test_lancer_installation_commande(monkeypatch, tmp_path):
    vu = {}
    monkeypatch.setattr(mise_a_jour.subprocess, "Popen", lambda cmd, **k: vu.update(cmd=cmd, **k))
    mise_a_jour.lancer_installation(tmp_path / "LMAgent-9.9.9.msi")
    script = vu["cmd"][-1]
    assert "Wait-Process" in script and "msiexec" in script and "/passive" in script and "/qn" not in script and "LMAgent-9.9.9.msi" in script
    assert "/l*v" in script and "installation_LMAgent-9.9.9.txt" in script      # journal de l'installeur
    assert (emplacements.dossier("logs")).is_dir()


def test_powershell_jamais_detache(monkeypatch, tmp_path):
    """Sans console (DETACHED_PROCESS), PowerShell se ferme sans rien faire : la mise à jour ne s'installait pas."""
    vu = {}
    monkeypatch.setattr(mise_a_jour.subprocess, "Popen", lambda cmd, **k: vu.update(k))
    mise_a_jour.lancer_installation(tmp_path / "x.msi")
    flags = vu["creationflags"]
    assert not flags & getattr(mise_a_jour.subprocess, "DETACHED_PROCESS", 0x8)
    assert flags & getattr(mise_a_jour.subprocess, "CREATE_NO_WINDOW", 0x08000000)


def test_sans_droit_de_sortir_du_job(monkeypatch, tmp_path):
    essais = []

    def popen(cmd, creationflags=0, **k):
        essais.append(creationflags)
        if creationflags & mise_a_jour.subprocess.CREATE_BREAKAWAY_FROM_JOB:
            raise PermissionError("accès refusé")
    monkeypatch.setattr(mise_a_jour.subprocess, "Popen", popen)
    mise_a_jour.lancer_installation(tmp_path / "x.msi")
    assert len(essais) == 2 and not essais[1] & mise_a_jour.subprocess.CREATE_BREAKAWAY_FROM_JOB


def test_chemins_avec_apostrophe(tmp_path):
    cmd = mise_a_jour.commande_installation(tmp_path / "l'appli" / "LMAgent-1.0.0.msi", pid=42,
                                            exe=r"C:\Users\d'Artagnan\LMAgent.exe")
    script = cmd[-1]
    assert "Wait-Process -Id 42" in script
    assert "l''appli" in script and "'C:\\Users\\d''Artagnan\\LMAgent.exe'" in script


def test_anciens_journaux_d_installation_supprimes(tmp_path):
    """~840 Ko par installation, jamais effacés : seuls les 2 plus récents restent, plus celui à venir."""
    import os
    logs = emplacements.dossier("logs")
    logs.mkdir(parents=True, exist_ok=True)
    for i in range(5):
        f = logs / f"installation_LMAgent-1.0.{i}.txt"
        f.write_text("x")
        os.utime(f, (1000 + i, 1000 + i))
    (logs / "2026-12-03.log").write_text("journal du jour")
    mise_a_jour.commande_installation(tmp_path / "LMAgent-1.0.9.msi", pid=42)
    assert sorted(f.name for f in logs.glob("installation_*.txt")) == ["installation_LMAgent-1.0.3.txt",
                                                                        "installation_LMAgent-1.0.4.txt"]
    assert (logs / "2026-12-03.log").exists()          # les autres journaux ne sont pas touchés


def test_telechargement_dans_un_dossier_vide_a_chaque_fois(github):
    vieux = emplacements.dossier("mises_a_jour") / "ancien.msi"
    vieux.parent.mkdir(parents=True, exist_ok=True)
    vieux.write_bytes(b"x")
    msi = mise_a_jour.preparer(mise_a_jour.derniere_version("x/y"))
    assert msi.parent == emplacements.dossier("mises_a_jour") and not vieux.exists()


# --- nouvelle version annoncée dans les pages (rien n'est installé) ---------------------------------------------
@pytest.fixture
def dispo(monkeypatch):
    d = {"verifie": None, "disponible": False, "version": "", "msi": "", "page": "", "nouveautes": 0, "branche": "",
         "erreur": ""}
    monkeypatch.setattr(mise_a_jour, "DISPONIBLE", d)
    return d


@pytest.mark.parametrize("tag, attendu", [("v9.9.9", True), ("v0.0.1", False)])
def test_annonce_version_installee(github, dispo, monkeypatch, tag, attendu):
    monkeypatch.setattr(emplacements, "INSTALLEE", True)
    monkeypatch.setattr(mise_a_jour, "lancer_installation", lambda msi: pytest.fail("rien ne doit s'installer"))
    github["tag"] = tag
    d = mise_a_jour.rafraichir()
    assert d["disponible"] is attendu and d["version"] == tag[1:] and d["msi"].endswith(".msi") and d["verifie"]


def test_annonce_github_injoignable(dispo, monkeypatch):
    monkeypatch.setattr(emplacements, "INSTALLEE", True)

    def coupe(depot):
        raise OSError("hors ligne")
    monkeypatch.setattr(mise_a_jour, "derniere_version", coupe)
    d = mise_a_jour.rafraichir()
    assert d["disponible"] is False and "hors ligne" in d["erreur"]


@pytest.mark.parametrize("reponses, attendu", [
    ([(0, "main"), (0, ""), (0, "3")], (3, "main")),
    ([(0, "main"), (0, ""), (0, "0")], (0, "main")),
    ([(0, "main"), (1, "réseau coupé")], (0, "main")),
    ([(1, "pas un dépôt git")], (0, "")),
])
def test_nouveautes_depuis_le_code(monkeypatch, dispo, reponses, attendu):
    import maj_code
    restantes = list(reponses)
    monkeypatch.setattr(maj_code, "_git", lambda *a, **k: restantes.pop(0))
    monkeypatch.setattr(emplacements, "INSTALLEE", False)
    d = mise_a_jour.rafraichir()
    assert (d["nouveautes"], d["branche"]) == attendu and d["disponible"] is (attendu[0] > 0) and not restantes


def test_annoncer_en_arriere_plan(monkeypatch, dispo):
    fils, vus = [], []
    monkeypatch.setattr("threading.Thread", lambda target, daemon: type("F", (), {"start": lambda s: fils.append(target)})())
    monkeypatch.setattr(mise_a_jour, "rafraichir", lambda: vus.append(1))

    class Fin(Exception):
        pass

    def dormir(s):
        assert s == mise_a_jour.INTERVALLE_H * 3600
        raise Fin
    monkeypatch.setattr("time.sleep", dormir)
    mise_a_jour.annoncer()
    with pytest.raises(Fin):
        fils[0]()
    assert vus == [1]


def test_etat_lu_par_les_pages(client, dispo):
    dispo.update(verifie="2026-11-28T18:00:00", disponible=True, version="9.9.9", msi="https://exemple/LMAgent.msi")
    e = client.get("/api/mise_a_jour/etat").get_json()
    assert e["disponible"] and e["version"] == "9.9.9" and e["actuelle"] == mise_a_jour.__version__
    assert 'id="maj-dispo"' in client.get("/parametres").get_data(as_text=True)
