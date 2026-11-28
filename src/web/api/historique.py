from flask import abort
from flask import jsonify
import routines
import api


@api.api.get("/historique/<nom>")
def historique(nom):
    f = routines.fichier_du_journal(nom, prefixe="web_")
    if not f:
        abort(404)
    return jsonify(sortie=routines.fin_de_fichier(f, 400))
