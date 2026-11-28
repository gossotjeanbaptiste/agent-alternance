from flask import jsonify
from flask import request
import api


@api.api.post("/extension_presente")
def extension_presente():
    """L'extension Chrome se signale (installée, Chrome démarré) : aucune donnée échangée, origine vérifiée."""
    import extension_lba
    ok = extension_lba.noter_presence(request.headers.get("Origin"))
    return jsonify(ok=ok), (200 if ok else 404)
