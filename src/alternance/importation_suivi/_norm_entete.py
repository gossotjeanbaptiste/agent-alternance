import re
import unicodedata


def _norm_entete(texte):
    """« Date d'envoi » -> « date d envoi » : sans accents, majuscules ni ponctuation (comparaison des en-têtes)."""
    t = unicodedata.normalize("NFKD", str(texte or "")).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t).split())
