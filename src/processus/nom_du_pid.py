import processus


def nom_du_pid(pid):
    """Nom du programme qui a ce numéro de processus, ou None (arrêté, numéro illisible)."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return None
    return next((n for p, n in processus.programmes() if p == pid), None)
