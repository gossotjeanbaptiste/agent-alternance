def _decharger_sur(base, modele):
    """Décharge les instances du modèle chargées sur le serveur LM Studio « base » ; renvoie leur nombre
    (0 si le serveur est éteint ou injoignable)."""
    import json
    import urllib.request
    try:
        with urllib.request.urlopen(base + "/api/v1/models", timeout=5) as r:
            infos = json.loads(r.read())
    except Exception:
        return 0                          # serveur éteint ou injoignable : rien à décharger
    dechargees = 0
    for m in infos.get("models", []):
        if m.get("key") != modele:
            continue
        for inst in m.get("loaded_instances") or []:
            req = urllib.request.Request(base + "/api/v1/models/unload", method="POST",
                                         data=json.dumps({"instance_id": inst["id"]}).encode(),
                                         headers={"Content-Type": "application/json"})
            try:
                urllib.request.urlopen(req, timeout=60).close()
                dechargees += 1
            except Exception:
                pass
    return dechargees
