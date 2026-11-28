"""Choix de la messagerie : Outlook classique (par défaut) ou IMAP (Gmail…).

    config_alternance.json -> "messagerie": {"type": "outlook"}   ou   {"type": "imap", "imap": {...}}
"""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from outlook import texte_mail  # noqa: F401  (marche pour les deux : mail Outlook ou IMAP)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par messagerie.nom
from .type_messagerie import type_messagerie  # noqa: E402,F401
from .nom_messagerie import nom_messagerie  # noqa: E402,F401
from .ouvrir import ouvrir  # noqa: E402,F401
