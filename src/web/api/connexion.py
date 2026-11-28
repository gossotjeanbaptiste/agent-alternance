from flask import current_app
from flask import jsonify
from flask import request
from flask import session
import api


@api.api.post("/connexion")
def connexion():
    """Premier lancement : crée le compte puis connecte ; sinon vérifie l'identifiant et le mot de passe."""
    import auth
    d = request.get_json(force=True, silent=True) or {}
    ident, mdp = str(d.get("identifiant") or ""), str(d.get("mot_de_passe") or "")
    if not auth.compte_existe():
        ok, message = auth.creer_compte(ident, mdp, str(d.get("confirmation") or ""))
        if ok:
            current_app.secret_key = auth.cle_secrete()
    else:
        ok, message = auth.verifier(ident, mdp)
    if not ok:
        return jsonify(ok=False, message=message), 401
    session.clear()
    session["connecte"] = auth.identifiant()
    session.permanent = bool(d.get("rester"))
    return jsonify(ok=True, message=message)
