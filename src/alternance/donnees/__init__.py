"""Emplacement des données personnelles : alternance/donnees/ (non versionné, sauf les modèles *.example.*).

Avant, ces fichiers étaient directement dans alternance/. Au premier lancement, ils sont déplacés
tout seuls dans alternance/donnees/ (sur chaque PC), et le chemin du tableau est corrigé dans la config.
Un fichier ouvert (le tableau dans Excel…) est laissé en place : il sera déplacé au lancement suivant.

Variable d'environnement LMAGENT_DONNEES : utilise un autre dossier de données (les tests s'en servent
pour ne jamais toucher aux vraies données) ; dans ce cas, aucun rangement n'est fait. Même chose pour la
version installée : ses données sont dans %APPDATA%/LMAgent/donnees (voir emplacements.py).
"""
import os
from pathlib import Path
import emplacements  # noqa: E402  (racine du projet sur le chemin : voir commun.py)


ALTERNANCE = Path(__file__).resolve().parents[3] / "alternance"   # dossier alternance/ du projet (données, modèles)
AUTRE = os.environ.get("LMAGENT_DONNEES") or (None if emplacements.DEPUIS_LE_CODE else str(emplacements.donnees()))
DONNEES = Path(AUTRE) if AUTRE else emplacements.donnees()

PERSONNELS = ["config_alternance.json", "profil.md", "interdits.md", "reponses_lba.json",
              "entreprises_refusees.csv", "suivi_alternance.xlsx"]


A_CREER = {"config_alternance.json": "config_alternance.example.json", "profil.md": "profil.example.md",
           "interdits.md": "interdits.example.md"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par donnees.nom
from .ranger import ranger  # noqa: E402,F401
from .initialiser import initialiser  # noqa: E402,F401
from ._corriger_chemin_tableau import _corriger_chemin_tableau  # noqa: E402,F401
from .chemin import chemin  # noqa: E402,F401
