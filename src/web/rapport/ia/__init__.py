"""Rapport rédigé par le modèle local (la tour, sinon ce PC) à partir du bilan de la page Rapport :
« pour moi » ou « pour l'école » (consignes dans rapport/consignes_ia ; annexe de l'école écrite par le code).

Rédigé en arrière-plan (la page suit l'avancement par /api/rapport/etat), enregistré dans le dossier
personnel « rapports » (rapport_AAAA-MM-JJ_HHMM.md, ou …_ecole.md), puis le modèle est déchargé.
"""
import re
import threading  # noqa: F401  (lu par les fonctions du paquet)


ETAT = {"etat": "inactif", "message": "", "fichier": ""}   # inactif | en cours | fini | erreur
NOM = re.compile(r"^rapport_(\d{4})-(\d\d)-(\d\d)_(\d\d)(\d\d)(?:_(ecole))?\.md$")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.ia.nom
from .dossier import dossier  # noqa: E402,F401
from .enregistres import enregistres  # noqa: E402,F401
from .decrire import decrire  # noqa: E402,F401
from .liste import liste  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from .nettoyer import nettoyer  # noqa: E402,F401
from .rediger import rediger  # noqa: E402,F401
from ._travail import _travail  # noqa: E402,F401
from .lancer import lancer  # noqa: E402,F401
