import os
import boucle


def garder_ouvert():
    """Vrai pour un passage qui n'est pas le dernier de sa boucle."""
    return boucle.fichier() is not None and os.environ.get("LMAGENT_GARDER_OUVERT") == "1"
