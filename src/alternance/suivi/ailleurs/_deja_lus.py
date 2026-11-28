import donnees
import json
from suivi import ailleurs


def _deja_lus():
    try:
        return json.loads(donnees.chemin(ailleurs.FICHIER).read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return []
