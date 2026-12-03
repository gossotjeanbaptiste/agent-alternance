import json
import urllib.parse
import urllib.request


def lire_json(url, parametres):
    """Requête GET sur une API publique (sans clé) et réponse JSON."""
    req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(parametres)}",
                                 headers={"User-Agent": "LMAgent", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())
