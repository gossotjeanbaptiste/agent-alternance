from flask import render_template
import routines
import suivi_donnees
import pages


@pages.pages.route("/")
def accueil():
    import statistiques
    return render_template("accueil.html", page="accueil", s=statistiques.calculer(suivi_donnees.lire()),
                           routine=routines.ROUTINE["nom"] if routines.en_cours() else None)
