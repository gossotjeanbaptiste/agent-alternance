from flask import jsonify
from flask import request
import api


@api.api.post("/signature")
def signature():
    import parametres
    d = request.get_json(force=True)
    if not isinstance(d.get("signature"), dict):
        return jsonify(ok=False, message="Données invalides."), 400
    ok, message = parametres.enregistrer(d["signature"], d.get("debut"), d.get("ajouter"))
    return jsonify(ok=ok, message=message)
