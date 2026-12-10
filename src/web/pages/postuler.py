from flask import render_template
from flask import request
import pages


@pages.pages.route("/postuler")
def postuler():
    # la page sort tout de suite (tableau seulement) ; les cartes, qui demandent de lire les brouillons, arrivent
    # ensuite par /api/postuler/cartes (squelettes en attendant)
    a_faire = pages.lignes_a_postuler()
    from messagerie import nom_messagerie
    import extension_lba
    import lettres
    return render_template("postuler.html", page="postuler", n=len(a_faire),
                           nb_a_trouver=sum(l.get("Statut") == pages.ADRESSE_A_TROUVER for l in a_faire),
                           frais=bool(request.args.get("frais")), erreur=lettres.CACHE["note"],   # dernière lecture : la place est prise d'avance
                           messagerie=nom_messagerie(),
                           extension=extension_lba.etat())
