from flask import abort
from flask import jsonify
from flask import redirect
from flask import request
import urllib.parse
import securite


def proteger():
    if request.host.rsplit(":", 1)[0] not in securite.LOCAUX:
        abort(403)
    if request.endpoint in ("api.extension", "api.extension_presente", "api.extension_fiche", "api.extension_site"):   # extension Chrome : ses propres contrôles
        return None
    if request.method == "POST":
        if request.headers.get("X-Jeton") != securite.JETON:
            abort(403)
        origine = request.headers.get("Origin")
        if origine and urllib.parse.urlparse(origine).hostname not in securite.LOCAUX:
            abort(403)
    if request.endpoint in securite.PUBLICS:
        return None
    if securite.connecte():
        import assistant
        if request.endpoint in securite.ASSISTANT or not assistant.a_faire():
            return None
        if request.path.startswith("/api/"):
            return jsonify(ok=False, message="Termine d'abord l'assistant de premier lancement."), 409
        return redirect("/assistant")
    if request.path.startswith("/api/"):
        return jsonify(ok=False, message="Connexion requise.", connexion=True), 401
    suite = request.full_path.rstrip("?") if request.path != "/" else ""
    return redirect("/connexion" + (f"?suite={urllib.parse.quote(suite)}" if suite else ""))
