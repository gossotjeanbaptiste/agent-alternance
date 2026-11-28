from flask import jsonify
from flask import request
import api


@api.api.post("/extension/<jeton>")
def extension(jeton):
    """Données d'un formulaire prérempli, pour l'extension Chrome de LMAgent seulement (jeton à usage unique,
    origine de l'extension vérifiée ; pas de session ni de jeton d'interface : voir extension_lba.py)."""
    import extension_lba
    donnees = extension_lba.retirer(jeton, request.headers.get("Origin"))
    r = jsonify(ok=donnees is not None, donnees=donnees)
    r.headers["Cache-Control"] = "no-store"
    return r, (200 if donnees is not None else 404)
