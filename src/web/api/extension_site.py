from flask import jsonify
from flask import request
import api


@api.api.post("/extension_site")
def extension_site():
    """Icône de l'extension cliquée sur le site d'une entreprise : données pour l'extension LMAgent seulement (origine
    vérifiée ; adresse de l'onglet donnée par Chrome lui-même, voir extension_lba.donnees_site)."""
    import extension_lba
    d = request.get_json(force=True, silent=True) or {}
    donnees = extension_lba.donnees_site(str(d.get("url") or ""), request.headers.get("Origin"))
    r = jsonify(ok=donnees is not None, donnees=donnees)
    r.headers["Cache-Control"] = "no-store"
    return r, (200 if donnees is not None else 404)
