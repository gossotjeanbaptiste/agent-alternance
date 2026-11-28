"""Routines lancées tous les jours par le Planificateur de tâches Windows (schtasks).

Une tâche par heure de passage : « LMAgent_<routine>_<HHMM> » (ex. LMAgent_recherche_1000), qui lance
lmagent --routine <routine> --fois <passages> (l'exe dans la version installée, python lmagent.py depuis le code).
Une même routine peut donc être planifiée à plusieurs heures, chacune avec son nombre de passages. Les tâches des
versions précédentes (« LMAgent_<routine> », une seule heure) restent affichées et supprimables.
Le PC doit être allumé et la session ouverte à l'heure prévue.
"""
import re
import subprocess

PREFIXE = "LMAgent_"
ROUTINES = ("relances", "recherche", "tout", "mails", "reponses")
SANS_FENETRE = getattr(subprocess, "CREATE_NO_WINDOW", 0)
NOM_TACHE = re.compile(rf"^\\?{PREFIXE}({'|'.join(ROUTINES)})(?:_(\d{{4}}))?$")
HEURE = re.compile(r"([01]\d|2[0-3]):[0-5]\d")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par planification.nom
from ._encodage import _encodage  # noqa: E402,F401
from ._schtasks import _schtasks  # noqa: E402,F401
from ._lignes import _lignes  # noqa: E402,F401
from .nom_tache import nom_tache  # noqa: E402,F401
from .taches import taches  # noqa: E402,F401
from .planifier import planifier  # noqa: E402,F401
from .supprimer import supprimer  # noqa: E402,F401
