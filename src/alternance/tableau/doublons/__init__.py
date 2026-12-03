"""Entreprise déjà dans le tableau ? Même SIRET, même domaine mail (même adresse exacte pour une messagerie grand
public : un autre établissement de la même entreprise peut avoir la même adresse), ou même nom ET même ville
(plusieurs établissements du même nom à des adresses différentes sont permis)."""
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from tableau.texte import cle_lieu  # noqa: F401  (lu par les fonctions du paquet)
from tableau.texte import norm  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tableau.doublons.nom
from .deja_contactee import deja_contactee  # noqa: E402,F401
from .retenir import retenir  # noqa: E402,F401
