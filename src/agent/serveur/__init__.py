"""Ce PC fait tourner le modèle : ses niveaux essayés dans l'ordre (carte graphique dédiée, NPU Intel, carte graphique
du processeur, processeur : voir local.py), LM Studio démarré si besoin ; envoi des requêtes, avec bascule sur le
niveau suivant si celui-ci lâche en cours de route."""
import urllib.error
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.serveur.nom
from ._lmstudio_demarre import _lmstudio_demarre  # noqa: E402,F401
from .a_decharger_local import a_decharger_local  # noqa: E402,F401
from .ensure_server import ensure_server  # noqa: E402,F401
from .post_chat import post_chat  # noqa: E402,F401
