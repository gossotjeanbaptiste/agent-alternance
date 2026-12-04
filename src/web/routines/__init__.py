"""Lancement des routines en arrière-plan et lecture de leur sortie ; file d'attente : une routine demandée pendant
qu'une autre tourne attend son tour et démarre toute seule à la fin de la précédente (fil de surveille_file)."""
import threading  # noqa: F401  (lu par les fonctions du paquet)
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
from chemins import ALT
from chemins import LOGS  # noqa: F401  (lu par les fonctions du paquet)
from chemins import ROOT  # noqa: F401  (lu par les fonctions du paquet)
from dechargement import decharger_modele  # noqa: F401  (routines.decharger_modele : remplacé par les tests)


SCRIPTS = {"relances": ALT / "relances.py", "recherche": ALT / "recherche.py", "tout": ALT / "alternance",
           "mails": ALT / "alternance", "reponses": ALT / "reponses_lba"}  # noms connus
ROUTINE = {"proc": None, "nom": None, "fichier": None, "debut": None, "numero": 0}   # numero : lancement n° (fin annoncée)
FILE = []                 # routines en attente, dans l'ordre : {"nom", "essai", "fois", "depuis"} (perdues en quittant)
FILE_MAX = 10
VERROU_FILE = threading.Lock()
VUE = {"routine": None}   # routine vue en cours par le fil de la file (fin annoncée par une notification Windows)
PAUSE_FILE_S = 3          # la file est regardée toutes les 3 s
_EXTERNE = {"quand": 0, "etat": None}     # routine lancée hors de cette interface, vérifiée au plus toutes les 3 s


NOMS = {"relances": "Relances", "recherche": "Recherche", "tout": "Les deux", "mails": "Mails reçus",
        "reponses": "Réponses La Bonne Alternance"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par routines.nom
from .lancee_ici import lancee_ici  # noqa: E402,F401
from .externe import externe  # noqa: E402,F401
from .en_cours import en_cours  # noqa: E402,F401
from .commande import commande  # noqa: E402,F401
from .lancer import lancer  # noqa: E402,F401
from .libelle import libelle  # noqa: E402,F401
from .mettre_en_file import mettre_en_file  # noqa: E402,F401
from .retirer_de_la_file import retirer_de_la_file  # noqa: E402,F401
from .file_affichee import file_affichee  # noqa: E402,F401
from .lancer_suivante import lancer_suivante  # noqa: E402,F401
from .annoncer_fin import annoncer_fin  # noqa: E402,F401
from .surveiller_file import surveiller_file  # noqa: E402,F401
from .annuler import annuler  # noqa: E402,F401
from ._annuler_externe import _annuler_externe  # noqa: E402,F401
from ._apres_annulation import _apres_annulation  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
from .resume import resume  # noqa: E402,F401
from .libelle_lancement import libelle_lancement  # noqa: E402,F401
from .historique import historique  # noqa: E402,F401
from .fichier_du_journal import fichier_du_journal  # noqa: E402,F401
from .fin_de_fichier import fin_de_fichier  # noqa: E402,F401
