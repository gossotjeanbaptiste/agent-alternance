import emplacements
import json
import auth


def _ecrire(d):
    auth.FICHIER.parent.mkdir(parents=True, exist_ok=True)
    emplacements.ecrire_d_un_coup(auth.FICHIER, json.dumps(d, ensure_ascii=False, indent=2))
