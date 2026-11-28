import json
import auth


def _lire():
    try:
        return json.loads(auth.FICHIER.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}
