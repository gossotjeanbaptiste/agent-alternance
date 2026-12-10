"""État et pilotage de la tour depuis l'interface (absent sur la branche 100 % locale)."""
import chemins  # noqa: F401


try:
    import tour
    if getattr(tour, "__file__", None) is None:   # dossier src/tour sans __init__.py (cache laissé par git) :
        tour = None                                # pas le paquet de la tour, seulement un dossier vide
except Exception:
    tour = None

ACTIONS = ("reveiller", "serveur", "veille", "fermer_lmstudio", "eteindre", "annuler_arret")
ETAT = {"action": None, "messages": [], "arret": None}   # arret : heure prévue de l'arrêt (bouton Éteindre), annulable
DELAI_ARRET = 60           # s entre « Éteindre » et l'arrêt de la tour

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour_web.nom
from .disponible import disponible  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
from .lancer_action import lancer_action  # noqa: E402,F401
from ._executer import _executer  # noqa: E402,F401
from ._eteindre import _eteindre  # noqa: E402,F401
