from flask import jsonify
from flask import request
import relations
import api_linkedin


@api_linkedin.api_linkedin.post("/ajouter")
def ajouter():
    ok, message = relations.ajouter(request.get_json(force=True, silent=True) or {})
    return jsonify(ok=ok, message=message), (200 if ok else 400)
