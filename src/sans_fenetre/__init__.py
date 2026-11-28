"""Pas de fenêtre de terminal qui clignote pour les commandes lancées en arrière-plan.

Une routine lancée par l'interface (ou par le Planificateur) tourne sans console : chaque commande qu'elle lance
(tasklist, powershell, lms, schtasks, passage suivant d'une boucle…) ouvrirait alors sa propre fenêtre de terminal,
le temps d'un éclair. `activer()` ajoute CREATE_NO_WINDOW à toutes ces commandes, tant que le processus n'a pas
de console à leur prêter. Sans effet sur les applications à fenêtre (Outlook, LM Studio) ni hors de Windows.
"""
import subprocess

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
CREATE_NEW_CONSOLE = getattr(subprocess, "CREATE_NEW_CONSOLE", 0x00000010)
DETACHED_PROCESS = getattr(subprocess, "DETACHED_PROCESS", 0x00000008)
_ORIGINAL = _VRAI = subprocess.Popen.__init__

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sans_fenetre.nom
from .a_une_console import a_une_console  # noqa: E402,F401
from .drapeaux import drapeaux  # noqa: E402,F401
from ._init import _init  # noqa: E402,F401
from .activer import activer  # noqa: E402,F401
from .desactiver import desactiver  # noqa: E402,F401
