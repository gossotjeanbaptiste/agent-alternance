import json
import tour
import urllib.request
from tour import lmstudio


def modele_charge():
    """Notre modèle est-il déjà chargé sur la tour ? (sa mémoire est alors déjà réservée)"""
    try:
        base = lmstudio.T["url_lmstudio"].rstrip("/")
        base = base[:-3] if base.endswith("/v1") else base
        with urllib.request.urlopen(f"{base}/api/v1/models", timeout=5) as r:
            infos = json.loads(r.read())
        modele = tour._cfg.get("modele", "")
        return any(m.get("key") == modele and m.get("loaded_instances") for m in infos.get("models", []))
    except Exception:
        return False
