"""Brouillons IMAP : dépôt dans le dossier Brouillons (jamais d'envoi), relance avec le mail d'origine cité et ses
pièces jointes, mise à la corbeille des brouillons d'une adresse, brouillon « adresse à trouver » réadressé à
l'adresse trouvée (copie déposée avec le nouveau destinataire, puis l'ancien à la corbeille)."""
from commun import P  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _adresses  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _decoder  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _texte_en_html  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.brouillons.nom
from ._avec_destinataire import _avec_destinataire  # noqa: E402,F401
from .brouillons import Brouillons  # noqa: E402,F401
