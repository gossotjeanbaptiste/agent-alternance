"""Échange avec l'extension Chrome de LMAgent (dossier web/extension) pour préremplir le formulaire La Bonne Alternance
dans le Chrome habituel de l'utilisateur.

Sécurité :
- les données d'une candidature sont déposées sous un jeton tiré au hasard (256 bits), valable 2 minutes et
  utilisable UNE seule fois ; il n'est transmis que dans l'adresse ouverte dans Chrome (#lmagent=…), que
  l'extension efface aussitôt ;
- le point d'entrée /api/extension/<jeton> n'accepte que l'origine de l'extension LMAgent (identifiant fixe,
  tiré de la clé de son manifest) : une page web ne peut pas lire ces données ;
- l'extension n'a aucune permission sur les cookies (voir son manifest) ; elle a accès aux sites (formulaires des
  entreprises) mais n'agit sur une page que si elle a été ouverte par LMAgent (même jeton) ou si l'on clique son icône
  (via /api/extension_site).
"""
import sys
import threading
import time  # noqa: F401  (lu par les fonctions du paquet)
from pathlib import Path

ID_EXTENSION = "cckhnfpgngobgcbagnjjddiojhdnbgoo"     # dérivé de la clé publique de web/extension/manifest.json
ORIGINE = f"chrome-extension://{ID_EXTENSION}"
DUREE_S = 120
EN_ATTENTE = {}            # jeton -> (expiration, données)
VERROU = threading.Lock()


SOURCE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[3])) / "web" / "extension"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par extension_lba.nom
from ._purger import _purger  # noqa: E402,F401
from .deposer import deposer  # noqa: E402,F401
from .retirer import retirer  # noqa: E402,F401
from .donnees_fiche import donnees_fiche  # noqa: E402,F401
from .donnees_site import donnees_site  # noqa: E402,F401
from .dossier_extension import dossier_extension  # noqa: E402,F401
from ._fichier_presence import _fichier_presence  # noqa: E402,F401
from .noter_presence import noter_presence  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
from .adresse import adresse  # noqa: E402,F401
from .ouvrir_dans_chrome import ouvrir_dans_chrome  # noqa: E402,F401
