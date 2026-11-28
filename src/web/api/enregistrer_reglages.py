from flask import jsonify
from flask import request
import api


@api.api.post("/reglages")
def enregistrer_reglages():
    import reglages_web
    d = request.get_json(force=True)
    if not isinstance(d.get("valeurs"), dict):
        return jsonify(ok=False, message="Données invalides."), 400
    ok, message = reglages_web.enregistrer(d["valeurs"])
    return jsonify(ok=ok, message=message)
