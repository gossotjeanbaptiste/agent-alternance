"""Lecture de la messagerie IMAP, avec la même interface que outlook.Outlook : envois, mails reçus,
destinataires et textes des brouillons, mails programmés (Gmail)."""
import re
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from imap.objets import MailImap  # noqa: F401  (lu par les fonctions du paquet)
from imap.objets import Recu  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _adresses  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _date_locale  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _decoder  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _texte  # noqa: F401  (lu par les fonctions du paquet)

# jetons d'une expression IMAP : parenthèses, chaîne entre guillemets (échappements « \ »), mot (NIL, nombre)
JETONS = re.compile(r'\(|\)|"((?:[^"\\]|\\.)*)"|[^\s()"]+')
# {(adresse, uid, sujet, à, cc): texte} des brouillons déjà lus (page « À postuler ») : seuls les nouveaux sont relus
TEXTES = {}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.lecture.nom
from ._structure import _structure  # noqa: E402,F401
from ._parties_texte import _parties_texte  # noqa: E402,F401
from ._reponse_en_texte import _reponse_en_texte  # noqa: E402,F401
from ._par_uid import _par_uid  # noqa: E402,F401
from .lecture import Lecture  # noqa: E402,F401
