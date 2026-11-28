"""Actions de la page Rapport : rapport rédigé par le modèle local (lancement, avancement)."""
from flask import Blueprint


api_rapport = Blueprint("api_rapport", __name__, url_prefix="/api/rapport")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.api.nom
from .rediger import rediger  # noqa: E402,F401
from .etat import etat  # noqa: E402,F401
