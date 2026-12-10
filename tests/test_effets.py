"""Effets de l'interface (web/static/effets.js, exécuté avec Node.js s'il est installé) : lecture et écriture des
chiffres qui défilent — le texte final doit rester exactement celui du serveur."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

EFFETS_JS = Path(__file__).resolve().parent.parent / "web" / "static" / "effets.js"
ONGLET_JS = EFFETS_JS.parent.parent / "templates" / "_onglet.js"   # écrit en ligne dans base.html


def node(expression, fichier=EFFETS_JS):
    n = shutil.which("node")
    if not n:
        pytest.skip("Node.js non installé")
    script = f"const e = require({json.dumps(str(fichier))}); console.log(JSON.stringify({expression}));"
    r = subprocess.run([n, "-e", script], capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


@pytest.mark.parametrize("texte, n, dec", [("12", 12, 0), ("3,5", 3.5, 1), ("32 %", 32, 0), (" 2.25 ", 2.25, 2)])
def test_lire_chiffre(texte, n, dec):
    c = node(f"e.lireChiffre({json.dumps(texte)})")
    assert (c["n"], c["dec"]) == (n, dec)


@pytest.mark.parametrize("texte", ["12", "3,5", "32 %", "2.25"])
def test_valeur_finale_identique(texte):
    """À la fin du défilement, le chiffre écrit est le texte de départ (virgule, %, décimales compris)."""
    assert node(f"(c => e.ecrireChiffre(c, c.n))(e.lireChiffre({json.dumps(texte)}))") == texte


@pytest.mark.parametrize("texte", ["", "—", "12 sur 40", "a1b2"])
def test_pas_un_chiffre_seul(texte):
    assert node(f"e.lireChiffre({json.dumps(texte)})") is None


def test_debut_a_zero():
    assert node("e.ecrireChiffre(e.lireChiffre('3,5 %'), 0)") == "0,0 %"


def test_meme_liste_de_blocs_animes_dans_le_css_et_le_js():
    """effets.js numérote (--i) les blocs que style.css fait entrer en cascade : les deux listes doivent être identiques."""
    js = EFFETS_JS.read_text(encoding="utf-8").split("const ANIMES = ")[1].split(";")[0].strip('"')
    css = (EFFETS_JS.parent / "style.css").read_text(encoding="utf-8")
    bloc = css.split("@keyframes apparait { from { opacity: 0; } }")[1].split(" {\n  animation: entree-carte")[0]
    assert " ".join(bloc.split()) == " ".join(js.split())


@pytest.mark.parametrize("lien, clic, attendu", [
    ({"pathname": "/postuler"}, {}, True),                                   # autre page de l'interface
    ({"pathname": "/suivi", "search": ""}, {}, False),                       # ancre de la même page
    ({"pathname": "/suivi", "search": "?frais=1"}, {}, True),
    ({"pathname": "/postuler", "target": "_blank"}, {}, False),              # nouvel onglet
    ({"pathname": "/postuler", "download": True}, {}, False),
    ({"pathname": "/api/a_trouver/export"}, {}, False),
    ({"pathname": "/postuler", "origin": "https://www.google.com"}, {}, False),
    ({"pathname": "/postuler"}, {"ctrlKey": True}, False),
    ({"pathname": "/postuler"}, {"button": 1}, False),
])
def test_barre_de_progression_seulement_vers_une_page_de_l_interface(lien, clic, attendu):
    a = {"origin": "http://127.0.0.1:8765", "search": "", "target": "", **lien}
    expr = (f"(() => {{ globalThis.location = {{origin: 'http://127.0.0.1:8765', pathname: '/suivi', search: ''}};"
            f" const a = {json.dumps(a)}; a.hasAttribute = n => !!a[n];"
            f" return e.lienInterne({json.dumps(clic)}, a); }})()")
    assert node(expr) is attendu


def test_depart_de_l_encadre_de_l_onglet():
    """L'encadré part de la place de l'ancien onglet (décalage, largeur relative) ; rien s'il est déjà au bon endroit."""
    assert node("e.departOnglet({x: 200, w: 120}, {x: 330, w: 60})", ONGLET_JS) == "translateX(-130.0px) scaleX(2.000)"
    assert node("e.departOnglet({x: 330, w: 60}, {x: 330, w: 60})", ONGLET_JS) is None
    assert node("e.departOnglet(null, {x: 330, w: 60})", ONGLET_JS) is None
    assert node("e.departOnglet({x: 1, w: 0}, {x: 330, w: 60})", ONGLET_JS) is None


def test_glissement_de_l_onglet_ecrit_en_ligne_sans_bloquer_l_affichage(client):
    """Le code du glissement est écrit dans la page juste après le menu (exécuté avant le premier affichage, rien à
    télécharger), tel quel depuis _onglet.js ; rien ne bloque l'affichage (aucun blocking="render")."""
    h = client.get("/").get_data(as_text=True)
    assert "blocking=" not in h and "menu-pret" not in h and "/static/onglet.js" not in h
    script = h.split("</nav>")[1].split("<main")[0]
    assert "function glisserOnglet()" in script and "<script src" not in script
    assert ONGLET_JS.read_text(encoding="utf-8").strip() in script


ACTIONS_JS = EFFETS_JS.parent / "actions.js"
ESSAI_CLICS = """
const vm = require("vm"), fs = require("fs");
let ecouteur, maintenant = 1000000;
const ctx = { document: { addEventListener: (t, f) => { ecouteur = f; } }, Date: { now: () => maintenant } };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], "utf-8"), ctx);
const cliquer = (n, b, fenetreFermee = false) => ecouteur({ target: { isConnected: n.relie,
  closest: s => s === "button" ? b : (fenetreFermee && s.startsWith("dialog") ? {} : null) } });
const carte = { nom: "carte" }, oui = { nom: "oui" };
const r = {};
r.sansClic = vm.runInContext("boutonDeLAction()", ctx);
cliquer({ relie: true }, carte); maintenant += 200;
r.apresClic = (vm.runInContext("boutonDeLAction()", ctx) || {}).nom;
maintenant += 5000;
r.minuterie = vm.runInContext("boutonDeLAction()", ctx);
cliquer({ relie: false }, oui); maintenant += 100;   // « Oui » d'une fenêtre déjà retirée de la page
r.apresFenetre = (vm.runInContext("boutonDeLAction()", ctx) || {}).nom;
maintenant += 5000; cliquer({ relie: true }, carte); maintenant += 300;
cliquer({ relie: true }, oui, true); maintenant += 100;   // « Oui » d'une fenêtre fermée encore là le temps de sa sortie
r.fenetreQuiSort = (vm.runInContext("boutonDeLAction()", ctx) || {}).nom;
console.log(JSON.stringify(r));
"""


def test_bouton_de_l_action_seulement_juste_apres_un_clic():
    # un poster() parti sans clic (minuterie, dépôt de fichier) ne marque aucun bouton « en cours » ;
    # après une fenêtre Oui / Non refermée, c'est le bouton de la carte cliqué avant qui travaille
    n = shutil.which("node")
    if not n:
        pytest.skip("Node.js non installé")
    r = subprocess.run([n, "-e", ESSAI_CLICS, str(ACTIONS_JS)], capture_output=True, text=True, encoding="utf-8",
                       timeout=30)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == {"sansClic": None, "apresClic": "carte", "minuterie": None, "apresFenetre": "carte",
                                     "fenetreQuiSort": "carte"}


def test_etapes_trace_un_seul_balayage_qui_ralentit():
    # deux parts (60 puis 40, trait de 59,2 et 39,2 : écart de 0,8) : la 2e commence quand la place de la 1re finit,
    # le dernier trait finit à 500 ms pile (tour = 99,2 : l'écart final ne prend pas de temps) et le tour ralentit à la fin
    a = node("e.etapesTrace(0, 59.2, 60, 500, 99.2)")
    b = node("e.etapesTrace(60, 39.2, 99.2, 500, 99.2)")
    assert a["delai"] == 0 and abs(a["delai"] + a["duree"] - b["delai"]) < 1e-6 and abs(b["delai"] + b["duree"] - 500) < 1e-6
    assert a["duree"] < b["duree"]                            # 60 % du tour plus vite que les 40 % restants
    assert a["images"][0]["strokeDashoffset"] == "59.7px" and a["images"][-1]["strokeDashoffset"] == "0px"
    valeurs = [float(i["strokeDashoffset"][:-2]) for i in b["images"]]
    assert valeurs == sorted(valeurs, reverse=True)           # le trait ne fait que s'allonger


FILTRES_JS = EFFETS_JS.parent / "filtres.js"


def test_basculer_sans_animation_cache_et_montre_tout_de_suite():
    # navigateur sans animate (ou mouvement réduit) : la carte est cachée / montrée tout de suite, et comptée comme telle
    expr = """(() => {
      const cl = new Set(), el = { style: { display: "" }, classList: { contains: c => cl.has(c),
        toggle: (c, oui) => oui ? cl.add(c) : cl.delete(c), remove: c => cl.delete(c) } };
      const r = [];
      e.basculer(el, false); r.push(el.style.display, e.estCachee(el));
      e.basculer(el, true); r.push(el.style.display, e.estCachee(el), el.style.animation);
      return r;
    })()"""
    assert node(expr, FILTRES_JS) == ["none", True, "", False, "none"]
