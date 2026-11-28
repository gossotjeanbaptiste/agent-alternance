import socket


def _port_ouvert(cible, port=22):
    hote = cible.split("@")[-1]
    if not hote:
        return False
    try:
        with socket.create_connection((hote, port), timeout=4):
            return True
    except Exception:
        return False
