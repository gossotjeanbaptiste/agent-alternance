import shutil
from datetime import datetime
import importation_suivi


def _sauvegarder_tableau(chemin_tableau):
    """Copie du tableau actuel dans le dossier « imports », avant qu'il soit réécrit. Renvoie son chemin (None s'il
    n'y a pas encore de tableau)."""
    import donnees as donnees_paquet
    if not chemin_tableau.exists():
        return None
    dossier = donnees_paquet.chemin(importation_suivi.DOSSIER)
    dossier.mkdir(parents=True, exist_ok=True)
    copie = dossier / f"{datetime.now():%Y-%m-%d_%H%M%S}_tableau_avant_import{chemin_tableau.suffix}"
    shutil.copy2(chemin_tableau, copie)
    return copie
