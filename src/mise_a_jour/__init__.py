"""Mises à jour automatiques de la version installée, depuis les versions publiées sur GitHub.

Au lancement de l'interface (et toutes les 6 heures ensuite, si aucune routine ne tourne) :
1. demande à GitHub la dernière version publiée (tag vX.Y.Z) du dépôt indiqué dans les réglages ;
2. si elle est plus récente, télécharge le .msi et son empreinte .sha256, et vérifie l'empreinte ;
3. lance l'installation sans questions, avec la fenêtre de progression de Windows (msiexec /passive, comme
   MyCMS ; installation par utilisateur : pas de demande d'autorisation Windows)
   après la fermeture de LMAgent, puis relance LMAgent.

Rien de tout cela quand LMAgent tourne depuis le code, ni si le réglage « mises_a_jour_auto » est décoché
dans Paramètres. Depuis le code, seul le bouton « Vérifier maintenant » met à jour : par git (maj_code/),
puis l'interface se relance d'elle-même.
"""
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)
import emplacements  # noqa: F401  (lu par les fonctions du paquet)
from version import __version__


API = "https://api.github.com/repos/{depot}/releases/latest"
DEPOT_DEFAUT = "gossotjeanbaptiste/agent-alternance"
INTERVALLE_H = 6
# dernière recherche de nouveauté (annoncer / rafraichir), lue par le bandeau des pages : rien n'est installé
DISPONIBLE = {"verifie": None, "disponible": False, "version": "", "msi": "", "page": "", "nouveautes": 0,
              "branche": "", "erreur": ""}
ENTETES = {"User-Agent": f"LMAgent/{__version__}", "Accept": "application/vnd.github+json"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par mise_a_jour.nom
from .reglages import reglages  # noqa: E402,F401
from .numero import numero  # noqa: E402,F401
from .plus_recente import plus_recente  # noqa: E402,F401
from .derniere_version import derniere_version  # noqa: E402,F401
from ._telecharger import _telecharger  # noqa: E402,F401
from .empreinte_attendue import empreinte_attendue  # noqa: E402,F401
from .empreinte import empreinte  # noqa: E402,F401
from .dossier_telechargement import dossier_telechargement  # noqa: E402,F401
from .preparer import preparer  # noqa: E402,F401
from ._ps import _ps  # noqa: E402,F401
from .commande_installation import commande_installation  # noqa: E402,F401
from .lancer_installation import lancer_installation  # noqa: E402,F401
from .lancer_detache import lancer_detache  # noqa: E402,F401
from .verifier import verifier  # noqa: E402,F401
from .surveiller import surveiller  # noqa: E402,F401
from .au_demarrage import au_demarrage  # noqa: E402,F401
from .rafraichir import rafraichir  # noqa: E402,F401
from .annoncer import annoncer  # noqa: E402,F401
