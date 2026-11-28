"""Lancement de Chrome (profil à part, port de débogage local) et onglet piloté par le protocole DevTools."""
from chrome.websocket import WebSocket  # noqa: F401  (lu par les fonctions du paquet)


PORT = 9333   # port de débogage, seulement sur 127.0.0.1

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par chrome.session.nom
from .chrome_introuvable import ChromeIntrouvable  # noqa: E402,F401
from .trouver_chrome import trouver_chrome  # noqa: E402,F401
from ._json import _json  # noqa: E402,F401
from ._chrome_pret import _chrome_pret  # noqa: E402,F401
from ._lancer import _lancer  # noqa: E402,F401
from .ouvrir import ouvrir  # noqa: E402,F401
from .onglet import Onglet  # noqa: E402,F401
