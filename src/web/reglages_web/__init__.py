"""Page Paramètres, partie « Tous les réglages » : affichage et enregistrement des réglages décrits
dans src/alternance/reglages.py (config_alternance.json et config.json).

Les routines relisent la config à chaque lancement : un changement compte dès la prochaine routine.
L'interface met à jour sa copie en mémoire ; quelques listes lues au démarrage (adresses, sites)
ne comptent pour l'interface qu'après l'avoir relancée.
"""
import chemins  # noqa: F401
import commun
import emplacements


FICHIERS = {"alternance": lambda: commun.donnees.chemin("config_alternance.json"),
            "agent": lambda: emplacements.config_agent()}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par reglages_web.nom
from ._lire import _lire  # noqa: E402,F401
from ._affichage import _affichage  # noqa: E402,F401
from .sections import sections  # noqa: E402,F401
from ._convertir import _convertir  # noqa: E402,F401
from ._appliquer import _appliquer  # noqa: E402,F401
from ._ecrire_fichiers import _ecrire_fichiers  # noqa: E402,F401
from ._copies_en_memoire import _copies_en_memoire  # noqa: E402,F401
from .enregistrer import enregistrer  # noqa: E402,F401
