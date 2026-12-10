from flask import jsonify
from flask import render_template
from flask import request
import api


@api.api.get("/postuler/cartes")
def cartes_postuler():
    """Cartes de la page À postuler (lettres lues dans les brouillons), rendues par le même morceau de template que
    la page ; ?frais=1 (bouton « 🔄 Recharger ») relit la messagerie sans attendre la fin du cache."""
    import lettres
    import pages
    a_faire = pages.lignes_a_postuler()
    if request.args.get("frais"):
        lettres.CACHE["quand"] = 0
    erreur = lettres.ajouter_lettres(a_faire)
    from messagerie import nom_messagerie
    html = render_template("_cartes_postuler.html", lignes=a_faire, messagerie=nom_messagerie())
    return jsonify(ok=True, cartes=html, erreur=erreur, n=len(a_faire),
                   nb_a_trouver=sum(l.get("Statut") == pages.ADRESSE_A_TROUVER for l in a_faire))
