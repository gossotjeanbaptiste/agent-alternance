import re


def recherche_contact(l):
    """Recherche Google pour trouver l'adresse de contact (« Entreprise Ville contact recrutement email »)."""
    from urllib.parse import quote_plus
    lieu = str(l.get("Lieu") or "")
    ville = re.split(r"\b\d{5}\b", lieu)[-1].strip(" ,") or lieu
    return "https://www.google.com/search?q=" + quote_plus(
        f"{l.get('Entreprise') or ''} {ville} contact recrutement email".replace("  ", " ").strip())
