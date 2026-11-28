import json
import urllib.request
import lba_recherche


def coordonnees(adresse):
    """(latitude, longitude) d'une adresse en France, ou None."""
    q = urllib.parse.urlencode({"q": adresse, "limit": 1})
    with urllib.request.urlopen(f"{lba_recherche.API_ADRESSE}?{q}", timeout=20) as r:
        points = json.loads(r.read()).get("features") or []
    if not points:
        return None
    lon, lat = points[0]["geometry"]["coordinates"]
    return lat, lon
