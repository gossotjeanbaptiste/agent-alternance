import json
import avancement


def lire():
    try:
        d = json.loads(avancement.fichier().read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}
