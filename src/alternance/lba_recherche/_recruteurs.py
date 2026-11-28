import json
import urllib.request
import lba_recherche


def _recruteurs(lat, lon, romes):
    c = lba_recherche.CFG["la_bonne_alternance"]
    params = {"latitude": lat, "longitude": lon, "radius": lba_recherche.RAYON_KM}
    if romes:
        params["romes"] = ",".join(romes)
    req = urllib.request.Request(f"{lba_recherche.API_LBA}?{urllib.parse.urlencode(params)}",
                                 headers={"Authorization": f"Bearer {c['jeton_api']}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read())
    return (data.get("jobs") or []) + (data.get("recruiters") or [])
