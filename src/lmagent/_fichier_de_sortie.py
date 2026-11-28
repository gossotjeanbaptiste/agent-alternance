import sys


def _fichier_de_sortie():
    """sys.stdout s'il correspond à un vrai fichier (à transmettre aux passages), sinon None (console : hérité)."""
    try:
        sys.stdout.fileno()
    except (AttributeError, OSError, ValueError):
        return None
    return sys.stdout
