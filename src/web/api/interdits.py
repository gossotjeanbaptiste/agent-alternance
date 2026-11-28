from flask import jsonify
from flask import request
import api


@api.api.post("/interdits")
def interdits():
    import parametres
    d = request.get_json(force=True)
    if not isinstance(d.get("texte"), str):
        return jsonify(ok=False, message="Données invalides."), 400
    ok, message = parametres.enregistrer_interdits(d["texte"])
    return jsonify(ok=ok, message=message)
