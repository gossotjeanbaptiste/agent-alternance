from flask import render_template
from flask import request
import lettres
import suivi_donnees
import pages


@pages.pages.route("/postuler")
def postuler():
    # formulaires d'abord, puis les candidatures par mail (brouillons à envoyer), puis les adresses à trouver
    ordre = {"Brouillon": 1, pages.ADRESSE_A_TROUVER: 2}
    a_faire = [l for l in suivi_donnees.lire() if l.get("Statut") in pages.PAGE_A_POSTULER]
    a_faire.sort(key=lambda l: ordre.get(l.get("Statut"), 0))
    if request.args.get("frais"):       # bouton « 🔄 Recharger » : lettres relues dans la messagerie
        lettres.CACHE["quand"] = 0
    erreur = lettres.ajouter_lettres(a_faire)
    from messagerie import nom_messagerie
    import extension_lba
    return render_template("postuler.html", page="postuler", lignes=a_faire, erreur=erreur,
                           messagerie=nom_messagerie(), extension=extension_lba.etat())
