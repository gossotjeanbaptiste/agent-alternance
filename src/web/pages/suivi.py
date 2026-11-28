from datetime import date
from flask import render_template
import suivi_donnees
import pages


@pages.pages.route("/suivi")
def suivi():
    lignes = suivi_donnees.lire()
    lignes.sort(key=lambda l: (l.get("Date envoi") or l.get("Date ajout") or date.min), reverse=True)
    return render_template("suivi.html", page="suivi", lignes=lignes)
