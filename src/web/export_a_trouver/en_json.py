import json
from datetime import date
import export_a_trouver


def en_json(fiches, erreur=None):
    """Pour un agent : {"consignes", "date", "erreur", "entreprises": [fiches, avec "email" vide à remplir]}."""
    return json.dumps({"consignes": export_a_trouver.CONSIGNES, "date": date.today().isoformat(), "erreur": erreur or "",
                       "entreprises": [{**f, "email": ""} for f in fiches]}, ensure_ascii=False, indent=2)
