"""Lecture de la messagerie IMAP, avec la même interface que outlook.Outlook : envois, mails reçus,
destinataires et textes des brouillons, mails programmés (Gmail)."""
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from imap.objets import MailImap  # noqa: F401  (lu par les fonctions du paquet)
from imap.objets import Recu  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _adresses  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _date_locale  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _decoder  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _texte  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.lecture.nom
from .lecture import Lecture  # noqa: E402,F401
