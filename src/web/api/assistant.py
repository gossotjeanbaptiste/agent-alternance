from flask import abort
from flask import jsonify
from flask import request
import api


@api.api.post("/assistant/<etape>")
def assistant(etape):
    import assistant as a
    if etape not in a.ETAPES:
        abort(404)
    d = request.get_json(force=True, silent=True) or {}
    ok, message = a.ETAPES[etape](d)
    return jsonify(ok=ok, message=message), (200 if ok else 400)
