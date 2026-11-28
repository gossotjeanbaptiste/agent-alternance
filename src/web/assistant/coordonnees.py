import json
import assistant


def coordonnees(nom):
    """{"nom", "lat", "lon"} d'une commune française (geo.api.gouv.fr), ou None."""
    q = assistant.urllib.parse.urlencode({"nom": nom, "fields": "nom,centre,population", "boost": "population", "limit": 1})
    with assistant.urllib.request.urlopen(assistant.GEO + q, timeout=10) as r:
        res = json.loads(r.read())
    if not res or not (res[0].get("centre") or {}).get("coordinates"):
        return None
    lon, lat = res[0]["centre"]["coordinates"]
    return {"nom": res[0]["nom"], "lat": round(lat, 4), "lon": round(lon, 4)}
