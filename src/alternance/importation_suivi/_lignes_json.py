import json


def _lignes_json(donnees):
    """Lignes d'un fichier JSON : liste d'objets ({"Entreprise": …}) ou objet contenant une telle liste ; l'en-tête
    réunit toutes les clés, dans leur ordre d'apparition."""
    d = json.loads(donnees.decode("utf-8-sig"))
    if isinstance(d, dict):
        d = next((v for v in d.values() if isinstance(v, list)), [])
    objets = [o for o in d if isinstance(o, dict)] if isinstance(d, list) else []
    if not objets:
        raise ValueError("ce fichier JSON ne contient pas de liste de candidatures")
    entete = list(dict.fromkeys(k for o in objets for k in o))
    return [entete] + [[o.get(k, "") for k in entete] for o in objets]
