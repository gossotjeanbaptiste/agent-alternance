"""
Interface web locale de lm_agent — accessible UNIQUEMENT depuis ce PC.

    python lmagent.py       (ou python src\\web\\app ; le navigateur s'ouvre sur http://127.0.0.1:8765)

Organisation (src/web/ : un dossier par sujet, une fonction par fichier) :
    app/              démarrage du serveur (ce paquet)
    securite/         accès réservé à ce PC, jeton contre les requêtes venues d'autres sites
    chemins.py        chemins du projet
    pages/            les pages affichées
    api/              les actions (changer un statut, lancer une routine, piloter la tour)
    suivi_donnees/    lecture du tableau, statistiques, modification d'une ligne
    routines/         lancement des routines en arrière-plan
    tour_web/         état et pilotage de la tour
    lettres/          lettres « À postuler » (fichier local et brouillons de la messagerie)
    parametres/       page Paramètres : signature des candidatures par formulaire
    auth/             compte de l'interface (identifiant + mot de passe haché), frein aux essais répétés
    relations/        relations LinkedIn dans les entreprises du tableau
    theme/            thème clair, sombre ou du système (réglage « interface.theme »)
    rapport/          page Rapport : bilan chiffré, rapport rédigé par le modèle (rapport/api)
    templates/        le HTML des pages        static/  style et JavaScript
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # modules de l'interface (src/web)
import auth  # noqa: E402
import chemins  # noqa: E402,F401
import securite  # noqa: E402
import theme  # noqa: E402
import tour_web  # noqa: E402
from api import api  # noqa: E402
from rapport.api import api_rapport  # noqa: E402
from api_linkedin import api_linkedin  # noqa: E402
from pages import pages  # noqa: E402
from tableau import STATUTS  # noqa: E402


HOTE, PORT = "127.0.0.1", 8765   # 127.0.0.1 = joignable uniquement depuis ce PC

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par app.nom
from .alphabetique import alphabetique  # noqa: E402,F401
from .creer_app import creer_app  # noqa: E402,F401
from .deja_lancee import deja_lancee  # noqa: E402,F401
from .lancer_interface import lancer_interface  # noqa: E402,F401
