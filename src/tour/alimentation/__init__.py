"""Veille, arrêt et redémarrage de la tour par SSH (jamais déclenchés sans demande)."""
from tour import _print  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.alimentation.nom
from .veille import veille  # noqa: E402,F401
from .eteindre import eteindre  # noqa: E402,F401
from .redemarrer import redemarrer  # noqa: E402,F401
from .annuler import annuler  # noqa: E402,F401
