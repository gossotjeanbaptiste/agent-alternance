import urllib.request
from agent import serveur


def ouvrir_surveille(req, timeout):
    """Comme urllib.request.urlopen (http seulement : la tour, ce PC), sur une connexion gardée (ConnexionGardee)."""
    http = urllib.request.HTTPHandler()
    http.http_open = lambda r: http.do_open(serveur.ConnexionGardee, r)
    return urllib.request.build_opener(http).open(req, timeout=timeout)
