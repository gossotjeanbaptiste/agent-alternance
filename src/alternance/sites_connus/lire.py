import json
import sites_connus


def lire():
    """{clé: {"date": "AAAA-MM-JJ", "site", "email", "formulaire"}} ; {} si le fichier manque ou est illisible."""
    try:
        d = json.loads(sites_connus.fichier().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return d if isinstance(d, dict) else {}
