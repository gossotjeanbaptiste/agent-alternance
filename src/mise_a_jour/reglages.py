import json
import mise_a_jour


def reglages():
    """(automatique ?, dépôt) d'après config.json."""
    try:
        c = json.loads(mise_a_jour.emplacements.config_agent().read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        c = {}
    return bool(c.get("mises_a_jour_auto", True)), str(c.get("mises_a_jour_depot") or mise_a_jour.DEPOT_DEFAUT)
