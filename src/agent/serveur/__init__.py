"""Choix du serveur qui fait tourner le modèle (la tour d'abord, ce PC en dernier recours), chargement du modèle,
envoi des requêtes (avec bascule sur le serveur suivant si celui-ci lâche)."""
import time  # noqa: F401  (lu par les fonctions du paquet)
import urllib.error
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)


ESSAIS_CHARGEMENT = 3      # LM Studio tout juste ouvert répond avant d'être prêt à charger un modèle
ATTENTE_CHARGEMENT_S = 5
DELAI_REPONSE_S = 900       # attente la plus longue d'une réponse du modèle (serveur bloqué)
# connexion au modèle vérifiée par le système (keepalive TCP) : après 10 s sans échange, une sonde toutes les 3 s,
# 3 sans réponse = connexion morte (PC sorti de veille, tour éteinte) ; une connexion oubliée par l'autre côté
# répond tout de suite « réinitialisée »
KEEPALIVE_S, KEEPALIVE_INTERVALLE_S, KEEPALIVE_ESSAIS = 10, 3, 3

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.serveur.nom
from ._charger_une_fois import _charger_une_fois  # noqa: E402,F401
from ._charger_distant import _charger_distant  # noqa: E402,F401
from ._lmstudio_demarre import _lmstudio_demarre  # noqa: E402,F401
from .a_decharger_local import a_decharger_local  # noqa: E402,F401
from ._serveurs_a_essayer import _serveurs_a_essayer  # noqa: E402,F401
from ._serveur_distant import _serveur_distant  # noqa: E402,F401
from .ensure_server import ensure_server  # noqa: E402,F401
from .connexion_gardee import ConnexionGardee  # noqa: E402,F401
from .ouvrir_surveille import ouvrir_surveille  # noqa: E402,F401
from .post_chat import post_chat  # noqa: E402,F401
