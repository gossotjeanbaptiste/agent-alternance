import csv
import io
import export_a_trouver


def en_csv(fiches, erreur=None):
    """Tableau (séparateur « ; », BOM pour Excel) : une ligne par entreprise, colonnes CHAMPS + email à remplir."""
    sortie = io.StringIO()
    w = csv.DictWriter(sortie, fieldnames=export_a_trouver.CHAMPS + ["email"], delimiter=";", extrasaction="ignore",
                       restval="")
    w.writeheader()
    w.writerows(fiches)
    return "﻿" + sortie.getvalue()
