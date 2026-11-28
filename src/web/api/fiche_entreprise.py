from flask import jsonify
from flask import request
import api


@api.api.post("/suivi/fiche")
def fiche_entreprise():
    """Fiche d'une entreprise modifiée depuis la page Suivi (bouton ✏️)."""
    import fiche
    d = request.get_json(force=True, silent=True) or {}
    try:
        n = int(d.get("ligne"))
    except (TypeError, ValueError):
        return jsonify(ok=False, message="Ligne invalide."), 400
    ok, message = fiche.modifier(n, str(d.get("entreprise") or ""), d.get("champs") or {})
    return jsonify(ok=ok, message=message), (200 if ok else 400)
