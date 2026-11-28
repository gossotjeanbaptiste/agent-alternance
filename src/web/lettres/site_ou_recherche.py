import re


def site_ou_recherche(l):
    """(site de l'entreprise ou "", recherche Google sur son nom et sa ville).
    Site : celui noté par la recherche (« Site : … » dans Notes), sinon le domaine de son adresse mail
    (sauf messageries grand public comme gmail.com)."""
    from urllib.parse import quote_plus
    from mails import DOMAINES_PERSO, adresses, domaine
    m = re.search(r"Site : (\S+)", str(l.get("Notes") or ""))
    site = m.group(1) if m else ""
    if not site:
        d = next((domaine(a) for a in adresses(l.get("Email")) if domaine(a) not in DOMAINES_PERSO), "")
        if d and d not in DOMAINES_PERSO and re.search(r"\.[a-z]{2,}$", d):
            site = "https://" + d
    lieu = str(l.get("Lieu") or "")
    ville = re.split(r"\b\d{5}\b", lieu)[-1].strip(" ,") or lieu
    return site, "https://www.google.com/search?q=" + quote_plus(f"{l.get('Entreprise') or ''} {ville}".strip())
