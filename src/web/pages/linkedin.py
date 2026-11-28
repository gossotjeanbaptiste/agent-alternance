from flask import render_template
import relations
import suivi_donnees
import pages


@pages.pages.route("/linkedin")
def linkedin():
    rel = relations.lire_relations()
    trouves = relations.correspondances(suivi_donnees.lire(), rel) if rel else []
    from datetime import datetime
    maj = f"{datetime.fromtimestamp(relations.FICHIER.stat().st_mtime):%d/%m/%Y}" if relations.FICHIER.exists() else ""
    return render_template("linkedin.html", page="linkedin", trouves=trouves, maj=maj,
                           total=len(rel) if rel is not None else None)
