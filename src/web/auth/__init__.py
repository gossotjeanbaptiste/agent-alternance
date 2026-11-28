"""Authentification de l'interface : un seul compte (identifiant + mot de passe), créé au premier lancement.

- Le compte est gardé dans alternance/donnees/acces_interface.json (non versionné) : mot de passe haché
  (werkzeug, jamais en clair) et clé secrète des sessions (pour rester connecté après un redémarrage).
- Mot de passe oublié : supprimer ce fichier, la page de création du compte revient au prochain affichage.
- Tentatives répétées : après 5 échecs, une attente qui double à chaque nouvel échec (30 s, 60 s…).
"""
import time  # noqa: F401  (lu par les fonctions du paquet)
import chemins  # noqa: F401
import donnees


FICHIER = donnees.chemin("acces_interface.json")
LONGUEUR_MIN = 8
ESSAIS_LIBRES = 5
ECHECS = {"nb": 0, "jusqua": 0.0}   # en mémoire : remis à zéro au redémarrage de l'interface

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par auth.nom
from ._lire import _lire  # noqa: E402,F401
from ._ecrire import _ecrire  # noqa: E402,F401
from .compte_existe import compte_existe  # noqa: E402,F401
from .identifiant import identifiant  # noqa: E402,F401
from .cle_secrete import cle_secrete  # noqa: E402,F401
from ._verifier_nouveau import _verifier_nouveau  # noqa: E402,F401
from .creer_compte import creer_compte  # noqa: E402,F401
from .attente_restante import attente_restante  # noqa: E402,F401
from .verifier import verifier  # noqa: E402,F401
from .changer_mot_de_passe import changer_mot_de_passe  # noqa: E402,F401
