from flask import jsonify
from flask import request
import rapport
from rapport import api


@api.api_rapport.post("/rediger")
def rediger():
    """Lance la rédaction en arrière-plan pour la période {jours} ou {du, au} de la page ; {type} : moi / ecole."""
    d = request.get_json(force=True, silent=True) or {}
    ok, message = rapport.ia.lancer({k: d.get(k) for k in ("jours", "du", "au") if d.get(k)},
                                    type_=str(d.get("type") or "moi"))
    return jsonify(ok=ok, message=message), (200 if ok else 409)
