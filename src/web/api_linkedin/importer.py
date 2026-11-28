from flask import jsonify
from flask import request
import relations
import api_linkedin


@api_linkedin.api_linkedin.post("/importer")
def importer():
    ok, message = relations.importer(request.files.get("fichier"))
    return jsonify(ok=ok, message=message), (200 if ok else 400)
