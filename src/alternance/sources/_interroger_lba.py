import json
import sources


def _interroger_lba(c, v):
    """Réponse de l'API La Bonne Alternance autour de la ville v (dict), ou None en cas d'erreur (signalée)."""
    q = sources.urllib.parse.urlencode({"romes": ",".join(c["codes_rome"]), "latitude": v["lat"],
                                "longitude": v["lon"], "radius": v.get("rayon_km") or c["rayon_km"]})
    req = sources.urllib.request.Request(f"https://api.apprentissage.beta.gouv.fr/api/job/v1/search?{q}",
                                 headers={"Authorization": f"Bearer {c['jeton_api']}"})
    try:
        with sources.urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read())
    except Exception as e:
        sources.say(f"   ⚠️ La Bonne Alternance ({v['nom']}) : {e}")
        return None
