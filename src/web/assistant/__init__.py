"""Assistant de premier lancement : import d'une installation existante, deuxième PC (tour) ou non,
messagerie, La Bonne Alternance (villes), profil et signature, CV.

L'assistant s'affiche tant que config.json n'existe pas ou contient "assistant_a_faire": true
(installation neuve) ; il écrit les réponses dans config.json et alternance/donnees/config_alternance.json
(ou %APPDATA%\\LMAgent pour la version installée) et met à jour les copies en mémoire.
"""
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)
import chemins  # noqa: F401


TAILLE_CV_MAX = 10 * 1024 * 1024
EXTENSIONS_CV = {".pdf", ".doc", ".docx", ".odt"}
GEO = "https://geo.api.gouv.fr/communes?"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par assistant.nom
from ._lire import _lire  # noqa: E402,F401
from .config_agent import config_agent  # noqa: E402,F401
from ._ecrire_agent import _ecrire_agent  # noqa: E402,F401
from ._ecrire_alternance import _ecrire_alternance  # noqa: E402,F401
from .a_faire import a_faire  # noqa: E402,F401
from .lm_studio_present import lm_studio_present  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
from ._config_dans import _config_dans  # noqa: E402,F401
from .chercher_ancienne_installation import chercher_ancienne_installation  # noqa: E402,F401
from ._perso import _perso  # noqa: E402,F401
from ._copier_donnees import _copier_donnees  # noqa: E402,F401
from ._importer_config_agent import _importer_config_agent  # noqa: E402,F401
from ._adapter_chemins import _adapter_chemins  # noqa: E402,F401
from .importer import importer  # noqa: E402,F401
from .etape_tour import etape_tour  # noqa: E402,F401
from .etape_messagerie import etape_messagerie  # noqa: E402,F401
from .coordonnees import coordonnees  # noqa: E402,F401
from ._cle import _cle  # noqa: E402,F401
from ._ville_saisie import _ville_saisie  # noqa: E402,F401
from ._villes_connues import _villes_connues  # noqa: E402,F401
from .etape_lba import etape_lba  # noqa: E402,F401
from .etape_profil import etape_profil  # noqa: E402,F401
from .etape_cv import etape_cv  # noqa: E402,F401
from .terminer import terminer  # noqa: E402,F401

ETAPES = {"tour": etape_tour, "messagerie": etape_messagerie, "lba": etape_lba, "profil": etape_profil,
          "terminer": lambda d: terminer(), "importer": lambda d: importer(d.get("chemin") or None)}
