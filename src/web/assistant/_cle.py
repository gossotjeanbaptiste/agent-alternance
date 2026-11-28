import unicodedata


def _cle(nom):
    """Nom de ville comparable : minuscules, sans accents ni tirets."""
    s = unicodedata.normalize("NFD", str(nom)).encode("ascii", "ignore").decode().lower()
    return " ".join(s.replace("-", " ").replace("'", " ").split())
