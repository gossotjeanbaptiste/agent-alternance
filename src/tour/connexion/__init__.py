"""Connexion SSH à la tour : par Tailscale (de partout), sinon par le réseau local ; scripts PowerShell à distance."""
from tour import T  # noqa: F401  (lu par les fonctions du paquet)
from tour import _print  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.connexion.nom
from ._port_ouvert import _port_ouvert  # noqa: E402,F401
from .ssh_ok import ssh_ok  # noqa: E402,F401
from .ssh_lan_ok import ssh_lan_ok  # noqa: E402,F401
from ._cible_ssh import _cible_ssh  # noqa: E402,F401
from ._ssh_brut import _ssh_brut  # noqa: E402,F401
from .ps_distant import ps_distant  # noqa: E402,F401
from .ssh import ssh  # noqa: E402,F401
from ._ssh_action import _ssh_action  # noqa: E402,F401
