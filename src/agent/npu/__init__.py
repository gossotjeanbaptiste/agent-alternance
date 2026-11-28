"""Le modèle sur le NPU Intel de ce PC, servi par OpenVINO Model Server (OVMS) : même API que LM Studio (compatible
OpenAI) sur 127.0.0.1, sous l'adresse /v3. OVMS est lancé sans fenêtre et arrêté à la fin, seulement si c'est le
script qui l'a lancé (son numéro de processus est noté dans un fichier : le dernier passage d'une boucle, ou
l'annulation d'une routine depuis l'interface, l'arrête aussi)."""
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
import time  # noqa: F401  (lu par les fonctions du paquet)


PORT = 8771
NOM = "lmagent-npu"            # nom du modèle dans les requêtes envoyées à OVMS
ATTENTE_MAX_S = 900            # 1re fois : compilation du modèle pour le NPU (1 à 2 min ; plus sur un PC lent)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.npu.nom
from .url import url  # noqa: E402,F401
from ._fichier_pid import _fichier_pid  # noqa: E402,F401
from .pret import pret  # noqa: E402,F401
from ._attendre_pret import _attendre_pret  # noqa: E402,F401
from .demarrer import demarrer  # noqa: E402,F401
from .arreter import arreter  # noqa: E402,F401
from .adapter import adapter  # noqa: E402,F401
