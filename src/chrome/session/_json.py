import json
import urllib.request
from chrome import session


def _json(chemin, methode="GET"):
    req = urllib.request.Request(f"http://127.0.0.1:{session.PORT}{chemin}", method=methode)
    with urllib.request.urlopen(req, timeout=5) as r:
        return json.loads(r.read())
