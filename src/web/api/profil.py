from flask import jsonify
from flask import request
import api


@api.api.post("/profil")
def profil():
    import parametres
    d = request.get_json(force=True, silent=True) or {}
    if not isinstance(d.get("texte"), str):
        return jsonify(ok=False, message="Données invalides."), 400
    ok, message = parametres.enregistrer_profil(d["texte"])
    return jsonify(ok=ok, message=message), (200 if ok else 400)
