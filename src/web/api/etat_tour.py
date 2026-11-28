from flask import abort
from flask import jsonify
import tour_web
import api


@api.api.get("/tour")
def etat_tour():
    if not tour_web.disponible():
        abort(404)
    return jsonify(etat=tour_web.etat(), action=tour_web.ETAT["action"], messages=tour_web.ETAT["messages"][-30:])
