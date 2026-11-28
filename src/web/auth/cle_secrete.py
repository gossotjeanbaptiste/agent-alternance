import secrets
import auth


def cle_secrete():
    """Clé qui signe les cookies de session ; créée au besoin et gardée dans le fichier."""
    d = auth._lire()
    if not d.get("cle"):
        d["cle"] = secrets.token_hex(32)
        auth._ecrire(d)
    return d["cle"]
