"""Jours ouvrables, jours fériés français et heures d'envoi des relances."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par jours.nom
from ._paques import _paques  # noqa: E402,F401
from .feries import feries  # noqa: E402,F401
from .ouvrable import ouvrable  # noqa: E402,F401
from .prochain_ouvrable import prochain_ouvrable  # noqa: E402,F401
from .date_relance import date_relance  # noqa: E402,F401
from .heure_aleatoire import heure_aleatoire  # noqa: E402,F401
