"""Protections de l'interface.

- l'en-tête Host doit être 127.0.0.1 ou localhost (protection « DNS rebinding ») ;
- toute action (POST) exige un jeton secret tiré au hasard à chaque démarrage, et une origine locale
  (empêche un site web ouvert dans ton navigateur d'envoyer des requêtes à l'interface) ;
- il faut être connecté (identifiant + mot de passe, voir auth.py) pour tout le reste que la page
  de connexion et les fichiers statiques (logo, style).
"""
import secrets


JETON = secrets.token_urlsafe(24)
LOCAUX = ("127.0.0.1", "localhost")
PUBLICS = {"static", "pages.connexion", "api.connexion"}   # accessibles sans être connecté
# accessibles pendant l'assistant de premier lancement (le reste y renvoie tant qu'il n'est pas terminé)
ASSISTANT = {"pages.assistant", "api.assistant", "api.assistant_cv", "api.deconnexion", "api.quitter"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par securite.nom
from .connecte import connecte  # noqa: E402,F401
from .proteger import proteger  # noqa: E402,F401
from .suite_sure import suite_sure  # noqa: E402,F401
