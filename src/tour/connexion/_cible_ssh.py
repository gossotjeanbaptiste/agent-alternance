import tour
from tour import connexion


def _cible_ssh():
    """Le chemin SSH qui marche : Tailscale d'abord, réseau local sinon."""
    if tour.ssh_ok():
        return connexion.T["ssh"]
    if tour.ssh_lan_ok():
        return connexion.T["ssh_lan"]
    return None
