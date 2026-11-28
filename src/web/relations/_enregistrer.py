import csv
import io
import os
import relations


def _enregistrer(liste):
    """Écrit Connections.csv (format de LinkedIn), d'un seul coup ; l'ancien fichier est gardé en .bak."""
    relations.FICHIER.parent.mkdir(parents=True, exist_ok=True)
    tampon = io.StringIO()
    tampon.write("Notes:\nRelations LinkedIn (export LinkedIn et ajouts depuis LMAgent)\n\n")
    w = csv.DictWriter(tampon, fieldnames=relations.COLONNES, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(liste)
    tmp = relations.FICHIER.with_name(relations.FICHIER.name + ".tmp")
    tmp.write_text(tampon.getvalue(), encoding="utf-8")
    if relations.FICHIER.exists():
        os.replace(relations.FICHIER, relations.FICHIER.with_name(relations.FICHIER.name + ".bak"))
    os.replace(tmp, relations.FICHIER)
