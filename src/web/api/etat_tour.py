from flask import abort
from flask import jsonify
import tour_web
import api


@api.api.get("/tour")
def etat_tour():
    if not tour_web.disponible():
        abort(404)
    import time
    import veille_tour
    arret = tour_web.ETAT.get("arret")
    return jsonify(etat=tour_web.etat(), action=tour_web.ETAT["action"], messages=tour_web.ETAT["messages"][-30:],
                   arret_dans=max(0, round(arret - time.time())) if arret else 0,
                   aide=veille_tour.AIDE_EXTINCTION, maj=veille_tour.MAJ_EN_ATTENTE)
