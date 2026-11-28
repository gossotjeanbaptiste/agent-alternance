import socket
import app


def deja_lancee():
    """Vrai si une interface écoute déjà sur ce port (Windows laisserait en lancer une 2e en parallèle)."""
    try:
        with socket.create_connection((app.HOTE, app.PORT), timeout=1):
            return True
    except OSError:
        return False
