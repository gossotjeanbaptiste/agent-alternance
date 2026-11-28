import json
import auth


def _ecrire(d):
    auth.FICHIER.parent.mkdir(parents=True, exist_ok=True)
    auth.FICHIER.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
