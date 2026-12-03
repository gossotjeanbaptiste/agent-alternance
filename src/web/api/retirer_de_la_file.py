from flask import jsonify
from flask import request
import routines
import api


@api.api.post("/routine_file/retirer")
def retirer_de_la_file():
    """Bouton ✕ d'une routine en attente (page Routines) : {"position": 1} = la prochaine."""
    try:
        position = int((request.get_json(silent=True, force=True) or {}).get("position"))
    except (TypeError, ValueError):
        return jsonify(ok=False, message="Position invalide."), 400
    if not routines.retirer_de_la_file(position):
        return jsonify(ok=False, message="Cette routine n'est plus dans la file (elle a peut-être démarré)."), 409
    return jsonify(ok=True, message="Routine retirée de la file d'attente.")
