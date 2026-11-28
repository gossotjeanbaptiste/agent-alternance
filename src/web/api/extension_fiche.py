from flask import jsonify
from flask import request
import api


@api.api.post("/extension_fiche")
def extension_fiche():
    """Formulaire ouvert hors de LMAgent : données pour l'extension Chrome de LMAgent seulement (origine vérifiée ;
    adresse de la fiche donnée par Chrome lui-même, voir extension_lba.donnees_fiche)."""
    import extension_lba
    d = request.get_json(force=True, silent=True) or {}
    donnees = extension_lba.donnees_fiche(str(d.get("url") or ""), request.headers.get("Origin"))
    r = jsonify(ok=donnees is not None, donnees=donnees)
    r.headers["Cache-Control"] = "no-store"
    return r, (200 if donnees is not None else 404)
