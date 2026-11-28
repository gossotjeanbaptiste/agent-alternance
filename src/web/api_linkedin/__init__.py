"""Actions de la page LinkedIn : import de l'export (Connections.csv ou archive .zip) et ajout d'une relation."""
from flask import Blueprint


api_linkedin = Blueprint("api_linkedin", __name__, url_prefix="/api/linkedin")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par api_linkedin.nom
from .importer import importer  # noqa: E402,F401
from .ajouter import ajouter  # noqa: E402,F401
