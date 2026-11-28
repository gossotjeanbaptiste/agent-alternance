import re
import mails


def adresse_a_trouver(entreprise):
    """Adresse de remplacement propre à l'entreprise : « Pixelo Lyon » -> a-trouver@pixelo-lyon.invalid."""
    import unicodedata
    s = unicodedata.normalize("NFKD", str(entreprise or "")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:50].strip("-")
    return f"a-trouver@{s or 'entreprise'}{mails.A_TROUVER}"
