from flask import jsonify
import api


@api.api.get("/planification")
def liste_planification():
    import planification
    return jsonify(planification.taches())
