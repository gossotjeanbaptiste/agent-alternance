"""Ligne de commande de la tour : python src\\tour <commande> (liste dans la description du paquet)."""
from tour import T  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.cli.nom
from ._confirmer import _confirmer  # noqa: E402,F401
from ._etat import _etat  # noqa: E402,F401
from ._fermer_lmstudio import _fermer_lmstudio  # noqa: E402,F401
from ._tailscale import _tailscale  # noqa: E402,F401
from .main import main  # noqa: E402,F401
