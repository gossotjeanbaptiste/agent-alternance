import json
import reglages_web


def _lire(fichier):
    try:
        return json.loads(reglages_web.FICHIERS[fichier]().read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
