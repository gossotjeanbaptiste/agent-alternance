"""Brouillon de relance écrit par le modèle, dans le ton du dernier mail envoyé (jamais envoyé par le script :
tu le planifies toi-même dans ta messagerie)."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import PROFIL  # noqa: F401  (lu par les fonctions du paquet)
from commun import interdits  # noqa: F401  (lu par les fonctions du paquet)
from commun import PROJETS_SANS_NOM  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from jours import heure_aleatoire  # noqa: F401  (lu par les fonctions du paquet)
from jours import prochain_ouvrable  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_generique  # noqa: F401  (lu par les fonctions du paquet)
from mails import joindre  # noqa: F401  (lu par les fonctions du paquet)
from mails import texte_vers_html  # noqa: F401  (lu par les fonctions du paquet)
from messagerie import texte_mail  # noqa: F401  (lu par les fonctions du paquet)
from messagerie import type_messagerie  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm  # noqa: F401  (lu par les fonctions du paquet)
from tableau import as_date  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.relance.nom
from ._consigne_ton import _consigne_ton  # noqa: E402,F401
from ._rediger import _rediger  # noqa: E402,F401
from ._noter_relance import _noter_relance  # noqa: E402,F401
from .preparer_relance import preparer_relance  # noqa: E402,F401
