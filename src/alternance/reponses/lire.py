import json
import reponses as reponses_paquet


def lire():
    try:
        return json.loads(reponses_paquet.FICHIER.read_text(encoding="utf-8"))
    except Exception:
        return {}
