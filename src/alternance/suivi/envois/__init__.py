"""Ce que la messagerie dit des envois d'une candidature : premier mail envoyé, relance envoyée, relance programmée,
brouillon de relance disparu (supposé programmé, ou supprimé : relance à recréer)."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from jours import date_relance  # noqa: F401  (lu par les fonctions du paquet)
from messagerie import nom_messagerie  # noqa: F401  (lu par les fonctions du paquet)
from tableau import MAIL  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.envois.nom
from ._envoi_constate import _envoi_constate  # noqa: E402,F401
from ._brouillon_de_relance import _brouillon_de_relance  # noqa: E402,F401
from .constater import constater  # noqa: E402,F401
