"""Page « Écartées » : entreprises refusées par le filtre d'activité, avec la raison, un lien vers leur site
(ou une recherche Google), et les décisions « Candidater quand même », « Abandonner », « Remettre »."""
import chemins  # noqa: F401  (rend les modules d'alternance importables)
import routines  # noqa: F401  (lu par les fonctions du paquet)
from tableau import COLS_A_CONTACTER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)
from tableau import cle_lieu  # noqa: F401  (lu par les fonctions du paquet)
from tableau import deja_contactee  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)
from tableau import ville  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par ecartees.nom
from ._site import _site  # noqa: E402,F401
from ._iso import _iso  # noqa: E402,F401
from .noter_candidatures_faites import noter_candidatures_faites  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from ._infos import _infos  # noqa: E402,F401
from ._entetes_a_contacter import _entetes_a_contacter  # noqa: E402,F401
from ._deja_a_contacter import _deja_a_contacter  # noqa: E402,F401
from ._ecrire_a_contacter import _ecrire_a_contacter  # noqa: E402,F401
from .candidater import candidater  # noqa: E402,F401
from .abandonner import abandonner  # noqa: E402,F401
from .remettre import remettre  # noqa: E402,F401

ACTIONS = {"candidater": candidater, "abandonner": abandonner, "remettre": remettre}
