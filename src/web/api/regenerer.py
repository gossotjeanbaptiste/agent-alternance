from flask import jsonify
from flask import request
import api


@api.api.post("/regenerer_brouillon")
def regenerer():
    """« 🔁 Régénérer un brouillon » : candidature par mail dont le brouillon est introuvable, réécrite et redéposée."""
    import redaction
    d = request.get_json(force=True, silent=True) or {}
    try:
        ligne = int(d.get("ligne"))
    except (TypeError, ValueError):
        return jsonify(ok=False, message="Ligne invalide."), 400
    ok, message = redaction.regenerer_brouillon(ligne, str(d.get("entreprise") or ""))
    return jsonify(ok=ok, message=message), (200 if ok else 400)
