from pathlib import Path
import sys


def sortie_vers_fichier(nom):
    """Sans console : print et erreurs vont dans logs/<nom>.txt. LMAGENT_SORTIE impose le fichier (routine lancée
    par l'interface, qui affiche ce fichier) et est transmise aux passages suivants d'une routine."""
    import os
    import emplacements
    chemin = Path(os.environ.get("LMAGENT_SORTIE") or emplacements.dossier("logs") / f"{nom}.txt")
    chemin.parent.mkdir(parents=True, exist_ok=True)
    flux = open(chemin, "a", encoding="utf-8", errors="replace", buffering=1)
    sys.stdout = sys.stderr = flux
    os.environ["LMAGENT_SORTIE"] = str(chemin)
    return chemin
