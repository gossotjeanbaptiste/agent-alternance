from flask import abort
from flask import jsonify
import tour_web
import api


@api.api.post("/tour/<nom>")
def action_tour(nom):
    if not tour_web.disponible() or nom not in tour_web.ACTIONS:
        abort(404)
    ok, message = tour_web.lancer_action(nom)
    return jsonify(ok=ok, message=message), (200 if ok else 409)
