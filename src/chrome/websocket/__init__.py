"""Client WebSocket minimal (bibliothèque standard seulement) : juste ce qu'il faut pour parler à Chrome
(messages texte, trames masquées côté client, réponses non fragmentées ou fragmentées)."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par chrome.websocket.nom
from .web_socket import WebSocket  # noqa: E402,F401
