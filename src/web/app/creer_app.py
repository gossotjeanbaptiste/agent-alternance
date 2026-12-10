from datetime import timedelta
from flask import Flask
from flask import session
from pathlib import Path
import auth
import securite
import theme
import tour_web
import app


def creer_app():
    import emplacements
    web = emplacements.RESSOURCES / "web"   # dans l'exe : fichiers extraits ; depuis le code : dossier web/
    serveur_flask = Flask(__name__, template_folder=str(web / "templates"), static_folder=str(web / "static"))
    serveur_flask.secret_key = auth.cle_secrete()   # signe le cookie de session (gardée : on reste connecté après un redémarrage)
    serveur_flask.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Strict",
                      PERMANENT_SESSION_LIFETIME=timedelta(days=30),
                      MAX_CONTENT_LENGTH=25 * 1024 * 1024)   # fichier envoyé (CV, export LinkedIn) : refusé au-delà de 25 Mo
    serveur_flask.before_request(securite.proteger)

    @serveur_flask.url_defaults
    def version_statique(endpoint, values):
        """style.css?v=… : le navigateur reprend un fichier dès qu'il change (sinon il pouvait garder l'ancien
        script après une mise à jour : tri, groupes… cassés jusqu'à un rechargement forcé)."""
        if endpoint == "static" and values.get("filename"):
            try:
                values["v"] = int((Path(serveur_flask.static_folder) / values["filename"]).stat().st_mtime)
            except OSError:
                pass

    serveur_flask.context_processor(lambda: {"jeton": securite.JETON, "avec_tour": tour_web.disponible(), "statuts": app.STATUTS, "statuts_tries": app.alphabetique(app.STATUTS),
                                   "connecte": session.get("connecte"), "theme": theme.attribut(),
                                   "sans_lumieres": theme.sans_lumieres()})
    serveur_flask.register_blueprint(app.pages)
    serveur_flask.register_blueprint(app.api)
    serveur_flask.register_blueprint(app.api_rapport)
    serveur_flask.register_blueprint(app.api_linkedin)
    return serveur_flask
