"""Avancement de la routine en cours, lu en direct par la page Routines (aussi pour une routine programmée par le
Planificateur de tâches, que l'interface n'a pas lancée).

Fichier taches/avancement.json : {pid (processus de la routine ou de sa boucle de passages), cree (heure de création de
ce processus : un numéro repris plus tard par un autre programme ne passe pas pour la routine), routine, passage,
total, etape, detail, k, n, debut, maj, sortie (journal de la routine), fini, code}.
- lmagent.routine : commencer() au lancement, passage() avant chaque passage, finir() à la fin ;
- pendant un passage : etape("Rédaction des candidatures", "Forgeval Dev", 2, 5).
Écrit d'un seul coup (fichier à côté puis remplacé) : la page ne lit jamais un fichier à moitié écrit.
Toute erreur est ignorée : l'avancement ne doit jamais gêner la routine.
"""


VERROU = None   # verrou « une seule routine à la fois », gardé par la routine en cours (attendre_son_tour)
ATTENTE_VERROU_S = 30
CODE_MESSAGERIE = 3    # code de sortie d'une routine arrêtée faute de messagerie (messagerie.MessagerieSurveillee)
import time  # noqa: E402,F401  (avancement.time.sleep remplacé dans les tests)
PROCESSUS = ("lmagent.exe", "python.exe", "pythonw.exe", "py.exe")   # ce qui peut faire tourner une routine

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par avancement.nom
from .attendre_son_tour import attendre_son_tour  # noqa: E402,F401
from .fichier import fichier  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from ._ecrire import _ecrire  # noqa: E402,F401
from .creation import creation  # noqa: E402,F401
from ._maj import _maj  # noqa: E402,F401
from .commencer import commencer  # noqa: E402,F401
from .passage import passage  # noqa: E402,F401
from .etape import etape  # noqa: E402,F401
from .finir import finir  # noqa: E402,F401
from .annulee import annulee  # noqa: E402,F401
from .processus_actif import processus_actif  # noqa: E402,F401
from .en_cours import en_cours  # noqa: E402,F401
