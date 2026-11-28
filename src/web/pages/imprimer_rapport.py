from flask import abort
from flask import render_template
from flask import request
import pages


@pages.pages.route("/rapport/imprimer")
def imprimer_rapport():
    """Le rapport rédigé seul, sans menu ni boutons, pour l'imprimer ou l'enregistrer en PDF."""
    import rapport
    rapport_ia, rapport_md = rapport.ia, rapport.rendu
    nom = request.args.get("ia") or ""
    texte = rapport_ia.lire(nom)
    if not texte:
        abort(404)
    return render_template("rapport_imprimer.html", ia_html=rapport_md.en_html(texte), infos=rapport_ia.decrire(nom))
