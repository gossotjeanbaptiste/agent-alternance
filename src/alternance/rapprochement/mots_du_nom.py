import re
import rapprochement


def mots_du_nom(entreprise):
    """Mots d'au moins 5 lettres du nom, sans accents (« Forgeval Dev » -> [forgeval])."""
    import unicodedata
    s = unicodedata.normalize("NFKD", str(entreprise or "")).encode("ascii", "ignore").decode().lower()
    return [m for m in re.split(r"[^a-z0-9]+", s) if len(m) >= 5 and m not in rapprochement.MOTS_COURANTS]
