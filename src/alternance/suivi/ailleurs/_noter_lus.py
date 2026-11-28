import commun
import donnees
import json
from suivi import ailleurs


def _noter_lus(lus):
    if not commun.ESSAI:
        donnees.chemin(ailleurs.FICHIER).write_text(json.dumps(lus[-ailleurs.GARDES:], ensure_ascii=False, indent=1), encoding="utf-8")
