"""Mise à jour de LMAgent lancé depuis le code (bouton « Vérifier maintenant » de Paramètres) : nouveautés de la
branche récupérées par git (avance rapide seulement, jamais si des fichiers suivis ont été modifiés à la main),
puis l'interface se relance d'elle-même, sans rouvrir le navigateur (la page ouverte se recharge)."""
import sys  # noqa: F401  (lu par les fonctions du paquet)
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]       # dossier du dépôt (ce fichier : src/maj_code/__init__.py)
SANS_NAVIGATEUR = "LMAGENT_SANS_NAVIGATEUR"        # relance : la page déjà ouverte se recharge toute seule

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par maj_code.nom
from ._git import _git  # noqa: E402,F401
from .mettre_a_jour import mettre_a_jour  # noqa: E402,F401
from .commande_relance import commande_relance  # noqa: E402,F401
from .lancer_relance import lancer_relance  # noqa: E402,F401
from .nouveautes import nouveautes  # noqa: E402,F401
