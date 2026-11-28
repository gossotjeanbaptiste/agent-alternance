import commun
import assistant


def _villes_connues():
    """Villes déjà présentes dans la config (importée ou précédente), par nom comparable."""
    c = assistant._lire(commun.donnees.chemin("config_alternance.json")) or {}
    lba = c.get("la_bonne_alternance") or {}
    connues = {}
    for v in (lba.get("villes") or []) + [lba.get("centre") or {}]:
        if isinstance(v, dict) and v.get("nom") and v.get("lat") is not None and v.get("lon") is not None:
            connues.setdefault(assistant._cle(v["nom"]), {"nom": v["nom"], "lat": v["lat"], "lon": v["lon"]})
    return connues
