"""Un mail du serveur, dont le contenu n'est téléchargé que si on en a besoin ; un mail reçu (comme dans outlook.py)."""
from imap.texte import _decoder  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _texte  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.objets.nom
from .mail_imap import MailImap  # noqa: E402,F401
from .recu import Recu  # noqa: E402,F401
