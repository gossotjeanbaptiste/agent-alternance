"""Lancement des routines en arrière-plan et lecture de leur sortie."""
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
from chemins import ALT
from chemins import LOGS  # noqa: F401  (lu par les fonctions du paquet)
from chemins import ROOT  # noqa: F401  (lu par les fonctions du paquet)
from dechargement import decharger_modele  # noqa: F401  (routines.decharger_modele : remplacé par les tests)


SCRIPTS = {"relances": ALT / "relances.py", "recherche": ALT / "recherche.py", "tout": ALT / "alternance",
           "mails": ALT / "alternance", "reponses": ALT / "reponses_lba"}  # noms connus
ROUTINE = {"proc": None, "nom": None, "fichier": None, "debut": None}
_EXTERNE = {"quand": 0, "etat": None}     # routine lancée hors de cette interface, vérifiée au plus toutes les 3 s


NOMS = {"relances": "Relances", "recherche": "Recherche", "tout": "Les deux", "mails": "Mails reçus",
        "reponses": "Réponses La Bonne Alternance"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par routines.nom
from .lancee_ici import lancee_ici  # noqa: E402,F401
from .externe import externe  # noqa: E402,F401
from .en_cours import en_cours  # noqa: E402,F401
from .commande import commande  # noqa: E402,F401
from .lancer import lancer  # noqa: E402,F401
from .annuler import annuler  # noqa: E402,F401
from ._annuler_externe import _annuler_externe  # noqa: E402,F401
from ._apres_annulation import _apres_annulation  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
from .resume import resume  # noqa: E402,F401
from .libelle_lancement import libelle_lancement  # noqa: E402,F401
from .historique import historique  # noqa: E402,F401
from .fichier_du_journal import fichier_du_journal  # noqa: E402,F401
from .fin_de_fichier import fin_de_fichier  # noqa: E402,F401
