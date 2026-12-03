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
const notes = [], messages = [], etiquettes = [];
const etats = cas.etats.slice();
const memoire = cas.vue ? { "lmagent-routine-en-cours": cas.vue } : {};
const document = { hidden: cas.cache, hasFocus: () => cas.focus, addEventListener() {}, querySelector: () => ({ content: "jeton" }),querySelectorAll: () => [], getElementById: () => ({ classList: { add() {}, remove() {} }, style: {} }) };
function Notification(titre, o) { notes.push(o.body); etiquettes.push(o.tag); }
Notification.permission = cas.permission;
const bac = { document, location: { pathname: cas.page, search: "" }, Notification, console, notes, messages, JSON,
  URLSearchParams, history: { replaceState() {} }, localStorage: { getItem: () => null, setItem() {} },
  sessionStorage: { getItem: (k) => memoire[k] ?? null, setItem: (k, v) => { memoire[k] = v; }, removeItem: (k) => { delete memoire[k]; } },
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
  console.log(JSON.stringify(cas.etiquettes ? { notes, etiquettes } : { notes, messages }));
})();
"""


def simuler(etats, cache=True, page="/suivi", permission="granted", focus=True, vue=None, etiquettes=False):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js non installé")
    cas = {"etats": etats, "cache": cache, "page": page, "permission": permission, "focus": focus, "vue": vue,
           "etiquettes": etiquettes, "app": str(APP_JS)}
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

    def test_sans_autorisation_ou_reglage_coupe_message_garde_dans_la_page(self):
        attendu = {"notes": [], "messages": ["Routine terminée : Recherche"]}
        assert simuler([EN_COURS, FINIE], permission="default") == attendu
        assert simuler([EN_COURS, {**FINIE, "notifier": False}]) == attendu

    def test_fenetre_visible_mais_pas_au_premier_plan_notification(self):
        """Onglet affiché mais une autre fenêtre devant (VS Code, Gmail…) : la page n'est pas regardée."""
        assert simuler([EN_COURS, FINIE], cache=False, focus=False) == {"notes": ["Routine terminée : Recherche"], "messages": []}
        assert simuler([EN_COURS, FINIE], cache=False, focus=False, page="/routines")["notes"] == ["Routine terminée : Recherche"]

    def test_suivante_de_la_file_qui_demarre_aussitot(self):
        """La routine en attente démarre avant que la page voie « aucune routine » : la fin de la première est annoncée."""
        premiere = {**EN_COURS, "numero": 1}
        suivante = {**EN_COURS, "nom": "Relances", "numero": 2, "code": 1}
        assert simuler([premiere, suivante, {**suivante, "en_cours": False, "code": 0}])["notes"] == \
            ["Routine terminée : Recherche (« Relances » démarre)", "Routine terminée : Relances"]
        assert simuler([premiere, premiere])["notes"] == []                     # même lancement : rien

    def test_etiquette_propre_a_chaque_lancement(self):
        """Une étiquette commune remplaçait en silence la notification restée dans le centre de notifications de Windows."""
        a = {**EN_COURS, "numero": 1, "lancement": "2026-12-03T09:00:00"}
        b = {**EN_COURS, "nom": "Relances", "numero": 2, "lancement": "2026-12-03T09:20:00"}
        r = simuler([a, b, {**b, "en_cours": False, "code": 0}], etiquettes=True)
        assert r["etiquettes"] == ["lmagent-fin-routine-2026-12-03T09:00:00", "lmagent-fin-routine-2026-12-03T09:20:00"]
        prog = {**EN_COURS, "nom": "Relances (programmée)"}      # sans heure de début : le nom
        assert simuler([prog, FINIE], etiquettes=True)["etiquettes"] == ["lmagent-fin-routine-Relances (programmée)"]

    def test_fin_annoncee_apres_un_changement_de_page(self):
        """Routine vue en cours sur la page précédente (retenue pour l'onglet), finie pendant le chargement de celle-ci."""
        assert simuler([FINIE], vue="Recherche")["notes"] == ["Routine terminée : Recherche"]
        assert simuler([FINIE])["notes"] == []
