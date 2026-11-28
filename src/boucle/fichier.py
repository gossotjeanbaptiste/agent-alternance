import emplacements
import os


def fichier():
    """Fichier d'état de la boucle en cours, ou None hors boucle."""
    ident = os.environ.get("LMAGENT_BOUCLE")
    if not ident:
        return None
    return emplacements.dossier("taches") / f"boucle_{ident}.json"
