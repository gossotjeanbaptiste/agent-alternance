"""Choix de la messagerie : Outlook classique (par défaut) ou IMAP (Gmail…).

    config_alternance.json -> "messagerie": {"type": "outlook"}   ou   {"type": "imap", "imap": {...}}
"""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from outlook import texte_mail  # noqa: F401  (marche pour les deux : mail Outlook ou IMAP)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
import processus  # noqa: F401  (lu par les fonctions du paquet)
import time  # noqa: F401  (messagerie.time.sleep remplacé dans les tests)

# routine dont la messagerie ne répond plus (Outlook planté ou fermé, connexion IMAP coupée) : pause, puis un essai
# de reconnexion toutes les PAUSE_REPRISE_S secondes ; après ESSAIS_REPRISE essais (~8 min, plus le temps
# d'ouverture d'Outlook ou de connexion à chaque essai), arrêt avec un message clair (MessagerieSurveillee)
ESSAIS_REPRISE, PAUSE_REPRISE_S = 15, 30

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par messagerie.nom
from .type_messagerie import type_messagerie  # noqa: E402,F401
from .nom_messagerie import nom_messagerie  # noqa: E402,F401
from .ouvrir import ouvrir  # noqa: E402,F401
from .cause_du_probleme import cause_du_probleme  # noqa: E402,F401
from .messagerie_surveillee import MessagerieSurveillee  # noqa: E402,F401
