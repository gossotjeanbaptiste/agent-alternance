from flask import current_app
from flask import jsonify
from flask import request
from flask import session
import api


@api.api.post("/mot_de_passe")
def mot_de_passe():
    """Change le mot de passe ; les autres sessions (autres navigateurs) sont déconnectées, pas celle-ci."""
    import auth
    d = request.get_json(force=True, silent=True) or {}
    ok, message = auth.changer_mot_de_passe(str(d.get("actuel") or ""), str(d.get("nouveau") or ""),
                                             str(d.get("confirmation") or ""))
    if ok:
        current_app.secret_key = auth.cle_secrete()   # nouvelle clé : les anciens cookies ne valent plus rien
        session["connecte"] = auth.identifiant()       # celui-ci est re-signé avec la nouvelle clé
    return jsonify(ok=ok, message=message), (200 if ok else 400)
