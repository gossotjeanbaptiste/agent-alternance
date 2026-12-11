"""Connexion au serveur IMAP : identifiants, reprise si le serveur coupe, dossiers spéciaux, lecture des en-têtes
et téléchargement des mails."""
import time  # noqa: F401  (lu par les fonctions du paquet)
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from imap.texte import _date_imap  # noqa: F401  (lu par les fonctions du paquet)


ESSAIS_RESEAU, PAUSE_RESEAU = 4, 20   # 1 essai + 3 nouveaux essais à 20 s d'intervalle

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.connexion.nom
from .injoignable import Injoignable  # noqa: E402,F401
from .connexion import Connexion  # noqa: E402,F401
