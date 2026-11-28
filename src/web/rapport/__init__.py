"""Page Rapport : bilan des recherches sur une période, d'après le tableau de suivi et les journaux.

    periode(args)     dates choisies (7, 30, 90 derniers jours, tout, ou du … au …)
    generer(args)     le rapport complet (tableau, journaux, entreprises écartées) affiché par rapport.html
    texte(r)          le même rapport en texte simple, à copier dans un mail ou un document
"""
from datetime import date


PERIODES = [("7", "7 derniers jours"), ("30", "30 derniers jours"), ("90", "90 derniers jours"), ("0", "Depuis le début")]
DEBUT_DE_TOUT = date(2000, 1, 1)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.nom
from ._date import _date  # noqa: E402,F401
from .periode import periode  # noqa: E402,F401
from .ecartees import ecartees  # noqa: E402,F401
from .generer import generer  # noqa: E402,F401
from .disques import disques  # noqa: E402,F401
from .disque import disque  # noqa: E402,F401
from ._liste import _liste  # noqa: E402,F401
from .texte import texte  # noqa: E402,F401

# sous-dossiers (rapport.bilan, rapport.ia…)
from . import journal, bilan, rendu, consignes_ia, contexte_ia, ia, api  # noqa: E402,F401
