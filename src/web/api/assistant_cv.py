from flask import jsonify
from flask import request
import api


@api.api.post("/assistant_cv")
def assistant_cv():
    import assistant as a
    ok, message = a.etape_cv(request.files.get("fichier"))
    return jsonify(ok=ok, message=message), (200 if ok else 400)
