"""Point d'entrée unique de LMAgent (c'est lui qui devient LMAgent.exe dans la version installée).

    python src                                  interface web (http://127.0.0.1:8765)
    python src --routine relances|recherche|tout|mails|reponses [--essai] [--fois N] [--depuis AAAA-MM-JJ]
    python src --postuler [--reponses]          assistant de candidature par formulaire
    python src --maj-tableau [--voir]           mise à jour interactive du tableau
    python src --agent [--task "…" | --tache nom]   agent en chat / tâche automatique

python lmagent.py (le lanceur de 3 lignes gardé à la racine du projet) fait la même chose : c'est lui que lancent les
tâches planifiées et les raccourcis. Les anciens scripts marchent toujours (python src/web/app, src/alternance/relances.py…).
"""
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]   # racine du projet (lmagent.py, le lanceur) ; ici src/lmagent/
ICI = Path(getattr(sys, "_MEIPASS", RACINE))
for p in (ICI / "src" / "alternance", ICI / "src" / "web", ICI / "src"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

ROUTINES = ("relances", "recherche", "tout", "mails", "reponses")   # mails : mails reçus seulement
INTERACTIFS = ("--postuler", "--maj-tableau", "--agent")   # posent des questions au clavier

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par lmagent.nom
from .sans_console import sans_console  # noqa: E402,F401
from .sortie_vers_fichier import sortie_vers_fichier  # noqa: E402,F401
from .ouvrir_console import ouvrir_console  # noqa: E402,F401
from .sortie_utf8 import sortie_utf8  # noqa: E402,F401
from .preparer_sortie import preparer_sortie  # noqa: E402,F401
from .commande_soi import commande_soi  # noqa: E402,F401
from ._valeur import _valeur  # noqa: E402,F401
from ._fichier_de_sortie import _fichier_de_sortie  # noqa: E402,F401
from ._garder_eveille import _garder_eveille  # noqa: E402,F401
from .routine import routine  # noqa: E402,F401
from ._routine import _routine  # noqa: E402,F401
from .script import script  # noqa: E402,F401
from .agent import agent  # noqa: E402,F401
from .interface import interface  # noqa: E402,F401
from .main import main  # noqa: E402,F401
