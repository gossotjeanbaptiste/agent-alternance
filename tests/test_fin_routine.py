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
        assert r == {"en_cours": False, "nom": "Recherche", "code": 1, "annulee": False, "notifier": True}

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
const notes = [], messages = [];
const etats = cas.etats.slice();
const document = { hidden: cas.cache, addEventListener() {}, querySelector: () => ({ content: "jeton" }),querySelectorAll: () => [], getElementById: () => ({ classList: { add() {}, remove() {} }, style: {} }) };
function Notification(titre, o) { notes.push(o.body); }
Notification.permission = cas.permission;
const bac = { document, location: { pathname: cas.page, search: "" }, Notification, console, notes, messages, JSON,
  URLSearchParams, history: { replaceState() {} }, localStorage: { getItem: () => null, setItem() {} },
  window: { addEventListener() {}, focus() {} },
  setTimeout: (f) => { if (etats.length) bac.suivant = f; }, clearTimeout() {},
  fetch: async () => ({ ok: true, json: async () => etats.shift() }) };
bac.window.Notification = Notification;
vm.createContext(bac);
vm.runInContext(fs.readFileSync(cas.app, "utf-8"), bac);
vm.runInContext("annoncer = (t, e) => messages.push(t);", bac);
(async () => {
  bac.suivant = bac.suivreFinRoutine;
  while (bac.suivant) { const f = bac.suivant; bac.suivant = null; await f(); }
  console.log(JSON.stringify({ notes, messages }));
})();
"""


def simuler(etats, cache=True, page="/suivi", permission="granted"):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js non installé")
    cas = {"etats": etats, "cache": cache, "page": page, "permission": permission, "app": str(APP_JS)}
    r = subprocess.run([node, "-e", SCRIPT, json.dumps(cas)], capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


EN_COURS = {"en_cours": True, "nom": "Recherche", "code": None, "annulee": False, "notifier": True}
FINIE = {"en_cours": False, "nom": "Recherche", "code": 0, "annulee": False, "notifier": True}


class TestAnnonce:
    def test_onglet_cache_notification(self):
        assert simuler([EN_COURS, EN_COURS, FINIE]) == {"notes": ["Routine terminée : Recherche"], "messages": []}

    def test_une_seule_fois_et_rien_sans_routine_vue(self):
        assert simuler([FINIE, FINIE])["notes"] == []                     # déjà finie à l'ouverture de la page
        assert simuler([EN_COURS, FINIE, FINIE])["notes"] == ["Routine terminée : Recherche"]

    def test_erreur_annulee_programmee(self):
        assert simuler([EN_COURS, {**FINIE, "code": 2}])["notes"] == ["Routine terminée avec une erreur : Recherche"]
        assert simuler([EN_COURS, {**FINIE, "code": None, "annulee": True}])["notes"] == ["Routine annulée : Recherche"]
        prog = {**EN_COURS, "nom": "Relances (programmée)"}
        assert simuler([prog, {**FINIE, "code": 1, "nom": "Ancienne"}])["notes"] == ["Routine terminée : Relances (programmée)"]

    def test_page_affichee_message_dans_la_page(self):
        assert simuler([EN_COURS, FINIE], cache=False) == {"notes": [], "messages": ["Routine terminée : Recherche"]}
        assert simuler([EN_COURS, FINIE], cache=False, page="/routines") == {"notes": [], "messages": []}

    def test_sans_autorisation_ou_reglage_coupe(self):
        assert simuler([EN_COURS, FINIE], permission="default")["notes"] == []
        assert simuler([EN_COURS, {**FINIE, "notifier": False}])["notes"] == []
