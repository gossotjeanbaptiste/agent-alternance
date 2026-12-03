import socket


def _ip(hote):
    """Adresse IP du domaine, ou None s'il n'existe pas (réponse du DNS : quasi instantanée)."""
    try:
        return socket.gethostbyname(hote)
    except Exception:   # domaine inexistant, réseau coupé
        return None
