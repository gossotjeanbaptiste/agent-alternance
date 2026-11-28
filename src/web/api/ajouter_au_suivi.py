from flask import jsonify
from flask import request
import suivi_donnees
import api


@api.api.post("/suivi/ajouter")
def ajouter_au_suivi():
    """Formulaire « Ajouter une candidature » de la page Suivi."""
    d = request.get_json(force=True, silent=True) or {}
    ok, message, doublon = suivi_donnees.ajouter(d)
    return jsonify(ok=ok, message=message, doublon=doublon), (200 if ok else 400)
