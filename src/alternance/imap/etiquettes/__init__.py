"""Libellé Gmail « Adresse à trouver » sur les brouillons sans vraie adresse (réglage messagerie.etiquette_a_trouver).

Posé à la création du brouillon, puis remis d'aplomb à chaque routine (etiqueter_brouillons) : ajouté aux brouillons
adressés à une adresse de remplacement (…@….invalid), retiré de ceux qui ont reçu leur vraie adresse. Les autres
brouillons sont donc prêts à partir. Gmail seulement (extension X-GM-EXT-1) ; une erreur ici ne fait jamais perdre
le brouillon : elle est seulement notée dans le journal.
"""
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from mails import etiquette_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _adresses  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.etiquettes.nom
from .utf7_imap import utf7_imap  # noqa: E402,F401
from ._entre_guillemets import _entre_guillemets  # noqa: E402,F401
from .etiquettes import Etiquettes  # noqa: E402,F401
