from flask import jsonify
import routines
import api


@api.api.post("/annuler_routine")
def annuler_routine():
    """Bouton « Annuler » de la page Routines."""
    ok, message = routines.annuler()
    return jsonify(ok=ok, message=message), (200 if ok else 409)
