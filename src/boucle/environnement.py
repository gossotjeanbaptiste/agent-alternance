import os


def environnement(ident, passage, total):
    """Variables d'environnement d'un passage (passage compté à partir de 1)."""
    return {**os.environ, "LMAGENT_BOUCLE": str(ident), "LMAGENT_GARDER_OUVERT": "1" if passage < total else "0",
            "LMAGENT_PASSAGE": str(passage)}
