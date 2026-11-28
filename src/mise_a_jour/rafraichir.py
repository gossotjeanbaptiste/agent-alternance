from datetime import datetime
import mise_a_jour


def rafraichir():
    """Cherche, sans rien installer, s'il y a du nouveau ; le résultat est gardé dans DISPONIBLE (lu par le bandeau
    « Nouvelle version disponible » des pages). Version installée : dernière version publiée sur GitHub ; depuis le
    code : nouveautés de la branche (git). Renvoie DISPONIBLE."""
    d = mise_a_jour.DISPONIBLE
    d.update(verifie=datetime.now().isoformat(timespec="seconds"), erreur="")
    if not mise_a_jour.emplacements.INSTALLEE:
        import maj_code
        n, branche = maj_code.nouveautes()
        d.update(disponible=n > 0, nouveautes=n, branche=branche, version="", msi="", page="")
        return d
    try:
        info = mise_a_jour.derniere_version(mise_a_jour.reglages()[1])
    except Exception as e:
        d.update(disponible=False, erreur=f"vérification impossible ({e})")
        return d
    plus = bool(info) and mise_a_jour.plus_recente(info["version"])
    d.update(disponible=plus, version=(info or {}).get("version", "").lstrip("v"), msi=(info or {}).get("msi", ""),
             page=(info or {}).get("page", ""), nouveautes=0)
    return d
