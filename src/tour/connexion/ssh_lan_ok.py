from tour import connexion


def ssh_lan_ok(timeout=4):
    """SSH de la tour joignable par le réseau local (marche même si Tailscale est coupé)."""
    return bool(connexion.T.get("ssh_lan")) and connexion._port_ouvert(connexion.T["ssh_lan"], timeout=timeout)
