import http.client
import socket
from agent import serveur


class ConnexionGardee(http.client.HTTPConnection):
    """Connexion au modèle qui vérifie toutes les quelques secondes que l'autre côté est toujours là (keepalive TCP) :
    si le PC s'est endormi pendant la rédaction, la réponse de la tour est perdue ; au réveil, la vérification le
    découvre en quelques secondes au lieu d'attendre la fin du délai (15 min)."""

    def connect(self):
        super().connect()
        s = self.sock
        s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        for nom, valeur in (("TCP_KEEPIDLE", serveur.KEEPALIVE_S), ("TCP_KEEPINTVL", serveur.KEEPALIVE_INTERVALLE_S),
                            ("TCP_KEEPCNT", serveur.KEEPALIVE_ESSAIS)):
            if hasattr(socket, nom):
                try:
                    s.setsockopt(socket.IPPROTO_TCP, getattr(socket, nom), valeur)
                except OSError:
                    pass
