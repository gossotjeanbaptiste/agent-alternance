from tour import connexion


def ssh_ok(timeout=4):
    """SSH de la tour joignable par Tailscale."""
    return connexion._port_ouvert(connexion.T["ssh"], timeout=timeout)
