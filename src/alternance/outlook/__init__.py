"""Lecture d'Outlook (classique, via COM) et création des brouillons."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import P  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from mails import etiquette_a_trouver  # noqa: F401  (lu par les fonctions du paquet)

# brouillons déjà lus (Outlook.textes_brouillons / destinataires_brouillons) : identifiant -> (date de modification,
# (sujet, texte, [destinataires])) ; seuls les nouveaux ou modifiés sont rouverts (comme imap.lecture.TEXTES)
BROUILLONS = {}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par outlook.nom
from ._chemins_outlook import _chemins_outlook  # noqa: E402,F401
from ._separateur_liste import _separateur_liste  # noqa: E402,F401
from .categories_modifiees import categories_modifiees  # noqa: E402,F401
from .msg import Msg  # noqa: E402,F401
from ._outlook_lance import _outlook_lance  # noqa: E402,F401
from .outlook import Outlook  # noqa: E402,F401
from .texte_mail import texte_mail  # noqa: E402,F401
