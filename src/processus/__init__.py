"""Programmes qui tournent sur ce PC : « ce programme tourne-t-il ? » et « quel programme a ce numéro de processus ? ».

La liste est lue directement par Windows (CreateToolhelp32Snapshot, ~10 ms) au lieu de lancer `tasklist`
(~300 ms à chaque fois : page À postuler Outlook fermé, suivi d'une routine toutes les 3 s…). `tasklist` reste en
secours si la lecture par Windows échoue.
"""
import subprocess  # noqa: F401  (processus.subprocess.run remplacé dans les tests)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par processus.nom
from .entree_processus import EntreeProcessus  # noqa: E402,F401
from .liste import liste  # noqa: E402,F401
from .liste_tasklist import liste_tasklist  # noqa: E402,F401
from .programmes import programmes  # noqa: E402,F401
from .tourne import tourne  # noqa: E402,F401
from .nom_du_pid import nom_du_pid  # noqa: E402,F401
