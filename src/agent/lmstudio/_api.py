import json
import urllib.request


def _api(base, methode, chemin, corps=None, timeout=180):
    req = urllib.request.Request(base + chemin, method=methode,
                                 data=None if corps is None else json.dumps(corps).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        txt = r.read()
    return json.loads(txt) if txt else {}
