import json
import boucle


def reprendre():
    """Ce que les passages précédents ont laissé ouvert ({} s'il n'y a rien) ; le fichier est supprimé."""
    f = boucle.fichier()
    if f is None or not f.exists():
        return {}
    try:
        etat = json.loads(f.read_text(encoding="utf-8"))
    except ValueError:
        etat = {}
    f.unlink(missing_ok=True)
    return etat if isinstance(etat, dict) else {}
