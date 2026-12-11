"""Annonce de la fin d'une routine : état léger lu par toutes les pages (routines.resume, /api/routine/resume) et
notification du navigateur quand la page Routines n'est pas affichée (web/static/app.js, exécuté avec Node.js)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import routines

APP_JS = Path(__file__).resolve().parent.parent / "web" / "static" / "app.js"


class FauxProc:
    def __init__(self, code=None):
        self.returncode = code

    def poll(self):
        return self.returncode


@pytest.fixture
def routine(monkeypatch):
    monkeypatch.setitem(routines.ROUTINE, "nom", "Recherche")
    monkeypatch.setitem(routines.ROUTINE, "annulee", False)    # un autre test peut l'avoir laissée à vrai
    monkeypatch.setitem(routines.ROUTINE, "debut", None)
    monkeypatch.setattr(routines, "externe", lambda: None)
    return routines.ROUTINE


class TestResume:
    def test_sans_routine(self, monkeypatch):
        monkeypatch.setitem(routines.ROUTINE, "proc", None)
        monkeypatch.setattr(routines, "externe", lambda: None)
        r = routines.resume()
        assert r["en_cours"] is False and r["code"] is None and r["notifier"] is True

    def test_en_cours_puis_finie(self, routine, monkeypatch):
        monkeypatch.setitem(routine, "proc", FauxProc())
        assert routines.resume()["en_cours"] is True
        monkeypatch.setitem(routine, "proc", FauxProc(1))
        r = routines.resume()
        assert r.pop("numero") == routine.get("numero") and r.pop("lancement") == ""
        assert r == {"en_cours": False, "nom": "Recherche", "code": 1, "annulee": False, "notifier": True}

    def test_lancement_heure_de_debut(self, routine, monkeypatch):
        from datetime import datetime
        monkeypatch.setitem(routine, "proc", FauxProc())
        monkeypatch.setitem(routine, "debut", datetime(2026, 12, 3, 9, 5, 7))
        assert routines.resume()["lancement"] == "2026-12-03T09:05:07"
        monkeypatch.setattr(routines, "externe", lambda: {"routine": "relances", "debut": "2026-12-03T08:00:00"})
        assert routines.resume()["lancement"] == "2026-12-03T08:00:00"

    def test_programmee_et_reglage_coupe(self, monkeypatch, cfg):
        monkeypatch.setattr(routines, "externe", lambda: {"routine": "relances"})
        cfg.setdefault("interface", {})["notifier_fin_routine"] = False
        r = routines.resume()
        assert r["en_cours"] is True and r["nom"] == "Relances (programmée)" and r["notifier"] is False

    def test_point_d_entree(self, client, routine, monkeypatch):
        monkeypatch.setitem(routine, "proc", FauxProc(0))
        rep = client.get("/api/routine/resume")
        assert rep.status_code == 200 and rep.headers["Cache-Control"] == "no-store"
        assert rep.get_json()["code"] == 0 and "sortie" not in rep.get_json()


# --- app.js (Node.js) ------------------------------------------------------------------------------------
SCRIPT = r"""
const vm = require("vm"), fs = require("fs");
const cas = JSON.parse(process.argv[1]);
const fenetres = [], messages = [];
const etats = cas.etats.slice();
const memoire = cas.vue ? { "lmagent-routine-en-cours": cas.vue } : {};
const document = { hidden: cas.cache, hasFocus: () => cas.focus, addEventListener() {}, querySelector: () => ({ content: "jeton", close() {} }),querySelectorAll: () => [], getElementById: () => ({ classList: { add() {}, remove() {} }, style: {} }) };
const bac = { document, location: { pathname: cas.page, search: "" }, console, fenetres, messages, JSON,
  URLSearchParams, history: { replaceState() {} }, localStorage: { getItem: () => null, setItem() {} },
  sessionStorage: { getItem: (k) => memoire[k] ?? null, setItem: (k, v) => { memoire[k] = v; }, removeItem: (k) => { delete memoire[k]; } },
  window: { addEventListener() {}, focus() {} },
  setTimeout: (f) => { if (etats.length) bac.suivant = f; }, clearTimeout() {},
  fetch: async () => ({ ok: true, json: async () => etats.shift() }) };
vm.createContext(bac);
vm.runInContext(fs.readFileSync(cas.app, "utf-8"), bac);
vm.runInContext("annoncer = (t, e) => messages.push(t); fenetre = (q) => { fenetres.push(q); return Promise.resolve(false); };", bac);
(async () => {
  bac.suivant = bac.suivreFinRoutine;
  while (bac.suivant) { const f = bac.suivant; bac.suivant = null; await f(); }
  console.log(JSON.stringify({ fenetres, messages }));
})();
"""


def simuler(etats, cache=True, page="/suivi", focus=True, vue=None):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js non installé")
    cas = {"etats": etats, "cache": cache, "page": page, "focus": focus, "vue": vue, "app": str(APP_JS)}
    r = subprocess.run([node, "-e", SCRIPT, json.dumps(cas)], capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


EN_COURS = {"en_cours": True, "nom": "Recherche", "code": None, "annulee": False, "notifier": True}
FINIE = {"en_cours": False, "nom": "Recherche", "code": 0, "annulee": False, "notifier": True}
FIN = {"fenetres": [], "messages": ["Routine terminée : Recherche"]}


class TestAnnonceDansLaPage:
    """La notification Windows vient de l'interface (TestNotificationWindows) ; la page met un message en bas."""
    def test_message_en_bas_de_page_sans_fenetre(self):
        assert simuler([EN_COURS, EN_COURS, FINIE]) == FIN
        assert simuler([EN_COURS, FINIE], cache=False) == FIN

    def test_une_seule_fois_et_rien_sans_routine_vue(self):
        assert simuler([FINIE, FINIE])["messages"] == []                  # déjà finie à l'ouverture de la page
        assert simuler([EN_COURS, FINIE, FINIE])["messages"] == ["Routine terminée : Recherche"]

    def test_erreur_annulee_programmee(self):
        assert simuler([EN_COURS, {**FINIE, "code": 2}])["messages"] == ["Routine terminée avec une erreur : Recherche"]
        assert simuler([EN_COURS, {**FINIE, "code": None, "annulee": True}])["messages"] == ["Routine annulée : Recherche"]
        prog = {**EN_COURS, "nom": "Relances (programmée)"}
        assert simuler([prog, {**FINIE, "code": 1, "nom": "Ancienne"}])["messages"] == ["Routine terminée : Relances (programmée)"]

    def test_rien_sur_la_page_routines(self):
        assert simuler([EN_COURS, FINIE], page="/routines") == {"fenetres": [], "messages": []}

    def test_suivante_de_la_file_qui_demarre_aussitot(self):
        premiere = {**EN_COURS, "numero": 1}
        suivante = {**EN_COURS, "nom": "Relances", "numero": 2, "code": 1}
        assert simuler([premiere, suivante, {**suivante, "en_cours": False, "code": 0}])["messages"] ==             ["Routine terminée : Recherche (« Relances » démarre)", "Routine terminée : Relances"]
        assert simuler([premiere, premiere])["messages"] == []

    def test_fin_annoncee_apres_un_changement_de_page(self):
        assert simuler([FINIE], vue="Recherche")["messages"] == ["Routine terminée : Recherche"]
        assert simuler([FINIE])["messages"] == []


class TestNotificationWindows:
    """routines.annoncer_fin (fil de la file d'attente) : notification par l'icône près de l'horloge."""
    @pytest.fixture
    def suite(self, monkeypatch):
        import icone_tache
        etats, envoyees = [], []
        monkeypatch.setattr(routines, "VUE", {"routine": None})
        monkeypatch.setattr(routines, "resume", lambda: etats.pop(0))
        monkeypatch.setattr(icone_tache, "notifier", lambda titre, texte: envoyees.append((titre, texte)))
        def jouer(*liste):
            etats.extend({"lancement": "", **e} for e in liste)
            return [routines.annoncer_fin() for _ in liste], envoyees
        return jouer

    def test_fin_notifiee_une_fois(self, suite):
        textes, envoyees = suite(EN_COURS, EN_COURS, FINIE, FINIE)
        assert textes == [None, None, "Routine terminée : Recherche", None]
        assert envoyees == [("LMAgent", "Routine terminée : Recherche")]

    def test_fin_remet_les_lettres_a_relire(self, suite, monkeypatch):
        """Nouveaux brouillons de la routine : la page À postuler les relit tout de suite (pas l'ancien cache)."""
        import lettres
        monkeypatch.setitem(lettres.CACHE, "quand", 10 ** 12)
        suite(EN_COURS)
        assert lettres.CACHE["quand"] == 10 ** 12
        suite(FINIE)
        assert lettres.CACHE["quand"] == 0

    def test_erreur_annulee_programmee_suivante(self, suite):
        assert suite(EN_COURS, {**FINIE, "code": 2})[0][1] == "Routine terminée avec une erreur : Recherche"
        assert suite(EN_COURS, {**FINIE, "code": None, "annulee": True})[0][1] == "Routine annulée : Recherche"
        prog = {**EN_COURS, "nom": "Relances (programmée)", "lancement": "123"}
        assert suite(prog, {**FINIE, "code": 1, "nom": "Ancienne"})[0][1] == "Routine terminée : Relances (programmée)"
        a, b = {**EN_COURS, "lancement": "09:00"}, {**EN_COURS, "nom": "Relances", "lancement": "09:20"}
        assert suite(a, b)[0][1] == "Routine terminée : Recherche (« Relances » démarre)"

    def test_probleme_de_messagerie_annonce(self, suite):
        texte = suite(EN_COURS, {**FINIE, "code": 3})[0][1]
        assert texte.startswith("Routine arrêtée : problème de messagerie détecté")

    def test_reglage_coupe_rien_envoye(self, suite):
        textes, envoyees = suite(EN_COURS, {**FINIE, "notifier": False})
        assert textes[1] == "Routine terminée : Recherche" and envoyees == []


def test_notifier_par_l_icone(monkeypatch):
    import icone_tache
    vues = []
    class Icone:
        def notify(self, texte, titre): vues.append((titre, texte))
    monkeypatch.setitem(icone_tache.ICONE, "objet", None)
    assert icone_tache.notifier("LMAgent", "x") is False                 # pas d'icône (pystray absent)
    monkeypatch.setitem(icone_tache.ICONE, "objet", Icone())
    assert icone_tache.notifier("LMAgent", "Routine terminée : Recherche") is True
    assert vues == [("LMAgent", "Routine terminée : Recherche")]


def test_plus_aucune_fenetre_du_navigateur():
    """Ni confirm(), alert(), prompt(), ni notification du navigateur dans les pages : des fenêtres de l'appli."""
    import re
    racine = APP_JS.parent.parent
    for f in list((racine / "static").glob("*.js")) + list((racine / "templates").glob("*.html")):
        code = re.sub(r"//[^\n]*", "", f.read_text(encoding="utf-8"))
        assert not re.search(r"(?<![\w.])(confirm|alert|prompt)\(|Notification", code), f.name
