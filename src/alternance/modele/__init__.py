"""Appels au modèle IA (via agent.post_chat : bon serveur, bascule automatique)."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import agent  # noqa: F401  (lu par les fonctions du paquet)


ESSAIS_JSON = 2   # une réponse au JSON illisible est redemandée une fois

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par modele.nom
from .llm import llm  # noqa: E402,F401
from .lire_json import lire_json  # noqa: E402,F401
from .llm_json import llm_json  # noqa: E402,F401
