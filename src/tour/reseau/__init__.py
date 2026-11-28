"""Rendre la tour joignable : Tailscale (sur ce PC et sur la tour), Wake-on-LAN, réveil complet."""
from tour import T  # noqa: F401  (lu par les fonctions du paquet)
from tour import _print  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.reseau.nom
from .tailscale_local import tailscale_local  # noqa: E402,F401
from .relancer_tailscale_tour import relancer_tailscale_tour  # noqa: E402,F401
from .wake_on_lan import wake_on_lan  # noqa: E402,F401
from ._attendre_reveil import _attendre_reveil  # noqa: E402,F401
from .reveiller import reveiller  # noqa: E402,F401
