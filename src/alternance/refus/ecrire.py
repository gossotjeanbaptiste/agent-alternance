import csv
import refus


def ecrire(tout):
    """Réécrit le fichier (trié par activité puis nom). Lève PermissionError s'il est ouvert dans Excel."""
    lignes = sorted(tout.values(), key=lambda l: (l["Activité"].lower(), l["Entreprise"].lower()))
    with open(refus.FICHIER, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=refus.COLS, delimiter=";", extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(lignes)
